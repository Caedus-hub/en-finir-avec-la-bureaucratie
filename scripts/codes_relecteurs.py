#!/usr/bin/env python3
"""Fabrique les codes personnels des relecteurs.

Usage : python scripts/codes_relecteurs.py Paul Marie Jean

Affiche :
  - la valeur à coller dans la variable RELECTEURS de Netlify (Site configuration → Environment variables) ;
  - le lien personnel de chaque relecteur, à lui envoyer en privé (le code est dans le lien).
Pour retirer un relecteur, enlève son morceau de RELECTEURS. Pour ajouter quelqu'un sans changer les codes
des autres, relance le script avec son seul prénom et ajoute le morceau obtenu à la fin de RELECTEURS.
Le prénom choisi apparaît tel quel dans le classement public des relecteurs.
"""
import secrets
import sys

SITE = "https://enfiniraveclabureaucratie.netlify.app"


def main():
    noms = [n.strip() for n in sys.argv[1:] if n.strip()]
    if not noms:
        sys.exit(__doc__)
    for n in noms:
        if any(c in n for c in ",:"):
            sys.exit(f"Le prénom « {n} » ne doit contenir ni virgule ni deux-points.")
    codes = {n: secrets.token_urlsafe(18) for n in noms}
    print("Variable RELECTEURS à coller dans Netlify :\n")
    print(",".join(f"{n}:{c}" for n, c in codes.items()))
    print("\nLiens personnels (à envoyer à chacun en privé) :\n")
    for n, c in codes.items():
        print(f"{n} : {SITE}/relecture/#code={c}")


if __name__ == "__main__":
    main()
