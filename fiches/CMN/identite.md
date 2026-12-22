---
entite: CMN
bloc: identite
nom_officiel: Centre des monuments nationaux
sigle: CMN
siren: 180046013
categorie_juridique: 7389
statut_juridique: Établissement public national à caractère administratif
tutelle:
  - Ministre chargé de la culture
texte_fondateur: Code du patrimoine, articles L. 141-1 et R. 141-1
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000017924141
annee_creation:
siege: Paris
site_officiel: http://www.monuments-nationaux.fr
perimetre: inclus
perimetre_motif: Le PLF 2027 classe le CMN parmi les opérateurs de l’État au programme 175 « Patrimoines ».
rattachement:
sources:
  - nom_officiel, sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/a22e547d-3d94-4923-b55c-82ebac6c5758
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000017924141
  - tutelle, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000024240183
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18004601300017
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=centre%20des%20monuments%20nationaux
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/180046013
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-liste-d-operateurs-par-programme-et-ministere/
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D180046013
---

## Notes

- Le champ annee_creation reste vide en raison de la divergence entre les sources. L’annuaire de l’administration donne le 21 avril 2000. L’historique de l’établissement situe sa création en 1914 sous le nom de Caisse nationale des monuments historiques et préhistoriques et le changement de nom en 2000 (https://www.monuments-nationaux.fr/qui-sommes-nous/notre-histoire-nos-valeurs). Le début d’activité de l’unité légale dans Sirene date de 1975.
- L’historique mentionne aussi le nom « Monuments Nationaux » en 2026. Le champ nom_officiel reprend la dénomination de l’article L. 141-1, également employée par l’annuaire et le PLF 2027.
- L’avis de situation Sirene du siège (p. 1) confirme le SIREN, le code de catégorie juridique et la commune. L’Annuaire des entreprises n’a pas affiché la fiche dans la réponse automatique.
