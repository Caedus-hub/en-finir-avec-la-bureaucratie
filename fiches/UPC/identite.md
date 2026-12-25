---
entite: UPC
bloc: identite
nom_officiel: Université Paris Cité
sigle:
siren: 130025737
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel expérimental
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 2019-209 du 20 mars 2019 portant création de l'université Paris Cité et approbation de ses statuts
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000038252458
annee_creation: 2019
siege: Paris
site_officiel: https://u-paris.fr/
perimetre: inclus
perimetre_motif: Établissement public créé par décret, placé sous la tutelle du ministre chargé de l'enseignement supérieur et inscrit parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, statut_juridique, tutelle, texte_fondateur, annee_creation, perimetre: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000038252458
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13002573700011
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=130025737
  - nom_officiel, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/27b9c635-130e-447a-8551-c5d808c9f7e6
  - site_officiel: https://u-paris.fr/
  - siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130025737
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (base LEGI, archive du 8 novembre 2026), Légifrance refusant l'accès automatique : décret n° 2019-209 du 20 mars 2019 (JORFTEXT000038252458, texte consolidé LEGITEXT000045309180), dans sa version en vigueur depuis le 7 mars 2022.
- **nom_officiel, statut_juridique** : article 1er (LEGIARTI000045309176) : « Est créée l'université Paris Cité, établissement public à caractère scientifique, culturel et professionnel expérimental ».
- **tutelle** : article 2 (LEGIARTI000045309174) : « placée sous la tutelle du ministre chargé de l'enseignement supérieur ».
- **annee_creation** : 2019, année du décret de création.
- **siren, categorie_juridique, siege** : avis de situation Sirene du siège, p. 1 (catégorie 7383, commune de Paris).
- **perimetre** : le jeu de données du PLF 2027 désigne ce SIREN sous le libellé « UNIVERSITE DE PARIS - établissement expérimental », ancien nom encore présent dans certains intitulés du décret consolidé.
- **sigle** : laissé vide, aucun sigle relevé dans les sources ouvertes.
