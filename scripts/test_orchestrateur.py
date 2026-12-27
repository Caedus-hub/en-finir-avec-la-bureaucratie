#!/usr/bin/env python3
"""Test hors ligne de l'orchestrateur avec un faux GitHub : python scripts/test_orchestrateur.py"""
import copy
import datetime as dt
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from commun import charger_blocs, charger_entites  # noqa: E402
from orchestrateur import GitHub, Orchestrateur, etat_vide, iso, vue_publique  # noqa: E402


class FauxGitHub(GitHub):
    def __init__(self):
        super().__init__("test/depot", None, simulation=True)
        self.items, self.fichiers = {}, {}
        self.commentaires = {}
        self.coms = []

    def relecture(self, cid, pr, nom, verdict, quand, auteur="mainteneur"):
        corps = ('<!-- relecture-bureaucratie {"v":1,"relecteur":"%s","verdict":"%s","sha":"%s"} -->\n## Relecture'
                 % (nom, verdict, "a" * 40))
        self.coms.append({"id": cid, "body": corps, "user": {"login": auteur}, "created_at": quand,
                          "issue_url": f"https://api.github.com/repos/test/depot/issues/{pr}"})

    def issue(self, n, titre, auteur, quand, corps="", pr=False, issues=None, etat="open", fusion=None):
        it = {"number": n, "title": titre, "user": {"login": auteur, "id": n * 10}, "state": etat,
              "created_at": quand, "closed_at": None, "updated_at": quand,
              "body": corps + "".join(f"\nCloses #{i}" for i in issues or [])}
        if pr:
            it["pull_request"] = {"merged_at": fusion}
        self.items[n] = it

    def issues_depuis(self, depuis):
        return [it for it in self.items.values()
                if not it.get("disparu") and (not depuis or it["updated_at"] >= depuis)]

    def numeros_ouverts(self):
        return {n for n, it in self.items.items() if it["state"] == "open" and not it.get("disparu")}

    def commentaires_depuis(self, depuis):
        return [c for c in self.coms if not depuis or c["created_at"] >= depuis]

    def fichiers_pr(self, numero):
        return [{"status": s, "filename": f} for s, f in self.fichiers.get(int(numero), [])]

    def ecrire(self, methode, chemin, corps=None, ok=(422,)):
        self.ecritures.append((methode, chemin, corps))
        n = int(chemin.split("/issues/")[1].split("/")[0]) if "/issues/" in chemin else None
        if n and methode == "PATCH":
            self.items[n].update(corps)
            if corps.get("state") == "closed":
                self.items[n]["closed_at"] = "2026-12-21T00:00:00Z"
        if n and chemin.endswith("/comments"):
            self.commentaires.setdefault(n, []).append(corps["body"])
        if n:
            self.items[n]["updated_at"] = "2099-01-01T00:00:00Z"


def verifier(cond, msg):
    print(("OK  " if cond else "ÉCHEC ") + msg)
    if not cond:
        verifier.echecs += 1


verifier.echecs = 0


# ---------- relecture par les agents ----------
FICHE = """---
entite: {ident}
bloc: identite
nom_officiel: Ministère d'essai
siren: 130019763
categorie_juridique: 7113
statut_juridique: Administration centrale de l'État
tutelle: aucun
texte_fondateur: Décret n° 2025-1 du 1er janvier 2025
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052457210
site_officiel: https://www.essai.gouv.fr
perimetre: inclus
perimetre_motif: Ministère de plein exercice.
sources:
  - nom_officiel, statut_juridique, site_officiel, perimetre: https://lannuaire.service-public.gouv.fr/gouvernement/abc
  - siren, categorie_juridique: https://annuaire-entreprises.data.gouv.fr/entreprise/130019763
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=130019763
---
tutelle : aucun ministère parent dans l'annuaire.
"""
LIGNES_JUSTES = {
    "nom_officiel": "https://lannuaire.service-public.gouv.fr/gouvernement/abc",
    "siren": "https://recherche-entreprises.api.gouv.fr/search?q=130019763",
    "categorie_juridique": "https://annuaire-entreprises.data.gouv.fr/entreprise/130019763",
    "statut_juridique": "https://lannuaire.service-public.gouv.fr/gouvernement/abc",
    "tutelle": "notes",
    "texte_fondateur": "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052457210",
    "site_officiel": "https://lannuaire.service-public.gouv.fr/gouvernement/abc",
    "perimetre": "https://lannuaire.service-public.gouv.fr/gouvernement/abc",
}


def compte_rendu(sha, verdict="valider", sauf=(), faux=None):
    t = f'<!-- relecture-agent {{"verdict": "{verdict}", "sha": "{sha}"}} -->\n## Relecture\n\n'
    t += "| Champ | Valeur dans la fiche | Lu sur | Verdict | Remarque |\n|---|---|---|---|---|\n"
    for c, u in LIGNES_JUSTES.items():
        if c in sauf:
            continue
        v, r = ("faux", "la source donne 7120") if c == faux else ("juste", "")
        t += f"| {c} | … | {u} | {v} | {r} |\n"
    return t


