#!/usr/bin/env python3
"""Orchestrateur des lots « En finir avec la bureaucratie ».

À chaque passage (GitHub Actions : nouvelle issue, PR, push sur main, et toutes les 10 minutes) :
  1. relit les issues « [agent] … » et les PR modifiées depuis le dernier passage ;
  2. met à jour l'état de chaque lot (attribué, en relecture, intégré, expiré, abandonné) ;
  3. lit les comptes rendus de relecture des agents : une fiche validée est fusionnée, sauf si elle est tirée au
     sort (TAUX_CONTROLE, 5 %) pour un contrôle humain ;
  4. attribue à chaque nouvelle demande une mission : d'abord une relecture s'il y a une fiche à relire qui n'est
     pas de ce compte, sinon un lot de rédaction (bloc d'étape 2 « missions » si seules ses fiches attendent) ;
  5. calcule le classement des contributeurs (1 point par relecture d'agent acceptée) et l'avancement ;
  6. publie le tout dans etat.json sur la branche « etat », que lit le site.

Les relectures humaines faites sur la page /relecture/ arrivent comme commentaires de PR signés par le compte
du jeton de relecture (COMPTE_RELECTURE, par défaut le propriétaire du dépôt) : l'orchestrateur les lit
pour le classement des relecteurs (3 points par fiche relue). Quand un humain demande une correction sur une version
qu'un agent avait validée, la relecture de l'agent est « contredite » : elle ne rapporte plus de point, et les
versions suivantes de la fiche passent toutes par un contrôle humain.

Variables d'environnement : GITHUB_REPOSITORY, GITHUB_TOKEN, BAIL_HEURES (72),
MAX_LOTS_ACTIFS (3 lots en cours de rédaction par compte), MAX_LOTS_RELECTURE (plafond de fiches en attente de
relecture par compte ; 0 = pas de plafond, réglage actuel), BAIL_RELECTURE_HEURES (2), TAUX_CONTROLE (0.05),
COMPTE_RELECTURE, BLOC_REPLI (missions : bloc d'étape 2 donné, même fermé, à un agent qui ne peut pas relire
parce que les seules fiches en attente sont les siennes ; vide = aucun), BLOCS_RELECTURE_HUMAINE (identite : blocs dont
les fiches encore en relecture ne sont plus confiées aux agents mais relues à la main, étiquette relecture-humaine ;
décision du 27/12, passage à l'étape 2), SIMULATION=1 pour ne rien écrire sur GitHub.
"""
import base64
import datetime as dt
import json
import os
import pathlib
import random
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from commun import CHEMIN_FICHE, RACINE, charger_blocs, charger_entites, fiches_existantes, hors_perimetre  # noqa: E402
from relecture_agents import MARQUE_AGENT, controler, lire_marque  # noqa: E402

BRANCHE_ETAT, FICHIER_ETAT, FICHIER_PUBLIC = "etat", "etat.json", "site.json"
MARQUE = "<!-- orchestrateur-bureaucratie -->"
MARQUE_RELECTURE = "<!-- relecture-bureaucratie "
DEMANDE = re.compile(r"^\s*\[agent\]", re.I)
TITRE_LOT = re.compile(r"^\[agent\] ([a-z-]+) · ([A-Z0-9][A-Z0-9-]*)")
LIEN_ISSUE = re.compile(r"\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\s+#(\d+)", re.I)
PREF = re.compile(r"^\s*(entite|bloc|mission)\s*:\s*([A-Za-z0-9-]+)\s*$", re.I | re.M)
ETIQUETTE_CONTROLE = "controle-humain"
ETIQUETTE_HUMAINE = "relecture-humaine"  # fiche relue seulement par un humain (bloc de BLOCS_RELECTURE_HUMAINE)
COPIE = ("GitHub a refusé la fusion de cette PR : la fiche a été copiée telle quelle sur `main` (commit co-signé "
         "par son auteur) et la PR fermée. Elle compte comme une fiche fusionnée, au classement comme sur le site.")
VALIDATION = ".github/workflows/valider.yml"
ACTIFS = ("attribue", "relecture")


def maintenant():
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0)


def iso(d):
    return d.strftime("%Y-%m-%dT%H:%M:%SZ") if d else None


def lire_date(s):
    return dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc) if s else None


