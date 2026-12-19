---
entite: IDENTIFIANT
bloc: identite
nom_officiel:
sigle:
siren:
categorie_juridique:
statut_juridique:
tutelle:
  -
texte_fondateur:
texte_fondateur_url:
annee_creation:
siege:
site_officiel:
perimetre:
perimetre_motif:
rattachement:
sources:
  -
  -
---

## Notes

<!--
Mode d'emploi (à supprimer) :

- entite : l'identifiant du lot, tel quel (ex. ANAH). Ne pas le modifier.
- nom_officiel : le nom exact donné par le texte fondateur ou par l'annuaire de l'administration.
- sigle : le sigle officiel, ou laisser vide.
- siren : 9 chiffres sans espace, vérifiés sur recherche-entreprises.api.gouv.fr ; « aucun » si l'entité n'a pas de personnalité morale (direction d'un ministère, par exemple).
- categorie_juridique : code INSEE à 4 chiffres donné par Sirene (ex. 7389) ; « aucun » si pas de SIREN.
- statut_juridique : en clair (ex. « Établissement public administratif de l'État », « Direction d'administration centrale », « Autorité administrative indépendante »).
- tutelle : un ministère par ligne, tel que le texte le désigne (ex. « Ministre chargé du logement »).
- texte_fondateur : le texte qui crée l'entité ou fixe son statut aujourd'hui (ex. « Code de la construction et de l'habitation, art. L. 321-1 »).
- texte_fondateur_url : lien Légifrance vers ce texte, si tu l'as.
- annee_creation : année de création (AAAA). Laisser vide si les sources divergent et l'expliquer dans les notes.
- siege : commune du siège.
- site_officiel : adresse du site, ou « aucun ».
- perimetre : une seule valeur parmi
    inclus      entité publique nationale qui entre dans la carte ;
    hors-champ  n'est pas une entité administrative nationale (pouvoir constitutionnel, juridiction, structure privée…) ;
    doublon     la même entité figure déjà sous un autre identifiant : le mettre dans « rattachement » ;
    disparue    dissoute ou fusionnée : mettre le successeur dans « rattachement » s'il est dans la liste ;
    categorie   la ligne regroupe plusieurs établissements (ex. « Universités ») : les lister dans les notes.
- perimetre_motif : une phrase qui justifie ce choix, avec sa source.
- rattachement : identifiant d'une autre entité de la liste (data/entites.json), seulement pour doublon, disparue, ou une entité qui dépend d'une autre.
- sources : une adresse par ligne, au moins deux, sources officielles seulement (Légifrance, annuaire de l'administration, Sirene, documents budgétaires, site de l'entité).

Notes : ce qui est incertain, les divergences entre sources, et pour une catégorie la liste des établissements avec leur SIREN.
Pas de noms de personnes dans ce bloc.
-->
