---
entite: OC-AZUR
bloc: identite
nom_officiel: Observatoire de la Côte d'Azur
sigle: OCA
siren: 190615633
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel constitué sous la forme d'un grand établissement
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 2023-1029 du 7 novembre 2023 portant organisation de l'Observatoire de la Côte d'Azur, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000048377449
annee_creation:
siege: Nice
site_officiel: https://www.oca.eu
perimetre: inclus
perimetre_motif: Grand établissement national (code de l'éducation, art. D. 711-3) et opérateur de l'État au PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000048377449
  - nom_officiel, tutelle, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052219591
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052219585
  - nom_officiel, sigle: https://www.oca.eu/fr/presentation-2
  - nom_officiel, site_officiel: https://www.oca.eu
  - siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D190615633
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19061563300012
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=190615633
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/190615633
---

## Notes

- **texte_fondateur** : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 2023-1029 du 7 novembre 2023, article 1er (LEGIARTI000048377449). Il remplace le décret n° 88-384 du 19 avril 1988 portant organisation de l'Observatoire de la Côte d'Azur (LEGITEXT000006066563), abrogé par son article 28 (LEGIARTI000048377493).
- **annee_creation** : champ laissé vide, les sources divergent. Le site de l'observatoire situe sa formation en 1988, par fusion de l'Observatoire de Nice et du CERGA, année du décret n° 88-384. Le décret de 2023, article 27 (LEGIARTI000048377491), transfère au « nouvel établissement » les droits, biens et obligations de l'« établissement public administratif » du même nom. Sirene donne le 4 juillet 1989 comme début d'activité, sous un SIREN inchangé.
- **tutelle** : code de l'éducation, article D. 717-1 (LEGIARTI000052219591, en vigueur depuis le 10 septembre 2025), qui cite l'observatoire (19°) parmi les « grands établissements placés sous la tutelle du ministre chargé de l'enseignement supérieur ».
- **statut_juridique** : mots de l'article 1er du décret. Le site de l'observatoire le présente aussi comme établissement-composante d'Université Côte d'Azur ; il garde son SIREN.
- **perimetre** : article D. 711-3 du code de l'éducation (LEGIARTI000052219585), 33°. La liste ne contient pas d'autre ligne pour cet observatoire ; UCA-2 désigne Université Côte d'Azur.
- **siren, categorie_juridique** : avis de situation Sirene du siège (p. 1), lu le 24 décembre 2026 : SIREN 190 615 633, catégorie 7383, unité active, commune de Nice. La page de l'Annuaire des entreprises, qui refuse les robots, n'a pas été ouverte.