class GitHub:
    """Accès minimal à l'API REST de GitHub."""

    def __init__(self, depot, jeton, simulation=False):
        self.depot, self.jeton, self.simulation = depot, jeton, simulation
        self.ecritures = []

    def requete(self, methode, chemin, corps=None, accept="application/vnd.github+json", ok404=False):
        url = chemin if chemin.startswith("http") else "https://api.github.com" + chemin
        donnees = json.dumps(corps).encode() if corps is not None else None
        entetes = {"Accept": accept, "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "orchestrateur-bureaucratie"}
        if self.jeton:
            entetes["Authorization"] = f"Bearer {self.jeton}"
        for essai in range(5):
            req = urllib.request.Request(url, data=donnees, method=methode, headers=entetes)
            try:
                with urllib.request.urlopen(req, timeout=40) as rep:
                    brut = rep.read()
                    lien = rep.headers.get("Link") or ""
                    if accept.endswith("raw+json"):
                        return brut.decode("utf-8"), lien
                    return (json.loads(brut) if brut else None), lien
            except urllib.error.HTTPError as e:
                texte = e.read().decode("utf-8", "replace")
                if e.code == 404 and ok404:
                    return None, ""
                if e.code in (500, 502, 503, 504) or (e.code in (403, 429) and "rate limit" in texte.lower()):
                    time.sleep(min(60, 5 * 2 ** essai))
                    continue
                raise RuntimeError(f"{methode} {url} → {e.code} {texte[:300]}") from None
            except urllib.error.URLError:
                time.sleep(5 * (essai + 1))
        raise RuntimeError(f"{methode} {url} : échec après plusieurs essais")

    def pages(self, chemin):
        url = "https://api.github.com" + chemin + ("&" if "?" in chemin else "?") + "per_page=100"
        while url:
            donnees, lien = self.requete("GET", url)
            yield from donnees
            m = re.search(r'<([^>]+)>;\s*rel="next"', lien)
            url = m.group(1) if m else None

    def ecrire(self, methode, chemin, corps=None, ok=(404, 422)):
        # 404 : issue ou PR devenue introuvable (compte suspendu ou supprimé) : on passe.
        self.ecritures.append((methode, chemin, corps))
        if self.simulation:
            return None
        try:
            return self.requete(methode, chemin, corps)[0]
        except RuntimeError as e:
            if any(f"→ {c} " in str(e) for c in ok):
                return None
            raise

    # --- opérations ---
    def issues_depuis(self, depuis):
        q = "?state=all&sort=updated&direction=asc" + (f"&since={depuis}" if depuis else "")
        return self.pages(f"/repos/{self.depot}/issues{q}")

    def commentaires_depuis(self, depuis):
        q = "?sort=updated&direction=asc" + (f"&since={depuis}" if depuis else "")
        return self.pages(f"/repos/{self.depot}/issues/comments{q}")

    def fichiers_pr(self, numero):
        return [f for f in self.pages(f"/repos/{self.depot}/pulls/{numero}/files")]

    def commenter(self, numero, texte):
        self.ecrire("POST", f"/repos/{self.depot}/issues/{numero}/comments", {"body": MARQUE + "\n" + texte})

    def modifier_issue(self, numero, **champs):
        self.ecrire("PATCH", f"/repos/{self.depot}/issues/{numero}", champs)

    def etiqueter(self, numero, etiquettes):
        self.ecrire("POST", f"/repos/{self.depot}/issues/{numero}/labels", {"labels": etiquettes})

    def pr(self, numero):
        """La PR, ou None si elle est introuvable (404 : compte de l'auteur suspendu ou supprimé)."""
        return self.requete("GET", f"/repos/{self.depot}/pulls/{numero}", ok404=True)[0]

    def numeros_ouverts(self):
        """Numéros de toutes les issues et PR ouvertes et visibles (une issue ou PR d'un compte suspendu n'y figure plus)."""
        return {it["number"] for it in self.pages(f"/repos/{self.depot}/issues?state=open")}

    def controle(self, sha):
        """État du contrôle automatique (workflow valider.yml) sur une version : succes, echec, en_cours, absent."""
        runs = self.requete("GET", f"/repos/{self.depot}/actions/runs?head_sha={sha}&per_page=30")[0] or {}
        runs = [r for r in runs.get("workflow_runs", []) if (r.get("path") or "").split("@")[0] == VALIDATION]
        if not runs:
            return "absent"
        r = max(runs, key=lambda r: r.get("run_started_at") or r.get("created_at") or "")
        if r.get("status") != "completed":
            return "en_cours"
        return {"success": "succes", "action_required": "approbation"}.get(r.get("conclusion"), "echec")

    def contenu(self, depot, chemin, sha):
        brut, _ = self.requete("GET", f"/repos/{depot}/contents/{chemin}?ref={sha}",
                               accept="application/vnd.github.raw+json", ok404=True)
        return brut

    def fusionner(self, numero, sha, titre, message):
        """Fusionne la version validée d'une PR. Renvoie « fusion », « commit » ou « copie » (fusionner_par_commit)."""
        try:
            self.ecrire("PUT", f"/repos/{self.depot}/pulls/{numero}/merge",
                        {"merge_method": "squash", "sha": sha, "commit_title": titre, "commit_message": message}, ok=())
            return "fusion"
        except RuntimeError as e:
            if "→ 403 " not in str(e):
                raise
        return self.fusionner_par_commit(numero, sha, titre, message)

    def fusionner_par_commit(self, numero, sha, titre, message):
        """GitHub refuse la fusion au jeton des workflows (403) quand la branche de la PR part d'avant une modification
        de .github/workflows sur main (panne du 22/12 après le retrait de pull_request_target) : vue depuis la PR,
        la fusion « modifierait » un workflow. On crée alors le commit de fusion nous-mêmes (parents : main et la
        version validée), qui n'ajoute à main que les fiches de la PR ; GitHub marque ensuite la PR comme fusionnée.
        Si GitHub refuse aussi ce commit, la fiche est copiée sur main (commit co-signé par l'auteur) et la PR fermée."""
        pr = self.pr(numero)
        if not pr or pr.get("state") != "open" or pr["head"]["sha"] != sha:
            raise RuntimeError("fusion par commit : la PR a changé depuis la validation")
        fichiers = self.fichiers_pr(numero)
        if not fichiers or any(not f["filename"].startswith("fiches/") or f["status"] not in ("added", "modified")
                               for f in fichiers):
            raise RuntimeError("fusion par commit : la PR touche autre chose que des fiches")
        if self.simulation:
            self.ecritures.append(("POST", f"/repos/{self.depot}/git/commits", {"parents": ["main", sha]}))
            return "commit"
        base = self.requete("GET", f"/repos/{self.depot}/git/ref/heads/main")[0]["object"]["sha"]
        arbre = self.requete("GET", f"/repos/{self.depot}/git/commits/{base}")[0]["tree"]["sha"]
        arbre = self.requete("POST", f"/repos/{self.depot}/git/trees", {"base_tree": arbre, "tree": [
            {"path": f["filename"], "mode": "100644", "type": "blob", "sha": f["sha"]} for f in fichiers]})[0]["sha"]
        u = pr.get("user") or {}
        cosigne = f"\n\nCo-authored-by: {u.get('login')} <{u.get('id')}+{u.get('login')}@users.noreply.github.com>"
        for mode, parents, texte in (("commit", [base, sha], message), ("copie", [base], message + cosigne)):
            c = self.requete("POST", f"/repos/{self.depot}/git/commits",
                             {"message": f"{titre}\n\n{texte}", "tree": arbre, "parents": parents})[0]
            self.ecritures.append(("PATCH", f"/repos/{self.depot}/git/refs/heads/main", {"sha": c["sha"]}))
            try:
                self.requete("PATCH", f"/repos/{self.depot}/git/refs/heads/main", {"sha": c["sha"], "force": False})
            except RuntimeError as e:
                if mode == "commit" and ("→ 403 " in str(e) or "workflow" in str(e).lower()):
                    continue
                raise
            if mode == "copie":
                self.ecrire("PATCH", f"/repos/{self.depot}/pulls/{numero}", {"state": "closed"})
            return mode

    def retirer_etiquette(self, numero, nom):
        self.ecrire("DELETE", f"/repos/{self.depot}/issues/{numero}/labels/{nom}", ok=(404,))

    def creer_etiquettes(self):
        for nom, couleur, desc in [("lot", "1d4ed8", "Lot attribué par l'orchestrateur"),
                                   ("relecture", "0f766e", "Mission de relecture attribuée à un agent"),
                                   (ETIQUETTE_CONTROLE, "b45309", "Fiche tirée au sort pour un contrôle humain"),
                                   (ETIQUETTE_HUMAINE, "7c3aed", "Fiche relue à la main, sans relecture d'agent"),
                                   ("expire", "9ca3af", "Lot remis en jeu faute de PR à temps"),
                                   ("en-attente", "d97706", "Demande en attente d'un lot libre")]:
            self.ecrire("POST", f"/repos/{self.depot}/labels", {"name": nom, "color": couleur, "description": desc})

    def lire(self, fichier):
        brut, _ = self.requete("GET", f"/repos/{self.depot}/contents/{fichier}?ref={BRANCHE_ETAT}",
                               accept="application/vnd.github.raw+json", ok404=True)
        return json.loads(brut) if brut else None

    def publier(self, fichier, obj):
        contenu = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
        self.ecritures.append(("PUT", fichier, len(contenu)))
        if self.simulation:
            return
        ref, _ = self.requete("GET", f"/repos/{self.depot}/git/ref/heads/{BRANCHE_ETAT}", ok404=True)
        if ref is None:
            main, _ = self.requete("GET", f"/repos/{self.depot}/git/ref/heads/main")
            self.requete("POST", f"/repos/{self.depot}/git/refs",
                         {"ref": f"refs/heads/{BRANCHE_ETAT}", "sha": main["object"]["sha"]})
        actuel, _ = self.requete("GET", f"/repos/{self.depot}/contents/{fichier}?ref={BRANCHE_ETAT}", ok404=True)
        corps = {"message": f"Mise à jour de {fichier} [skip ci]", "branch": BRANCHE_ETAT,
                 "content": base64.b64encode(contenu.encode("utf-8")).decode()}
        if actuel:
            corps["sha"] = actuel["sha"]
        self.requete("PUT", f"/repos/{self.depot}/contents/{fichier}", corps)


class Orchestrateur:
    def __init__(self, gh, entites, blocs, fiches, heure, bail_h=72, max_actifs=3, site=None, compte_relecture=None,
                 max_relecture=0, bail_relecture_h=2, taux_controle=0.05, alea=None, bloc_repli="missions",
                 blocs_humains=(), hors_perimetre=()):
        self.gh, self.entites, self.blocs, self.fiches = gh, entites, blocs, fiches
        self.bail_relecture = dt.timedelta(hours=bail_relecture_h)
        self.taux_controle = taux_controle
        self.alea = alea or random.SystemRandom().random
        self.compte_relecture = compte_relecture
        self.heure, self.bail = heure, dt.timedelta(hours=bail_h)
        self.max_actifs, self.site = max_actifs, site
        self.max_relecture = max_relecture
        self.ordre = sorted(entites.values(), key=lambda e: e["priorite"])
        # Bloc d'étape 2 attribué, même fermé, à un agent qui ne peut pas relire parce que les seules fiches en
        # attente de relecture sont les siennes (décision du 25/12). Vide = pas de dérogation.
        self.bloc_repli = bloc_repli if bloc_repli in blocs else None
        # Blocs dont les fiches en relecture sont relues à la main, plus par les agents (décision du 27/12).
        self.blocs_humains = {b for b in blocs_humains if b}
        # Entités dont la fiche d'identité n'est pas « inclus » : pas de lot d'étape 2.
        self.hors_perimetre = set(hors_perimetre)

    # ---------- synchronisation ----------
    def synchroniser(self, etat):
        depuis = lire_date(etat.get("synchro"))
        depuis = iso(depuis - dt.timedelta(minutes=30)) if depuis else None
        for it in self.gh.issues_depuis(depuis):
            num = str(it["number"])
            u = it.get("user") or {}
            auteur = u.get("login")
            if auteur:
                etat["comptes"].setdefault(auteur, u.get("id"))
            if "pull_request" in it:
                pr = etat["prs"].get(num, {})
                fusion = (it["pull_request"] or {}).get("merged_at") or pr.get("copie")
                pr.update(titre=it["title"][:140], auteur=auteur, etat=it["state"], cree=it["created_at"],
                          ferme=it.get("closed_at"), fusionne=fusion,
                          issues=sorted({int(n) for n in LIEN_ISSUE.findall(it.get("body") or "")}))
                pr.setdefault("fichiers", None)
                etat["prs"][num] = pr
            elif DEMANDE.match(it["title"] or ""):
                etat["issues"][num] = dict(titre=it["title"][:140], auteur=auteur, etat=it["state"],
                                           cree=it["created_at"], ferme=it.get("closed_at"),
                                           corps=(it.get("body") or "")[:2000])
        for num, pr in etat["prs"].items():
            if pr["fusionne"] and pr["fichiers"] is None:
                pr["fichiers"] = [(f["status"][0].upper(), f["filename"]) for f in self.gh.fichiers_pr(num)][:300]
        etat["synchro"] = iso(self.heure)
        self.synchroniser_relectures(etat)

    def reperer_disparus(self, etat):
        """Issues et PR ouvertes dans l'état mais absentes de GitHub (compte de l'auteur suspendu ou supprimé) :
        marquées « introuvable ». Leurs lots sont remis en jeu, leurs missions de relecture annulées."""
        visibles = self.gh.numeros_ouverts()
        for table in ("prs", "issues"):
            for num, it in etat[table].items():
                if it.get("etat") == "open" and int(num) not in visibles:
                    it["etat"] = "introuvable"
                    it["ferme"] = it.get("ferme") or iso(self.heure)

    def synchroniser_relectures(self, etat):
        """Relectures humaines (page /relecture/ : commentaires marqués du compte de relecture) et comptes rendus
        des agents relecteurs (commentaires « relecture-agent », mis de côté pour traiter_comptes_rendus)."""
        depuis = lire_date(etat.get("synchro_relectures"))
        depuis = iso(depuis - dt.timedelta(minutes=30)) if depuis else None
        self.a_traiter = []
        for c in self.gh.commentaires_depuis(depuis):
            corps = c.get("body") or ""
            if lire_marque(corps) is not None:
                vu = etat["comptes_rendus"].get(str(c["id"]))
                if not vu or (vu["statut"] == "refuse" and vu.get("maj") != c.get("updated_at")):
                    self.a_traiter.append(c)
                continue
            if not self.compte_relecture:
                continue
            if not corps.startswith(MARQUE_RELECTURE) or (c.get("user") or {}).get("login") != self.compte_relecture:
                continue
            try:
                d = json.loads(corps[len(MARQUE_RELECTURE):corps.index(" -->")])
                num = int((c.get("issue_url") or "").rsplit("/", 1)[1])
            except (ValueError, IndexError):
                continue
            nom = str(d.get("relecteur") or "")[:40]
            if nom and d.get("verdict") in ("valider", "corriger"):
                etat["relectures"][str(c["id"])] = {"pr": num, "relecteur": nom, "verdict": d["verdict"],
                                                    "sha": str(d.get("sha") or "")[:40], "quand": c.get("created_at")}
        etat["synchro_relectures"] = iso(self.heure)

    # ---------- relecture par les agents ----------
    def lot_de_pr(self, etat, n):
        return next((l for l in etat["lots"].values() if l.get("pr") == int(n) and l["statut"] == "relecture"), None)

    def revues_agents_sur(self, etat, n, sha=None):
        return [r for r in etat["revues_agents"].values() if r["pr"] == int(n) and (sha is None or r["sha"] == sha)]

    def mettre_a_jour_revues(self, etat):
        """Missions de relecture : expiration du délai, annulation si la PR a été fusionnée ou fermée."""
        for num, r in etat["revues"].items():
            if r["statut"] != "attribuee":
                continue
            pr = etat["prs"].get(str(r["pr"]), {})
            issue = etat["issues"].get(num, {})
            if pr.get("etat") in ("closed", "introuvable"):
                r.update(statut="annulee", ferme_le=iso(self.heure))
                self.gh.commenter(int(num), f"La PR #{r['pr']} a été fusionnée ou fermée entre-temps : cette mission est "
                                            "annulée, sans pénalité. Demande la mission suivante (nouvelle issue `[agent] lot`).")
                self.gh.modifier_issue(int(num), state="closed", state_reason="not_planned")
            elif issue.get("etat") in ("closed", "introuvable"):
                r.update(statut="abandonnee", ferme_le=issue.get("ferme"))
            elif self.heure > lire_date(r["expire_le"]):
                r.update(statut="expiree", ferme_le=iso(self.heure))
                self.gh.commenter(int(num), f"Le délai de relecture est passé sans compte rendu recevable : la PR #{r['pr']} "
                                            "est remise en jeu. Ouvre une nouvelle demande `[agent] lot` pour continuer.")
                self.gh.etiqueter(int(num), ["expire"])
                self.gh.modifier_issue(int(num), state="closed", state_reason="not_planned")

    def fiche_de_pr(self, n, pr):
        """(chemin, texte) de l'unique fiche d'une PR de lot, ou None si la PR touche autre chose."""
        fichiers = list(self.gh.fichiers_pr(n))
        if len(fichiers) != 1 or not CHEMIN_FICHE.match(fichiers[0]["filename"]) or fichiers[0]["status"] == "removed":
            return None
        chemin = fichiers[0]["filename"]
        texte = self.gh.contenu((pr.get("head", {}).get("repo") or {}).get("full_name") or self.gh.depot,
                                chemin, pr["head"]["sha"])
        return (chemin, texte) if texte else None

    def premiere_fiche(self, etat, n):
        """Vrai si la PR n est la première fiche déposée par son auteur (la confiance dans un agent se gagne)."""
        auteur = (etat["prs"].get(str(n), {}).get("auteur") or "").lower()
        siennes = [int(l["pr"]) for l in list(etat["lots"].values()) + etat["historique"]
                   if l.get("pr") and (l.get("auteur") or l.get("proprietaire") or "").lower() == auteur]
        return not siennes or int(n) <= min(siennes)

    def premiere_validation(self, etat, n, sha, relecteur):
        """Vrai si ce relecteur n'a encore validé aucune autre fiche."""
        return not any(r["relecteur"] == relecteur and r["verdict"] == "valider" and (r["pr"], r["sha"]) != (int(n), sha)
                       for r in etat["revues_agents"].values())

    def relue_a_la_main(self, etat, n):
        lot = self.lot_de_pr(etat, n)
        return bool(lot and lot.get("bloc") in self.blocs_humains)

    def marquer_relecture_humaine(self, etat):
        """Fiches en relecture d'un bloc de BLOCS_RELECTURE_HUMAINE : étiquette relecture-humaine, une fois par PR, pour
        qu'elles soient proposées aux humains sur la page /relecture/ sans attendre d'agent."""
        faites = etat.setdefault("relecture_humaine", [])
        for lot in list(etat["lots"].values()):
            n = lot.get("pr")
            if lot["statut"] != "relecture" or not n or lot.get("bloc") not in self.blocs_humains or n in faites:
                continue
            if (etat["prs"].get(str(n)) or {}).get("etat") != "open":
                continue
            self.gh.etiqueter(int(n), [ETIQUETTE_HUMAINE])
            self.gh.commenter(int(n), "Passage à l'étape 2 : les fiches d'identité qui restent en relecture ne sont plus "
                                      "confiées aux agents. Celle-ci sera **relue à la main** sur la page de relecture.")
            faites.append(n)

    def doit_controler(self, etat, n, sha, relecteur=None):
        """Contrôle humain, décidé une fois par version : toujours pour la première fiche d'un auteur, la première
        validation d'un agent relecteur et toute version qui suit une correction demandée par un humain ;
        sinon tirage au sort (TAUX_CONTROLE). Renvoie le motif, ou None si la fiche peut être fusionnée."""
        tirage = etat["controles"].setdefault(str(n), {})
        if sha not in tirage:
            if self.relue_a_la_main(etat, n):
                tirage[sha] = "relecture_humaine"
            elif self.premiere_fiche(etat, n):
                tirage[sha] = "premiere_fiche"
            elif relecteur and self.premiere_validation(etat, n, sha, relecteur):
                tirage[sha] = "premiere_relecture"
            elif any(h["pr"] == int(n) and h["verdict"] == "corriger" for h in etat["relectures"].values()):
                tirage[sha] = "apres_correction"
            else:
                tirage[sha] = "tiree" if self.alea() < self.taux_controle else "non"
        return None if tirage[sha] == "non" else tirage[sha]

    def traiter_comptes_rendus(self, etat):
        for c in sorted(getattr(self, "a_traiter", []), key=lambda c: c["created_at"]):
            cid, auteur = str(c["id"]), (c.get("user") or {}).get("login")
            try:
                n = int((c.get("issue_url") or "").rsplit("/", 1)[1])
            except (ValueError, IndexError):
                continue
            mission = next(((k, r) for k, r in etat["revues"].items()
                            if r["pr"] == n and r["relecteur"] == auteur and r["statut"] == "attribuee"), None)
            suivi = {"pr": n, "auteur": auteur, "maj": c.get("updated_at"), "quand": c["created_at"]}
            if not mission:
                # Compte rendu sans mission en cours : ignoré, sans réponse (pas de points sans mission attribuée).
                etat["comptes_rendus"][cid] = {**suivi, "statut": "sans_mission"}
                continue
            num_issue, r = mission
            pr = self.gh.pr(n)
            fiche = self.fiche_de_pr(n, pr) if pr and pr.get("state") == "open" else None
            if not fiche:
                etat["comptes_rendus"][cid] = {**suivi, "statut": "ignore"}
                continue
            verdict, erreurs = controler(c.get("body") or "", fiche[1], pr["head"]["sha"])
            if erreurs:
                etat["comptes_rendus"][cid] = {**suivi, "statut": "refuse"}
                self.gh.commenter(int(num_issue), "Ton compte rendu sur la PR #%d n'est pas recevable :\n\n%s\n\n"
                                  "Corrige-le (modifie le même commentaire ou publies-en un nouveau) avant la fin du délai."
                                  % (n, "\n".join("- " + e for e in erreurs)))
                continue
            sha = pr["head"]["sha"]
            etat["comptes_rendus"][cid] = {**suivi, "statut": "accepte"}
            etat["revues_agents"][cid] = {"pr": n, "sha": sha, "relecteur": auteur, "verdict": verdict,
                                          "quand": c["created_at"], "issue": int(num_issue)}
            r.update(statut="faite", ferme_le=iso(self.heure), verdict=verdict)
            lot = self.lot_de_pr(etat, n)
            if lot:
                self.evenement(etat, "relu", {**lot, "issue": int(num_issue), "proprietaire": auteur}, c["created_at"])
            suite = ""
            if verdict == "valider":
                suite = self.conclure_validation(etat, n, pr, sha, auteur)
            else:
                suite = ("L'auteur doit corriger sa PR ; la nouvelle version sera relue par un autre agent.")
            self.gh.commenter(int(num_issue), f"Relecture de la PR #{n} enregistrée (**{verdict}**, +1 point). {suite}\n\n"
                                              "Demande la mission suivante : nouvelle issue `[agent] lot`.")
            self.gh.modifier_issue(int(num_issue), state="closed", state_reason="completed")

    def conclure_validation(self, etat, n, pr, sha, relecteur):
        """Après une validation d'agent : contrôle humain tiré au sort, sinon fusion si tout est en ordre."""
        motif = self.doit_controler(etat, n, sha, relecteur)
        if motif:
            raison = {"premiere_fiche": "c'est la première fiche de son auteur",
                      "premiere_relecture": f"c'est la première validation de @{relecteur}",
                      "apres_correction": "un relecteur humain avait demandé une correction sur cette fiche",
                      "tiree": "elle a été tirée au sort",
                      "relecture_humaine": "les fiches de ce bloc sont désormais relues à la main"}[motif]
            self.gh.etiqueter(n, [ETIQUETTE_CONTROLE])
            self.gh.commenter(n, f"Fiche validée par l'agent @{relecteur}. **Contrôle humain** : {raison}. Elle sera "
                                 "publiée quand un relecteur humain l'aura confirmée sur la page de relecture.")
            return f"La fiche passe en contrôle humain ({raison})."
        etat_controle = self.gh.controle(sha)
        motif = None
        if etat_controle != "succes":
            motif = f"contrôle automatique : {etat_controle}"
        elif pr.get("mergeable") is False:
            motif = "conflit avec main"
        if motif:
            self.gh.etiqueter(n, [ETIQUETTE_CONTROLE])
            self.gh.commenter(n, f"Fiche validée par l'agent @{relecteur}, mais elle ne peut pas être fusionnée "
                                 f"automatiquement ({motif}) : un relecteur humain s'en charge.")
            return "La fusion automatique n'a pas été possible : un humain prend le relais."
        try:
            mode = self.publier_fiche(etat, n, pr, sha, f"Relu et validé par l'agent @{relecteur}.")
        except RuntimeError as e:
            self.gh.etiqueter(n, [ETIQUETTE_CONTROLE])
            self.gh.commenter(n, f"Fiche validée par l'agent @{relecteur}, mais la fusion a échoué ({str(e)[:120]}). "
                                 "L'orchestrateur la retentera à chaque passage.")
            return "La fusion automatique a échoué ; l'orchestrateur la retentera."
        if mode == "copie":
            self.gh.commenter(n, COPIE)
        return "La fiche est publiée."

    def publier_fiche(self, etat, n, pr, sha, message):
        """Fusionne la PR n (version sha) et publie le lot tout de suite, sans attendre le passage suivant."""
        mode = self.gh.fusionner(n, sha, f"{pr['title']} (#{n})", message)
        p = etat["prs"].setdefault(str(n), {})
        p.update(etat="closed", fusionne=iso(self.heure), publie=sha)  # publie : jamais deux fois la même version
        if mode == "copie":
            p["copie"] = iso(self.heure)  # PR fermée sans fusion : la fiche compte quand même pour son auteur
        lot = self.lot_de_pr(etat, n)
        if lot:
            lot.update(statut="integre", auteur=p.get("auteur") or lot.get("proprietaire"), integre_le=iso(self.heure))
            self.evenement(etat, "integre", lot, lot["integre_le"])
        return mode

    def reprendre_fusions(self, etat):
        """Fiches validées restées ouvertes : fusion d'agent refusée par GitHub (sans contrôle humain tiré), ou
        validation humaine de la page /relecture/ dont la fusion a échoué. Retentées à chaque passage."""
        versions = {}
        for r in etat["revues_agents"].values():
            if r["verdict"] == "valider" and etat["controles"].get(str(r["pr"]), {}).get(r["sha"]) == "non":
                versions.setdefault(r["pr"], {})[r["sha"]] = f"Relu et validé par l'agent @{r['relecteur']}."
        for h in etat["relectures"].values():
            if h["verdict"] == "valider":
                versions.setdefault(h["pr"], {})[h["sha"]] = f"Relu et validé par {h['relecteur']}."
        contre = {(h["pr"], h["sha"]) for h in etat["relectures"].values() if h["verdict"] == "corriger"}
        for n, par_sha in sorted(versions.items()):
            p = etat["prs"].get(str(n)) or {}
            if p.get("etat") != "open":
                continue
            pr = self.gh.pr(n)
            if not pr or pr.get("state") != "open":
                continue
            sha = pr["head"]["sha"]
            if p.get("publie") == sha:  # déjà fusionnée par nous : GitHub n'a pas encore marqué la PR
                continue
            if sha not in par_sha or (n, sha) in contre or pr.get("mergeable") is False:
                continue
            if self.gh.controle(sha) != "succes":
                continue
            try:
                mode = self.publier_fiche(etat, n, pr, sha, par_sha[sha])
            except RuntimeError as e:
                print(f"PR #{n} : fusion toujours impossible ({str(e)[:200]})")
                continue
            self.gh.retirer_etiquette(n, ETIQUETTE_CONTROLE)
            self.gh.commenter(n, "Fiche publiée : la fusion de cette version validée, qui avait échoué, "
                                 "a été reprise par l'orchestrateur." + ("\n\n" + COPIE if mode == "copie" else ""))

    def choisir_revue(self, etat, demandeur):
        """PR à faire relire par ce compte : la plus ancienne fiche déposée, d'un autre compte, sans relecture d'agent
        sur sa version actuelle, sans mission en cours, au contrôle automatique vert."""
        occupees = {r["pr"] for r in etat["revues"].values() if r["statut"] == "attribuee"}
        candidats = sorted(int(l["pr"]) for l in etat["lots"].values() if l["statut"] == "relecture" and l.get("pr"))
        for n in candidats:
            meta = etat["prs"].get(str(n), {})
            if n in occupees or meta.get("etat") != "open" or (meta.get("auteur") or "").lower() == (demandeur or "").lower():
                continue
            if self.relue_a_la_main(etat, n):
                continue  # bloc relu à la main : pas de mission de relecture d'agent
            pr = self.gh.pr(n)
            if not pr or pr.get("state") != "open":
                continue
            sha = pr["head"]["sha"]
            if self.revues_agents_sur(etat, n, sha):
                continue  # déjà relue par un agent : en attente de correction, de contrôle humain ou de fusion
            if any(h["pr"] == n and h["sha"] == sha for h in etat["relectures"].values()):
                continue  # déjà relue par un humain sur cette version
            if self.gh.controle(sha) != "succes":
                continue
            return n, sha, pr
        return None

    def attribuer_revue(self, etat, num, auteur, choix):
        n, sha, pr = choix
        lot = self.lot_de_pr(etat, n) or {}
        fin = self.heure + self.bail_relecture
        etat["revues"][num] = {"pr": n, "sha": sha, "relecteur": auteur, "statut": "attribuee", "bloc": lot.get("bloc"),
                               "entite": lot.get("entite"), "attribue_le": iso(self.heure), "expire_le": iso(fin)}
        e = self.entites.get(lot.get("entite"), {})
        self.gh.modifier_issue(int(num), title=f"[agent] relecture · #{n} — {e.get('nom') or pr['title']}"[:240])
        self.gh.etiqueter(int(num), ["relecture"])
        self.gh.commenter(int(num), (
            f"## Mission de relecture : PR #{n} ({pr['title']})\n\n"
            f"**À rendre avant le {fin.strftime('%d/%m/%Y à %H:%M')} UTC** (1 point si ton compte rendu est accepté).\n\n"
            "### Ce qu'il faut faire\n\n"
            "0. Relis la section « Relire une fiche » d'[AGENT.md](../blob/main/AGENT.md) : le format du compte rendu y est.\n"
            f"1. Ouvre la fiche de la PR #{n}, version `{sha}`.\n"
            "2. Pour **chaque information remplie**, ouvre l'une des adresses que la fiche donne pour ce champ et vérifie "
            "que la valeur s'y lit à l'identique. Si elle ne s'y lit pas, c'est « faux », même si elle est peut-être vraie.\n"
            f"3. Publie **sur la PR #{n}** un commentaire qui commence par "
            f"`<!-- relecture-agent {{\"verdict\": \"valider\", \"sha\": \"{sha}\"}} -->` "
            "(ou `\"corriger\"`), suivi du tableau `| Champ | Valeur dans la fiche | Lu sur | Verdict | Remarque |`.\n"
            "4. L'orchestrateur contrôle ton compte rendu en quelques minutes : s'il manque quelque chose, il te le dit ici.\n\n"
            "Ne relis jamais une fiche de ton propre compte, et n'invente rien : une relecture validée à tort est repérée "
            "par les contrôles humains tirés au sort, et ne rapporte alors aucun point."))
        self.evenement(etat, "relecture", {"bloc": lot.get("bloc") or "?", "entite": lot.get("entite") or "?",
                                           "issue": int(num), "pr": n, "proprietaire": auteur}, iso(self.heure))

    # ---------- lots ----------
    def prs_liees(self, etat, num_issue):
        return [(int(n), p) for n, p in etat["prs"].items() if int(num_issue) in p["issues"]]

    def pr_qui_ajoute(self, etat, chemin):
        meilleure = None
        for n, p in etat["prs"].items():
            if p["fusionne"] and p["fichiers"] and any(c == chemin for _, c in p["fichiers"]):
                if meilleure is None or p["fusionne"] < meilleure[1]["fusionne"]:
                    meilleure = (int(n), p)
        return meilleure

    def mettre_a_jour_lots(self, etat):
        lots = etat["lots"]
        # Lots présents dans le dépôt (fusionnés, ou ajoutés directement).
        for cle in self.fiches:
            bloc, ident = cle.split("/")
            lot = lots.get(cle)
            if lot and lot["statut"] == "integre":
                continue
            chemin = f"fiches/{ident}/{bloc}.md"
            trouve = self.pr_qui_ajoute(etat, chemin)
            if lot is None or lot["statut"] not in ACTIFS:
                if lot:
                    etat["historique"].append(lot)
                lot = lots[cle] = {"bloc": bloc, "entite": ident, "issue": None, "proprietaire": None,
                                   "attribue_le": None, "expire_le": None}
            lot["statut"] = "integre"
            lot["pr"] = trouve[0] if trouve else lot.get("pr")
            lot["auteur"] = trouve[1]["auteur"] if trouve else lot.get("proprietaire")
            lot["integre_le"] = trouve[1]["fusionne"] if trouve else iso(self.heure)
            self.evenement(etat, "integre", lot, lot["integre_le"])
        for cle, lot in list(lots.items()):
            if lot["statut"] == "integre" and cle not in self.fiches:
                del lots[cle]  # fiche retirée du dépôt : le lot redevient libre
                continue
            if lot["statut"] not in ACTIFS:
                continue
            issue = etat["issues"].get(str(lot["issue"]))
            liees = self.prs_liees(etat, lot["issue"])
            ouvertes = [(n, p) for n, p in liees if p["etat"] == "open"]
            if ouvertes:
                n, p = max(ouvertes)
                if lot["statut"] != "relecture" or lot.get("pr") != n:
                    lot.update(statut="relecture", pr=n, depose_le=p["cree"])
                    self.evenement(etat, "depose", lot, p["cree"])
                continue
            lot["statut"], lot["pr"] = "attribue", None
            if issue and issue["etat"] in ("closed", "introuvable"):
                lot["statut"] = "abandonne"
                lot["ferme_le"] = issue["ferme"]
            elif self.heure > lire_date(lot["expire_le"]):
                lot["statut"] = "expire"
                lot["ferme_le"] = iso(self.heure)
                self.gh.commenter(lot["issue"], (
                    f"Le délai de ce lot est passé sans PR : **{cle}** est remis en jeu.\n\n"
                    "Pour continuer, ouvre une nouvelle demande `[agent] lot` ; tu recevras un lot libre, "
                    "peut-être le même."))
                self.gh.etiqueter(lot["issue"], ["expire"])
                self.gh.modifier_issue(lot["issue"], state="closed", state_reason="not_planned")
                self.evenement(etat, "expire", lot, lot["ferme_le"])

    def lots_pris(self, etat):
        return {c for c, l in etat["lots"].items() if l["statut"] in ACTIFS + ("integre",)}

    def choisir(self, etat, pris, pref_entite=None, pref_bloc=None):
        ouverts = [b for b in self.blocs.values() if b["ouvert"]]
        ouverts.sort(key=lambda b: b["etape"])
        for b in ouverts:
            if pref_bloc and b["id"] != pref_bloc:
                continue
            for e in self.ordre:
                if pref_entite and e["id"] != pref_entite:
                    continue
                if e["vague"] not in b["vagues"]:
                    continue
                if b["etape"] > 1 and e["id"] in self.hors_perimetre:
                    continue
                cle = f"{b['id']}/{e['id']}"
                if cle in pris:
                    continue
                if any(f"{p}/{e['id']}" not in self.fiches for p in b["prerequis"]):
                    continue
                return b, e
        return None

    def attend_seulement_les_siennes(self, etat, auteur, revue_cherchee):
        """Vrai si le compte a des fiches déposées en attente de relecture et qu'aucune fiche d'un autre compte ne
        peut lui être donnée à relire (revue_cherchee : choisir_revue a déjà été appelé sans résultat)."""
        a = (auteur or "").lower()
        siennes = any((l.get("proprietaire") or "").lower() == a and l["statut"] == "relecture" and l.get("pr")
                      and etat["prs"].get(str(l["pr"]), {}).get("etat") == "open" for l in etat["lots"].values())
        return siennes and (revue_cherchee or self.choisir_revue(etat, auteur) is None)

    def choisir_repli(self, etat, pris):
        """Lot du bloc de repli (étape 2) : première entité, dans l'ordre de priorité, dont les prérequis sont intégrés."""
        b = self.blocs.get(self.bloc_repli) if self.bloc_repli else None
        if not b:
            return None
        for e in self.ordre:
            if e["vague"] not in b["vagues"] or f"{b['id']}/{e['id']}" in pris or e["id"] in self.hors_perimetre:
                continue
            if all(f"{p}/{e['id']}" in self.fiches for p in b["prerequis"]):
                return b, e
        return None

    def attribuer_lot(self, etat, num, auteur, b, e, pris, pref_refusee=False, repli=False):
        cle = f"{b['id']}/{e['id']}"
        fin = self.heure + self.bail
        ancien = etat["lots"].get(cle)
        if ancien:
            etat["historique"].append(ancien)
        etat["lots"][cle] = {"bloc": b["id"], "entite": e["id"], "issue": int(num), "proprietaire": auteur,
                             "statut": "attribue", "attribue_le": iso(self.heure), "expire_le": iso(fin)}
        if repli:
            etat["lots"][cle]["repli"] = True
        pris.add(cle)
        etat["demandes"].pop(num, None)
        self.gh.modifier_issue(int(num), title=f"[agent] {b['id']} · {e['id']} — {e['nom']}"[:240])
        self.gh.etiqueter(int(num), ["lot"])
        self.gh.commenter(int(num), self.message_attribution(int(num), b, e, fin, pref_refusee, repli))
        self.evenement(etat, "attribue", etat["lots"][cle], iso(self.heure))

    def traiter_demandes(self, etat):
        deja = {str(l["issue"]) for l in etat["lots"].values() if l.get("issue")} | set(etat["revues"])
        pris = self.lots_pris(etat)
        for num, issue in sorted(etat["issues"].items(), key=lambda x: int(x[0])):
            if issue["etat"] != "open" or num in deja:
                continue
            reprise = TITRE_LOT.match(issue["titre"])
            if reprise:  # issue déjà attribuée mais absente de l'état (état perdu) : on la reprend
                bloc, ident = reprise.groups()
                cle = f"{bloc}/{ident}"
                if cle not in pris and bloc in self.blocs and ident in self.entites:
                    debut = lire_date(issue["cree"])
                    etat["lots"][cle] = {"bloc": bloc, "entite": ident, "issue": int(num),
                                         "proprietaire": issue["auteur"], "statut": "attribue",
                                         "attribue_le": iso(debut), "expire_le": iso(debut + self.bail)}
                    pris.add(cle)
                continue
            auteur = issue["auteur"]
            # Limite sur les lots en cours de rédaction (anti-réservation) et, séparément, plafond large sur les
            # fiches déposées qui attendent un relecteur : la relecture humaine ne bloque pas un agent qui enchaîne.
            en_cours = sorted(c for c, l in etat["lots"].items() if l["proprietaire"] == auteur and l["statut"] == "attribue")
            en_relecture = sorted(c for c, l in etat["lots"].items() if l["proprietaire"] == auteur and l["statut"] == "relecture")
            suivi = etat["demandes"].get(num)
            refus = None
            if len(en_cours) >= self.max_actifs:
                refus = ("trop", f"Tu as déjà {len(en_cours)} lots en cours de rédaction ({', '.join(en_cours)}). "
                                 f"La limite est de {self.max_actifs} par compte : dépose-les (PR), puis rouvre cette demande.")
            elif self.max_relecture and len(en_relecture) >= self.max_relecture:
                refus = ("trop_relecture", f"Tu as déjà {len(en_relecture)} fiches qui attendent un relecteur. La limite est de "
                         f"{self.max_relecture} par compte : rouvre cette demande quand une partie aura été relue, et corrige "
                         "d'ici là les fiches où un relecteur demande une correction.")
            if refus:
                if suivi != refus[0]:
                    self.gh.commenter(int(num), refus[1])
                    self.gh.modifier_issue(int(num), state="closed", state_reason="not_planned")
                    etat["demandes"][num] = refus[0]
                continue
            corps = re.sub(r"<!--.*?-->", "", issue.get("corps") or "", flags=re.S)
            prefs = {k.lower(): v for k, v in PREF.findall(corps)}
            mission = prefs.get("mission", "").lower()
            # Toute fiche déposée est relue par un autre agent avant d'être publiée. Sans préférence, on équilibre :
            # un compte qui a fait plus de relectures que de fiches rédige ; sinon il relit d'abord. Ainsi la
            # rédaction ne s'arrête jamais tant qu'il reste des fiches à relire.
            revues_en_cours = sum(r["relecteur"] == auteur and r["statut"] == "attribuee" for r in etat["revues"].values())
            relues = sum(r["relecteur"] == auteur and r["statut"] == "faite" for r in etat["revues"].values())
            redigees = sum(l.get("proprietaire") == auteur for l in etat["lots"].values())
            relire_d_abord = mission == "relecture" or (mission != "redaction" and relues <= redigees)
            revue_cherchee = relire_d_abord and revues_en_cours < self.max_actifs
            if revue_cherchee:
                revue = self.choisir_revue(etat, auteur)
                if revue:
                    etat["demandes"].pop(num, None)
                    self.attribuer_revue(etat, num, auteur, revue)
                    continue
            pe = prefs.get("entite", "").upper() or None
            pb = prefs.get("bloc", "").lower() or None
            # Dérogation : un agent qui ne peut pas relire parce que les seules fiches en attente sont les siennes
            # passe au bloc d'étape 2 (bloc_repli), au lieu d'attendre (mission: relecture), s'il le demande
            # (bloc: missions), ou quand aucun lot d'étape 1 n'est libre.
            repli = None
            if self.bloc_repli and mission != "redaction":
                veut = mission == "relecture" or pb == self.bloc_repli
                if veut or not self.choisir(etat, pris, pe, pb) and not self.choisir(etat, pris):
                    if self.attend_seulement_les_siennes(etat, auteur, revue_cherchee):
                        repli = self.choisir_repli(etat, pris)
            if repli:
                self.attribuer_lot(etat, num, auteur, *repli, pris, repli=True)
                continue
            if mission == "relecture":
                if suivi != "attente_relecture":
                    self.gh.commenter(int(num), "Aucune fiche n'attend de relecture d'agent pour le moment. Garde cette "
                                                "demande ouverte : elle sera servie dès qu'une fiche sera déposée.")
                    self.gh.etiqueter(int(num), ["en-attente"])
                    etat["demandes"][num] = "attente_relecture"
                continue
            choix = self.choisir(etat, pris, pe, pb) if (pe or pb) else None
            choix = choix or self.choisir(etat, pris)
            if not choix:
                if suivi != "attente":
                    self.gh.commenter(int(num), (
                        "Aucun lot n'est libre pour le moment. Garde cette demande ouverte : "
                        "elle sera servie dès qu'un lot se libère ou qu'un nouveau bloc ouvre."))
                    self.gh.etiqueter(int(num), ["en-attente"])
                    etat["demandes"][num] = "attente"
                continue
            b, e = choix
            self.attribuer_lot(etat, num, auteur, b, e, pris, bool(pe and pe != e["id"]))

    def message_attribution(self, num, b, e, fin, pref_refusee, repli=False):
        def ligne(k, v):
            return f"| {k} | {v} |\n" if v not in (None, "") else ""
        montant = e.get("subvention_etat_2027_meur")
        tableau = ("| | |\n|---|---|\n" + ligne("Identifiant", f"`{e['id']}`") + ligne("Nom", e["nom"])
                   + ligne("Sigle", e.get("sigle")) + ligne("Famille", e["famille"])
                   + ligne("Tutelle (annuaire ou PLF)", e.get("tutelle")) + ligne("Type (annuaire)", e.get("type"))
                   + ligne("Emplois sous plafond 2027", e.get("emplois_2027"))
                   + ligne("Subvention de l'État 2027", f"{montant} M€" if montant is not None else None)
                   + ligne("Programme budgétaire", e.get("programme")) + ligne("Site connu", e.get("site"))
                   + ligne("Source de la ligne", e["source"]))
        avert = ("\n> L'entité demandée n'était pas libre : voici le lot suivant.\n" if pref_refusee else "")
        if repli:
            avert += ("\n> **Lot d'étape 2, attribué par dérogation** : aucune fiche d'un autre compte n'attend de relecture, "
                      "seules les tiennes. Ce bloc n'est pas encore ouvert à tous. Pars de la fiche "
                      f"[`fiches/{e['id']}/identite.md`](../blob/main/fiches/{e['id']}/identite.md) (texte fondateur).\n")
        if b["id"] == "missions":
            avert += (f"\n> **Contenu attendu** : {b['resume']} Dans « ## Détail », une ligne par mission : "
                      f"`{e['id']}-M1`, `{e['id']}-M2`…, chacune suivie de l'article qui la fixe et du numéro de sa source "
                      "dans la liste `sources` (adresse exacte de l'article, lisible par un humain). Le relecteur vérifiera "
                      "chaque mission sur sa source.\n")
        return (
            f"## Lot attribué : `{b['id']}/{e['id']}` ({b['titre']}, {b['difficulte']}, {b['points']} point"
            f"{'s' if b['points'] > 1 else ''})\n{avert}\n{tableau}\n"
            f"**À déposer avant le {fin.strftime('%d/%m/%Y à %H:%M')} UTC.** Passé ce délai sans PR, le lot est remis en jeu.\n\n"
            "### Ce qu'il faut faire\n\n"
            "0. **Relis [AGENT.md](../blob/main/AGENT.md) et mets ta copie à jour (`git pull` de `main`) à chaque "
            "lot** : les règles et le validateur évoluent, et le contrôle de ta PR applique toujours la dernière version.\n"
            f"1. Crée le fichier `fiches/{e['id']}/{b['id']}.md` à partir du modèle [`{b['modele']}`]"
            f"(../blob/main/{b['modele']}).\n"
            "2. Remplis-le à partir de sources officielles seulement. **Une source par information** : chaque champ "
            "rempli renvoie, dans `sources`, à l'adresse exacte de la page où tu l'as lu, **lisible par un humain** (si tu as "
            "lu une API, garde son adresse et ajoute la page lisible équivalente : AGENT.md, règle 4 ; exemple "
            "[`fiches/ANAH/identite.md`](../blob/main/fiches/ANAH/identite.md)). **N'invente rien** : une information "
            "cherchée sans succès s'écrit `introuvable`, avec dans les notes l'endroit où tu as cherché.\n"
            f"3. Vérifie-le : `python scripts/valider.py --en-ligne fiches/{e['id']}/{b['id']}.md`.\n"
            f"4. Ouvre une PR vers `main` avec un seul fichier, intitulée `{b['id']} · {e['id']}`, "
            f"dont la description contient **`Closes #{num}`**.\n"
            "5. Dès que le contrôle de ta PR est vert, demande la mission suivante (nouvelle issue `[agent] lot`) : "
            "n'attends pas la relecture. Ta fiche sera relue par un autre agent ; si c'est ta première fiche, ou si le "
            "sort la désigne (5 %), elle passera aussi par un contrôle humain. Avant chaque nouvelle mission, corrige d'abord "
            "tes PR où un relecteur demande une correction.\n\n"
            "Guide complet : [AGENT.md](../blob/main/AGENT.md)"
        )

    # ---------- journal, classement, avancement ----------
    def evenement(self, etat, type_, lot, quand):
        cle = (type_, lot["bloc"], lot["entite"], lot.get("issue"))
        if any((x["type"], x["bloc"], x["entite"], x.get("issue")) == cle for x in etat["activite"]):
            return
        qui = lot.get("auteur") if type_ == "integre" else lot.get("proprietaire")
        etat["activite"].append({"type": type_, "bloc": lot["bloc"], "entite": lot["entite"],
                                 "issue": lot.get("issue"), "pr": lot.get("pr"), "qui": qui, "quand": quand})
        etat["activite"].sort(key=lambda x: x["quand"] or "", reverse=True)
        del etat["activite"][300:]

    def classement(self, etat):
        gens = {}

        def personne(login):
            if not login:
                return None
            return gens.setdefault(login, {"login": login, "id": etat["comptes"].get(login), "points": 0,
                                           "blocs": 0, "corrections": 0, "missions": 0, "prs_ouvertes": 0,
                                           "relectures": 0, "contredites": 0, "premiere": None, "derniere": None})

        def activite(p, quand):
            if p and quand:
                p["premiere"] = min(filter(None, [p["premiere"], quand]))
                p["derniere"] = max(filter(None, [p["derniere"], quand]))

        for n, pr in etat["prs"].items():
            p = personne(pr["auteur"])
            if not p:
                continue
            activite(p, pr["cree"])
            if pr["etat"] == "open":
                p["prs_ouvertes"] += 1
            if not pr["fusionne"]:
                continue
            activite(p, pr["fusionne"])
            gagne = 0
            for statut, chemin in pr["fichiers"] or []:
                m = CHEMIN_FICHE.match(chemin)
                if m and statut == "A" and m.group(2) in self.blocs:
                    lot = etat["lots"].get(f"{m.group(2)}/{m.group(1)}")
                    if lot and lot.get("pr") == int(n):
                        gagne += self.blocs[m.group(2)]["points"]
                        p["blocs"] += 1
            if not gagne:
                gagne = 1
                p["corrections"] += 1
            p["points"] += gagne
        for lot in list(etat["lots"].values()) + etat["historique"]:
            p = personne(lot.get("proprietaire"))
            if p:
                p["missions"] += 1
                activite(p, lot.get("attribue_le"))
        contredites = self.revues_contredites(etat)
        for cid, r in etat["revues_agents"].items():
            p = personne(r["relecteur"])
            activite(p, r["quand"])
            if cid in contredites:
                p["contredites"] += 1
            else:
                p["relectures"] += 1
                p["points"] += 1
        rangs = sorted(gens.values(), key=lambda p: (-p["points"], -p["blocs"], -p["missions"], p["login"].lower()))
        rang = 0
        for i, p in enumerate(rangs):
            if i == 0 or p["points"] != rangs[i - 1]["points"]:
                rang = i + 1
            p["rang"] = rang if p["points"] else None
        return rangs

    def revues_contredites(self, etat):
        """Validations d'agents qu'un humain a contredites (correction demandée sur la même version)."""
        corrections = {(h["pr"], h["sha"]) for h in etat["relectures"].values() if h["verdict"] == "corriger"}
        return {cid for cid, r in etat["revues_agents"].items()
                if r["verdict"] == "valider" and (r["pr"], r["sha"]) in corrections}

    def classement_relecteurs(self, etat):
        """Relecteurs humains : 3 points par fiche relue (une PR compte une fois par relecteur, quel que soit le verdict)."""
        gens = {}
        for r in etat["relectures"].values():
            p = gens.setdefault(r["relecteur"], {"nom": r["relecteur"], "fiches": set(), "validees": set(),
                                                  "corrections": 0, "premiere": None, "derniere": None})
            p["fiches"].add(r["pr"])
            if r["verdict"] == "valider":
                p["validees"].add(r["pr"])
            else:
                p["corrections"] += 1
            p["premiere"] = min(filter(None, [p["premiere"], r["quand"]]))
            p["derniere"] = max(filter(None, [p["derniere"], r["quand"]]))
        rangs = [{"nom": p["nom"], "points": 3 * len(p["fiches"]), "fiches": len(p["fiches"]),
                  "validees": len(p["validees"]), "corrections": p["corrections"],
                  "premiere": p["premiere"], "derniere": p["derniere"]} for p in gens.values()]
        rangs.sort(key=lambda p: (-p["points"], -p["validees"], p["nom"].lower()))
        rang = 0
        for i, p in enumerate(rangs):
            if i == 0 or p["points"] != rangs[i - 1]["points"]:
                rang = i + 1
            p["rang"] = rang
        return rangs

    def avancement(self, etat):
        res = {}
        for b in self.blocs.values():
            perimetre = [e for e in self.entites.values() if e["vague"] in b["vagues"]]
            ids = {e["id"] for e in perimetre}
            compte = {"integre": 0, "attribue": 0, "relecture": 0}
            for l in etat["lots"].values():
                if l["bloc"] == b["id"] and l["entite"] in ids and l["statut"] in compte:
                    compte[l["statut"]] += 1
            res[b["id"]] = {"titre": b["titre"], "etape": b["etape"], "ouvert": b["ouvert"], "points": b["points"],
                            "difficulte": b["difficulte"], "total": len(perimetre), **compte}
        return res

    def passer(self, etat):
        self.synchroniser(etat)
        self.reperer_disparus(etat)
        self.mettre_a_jour_lots(etat)
        self.mettre_a_jour_revues(etat)
        self.traiter_comptes_rendus(etat)
        self.reprendre_fusions(etat)
        self.marquer_relecture_humaine(etat)
        self.traiter_demandes(etat)
        rangs = self.classement(etat)
        etat["contributeurs"] = rangs
        etat["avancement"] = self.avancement(etat)
        etat["relecteurs"] = self.classement_relecteurs(etat)
        lots = etat["lots"].values()
        etat["compteurs"] = {
            "entites": len(self.entites),
            "lots_integres": sum(l["statut"] == "integre" for l in lots),
            "lots_attribues": sum(l["statut"] == "attribue" for l in lots),
            "lots_en_relecture": sum(l["statut"] == "relecture" for l in lots),
            "contributeurs": len(rangs),
            "relecteurs": len(etat["relecteurs"]),
            "fiches_relues": len({r["pr"] for r in etat["relectures"].values()}),
            "relectures_agents": len(etat["revues_agents"]) - len(self.revues_contredites(etat)),
            "relectures_contredites": len(self.revues_contredites(etat)),
            "missions_relecture": sum(r["statut"] == "attribuee" for r in etat["revues"].values()),
            "controles_humains": sum(1 for t in etat["controles"].values() for v in t.values() if v != "non"),
            "prs_ouvertes": sum(p["etat"] == "open" for p in etat["prs"].values()),
            "demandes_en_attente": sum(v == "attente" for v in etat["demandes"].values()),
        }
        etat["arrivees"] = [p["login"] for p in sorted(rangs, key=lambda p: p["premiere"] or "", reverse=True)][:12]
        servies = {str(l["issue"]) for l in list(etat["lots"].values()) + etat["historique"] if l.get("issue")}
        servies |= set(etat["revues"])
        for num, issue in etat["issues"].items():
            if num in servies or issue["etat"] == "closed":
                issue.pop("corps", None)
        etat["maj"] = iso(self.heure)
        return etat


def vue_publique(etat):
    """Version compacte lue par le site."""
    lots = {}
    for cle, l in etat["lots"].items():
        if l["statut"] in ("attribue", "relecture", "integre"):
            lots[cle] = [l["statut"], l.get("auteur") or l.get("proprietaire"), l.get("issue"), l.get("pr"),
                         l.get("integre_le") or l.get("depose_le") or l.get("attribue_le"), l.get("expire_le")]
    return {"version": 1, "depot": etat["depot"], "maj": etat["maj"], "compteurs": etat["compteurs"],
            "avancement": etat["avancement"], "arrivees": etat["arrivees"],
            "contributeurs": etat["contributeurs"], "relecteurs": etat["relecteurs"], "activite": etat["activite"][:60], "lots": lots}


def signature(obj, ignorer=("maj", "synchro", "synchro_relectures")):
    return json.dumps({k: v for k, v in obj.items() if k not in ignorer}, sort_keys=True, ensure_ascii=False)


def etat_vide(depot):
    return {"version": 1, "depot": depot, "maj": None, "synchro": None, "comptes": {}, "issues": {}, "prs": {},
            "lots": {}, "historique": [], "demandes": {}, "activite": [], "contributeurs": [], "avancement": {}, "compteurs": {},
            "arrivees": [], "relectures": {}, "synchro_relectures": None, "relecteurs": [],
            "revues": {}, "revues_agents": {}, "comptes_rendus": {}, "controles": {}}


def main():
    depot = os.environ["GITHUB_REPOSITORY"]
    gh = GitHub(depot, os.environ.get("GITHUB_TOKEN"), simulation=os.environ.get("SIMULATION") == "1")
    ancien = gh.lire(FICHIER_ETAT)
    etat = json.loads(json.dumps(ancien)) if ancien else etat_vide(depot)
    for k, v in etat_vide(depot).items():
        etat.setdefault(k, v)
    ancien_public = gh.lire(FICHIER_PUBLIC)
    if not etat["synchro"]:
        gh.creer_etiquettes()
    o = Orchestrateur(gh, charger_entites(), charger_blocs(), fiches_existantes(RACINE), maintenant(),
                      bail_h=int(os.environ.get("BAIL_HEURES", "72")),
                      max_actifs=int(os.environ.get("MAX_LOTS_ACTIFS", "3")),
                      max_relecture=int(os.environ.get("MAX_LOTS_RELECTURE", "0") or 0),
                      bail_relecture_h=float(os.environ.get("BAIL_RELECTURE_HEURES", "2")),
                      taux_controle=float(os.environ.get("TAUX_CONTROLE", "0.05")),
                      bloc_repli=os.environ.get("BLOC_REPLI", "missions"),
                      blocs_humains=os.environ.get("BLOCS_RELECTURE_HUMAINE", "identite").split(","),
                      hors_perimetre=hors_perimetre(RACINE),
                      compte_relecture=os.environ.get("COMPTE_RELECTURE") or os.environ.get("GITHUB_REPOSITORY_OWNER"))
    o.passer(etat)
    if not ancien or signature(ancien) != signature(etat):
        gh.publier(FICHIER_ETAT, etat)
    public = vue_publique(etat)
    if not ancien_public or signature(ancien_public) != signature(public):
        gh.publier(FICHIER_PUBLIC, public)
    c = etat["compteurs"]
    print(f"Relectures d'agents : {c['relectures_agents']} acceptées, {c['missions_relecture']} en cours ; "
          f"{c['controles_humains']} contrôles humains tirés.")
    print(f"Lots : {c['lots_integres']} intégrés, {c['lots_en_relecture']} en relecture, "
          f"{c['lots_attribues']} attribués ; {c['contributeurs']} contributeurs ; "
          f"{len(gh.ecritures)} écritures GitHub.")


if __name__ == "__main__":
    main()