class FauxGitHubAgents(FauxGitHub):
    def __init__(self):
        super().__init__()
        self.prs = {}

    def ajouter_pr(self, n, ident, auteur, quand, issue):
        self.issue(n, f"identite · {ident}", auteur, quand, pr=True, issues=[issue])
        self.prs[n] = {"number": n, "state": "open", "title": f"identite · {ident}", "mergeable": True,
                       "head": {"sha": f"{n:040d}", "repo": {"full_name": f"{auteur}/depot"}}}
        self.fichiers[n] = [("added", f"fiches/{ident}/identite.md")]
        self.textes = getattr(self, "textes", {})
        self.textes[f"fiches/{ident}/identite.md"] = FICHE.format(ident=ident)

    def commenter_pr(self, cid, n, auteur, corps, quand):
        self.coms = [c for c in self.coms if c["id"] != cid]
        self.coms.append({"id": cid, "body": corps, "user": {"login": auteur}, "created_at": quand, "updated_at": quand,
                          "issue_url": f"https://api.github.com/repos/test/depot/issues/{n}"})

    def commentaires_depuis(self, depuis):
        return [c for c in self.coms if not depuis or c.get("updated_at", c["created_at"]) >= depuis]

    def pr(self, numero):
        it = self.items.get(int(numero), {})
        return None if it.get("disparu") else self.prs.get(int(numero))

    def controle(self, sha):
        return "succes"

    def contenu(self, depot, chemin, sha):
        return self.textes.get(chemin)

    def fichiers_pr(self, numero):
        return [{"status": s, "filename": f} for s, f in self.fichiers.get(int(numero), [])]

    def ecrire(self, methode, chemin, corps=None, ok=(422,)):
        if "/pulls/" in chemin:  # fusion
            self.ecritures.append((methode, chemin, corps))
            return None
        n = int(chemin.split("/issues/")[1].split("/")[0]) if "/issues/" in chemin else None
        if n and n not in self.items:  # commentaire ou étiquette sur une PR inconnue du faux dépôt
            self.ecritures.append((methode, chemin, corps))
            return None
        return super().ecrire(methode, chemin, corps, ok)

    def fusionnee(self, n, quand):
        self.items[n].update(state="closed", closed_at=quand, updated_at=quand)
        self.items[n]["pull_request"]["merged_at"] = quand
        self.prs[n]["state"] = "closed"


def test_compte_disparu(entites, blocs):
    """Compte GitHub suspendu : ses issues et PR renvoient 404 et disparaissent des listes (panne du 22/12)."""
    gh = FauxGitHubAgents()
    etat = etat_vide("test/depot")
    t = dt.datetime(2026, 12, 22, 8, 0, tzinfo=dt.timezone.utc)

    def passage(minutes):
        Orchestrateur(gh, entites, blocs, set(), t + dt.timedelta(minutes=minutes), max_actifs=3,
                      compte_relecture="mainteneur", alea=lambda: 0.5).passer(etat)

    def h(minutes):
        return iso(t + dt.timedelta(minutes=minutes))

    gh.issue(1, "[agent] lot", "nico", h(0))
    passage(0)
    lot = next(k for k, l in etat["lots"].items() if l["issue"] == 1)
    gh.ajouter_pr(20, etat["lots"][lot]["entite"], "nico", h(5), 1)
    passage(5)
    gh.issue(2, "[agent] lot", "kev", h(10), corps="mission: relecture")
    passage(10)
    verifier(etat["revues"].get("2", {}).get("pr") == 20, "kev reçoit la PR 20 de nico à relire")
    # le compte de nico est suspendu : sa PR et son issue deviennent introuvables
    gh.items[1]["disparu"] = gh.items[20]["disparu"] = True
    gh.issue(3, "[agent] lot", "kev", h(20), corps="mission: relecture")
    try:
        passage(20)
        ok = True
    except Exception as e:  # noqa
        ok = False
        print("   ", e)
    verifier(ok, "compte disparu : le passage ne plante pas")
    verifier(etat["prs"]["20"]["etat"] == "introuvable", "PR du compte disparu marquée introuvable")
    verifier(etat["revues"]["2"]["statut"] == "annulee", "mission de relecture sur la PR disparue annulée")
    verifier(etat["lots"][lot]["statut"] not in ("relecture", "attribue"), "lot du compte disparu remis en jeu")
    verifier("3" not in etat["revues"], "aucune relecture attribuée sur une PR disparue")
    gh.issue(4, "[agent] lot", "kev", h(30))
    passage(30)
    verifier(any(l.get("issue") == 4 for l in etat["lots"].values()), "kev reçoit ensuite un lot à rédiger")


