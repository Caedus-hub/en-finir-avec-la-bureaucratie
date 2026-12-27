"""Outils partagés par l'orchestrateur et le validateur (bibliothèque standard uniquement)."""
import json
import pathlib
import re

RACINE = pathlib.Path(__file__).resolve().parent.parent
CHEMIN_FICHE = re.compile(r"^fiches/([A-Z0-9][A-Z0-9-]*)/([a-z][a-z-]*)\.md$")


def charger_entites():
    data = json.loads((RACINE / "data" / "entites.json").read_text(encoding="utf-8"))
    return {e["id"]: e for e in data["entites"]}


def charger_blocs():
    data = json.loads((RACINE / "data" / "blocs.json").read_text(encoding="utf-8"))
    return {b["id"]: b for b in data["blocs"]}


def fiches_existantes(racine=RACINE):
    """Ensemble des lots déjà présents dans le dépôt : {"identite/ANAH", ...}."""
    lots = set()
    dossier = racine / "fiches"
    if dossier.is_dir():
        for f in dossier.glob("*/*.md"):
            lots.add(f"{f.stem}/{f.parent.name}")
    return lots


def hors_perimetre(racine=RACINE):
    """Entités dont la fiche d'identité publiée ne dit pas « perimetre: inclus » (disparue, doublon, catégorie,
    hors-champ…) : les blocs d'étape 2 ne leur sont pas attribués."""
    ids = set()
    for f in (racine / "fiches").glob("*/identite.md"):
        m = re.search(r"^perimetre:\s*(\S+)", f.read_text(encoding="utf-8"), re.M)
        if m and m.group(1) != "inclus":
            ids.add(f.parent.name)
    return ids


def _valeur(brut):
    brut = brut.strip()
    if len(brut) >= 2 and brut[0] == brut[-1] and brut[0] in "\"'":
        return brut[1:-1]
    return brut


def lire_entete(texte):
    """Lit l'en-tête YAML simple d'une fiche.

    Formats acceptés : « cle: valeur » et les listes
        cle:
          - élément
    Renvoie (entete: dict, corps: str). Lève ValueError si l'en-tête est absent ou mal formé.
    """
    texte = texte.lstrip("﻿").replace("\r\n", "\n")
    if not texte.startswith("---\n"):
        raise ValueError("la fiche doit commencer par une ligne « --- » (en-tête)")
    fin = texte.find("\n---", 4)
    if fin < 0:
        raise ValueError("l'en-tête n'est pas fermé par une ligne « --- »")
    bloc, corps = texte[4:fin], texte[fin + 4:]
    entete, cle = {}, None
    for n, ligne in enumerate(bloc.split("\n"), 2):
        if not ligne.strip() or ligne.lstrip().startswith("#"):
            continue
        m = re.match(r"^\s+-\s?(.*)$", ligne)
        if m:
            if cle is None:
                raise ValueError(f"ligne {n} : élément de liste sans clé")
            if not isinstance(entete[cle], list):
                if entete[cle] not in ("", None):
                    raise ValueError(f"ligne {n} : « {cle} » a déjà une valeur sur sa ligne")
                entete[cle] = []
            v = _valeur(m.group(1))
            if v:
                entete[cle].append(v)
            continue
        m = re.match(r"^([a-z_]+):(?:\s+(.*))?$", ligne)
        if not m:
            raise ValueError(f"ligne {n} : format attendu « cle: valeur » ({ligne.strip()[:60]})")
        cle = m.group(1)
        if cle in entete:
            raise ValueError(f"ligne {n} : clé « {cle} » en double")
        entete[cle] = _valeur(m.group(2) or "")
    return entete, corps


LIGNE_SOURCE = re.compile(r"^([a-z_]+(?:\s*,\s*[a-z_]+)*)\s*:\s*(https?://\S+)$")


def lire_sources(liste):
    """Lit les lignes « champ, champ: https://… » de la liste « sources ».

    Renvoie (lignes, fautes) : lignes = [(ensemble des champs, adresse)], fautes = lignes illisibles.
    """
    lignes, fautes = [], []
    for brut in liste if isinstance(liste, list) else []:
        m = LIGNE_SOURCE.match(brut.strip())
        if m:
            champs = {c.strip() for c in m.group(1).split(",")}
            lignes.append((champs, m.group(2)))
        else:
            fautes.append(brut)
    return lignes, fautes


def siren_valide(siren):
    if not re.fullmatch(r"\d{9}", siren):
        return False
    if siren == "356000000":  # La Poste, exception connue à la clé de Luhn
        return True
    total = 0
    for i, c in enumerate(reversed(siren)):
        d = int(c) * (2 if i % 2 else 1)
        total += d - 9 if d > 9 else d
    return total % 10 == 0
