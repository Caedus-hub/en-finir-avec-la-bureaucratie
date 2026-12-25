#!/usr/bin/env python3
"""Validateur des fiches.

Usage :
  python scripts/valider.py fiches/ANAH/identite.md      # fichiers donnés
  python scripts/valider.py --tout                       # toutes les fiches du dépôt
  python scripts/valider.py --pr --racine pr --base SHA  # dans GitHub Actions (PR)
Option --en-ligne : vérifie aussi le SIREN dans l'API publique Recherche d'entreprises.

Les données de référence (entités, blocs) et ce script viennent toujours de la branche
principale ; --racine désigne le dossier où lire les fiches proposées.
"""
import argparse
import json
import os
import pathlib
import re
import subprocess
import sys
import urllib.parse
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from commun import CHEMIN_FICHE, charger_blocs, charger_entites, lire_entete, lire_sources, siren_valide  # noqa: E402

CLES_IDENTITE = {
    "entite", "bloc", "nom_officiel", "sigle", "siren", "categorie_juridique", "statut_juridique",
    "tutelle", "texte_fondateur", "texte_fondateur_url", "annee_creation", "siege", "site_officiel",
    "perimetre", "perimetre_motif", "rattachement", "sources",
}
OBLIGATOIRES_IDENTITE = ["nom_officiel", "siren", "categorie_juridique", "statut_juridique", "tutelle",
                         "texte_fondateur", "site_officiel", "perimetre", "perimetre_motif"]
PERIMETRES = {"inclus", "hors-champ", "doublon", "disparue", "categorie"}
# Champs dont chaque valeur doit renvoyer à la page où elle a été lue (liste « sources »).
CHAMPS_A_SOURCER = {"nom_officiel", "sigle", "siren", "categorie_juridique", "statut_juridique", "tutelle",
                    "texte_fondateur", "annee_creation", "siege", "site_officiel", "perimetre", "rattachement"}
# « aucun » : l'agent a vérifié que la chose n'existe pas (pas de SIREN, pas de tutelle…) : source ou explication en notes.
# « introuvable » : l'agent a cherché sans trouver ; il dit dans les notes où il a cherché. Jamais de valeur devinée.
SPECIAUX = ("aucun", "introuvable")
JAMAIS_INTROUVABLES = {"nom_officiel", "perimetre", "perimetre_motif"}
CLES_BLOC = {"entite", "bloc", "annee_des_donnees", "sources"}
URL = re.compile(r"^https?://[^\s<>\"]+$")
# Un lien Légifrance doit désigner un texte précis par son identifiant (JORFTEXT…, LEGITEXT…, LEGIARTI… : 8 lettres
# + 12 chiffres), lu sur une page ou dans les données ouvertes de la DILA ; pas de page de recherche ni d'adresse vague.
LEGIFRANCE = re.compile(r"^https?://(www\.)?legifrance\.gouv\.fr/", re.I)
ID_LEGIFRANCE = re.compile(r"/[A-Z]{8}\d{12}(/|$|\?|#)")
COURRIEL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
TELEPHONE = re.compile(r"(?<![\d.,])(?:\+33\s?|0)[1-9](?:[\s.-]?\d{2}){4}(?![\d.,])")


class Rapport:
    def __init__(self):
        self.erreurs, self.avertissements = [], []

    def erreur(self, fichier, msg):
        self.erreurs.append((fichier, msg))

    def avert(self, fichier, msg):
        self.avertissements.append((fichier, msg))


def verifier_siren_en_ligne(siren, entete, f, r):
    try:
        url = "https://recherche-entreprises.api.gouv.fr/search?" + urllib.parse.urlencode({"q": siren})
        req = urllib.request.Request(url, headers={"User-Agent": "validateur-fiches"})
        with urllib.request.urlopen(req, timeout=20) as rep:
            res = json.load(rep).get("results", [])
    except Exception as e:  # l'API peut être indisponible : on n'en fait pas une erreur
        r.avert(f, f"SIREN non vérifié en ligne ({e.__class__.__name__})")
        return
    trouve = next((x for x in res if x.get("siren") == siren), None)
    if not trouve:
        r.erreur(f, f"SIREN {siren} introuvable dans le répertoire Sirene")
        return
    nj = str(trouve.get("nature_juridique") or "")
    if entete.get("categorie_juridique") not in ("", "aucun", nj):
        r.erreur(f, f"categorie_juridique {entete['categorie_juridique']} ≠ Sirene {nj} ({trouve.get('nom_complet')})")
    if trouve.get("etat_administratif") == "C" and entete.get("perimetre") == "inclus":
        r.avert(f, f"Sirene indique que l'unité légale {siren} est cessée")