class GitHubRefus(GitHub):
    """Vrai client GitHub, API simulée : fusion refusée (403) comme pour les PR parties d'avant un changement de
    workflow (22/12) ; le commit de fusion fait à la main est accepté, ou refusé lui aussi (refuser_commit)."""
    def __init__(self, refuser_commit=False):
        super().__init__("test/depot", None)
        self.appels, self.refuser_commit = [], refuser_commit

    def requete(self, methode, chemin, corps=None, accept=None, ok404=False):
        self.appels.append((methode, chemin, corps))
        if chemin.endswith("/merge"):
            raise RuntimeError(f'{methode} {chemin} → 403 {{"message":"Resource not accessible by integration"}}')
        if "/pulls/7/files" in chemin:
            return [{"filename": "fiches/X/identite.md", "status": "added", "sha": "b" * 40}], ""
        if chemin.endswith("/pulls/7"):
            return {"state": "open", "head": {"sha": "h" * 40}, "user": {"login": "ana", "id": 42}}, ""
        if chemin.endswith("/git/ref/heads/main"):
            return {"object": {"sha": "m" * 40}}, ""
        if "/git/commits/" in chemin:
            return {"tree": {"sha": "t" * 40}}, ""
        if chemin.endswith("/git/trees"):
            return {"sha": "u" * 40}, ""
        if chemin.endswith("/git/commits"):
            return {"sha": f"c{len(corps['parents'])}"}, ""
        if chemin.endswith("/git/refs/heads/main"):
            if self.refuser_commit and corps["sha"] == "c2":
                raise RuntimeError("PATCH refs → 403 refusing to allow a GitHub App to create or update workflow")
            return {}, ""
        raise AssertionError(chemin)


def test_fusion_refusee(entites, blocs):
    """Panne du 22/12 : GitHub refuse la fusion au jeton des workflows ; commit de fusion, sinon copie."""
    gh = GitHubRefus()
    mode = gh.fusionner(7, "h" * 40, "identite · X (#7)", "Relu et validé par l'agent @bob.")
    commits = [c for m, ch, c in gh.appels if m == "POST" and ch.endswith("/git/commits")]
    arbres = [c for m, ch, c in gh.appels if m == "POST" and ch.endswith("/git/trees")]
    refs = [c for m, ch, c in gh.appels if m == "PATCH" and ch.endswith("/git/refs/heads/main")]
    verifier(mode == "commit", f"fusion refusée (403) : commit de fusion fait à la main ({mode})")
    verifier(commits and commits[0]["parents"] == ["m" * 40, "h" * 40], "parents : main puis la version validée")
    verifier(arbres and arbres[0]["tree"] == [{"path": "fiches/X/identite.md", "mode": "100644", "type": "blob",
                                               "sha": "b" * 40}] and arbres[0]["base_tree"] == "t" * 40,
             "le commit n'ajoute à main que la fiche de la PR")
    verifier(refs == [{"sha": "c2", "force": False}], "main avancée sans forcer")
    gh = GitHubRefus(refuser_commit=True)
    mode = gh.fusionner(7, "h" * 40, "identite · X (#7)", "Relu.")
    commits = [c for m, ch, c in gh.appels if m == "POST" and ch.endswith("/git/commits")]
    verifier(mode == "copie" and commits[-1]["parents"] == ["m" * 40], f"commit refusé aussi : copie ({mode})")
    verifier("Co-authored-by: ana <42+ana@users.noreply.github.com>" in commits[-1]["message"],
             "la copie est co-signée par l'auteur")
    verifier(("PATCH", "/repos/test/depot/pulls/7", {"state": "closed"}) in gh.appels, "PR fermée après la copie")
    try:
        GitHubRefus().fusionner(7, "z" * 40, "t", "m")
        ok = False
    except RuntimeError:
        ok = True
    verifier(ok, "pas de fusion à la main si la PR a changé depuis la validation")

    # Reprise : une fiche validée par un agent dont la fusion avait échoué est fusionnée au passage suivant ;
    # une version contredite par un humain ne l'est pas.
    gh = FauxGitHubAgents()
    etat = etat_vide("test/depot")
    t = dt.datetime(2026, 12, 22, 20, 0, tzinfo=dt.timezone.utc)

    def passage(minutes):
        Orchestrateur(gh, entites, blocs, set(), t + dt.timedelta(minutes=minutes), max_actifs=3,
                      compte_relecture="mainteneur", alea=lambda: 0.5).passer(etat)

    for i, (issue, pr, qui) in enumerate([(1, 20, "ana"), (2, 21, "ana")]):
        gh.issue(issue, "[agent] lot", qui, iso(t + dt.timedelta(minutes=i)), corps="mission: redaction")
        passage(i)
        lot = next(k for k, l in etat["lots"].items() if l["issue"] == issue)
        gh.ajouter_pr(pr, etat["lots"][lot]["entite"], qui, iso(t + dt.timedelta(minutes=i)), issue)
    passage(3)
    for pr in (20, 21):
        sha = gh.prs[pr]["head"]["sha"]
        etat["revues_agents"][f"r{pr}"] = {"pr": pr, "sha": sha, "relecteur": "bob", "verdict": "valider",
                                           "quand": iso(t), "issue": 99}
        etat["controles"][str(pr)] = {sha: "non"}
    etat["relectures"]["h21"] = {"pr": 21, "relecteur": "Léa", "verdict": "corriger",
                                 "sha": gh.prs[21]["head"]["sha"], "quand": iso(t)}
    passage(10)
    fusions = [ch for m, ch, c in gh.ecritures if ch.endswith("/merge")]
    verifier(fusions == ["/repos/test/depot/pulls/20/merge"], f"fusion reprise pour la PR 20 seulement ({fusions})")
    lot20 = next(l for l in etat["lots"].values() if l.get("pr") == 20)
    verifier(lot20["statut"] == "integre" and etat["prs"]["20"]["etat"] == "closed", "lot 20 publié")
    verifier(any("reprise par l'orchestrateur" in c for c in gh.commentaires.get(20, [])) or
             any(ch.endswith("/issues/20/comments") for m, ch, c in gh.ecritures), "commentaire de reprise sur la PR")
    passage(20)
    fusions = [ch for m, ch, c in gh.ecritures if ch.endswith("/merge")]
    verifier(len(fusions) == 1, "pas de seconde fusion au passage suivant")


