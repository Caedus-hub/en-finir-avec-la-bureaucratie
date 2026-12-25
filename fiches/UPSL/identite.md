---
entite: UPSL
bloc: identite
nom_officiel: Université Paris sciences et lettres
sigle: PSL
siren: 130026149
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel constitué sous la forme d'un grand établissement
tutelle:
  - Ministre chargé de l'enseignement supérieur
  - Ministre chargé de la recherche
texte_fondateur: Décret n° 2019-1130 du 5 novembre 2019 portant création de l'Université Paris sciences et lettres (Université PSL) et approbation de ses statuts
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000039323049
annee_creation: 2019
siege: Paris
site_officiel: https://psl.eu
perimetre: inclus
perimetre_motif: Établissement public créé par décret et inscrit parmi les opérateurs de l'État du PLF 2027.
rattachement:
sources:
  - nom_officiel, sigle, statut_juridique, tutelle, texte_fondateur, annee_creation, siege, perimetre: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000039323049
  - tutelle, siege: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051038683
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13002614900018
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=130026149
  - site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/31017bd4-30b4-4a50-a412-ff706d86e15f
  - site_officiel: https://psl.eu
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=libelle_operateur%20like%20%22LETTRES%22
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (base LEGI, archive du 8 novembre 2026), Légifrance refusant l'accès automatique : décret n° 2019-1130 du 5 novembre 2019 (JORFTEXT000039323049, texte consolidé LEGITEXT000039325824), dont les statuts ont été pérennisés par le décret n° 2022-1475 du 24 novembre 2022 et modifiés par le décret n° 2025-63 du 23 janvier 2025.
- **statut_juridique** : article 1er du décret, version en vigueur depuis le 26 janvier 2025 (LEGIARTI000051038550) : « grand établissement au sens de l'article L. 717-1 du code de l'éducation ».
- **tutelle** : article 1er des statuts annexés (LEGIARTI000051038683) : « placée sous la tutelle des ministres chargés de l'enseignement supérieur et de la recherche ». L'article 2 du décret (LEGIARTI000046645051) ne cite que le ministre chargé de l'enseignement supérieur.
- **siege** : mêmes statuts, article 1er : « Son siège est fixé à Paris ».
- **annee_creation** : 2019, année du décret de création.
- **siren, categorie_juridique** : avis de situation Sirene du siège, p. 1 (catégorie 7383). Les SIREN 130017445 et 130021488, portés par les anciennes communautés d'universités « PSL », sont cessés.
- **perimetre** : le jeu de données du PLF 2027 désigne le SIREN 130026149 sous le libellé « UNIVERSITE PARIS SCIENCES ET LETTRES (PSL) - établissement expérimental ».