# Adresses faites pour les machines (API, archives brutes). Elles restent utiles aux agents, qui pourront relire
# les données plus tard, mais un relecteur humain n'y peut rien vérifier : chaque information qu'elles prouvent
# doit AUSSI renvoyer à une page lisible (le remplacement indiqué).
ADRESSES_MACHINE = (
    (re.compile(r"^https?://recherche-entreprises\.api\.gouv\.fr/", re.I),
     "la fiche lisible https://annuaire-entreprises.data.gouv.fr/entreprise/<SIREN>"),
    (re.compile(r"^https?://api-lannuaire\.service-public\.fr/", re.I),
     "la page de l'annuaire donnée par le champ « url_service_public » de l'API (https://lannuaire.service-public.gouv.fr/…)"),
    (re.compile(r"^https?://echanges\.dila\.gouv\.fr/", re.I),
     "le lien Légifrance du texte (AGENT.md, règle 7) ; « lu dans les données ouvertes de la DILA » va dans les notes"),
    (re.compile(r"^https?://(api\.[^/?#]*|[^/?#]*\.api\.[^/?#]*)([/?#]|$)|^https?://[^/?#]+/([^?#]*/)?api/"
                r"|\.(json|xml|zip|gz)([?#]|$)", re.I),
     "la page web lisible qui donne la même information"),
)


def page_lisible_pour(url):
    """None si l'adresse est lisible par un humain, sinon la page lisible à citer en plus."""
    for motif, remplacement in ADRESSES_MACHINE:
        if motif.search(url):
            return remplacement
    return None


def verifier_lien_legifrance(url, f, r):
    if LEGIFRANCE.match(url) and not ID_LEGIFRANCE.search(url):
        r.erreur(f, f"lien Légifrance sans identifiant de texte ({url[:80]}) : utiliser la forme "
                    "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000… (voir AGENT.md, règle 7)")


def verifier_sources_par_champ(entete, f, r, notes=""):
    """Chaque information remplie doit renvoyer à l'adresse où elle a été trouvée."""
    lignes, fautes = lire_sources(entete.get("sources"))
    for brut in fautes:
        if URL.match(brut.strip()):
            r.erreur(f, f"source sans champ : écrire « - champ, champ: {brut.strip()[:60]} » "
                        "(les champs que cette page prouve)")
        else:
            r.erreur(f, f"ligne de source illisible : « {brut[:80]} » (format : « - champ, champ: https://… »)")
    couverts, par_machine = set(), {}
    for _, u in lignes:
        verifier_lien_legifrance(u, f, r)
    for champs, u in lignes:
        for c in sorted(champs - CHAMPS_A_SOURCER):
            r.erreur(f, f"source : « {c} » n'est pas un champ à justifier ({', '.join(sorted(CHAMPS_A_SOURCER))})")
        remplacement = page_lisible_pour(u)
        if remplacement:
            for c in champs:
                par_machine.setdefault(c, remplacement)
        else:
            couverts |= champs
    tf_url = entete.get("texte_fondateur_url")
    if isinstance(tf_url, str) and URL.match(tf_url) and not page_lisible_pour(tf_url):
        couverts.add("texte_fondateur")
    for c in sorted(set(par_machine) - couverts):
        v = entete.get(c)
        if v in (None, "", [], "introuvable") or c not in CHAMPS_A_SOURCER:
            continue
        r.erreur(f, f"« {c} » n'a qu'une source d'API ou d'archive, illisible pour le relecteur : garde-la et ajoute "
                    f"{par_machine[c]} (AGENT.md, règle 4)")
        couverts.add(c)
    for cle in sorted(CHAMPS_A_SOURCER):
        v = entete.get(cle)
        if v == "introuvable":
            if cle in couverts:
                r.erreur(f, f"« {cle} » vaut « introuvable » mais une source lui est attribuée : remplis-le ou retire-le de « sources »")
            continue
        if v == "aucun" and cle not in couverts:
            if not re.search(r"(?<![a-z_])" + cle + r"(?![a-z_])", notes):
                r.erreur(f, f"« {cle} » vaut « aucun » : donne la source qui le montre, ou explique-le dans les notes "
                            f"en nommant le champ « {cle} »")
            continue
        if v in (None, "", []) or cle in couverts:
            continue
        r.erreur(f, f"« {cle} » est rempli mais aucune source ne le justifie : "
                    f"ajouter « - {cle}: <adresse de la page où tu l'as lu> » dans « sources »")
    if len({u for _, u in lignes if not page_lisible_pour(u)}) < 2:
        r.erreur(f, "« sources » : au moins deux pages différentes lisibles par un humain (les adresses d'API ne comptent pas)")