def test_relecture_agents(entites, blocs):
    gh = FauxGitHubAgents()
    etat = etat_vide("test/depot")
    fiches = {"identite/ANAH"}
    t = dt.datetime(2026, 12, 22, 8, 0, tzinfo=dt.timezone.utc)
    tirages = [0.5]

    def passage(heure):
        Orchestrateur(gh, entites, blocs, set(fiches), heure, max_actifs=3, compte_relecture="mainteneur",
                      alea=lambda: tirages[0]).passer(etat)

    def h(minutes):
        return iso(t + dt.timedelta(minutes=minutes))

    # alice rédige sa première fiche (PR 20)
    gh.issue(1, "[agent] lot", "alice", h(0))
    passage(t)
    gh.ajouter_pr(20, etat["lots"][next(k for k, l in etat["lots"].items() if l["issue"] == 1)]["entite"], "alice", h(5), 1)
    passage(t + dt.timedelta(minutes=5))

    # bob demande un lot : il reçoit d'abord la relecture de la fiche d'alice
    gh.issue(2, "[agent] lot", "bob", h(10))
    passage(t + dt.timedelta(minutes=10))
    verifier(etat["revues"].get("2", {}).get("pr") == 20, "relecture d'abord : bob reçoit la PR 20 à relire")
    verifier(gh.items[2]["title"].startswith("[agent] relecture · #20"), "titre de la mission de relecture")
    verifier('relecture-agent {"verdict": "valider"' in gh.commentaires[2][-1], "le message donne la marque à copier")

    # compte rendu incomplet → refusé, la mission reste ouverte ; corrigé → accepté
    sha20 = gh.prs[20]["head"]["sha"]
    gh.commenter_pr(900, 20, "bob", compte_rendu(sha20, sauf=("siren",)), h(20))
    passage(t + dt.timedelta(minutes=20))
    verifier(etat["comptes_rendus"]["900"]["statut"] == "refuse" and "siren" in gh.commentaires[2][-1],
             "compte rendu incomplet refusé, avec le champ manquant")
    verifier(etat["revues"]["2"]["statut"] == "attribuee", "la mission reste ouverte après un refus")
    gh.commenter_pr(900, 20, "bob", compte_rendu(sha20), h(25))
    passage(t + dt.timedelta(minutes=25))
    verifier(etat["comptes_rendus"]["900"]["statut"] == "accepte" and gh.items[2]["state"] == "closed",
             "compte rendu corrigé accepté, mission fermée")
    verifier(etat["controles"]["20"][sha20] == "premiere_fiche", "première fiche d'alice : contrôle humain obligatoire")
    verifier(not any(m == "PUT" for m, *_ in gh.ecritures), "pas de fusion avant le contrôle humain")
    bob = next(p for p in etat["contributeurs"] if p["login"] == "bob")
    verifier(bob["points"] == 1 and bob["relectures"] == 1, f"bob : 1 point de relecture ({bob})")

    # un compte rendu sans mission ne rapporte rien
    gh.commenter_pr(901, 20, "dave", compte_rendu(sha20), h(26))
    passage(t + dt.timedelta(minutes=26))
    verifier(etat["comptes_rendus"]["901"]["statut"] == "sans_mission" and len(etat["revues_agents"]) == 1,
             "compte rendu sans mission ignoré")

    # contrôle humain validé : la fiche est fusionnée, alice gagne la confiance
    gh.relecture(902, 20, "Marie", "valider", h(30))
    gh.coms[-1]["updated_at"] = h(30)
    gh.fusionnee(20, h(31))
    fiches.add(f"identite/{gh.prs[20]['title'].split(' · ')[1]}")
    passage(t + dt.timedelta(minutes=31))

    # deuxième fiche d'alice (PR 21), relue par carol : première validation de carol → contrôle humain
    gh.issue(3, "[agent] lot", "alice", h(40), corps="mission: redaction")
    passage(t + dt.timedelta(minutes=40))
    lot3 = next(l for l in etat["lots"].values() if l.get("issue") == 3)
    gh.ajouter_pr(21, lot3["entite"], "alice", h(45), 3)
    passage(t + dt.timedelta(minutes=45))
    gh.issue(4, "[agent] lot", "carol", h(50))
    passage(t + dt.timedelta(minutes=50))
    verifier(etat["revues"].get("4", {}).get("pr") == 21, "carol reçoit la PR 21")
    sha21 = gh.prs[21]["head"]["sha"]
    gh.commenter_pr(903, 21, "carol", compte_rendu(sha21), h(55))
    passage(t + dt.timedelta(minutes=55))
    verifier(etat["controles"]["21"][sha21] == "premiere_relecture", "première validation de carol : contrôle humain")

    # un humain contredit carol : sa relecture ne compte plus
    gh.relecture(904, 21, "Marie", "corriger", h(60))
    gh.coms[-1]["updated_at"] = h(60)
    gh.coms[-1]["body"] = gh.coms[-1]["body"].replace('"sha":"' + "a" * 40, '"sha":"' + sha21)
    passage(t + dt.timedelta(minutes=60))
    carol = next(p for p in etat["contributeurs"] if p["login"] == "carol")
    verifier(carol["points"] == 0 and carol["contredites"] == 1, f"relecture contredite : 0 point ({carol})")

    # troisième fiche d'alice (PR 22), relue par bob (déjà fiable), non tirée au sort → fusion automatique
    gh.issue(5, "[agent] lot", "alice", h(70), corps="mission: redaction")
    passage(t + dt.timedelta(minutes=70))
    lot5 = next(l for l in etat["lots"].values() if l.get("issue") == 5)
    gh.ajouter_pr(22, lot5["entite"], "alice", h(75), 5)
    passage(t + dt.timedelta(minutes=75))
    # équilibre : bob a fait plus de relectures (1) que de fiches (0) → sans préférence, il reçoit une fiche à rédiger
    gh.issue(60, "[agent] lot", "bob", h(78))
    passage(t + dt.timedelta(minutes=78))
    verifier("60" not in etat["revues"] and any(l.get("issue") == 60 for l in etat["lots"].values()),
             "équilibre : bob, plus de relectures que de fiches, reçoit un lot à rédiger")
    gh.issue(6, "[agent] lot", "bob", h(80), corps="mission: relecture")
    passage(t + dt.timedelta(minutes=80))
    verifier(etat["revues"].get("6", {}).get("pr") == 22, f"bob reçoit la PR 22 ({etat['revues'].get('6')})")
    sha22 = gh.prs[22]["head"]["sha"]
    gh.commenter_pr(905, 22, "bob", compte_rendu(sha22), h(85))
    passage(t + dt.timedelta(minutes=85))
    verifier(etat["controles"]["22"][sha22] == "non", "ni première fiche ni première validation : pas de contrôle")
    verifier(any(m == "PUT" and c.endswith("/pulls/22/merge") for m, c, _ in gh.ecritures), "fusion automatique de la PR 22")
    verifier(lot5["statut"] == "integre" and lot5["auteur"] == "alice", "fiche fusionnée par l'orchestrateur : publiée tout de suite")
    gh.fusionnee(22, h(86))
    fiches.add(f"identite/{lot5['entite']}")

    # tirage au sort : avec un tirage sous 5 %, la fiche suivante va au contrôle humain
    tirages[0] = 0.01
    gh.issue(7, "[agent] lot", "alice", h(90), corps="mission: redaction")
    passage(t + dt.timedelta(minutes=90))
    lot7 = next(l for l in etat["lots"].values() if l.get("issue") == 7)
    gh.ajouter_pr(23, lot7["entite"], "alice", h(95), 7)
    passage(t + dt.timedelta(minutes=95))
    gh.issue(8, "[agent] lot", "bob", h(100), corps="mission: relecture")
    passage(t + dt.timedelta(minutes=100))
    sha23 = gh.prs[23]["head"]["sha"]
    gh.commenter_pr(906, 23, "bob", compte_rendu(sha23), h(105))
    passage(t + dt.timedelta(minutes=105))
    verifier(etat["controles"]["23"][sha23] == "tiree", "tirage sous le taux : contrôle humain")
    verifier(not any(c.endswith("/pulls/23/merge") for _, c, _ in gh.ecritures), "fiche tirée au sort non fusionnée")

    # alice demande une relecture alors que seules ses fiches attendent : sans bloc de repli, elle patiente
    gh.issue(9, "[agent] lot", "alice", h(110), corps="mission: relecture")
    Orchestrateur(gh, entites, blocs, set(fiches), t + dt.timedelta(minutes=110), max_actifs=3,
                  compte_relecture="mainteneur", alea=lambda: tirages[0], bloc_repli="").passer(etat)
    verifier("9" not in etat["revues"] and etat["demandes"].get("9") == "attente_relecture",
             "jamais de relecture de ses propres fiches")
    # avec le bloc de repli (réglage par défaut), la même demande reçoit un lot d'étape 2 « missions », même fermé,
    # sur une entité dont l'identité est intégrée
    passage(t + dt.timedelta(minutes=111))
    lot9 = next((l for l in etat["lots"].values() if l.get("issue") == 9), {})
    verifier(lot9.get("bloc") == "missions" and lot9.get("repli") and f"identite/{lot9.get('entite')}" in fiches,
             f"seules ses fiches attendent : lot d'étape 2 par dérogation ({lot9})")
    verifier("dérogation" in gh.commentaires[9][-1] and f"{lot9.get('entite')}-M1" in gh.commentaires[9][-1],
             "le message du lot explique la dérogation et la numérotation des missions")
    # bob, lui, a des fiches d'autres comptes à relire : pas de dérogation
    verifier(not any(l.get("repli") and l["proprietaire"] == "bob" for l in etat["lots"].values()),
             "pas de lot d'étape 2 pour qui peut relire")

    # une mission sans compte rendu expire après 2 h
    gh.prs[21]["head"]["sha"] = "f" * 40  # alice a corrigé la PR 21 : nouvelle version à relire
    gh.issue(11, "[agent] lot", "bob", h(115), corps="mission: relecture")
    passage(t + dt.timedelta(minutes=115))
    verifier(etat["revues"].get("11", {}).get("pr") == 21, "la version corrigée de la PR 21 repart en relecture")
    passage(t + dt.timedelta(minutes=115 + 121))
    verifier(etat["revues"]["11"]["statut"] == "expiree" and gh.items[11]["state"] == "closed", "mission expirée après 2 h")
    verifier(etat["compteurs"]["relectures_agents"] == 3 and etat["compteurs"]["relectures_contredites"] == 1,
             f"compteurs de relecture ({etat['compteurs']})")


