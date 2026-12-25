"""Relecture des fiches par les agents : lecture et contrôle du compte rendu qu'un agent publie sur une PR.

Le compte rendu est un commentaire de PR qui commence par la marque

    <!-- relecture-agent {"verdict": "valider", "sha": "<sha complet de la version relue>"} -->

suivie d'un tableau, une ligne par information de la fiche :

    | Champ | Valeur dans la fiche | Lu sur | Verdict | Remarque |
    |---|---|---|---|---|
    | siren | 130019763 | https://recherche-entreprises.api.gouv.fr/search?q=130019763 | juste | |

« Lu sur » est l'une des adresses que la fiche donne pour ce champ (page lisible ou adresse d'API), ou
« notes » pour un « aucun » expliqué dans les notes. Pour valider, chaque champ rempli doit avoir sa ligne,
avec « juste ». Pour demander une correction, au moins une ligne « faux » avec une remarque, ou une remarque
générale (ligne « **Remarque générale :** … »).

Fiche d'un bloc d'étape 2 (ex. fiches/ANAH/missions.md) : une ligne par élément numéroté de la fiche
(ANAH-M1, ANAH-M2…), « Lu sur » étant l'une des adresses de sa liste « sources ».
"""
import json
import re

from commun import lire_entete, lire_sources
from valider import CHAMPS_A_SOURCER

MARQUE_AGENT = "<!-- relecture-agent "
LIGNE_TABLEAU = re.compile(r"^\s*\|(.+)\|\s*$")
REMARQUE_GENERALE = re.compile(r"^\s*\*\*Remarque générale\s*:\*\*\s*(\S.*)$", re.M | re.I)
SHA = re.compile(r"^[0-9a-f]{40}$")


def lire_marque(corps):
    """Renvoie le dict de la marque, ou None si le commentaire n'est pas un compte rendu d'agent."""
    corps = (corps or "").lstrip()
    if not corps.startswith(MARQUE_AGENT):
        return None
    try:
        d = json.loads(corps[len(MARQUE_AGENT):corps.index("-->")].strip())
    except (ValueError, IndexError):
        return {}
    return d if isinstance(d, dict) else {}


def lignes_tableau(corps):
    """Lignes du tableau : {champ: (valeur, lu_sur, verdict, remarque)}. La ligne d'en-tête et le séparateur sont ignorés."""
    res = {}
    for ligne in corps.split("\n"):
        m = LIGNE_TABLEAU.match(ligne)
        if not m:
            continue
        cellules = [c.strip() for c in m.group(1).split("|")]
        if len(cellules) < 4:
            continue
        champ = cellules[0].strip("`* ")
        if re.fullmatch(r"[A-Za-z0-9-]+-[A-Z]+\d+", champ):  # élément numéroté d'une fiche de bloc (ANAH-M1)
            champ = champ.upper()
        else:
            champ = champ.lower()
            if not re.fullmatch(r"[a-z_]+", champ) or champ == "champ":
                continue
        lu_sur = re.sub(r"^<|>$", "", cellules[2].strip("` "))
        m_lien = re.search(r"\((https?://[^)\s]+)\)", lu_sur)  # [texte](adresse)
        if m_lien:
            lu_sur = m_lien.group(1)
        verdict = cellules[3].strip("`* ").lower()
        remarque = cellules[4].strip() if len(cellules) > 4 else ""
        res[champ] = (cellules[1], lu_sur, verdict, remarque)
    return res


def champs_a_verifier(entete):
    """Champs de la fiche qu'un relecteur doit vérifier contre leur source : remplis et différents d'« introuvable »."""
    res = []
    for c in sorted(CHAMPS_A_SOURCER):
        v = entete.get(c)
        if v in (None, "", [], "introuvable"):
            continue
        res.append(c)
    return res


def elements_du_bloc(entete, corps_fiche):
    """Éléments numérotés d'une fiche de bloc (ANAH-M1, ANAH-M2…), dans l'ordre."""
    ident = re.escape(str(entete.get("entite") or ""))
    vus = []
    for x in re.findall(rf"\b{ident}-[A-Z]+\d+\b", corps_fiche or ""):
        if x not in vus:
            vus.append(x)
    return vus