def valider_fiche(chemin_rel, racine, entites, blocs, r, en_ligne=False):
    f = chemin_rel
    m = CHEMIN_FICHE.match(chemin_rel)
    if not m:
        r.erreur(f, "chemin attendu : fiches/<IDENTIFIANT>/<bloc>.md (ex. fiches/ANAH/identite.md)")
        return
    ident, bloc = m.groups()
    if ident not in entites:
        r.erreur(f, f"identifiant « {ident} » absent de data/entites.json")
    if bloc not in blocs:
        r.erreur(f, f"bloc « {bloc} » inconnu (voir data/blocs.json)")
        return
    chemin = pathlib.Path(racine) / chemin_rel
    brut = chemin.read_bytes()
    if len(brut) > 80_000:
        r.erreur(f, "fiche trop longue (plus de 80 Ko)")
    try:
        texte = brut.decode("utf-8")
    except UnicodeDecodeError:
        r.erreur(f, "le fichier doit être encodé en UTF-8")
        return
    try:
        entete, corps = lire_entete(texte)
    except ValueError as e:
        r.erreur(f, f"en-tête : {e}")
        return
    if entete.get("entite") != ident:
        r.erreur(f, f"« entite: {entete.get('entite')} » ne correspond pas au dossier {ident}")
    if entete.get("bloc") != bloc:
        r.erreur(f, f"« bloc: {entete.get('bloc')} » ne correspond pas au fichier {bloc}.md")
    sources = entete.get("sources")
    if bloc == "identite":
        verifier_sources_par_champ(entete, f, r, notes=re.sub(r"<!--.*?-->", "", corps, flags=re.S))
    elif not isinstance(sources, list) or len(sources) < 2:
        r.erreur(f, "« sources » doit être une liste d'au moins deux adresses")
    else:
        for s in sources:
            if not URL.match(s):
                r.erreur(f, f"source qui n'est pas une adresse web : {s[:80]}")
        if len([s for s in sources if URL.match(s) and not page_lisible_pour(s)]) < 2:
            r.erreur(f, "« sources » : au moins deux pages lisibles par un humain (les adresses d'API ne comptent pas)")
    sans_commentaires = re.sub(r"<!--.*?-->", "", texte, flags=re.S)
    if COURRIEL.search(sans_commentaires):
        r.erreur(f, "adresse électronique trouvée : pas de coordonnées personnelles dans les fiches")
    if TELEPHONE.search(sans_commentaires):
        r.erreur(f, "numéro de téléphone trouvé : pas de coordonnées dans les fiches")
    if "Mode d'emploi (à supprimer)" in texte:
        r.avert(f, "le mode d'emploi du modèle est resté dans la fiche")

    if bloc == "identite":
        for cle in sorted(set(entete) - CLES_IDENTITE):
            r.erreur(f, f"clé inconnue « {cle} » (voir modeles/identite.md)")
        for cle in OBLIGATOIRES_IDENTITE:
            v = entete.get(cle)
            if v in (None, "", []):
                aide = "" if cle in JAMAIS_INTROUVABLES else (
                    " (si tu as cherché sans trouver, écris « introuvable » et dis dans les notes où tu as cherché ; "
                    "n'invente jamais une valeur)")
                r.erreur(f, f"« {cle} » est obligatoire{aide}")
        for cle, v in entete.items():
            if v != "introuvable" and not (isinstance(v, list) and "introuvable" in v):
                continue
            if cle in JAMAIS_INTROUVABLES or cle in ("entite", "bloc", "sources"):
                r.erreur(f, f"« {cle} » ne peut pas valoir « introuvable »")
            elif v != "introuvable":
                r.erreur(f, f"« {cle} » : écrire « {cle}: introuvable » sur une seule ligne, pas dans une liste")
            elif not re.search(r"(?<![a-z_])" + cle + r"(?![a-z_])", re.sub(r"<!--.*?-->", "", corps, flags=re.S)):
                r.erreur(f, f"« {cle} » vaut « introuvable » : explique dans les notes, en nommant le champ « {cle} », "
                            "où tu as cherché")
        tut = entete.get("tutelle")
        if tut not in (None, "", *SPECIAUX) and not isinstance(tut, list):
            r.erreur(f, "« tutelle » doit être une liste (une ligne « - » par ministère), « aucun » ou « introuvable »")
        siren = entete.get("siren", "")
        cat = entete.get("categorie_juridique", "")
        if siren == "introuvable" and cat not in ("", *SPECIAUX):
            r.erreur(f, "SIREN introuvable : « categorie_juridique » doit valoir « introuvable » (elle se lit dans Sirene)")
        if siren and siren not in SPECIAUX:
            if not siren_valide(siren):
                r.erreur(f, f"SIREN « {siren} » invalide (9 chiffres sans espace, clé de contrôle)")
            elif en_ligne:
                verifier_siren_en_ligne(siren, entete, f, r)
            if cat and not re.fullmatch(r"\d{4}", cat):
                r.erreur(f, "« categorie_juridique » : code INSEE à 4 chiffres attendu (ex. 7389)")
        elif siren == "aucun" and cat not in ("", "aucun"):
            r.erreur(f, "pas de SIREN : « categorie_juridique » doit valoir « aucun »")
        site = entete.get("site_officiel", "")
        if site and site not in SPECIAUX and not URL.match(site):
            r.erreur(f, "« site_officiel » : adresse web, « aucun » ou « introuvable »")
        url = entete.get("texte_fondateur_url", "")
        if url and not URL.match(url):
            r.erreur(f, "« texte_fondateur_url » : adresse web attendue")
        elif url:
            verifier_lien_legifrance(url, f, r)
            if page_lisible_pour(url):
                r.erreur(f, f"« texte_fondateur_url » doit être une page lisible ({url[:80]}) : "
                            f"mets {page_lisible_pour(url)}")
        annee = entete.get("annee_creation", "")
        if annee and annee != "introuvable" and not (re.fullmatch(r"\d{4}", annee) and 1500 <= int(annee) <= 2027):
            r.erreur(f, "« annee_creation » : année sur 4 chiffres")
        per = entete.get("perimetre", "")
        if per and per not in PERIMETRES:
            r.erreur(f, f"« perimetre » : une valeur parmi {', '.join(sorted(PERIMETRES))}")
        rat = entete.get("rattachement", "")
        if per in ("doublon",) and not rat:
            r.erreur(f, "perimetre « doublon » : indiquer l'identifiant de l'autre entité dans « rattachement »")
        if rat:
            if rat == ident:
                r.erreur(f, "« rattachement » ne peut pas désigner l'entité elle-même")
            elif rat not in entites:
                r.erreur(f, f"« rattachement » : identifiant « {rat} » absent de data/entites.json")
        if per == "categorie" and len(corps.strip()) < 40:
            r.erreur(f, "perimetre « categorie » : lister les établissements dans les notes")
    else:
        for cle in sorted(set(entete) - CLES_BLOC):
            r.erreur(f, f"clé inconnue « {cle} » (voir modeles/bloc.md)")
        if not re.fullmatch(r"\d{4}", entete.get("annee_des_donnees", "")):
            r.erreur(f, "« annee_des_donnees » : année sur 4 chiffres")
        if "## Synthèse" not in corps:
            r.erreur(f, "section « ## Synthèse » manquante")
        if bloc == "missions" and not re.search(rf"\b{re.escape(ident)}-M\d+\b", corps):
            r.erreur(f, f"bloc missions : numéroter chaque mission « {ident}-M1 », « {ident}-M2 »… (voir le message du lot)")