def test_relecture_bloc():
    """Compte rendu d'agent sur une fiche de bloc d'étape 2 : une ligne par mission numérotée."""
    from relecture_agents import controler
    fiche = ("---\nentite: ANAH\nbloc: missions\nannee_des_donnees: 2026\nsources:\n"
             "  - https://exemple.gouv.fr/art-1\n  - https://exemple.gouv.fr/art-2\n---\n\n## Synthèse\n\nDeux missions.\n\n"
             "## Détail\n\n- ANAH-M1 : aider à rénover (source 1)\n- ANAH-M2 : lutter contre l'habitat indigne (source 2)\n")
    sha = "b" * 40

    def cr(lignes, verdict="valider"):
        t = f'<!-- relecture-agent {{"verdict": "{verdict}", "sha": "{sha}"}} -->\n## Relecture\n\n'
        t += "| Champ | Valeur dans la fiche | Lu sur | Verdict | Remarque |\n|---|---|---|---|---|\n"
        return t + "".join(f"| {c} | … | {u} | {v} | {r} |\n" for c, u, v, r in lignes)

    ok = cr([("ANAH-M1", "https://exemple.gouv.fr/art-1", "juste", ""), ("ANAH-M2", "https://exemple.gouv.fr/art-2", "juste", "")])
    v, err = controler(ok, fiche, sha)
    verifier(v == "valider" and not err, f"bloc missions : compte rendu complet accepté ({err})")
    v, err = controler(cr([("ANAH-M1", "https://exemple.gouv.fr/art-1", "juste", "")]), fiche, sha)
    verifier(v is None and any("ANAH-M2" in e for e in err), "bloc missions : une mission sans ligne → refus")
    v, err = controler(cr([("ANAH-M1", "https://ailleurs.fr/", "juste", ""),
                           ("ANAH-M2", "https://exemple.gouv.fr/art-2", "juste", "")]), fiche, sha)
    verifier(v is None and any("Lu sur" in e for e in err), "bloc missions : « Lu sur » hors des sources → refus")
    vide = fiche.split("## Détail")[0]
    v, err = controler(cr([]), vide, sha)
    verifier(v is None, "bloc missions sans mission numérotée : pas de validation")