def adresses_du_bloc(entete):
    adresses = set()
    for s in entete.get("sources") or []:
        adresses.update(u.rstrip(").,;") for u in re.findall(r"https?://\S+", str(s)))
    return adresses


def adresses_par_champ(entete):
    lignes, _ = lire_sources(entete.get("sources"))
    par = {}
    for champs, url in lignes:
        for c in champs:
            par.setdefault(c, set()).add(url)
    if entete.get("texte_fondateur_url"):
        par.setdefault("texte_fondateur", set()).add(entete["texte_fondateur_url"])
    return par


def controler(corps, texte_fiche, sha_attendu):
    """Contrôle un compte rendu d'agent contre la fiche relue.

    Renvoie (verdict, erreurs) : verdict = "valider" ou "corriger" quand le compte rendu est recevable,
    None sinon ; erreurs = liste de messages pour l'agent.
    """
    d = lire_marque(corps)
    if d is None:
        return None, ["ce commentaire n'est pas un compte rendu de relecture d'agent"]
    erreurs = []
    verdict = d.get("verdict")
    if verdict not in ("valider", "corriger"):
        erreurs.append("la marque doit contenir \"verdict\": \"valider\" ou \"corriger\"")
    sha = str(d.get("sha") or "")
    if not SHA.match(sha):
        erreurs.append("la marque doit contenir \"sha\" : le sha complet (40 caractères) de la version relue")
    elif sha_attendu and sha != sha_attendu:
        erreurs.append(f"la fiche a changé depuis ta relecture (version relue {sha[:7]}, version actuelle "
                       f"{sha_attendu[:7]}) : relis la version actuelle")
    try:
        entete, corps_fiche = lire_entete(texte_fiche)
    except ValueError as e:
        return None, erreurs + [f"fiche illisible : {e}"]
    tableau = lignes_tableau(corps)
    if entete.get("bloc", "identite") != "identite":
        champs = elements_du_bloc(entete, corps_fiche)
        toutes = adresses_du_bloc(entete)
        adresses = {c: toutes for c in champs}
        if not champs and verdict == "valider":
            erreurs.append("fiche sans élément numéroté (ex. « ID-M1 ») : elle ne peut pas être validée")
    else:
        champs = champs_a_verifier(entete)
        adresses = adresses_par_champ(entete)
    faux = []
    for c in champs:
        ligne = tableau.get(c)
        if not ligne:
            if verdict != "corriger":  # pour valider, chaque champ doit avoir été vérifié
                erreurs.append(f"il manque la ligne du champ « {c} »")
            continue
        _, lu_sur, v, remarque = ligne
        if v not in ("juste", "faux"):
            erreurs.append(f"« {c} » : le verdict doit être « juste » ou « faux » (lu : « {v[:20]} »)")
            continue
        sans_source = entete.get(c) == "aucun" and c not in adresses
        if sans_source:
            if lu_sur.lower() != "notes" and lu_sur not in adresses.get(c, set()):
                erreurs.append(f"« {c} » vaut « aucun » sans source : écris « notes » dans « Lu sur »")
        elif lu_sur not in adresses.get(c, set()):
            erreurs.append(f"« {c} » : « Lu sur » doit être l'une des adresses que la fiche donne pour ce champ "
                           f"({', '.join(sorted(adresses.get(c, set()))) or 'aucune'})")
        if v == "faux":
            faux.append(c)
            if not remarque:
                erreurs.append(f"« {c} » est « faux » : dis en une phrase ce qui ne va pas (colonne Remarque)")
    generale = REMARQUE_GENERALE.search(corps)
    if verdict == "valider" and faux:
        erreurs.append(f"verdict « valider » alors que {', '.join(faux)} est marqué « faux »")
    if verdict == "corriger" and not faux and not generale:
        erreurs.append("verdict « corriger » : marque au moins un champ « faux » ou écris une remarque générale")
    return (verdict if not erreurs else None), erreurs