def fichiers_de_la_pr(racine, base):
    sortie = subprocess.run(["git", "-C", racine, "diff", "--name-status", "--no-renames", base, "HEAD"],
                            check=True, capture_output=True, text=True).stdout
    lignes = [l.split("\t") for l in sortie.splitlines() if l.strip()]
    return [(s[0], s[-1]) for s in lignes]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("fichiers", nargs="*")
    p.add_argument("--tout", action="store_true")
    p.add_argument("--pr", action="store_true")
    p.add_argument("--racine", default=str(pathlib.Path(__file__).resolve().parent.parent))
    p.add_argument("--base")
    p.add_argument("--en-ligne", action="store_true")
    a = p.parse_args()
    entites, blocs = charger_entites(), charger_blocs()
    r = Rapport()
    racine = a.racine
    cibles = list(a.fichiers)
    if a.tout:
        cibles = sorted(str(x.relative_to(racine)).replace("\\", "/")
                        for x in pathlib.Path(racine, "fiches").glob("**/*.md"))
    if a.pr:
        changes = fichiers_de_la_pr(racine, a.base)
        ajoutees = []
        for statut, chemin in changes:
            if chemin.startswith("fiches/"):
                if statut.startswith("D"):
                    r.avert(chemin, "fiche supprimée : à confirmer par un mainteneur")
                else:
                    cibles.append(chemin)
                    if statut.startswith("A"):
                        ajoutees.append(chemin)
            else:
                r.avert(chemin, "fichier hors du dossier fiches/ : réservé aux mainteneurs, à relire")
        if len(ajoutees) > 1:
            r.avert("PR", f"{len(ajoutees)} nouvelles fiches dans la même PR : une PR par lot est préférable")
        evt = os.environ.get("GITHUB_EVENT_PATH")
        if ajoutees and evt:
            corps = (json.load(open(evt, encoding="utf-8"))["pull_request"].get("body") or "")
            if not re.search(r"\b(close[sd]?|fix(e[sd])?|resolve[sd]?)\s+#\d+", corps, re.I):
                r.erreur("PR", "la description de la PR doit contenir « Closes #<numéro de l'issue du lot> »")
    for c in cibles:
        valider_fiche(c.replace("\\", "/"), racine, entites, blocs, r, en_ligne=a.en_ligne)

    gh = os.environ.get("GITHUB_ACTIONS") == "true"
    for f, msg in r.avertissements:
        print(f"::warning file={f}::{msg}" if gh else f"AVERTISSEMENT {f} : {msg}")
    for f, msg in r.erreurs:
        print(f"::error file={f}::{msg}" if gh else f"ERREUR {f} : {msg}")
    resume = os.environ.get("GITHUB_STEP_SUMMARY")
    if resume:
        with open(resume, "a", encoding="utf-8") as out:
            out.write(f"### Validation des fiches\n\n{len(cibles)} fiche(s) vérifiée(s), "
                      f"{len(r.erreurs)} erreur(s), {len(r.avertissements)} avertissement(s).\n\n")
            for f, msg in r.erreurs:
                out.write(f"- ❌ `{f}` : {msg}\n")
            for f, msg in r.avertissements:
                out.write(f"- ⚠️ `{f}` : {msg}\n")
    print(f"{len(cibles)} fiche(s), {len(r.erreurs)} erreur(s), {len(r.avertissements)} avertissement(s)")
    sys.exit(1 if r.erreurs else 0)


if __name__ == "__main__":
    main()
