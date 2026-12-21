#!/usr/bin/env python3
"""Test hors ligne de l'orchestrateur avec un faux GitHub : python scripts/test_orchestrateur.py"""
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
        return [it for it in self.items.values() if not depuis or it["updated_at"] >= depuis]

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


def main():
    entites, blocs = charger_entites(), charger_blocs()
    gh = FauxGitHub()
    t0 = dt.datetime(2026, 12, 21, 8, 0, tzinfo=dt.timezone.utc)
    etat = etat_vide("test/depot")
    fiches = {"identite/ANAH"}

    def passage(heure, max_relecture=10):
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
    verifier(rel["Marie"]["points"] == 1 and rel["Marie"]["corrections"] == 1 and rel["Marie"]["validees"] == 1,
             f"Marie : 1 point pour 1 fiche relue deux fois ({rel['Marie']})")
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
    verifier(pub["relecteurs"] and pub["relecteurs"][0]["points"] == 1, "relecteurs publiés dans la vue publique")
    verifier("identite/ADEME" in pub["lots"] and taille < 50_000, f"vue publique compacte ({taille} octets)")
    print(f"\n{verifier.echecs} échec(s)")
    sys.exit(1 if verifier.echecs else 0)


if __name__ == "__main__":
    main()