def blocs_etape1(blocs):
    """Réglage d'avant le 27/12 (identite ouvert, missions fermé) : les tests historiques en dépendent."""
    b = copy.deepcopy(blocs)
    b["identite"]["ouvert"], b["missions"]["ouvert"], b["missions"]["vagues"] = True, False, [1, 2]
    return b


def test_etape2(entites, blocs):
    """27/12 : étape 2 ouverte (missions), identite fermé ; les fiches d'identité encore en relecture sont relues à la
    main (étiquette relecture-humaine, plus de mission de relecture d'agent) ; pas de lot d'étape 2 hors périmètre."""
    gh = FauxGitHubAgents()
    etat = etat_vide("test/depot")
    t = dt.datetime(2026, 12, 27, 8, 0, tzinfo=dt.timezone.utc)

    def h(minutes):
        return iso(t + dt.timedelta(minutes=minutes))

    # avant le passage : alice a une fiche d'identité en relecture (PR 20)
    gh.issue(1, "[agent] lot", "alice", h(0))
    Orchestrateur(gh, entites, blocs_etape1(blocs), set(), t, compte_relecture="mainteneur").passer(etat)
    ent = etat["lots"][next(k for k, l in etat["lots"].items() if l["issue"] == 1)]["entite"]
    gh.ajouter_pr(20, ent, "alice", h(5), 1)

    fiches = {"identite/MIN-EUROPE", "identite/MIN-INTERI"}

    def passage(minutes):
        Orchestrateur(gh, entites, blocs, set(fiches), t + dt.timedelta(minutes=minutes), compte_relecture="mainteneur",
                      blocs_humains=("identite",), hors_perimetre={"MIN-EUROPE"}, alea=lambda: 0.5).passer(etat)

    passage(10)
    verifier(etat["lots"][f"identite/{ent}"]["statut"] == "relecture", "étape 2 : la fiche d'identité reste en relecture")
    poses = [c for m, ch, c in gh.ecritures if ch.endswith("/issues/20/labels")]
    verifier(any("relecture-humaine" in c["labels"] for c in poses), "étape 2 : étiquette relecture-humaine posée")
    verifier(any("relue à la main" in c for c in gh.commentaires.get(20, [])), "étape 2 : message sur la PR")
    passage(15)
    poses2 = [c for m, ch, c in gh.ecritures if ch.endswith("/issues/20/labels")]
    verifier(len(poses2) == len(poses), "étape 2 : étiquette posée une seule fois")

    # bob demande un lot : pas de relecture d'agent de la fiche d'identité, un lot missions dans le périmètre
    gh.issue(2, "[agent] lot", "bob", h(20))
    passage(20)
    verifier("2" not in etat["revues"], "étape 2 : pas de mission de relecture d'agent sur une fiche d'identité")
    lot = next((k for k, l in etat["lots"].items() if l["issue"] == 2), None)
    verifier(lot == "missions/MIN-INTERI", f"étape 2 : lot missions, entité hors périmètre sautée ({lot})")
    gh.issue(3, "[agent] lot", "carol", h(25))
    passage(25)
    lot3 = next((k for k, l in etat["lots"].items() if l["issue"] == 3), None)
    verifier(lot3 is None, f"étape 2 : rien à attribuer sans fiche d'identité publiée ({lot3})")


def main():
    entites, blocs = charger_entites(), charger_blocs()
    test_etape2(entites, blocs)
    blocs = blocs_etape1(blocs)
    gh = FauxGitHub()
    t0 = dt.datetime(2026, 12, 21, 8, 0, tzinfo=dt.timezone.utc)
    etat = etat_vide("test/depot")
    fiches = {"identite/ANAH"}

    def passage(heure, max_relecture=0):
        Orchestrateur(gh, entites, blocs, set(fiches), heure, bail_h=72, max_actifs=2,
                      compte_relecture="mainteneur", max_relecture=max_relecture).passer(etat)

    # 3 demandes : alice (2), bob (1 avec préférence ADEME)
    gh.issue(1, "[agent] lot", "alice", iso(t0))
    gh.issue(2, "[agent] lot", "bob", iso(t0), corps="entite: ADEME")
    gh.issue(3, "[agent] lot", "alice", iso(t0), corps="<!-- entite: ADEME -->")
    gh.issue(4, "[agent] lot", "alice", iso(t0))  # 3e lot actif d'alice : refusé (max 2)
    gh.issue(5, "Bug sur le site", "carol", iso(t0))  # pas une demande
    passage(t0)
    lots = {k: v for k, v in etat["lots"].items() if v["statut"] == "attribue"}
    verifier(len(lots) == 3, f"3 lots attribués ({sorted(lots)})")
    verifier("identite/ADEME" in lots and lots["identite/ADEME"]["proprietaire"] == "bob", "préférence ADEME servie à bob")
    verifier("identite/ANAH" not in lots, "ANAH (déjà intégrée) non attribuée")
    premier = min(lots.values(), key=lambda l: l["issue"])
    verifier(premier["entite"] == "MIN-ACTION", f"le premier lot suit la priorité ({premier['entite']})")
    verifier(gh.items[4]["state"] == "closed" and etat["demandes"].get("4") == "trop", "4e demande refusée (limite)")
    verifier(gh.items[1]["title"].startswith("[agent] identite · MIN-ACTION"), "titre de l'issue mis à jour")
    verifier("Closes #1" in gh.commentaires[1][0], "le message d'attribution demande « Closes #1 »")
    verifier("5" not in etat["issues"], "une issue ordinaire est ignorée")

    # bob dépose une PR pour ADEME
    t1 = t0 + dt.timedelta(hours=5)
    gh.issue(10, "identite · ADEME", "bob", iso(t1), pr=True, issues=[2])
    passage(t1)
    verifier(etat["lots"]["identite/ADEME"]["statut"] == "relecture", "PR ouverte → lot en relecture")

    # bob enchaîne : sa fiche en relecture ne compte pas dans la limite de rédaction, seulement dans celle de relecture
    gh.issue(6, "[agent] lot", "bob", iso(t1))
    passage(t1, max_relecture=1)
    verifier(gh.items[6]["state"] == "closed" and etat["demandes"].get("6") == "trop_relecture",
             "demande refusée quand le plafond de fiches en relecture est atteint")
    verifier("attendent un relecteur" in gh.commentaires[6][-1], "message de refus propre à la relecture")
    gh.items[6].update(state="open", updated_at=iso(t1 + dt.timedelta(minutes=5)))
    passage(t1 + dt.timedelta(minutes=5))
    servi6 = [v for v in etat["lots"].values() if v.get("issue") == 6]
    verifier(servi6 and servi6[0]["statut"] == "attribue",
             "une fiche en relecture ne bloque pas le lot suivant (limite de rédaction à 2)")

    # relectures : Marie demande une correction puis valide (1 fiche), Jean valide ; un faux commentaire est ignoré
    gh.relecture(501, 10, "Marie", "corriger", iso(t1 + dt.timedelta(hours=1)))
    gh.relecture(502, 10, "Marie", "valider", iso(t1 + dt.timedelta(hours=2)))
    gh.relecture(503, 10, "Jean", "valider", iso(t1 + dt.timedelta(hours=2)))
    gh.relecture(504, 10, "Pirate", "valider", iso(t1 + dt.timedelta(hours=2)), auteur="quelquun")

    # fusion de la PR de bob
    t2 = t1 + dt.timedelta(hours=3)
    gh.items[10].update(state="closed", closed_at=iso(t2), updated_at=iso(t2))
    gh.items[10]["pull_request"]["merged_at"] = iso(t2)
    gh.fichiers[10] = [("added", "fiches/ADEME/identite.md")]
    gh.items[2].update(state="closed", closed_at=iso(t2), updated_at=iso(t2))
    fiches.add("identite/ADEME")
    passage(t2)
    lot = etat["lots"]["identite/ADEME"]
    verifier(lot["statut"] == "integre" and lot["auteur"] == "bob" and lot["pr"] == 10, "fusion → lot intégré, crédité à bob")
    top = etat["contributeurs"][0]
    verifier(top["login"] == "bob" and top["points"] == 1 and top["rang"] == 1, f"bob 1er du classement ({top})")

    rel = {p["nom"]: p for p in etat["relecteurs"]}
    verifier(set(rel) == {"Marie", "Jean"}, f"relecteurs comptés, faux commentaire ignoré ({sorted(rel)})")
    verifier(rel["Marie"]["points"] == 3 and rel["Marie"]["corrections"] == 1 and rel["Marie"]["validees"] == 1,
             f"Marie : 3 points pour 1 fiche relue deux fois ({rel['Marie']})")
    verifier(rel["Marie"]["rang"] == 1 and rel["Jean"]["rang"] == 1, "égalité de rang entre Marie et Jean")
    verifier(etat["compteurs"]["fiches_relues"] == 1, "compteur de fiches relues")
    n_avant = len(etat["relectures"])
    passage(t2 + dt.timedelta(minutes=10))
    verifier(len(etat["relectures"]) == n_avant, "pas de double comptage d'un passage à l'autre")

    # 72 h plus tard, alice n'a rien déposé : ses deux lots expirent, la demande 4 rouverte est servie ensuite
    t3 = t0 + dt.timedelta(hours=73)
    passage(t3)
    exp = [k for k, v in etat["lots"].items() if v["statut"] == "expire"]
    verifier(len(exp) == 2, f"2 lots expirés ({exp})")
    verifier(gh.items[1]["state"] == "closed", "issue du lot expiré fermée")
    gh.items[4].update(state="open", updated_at=iso(t3))
    passage(t3 + dt.timedelta(minutes=10))
    servi = [v for v in etat["lots"].values() if v.get("issue") == 4]
    verifier(servi and servi[0]["statut"] == "attribue", "demande rouverte servie quand la limite le permet")
    verifier(servi and servi[0]["entite"] == "MIN-ACTION", "le lot expiré est réattribué en premier")
    verifier(len(etat["historique"]) == 1, "l'ancien lot expiré est gardé dans l'historique")
    alice = next(p for p in etat["contributeurs"] if p["login"] == "alice")
    verifier(alice["missions"] == 3 and alice["rang"] is None, f"alice : 3 missions, pas de rang sans point ({alice['missions']})")

    # état perdu : une issue attribuée est reprise depuis son titre
    etat2 = etat_vide("test/depot")
    Orchestrateur(gh, entites, blocs, set(fiches), t3 + dt.timedelta(minutes=20), max_actifs=2).passer(etat2)
    verifier(any(v.get("issue") == 4 and v["statut"] == "attribue" for v in etat2["lots"].values()),
             "reconstruction de l'état depuis les titres des issues")

    pub = vue_publique(etat)
    taille = len(json.dumps(pub, ensure_ascii=False))
    verifier(pub["relecteurs"] and pub["relecteurs"][0]["points"] == 3, "relecteurs publiés dans la vue publique")
    verifier("identite/ADEME" in pub["lots"] and taille < 50_000, f"vue publique compacte ({taille} octets)")
    test_relecture_agents(entites, blocs)
    test_relecture_bloc()
    test_compte_disparu(entites, blocs)
    test_fusion_refusee(entites, blocs)
    print(f"\n{verifier.echecs} échec(s)")
    sys.exit(1 if verifier.echecs else 0)


if __name__ == "__main__":
    main()
