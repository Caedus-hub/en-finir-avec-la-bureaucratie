---
entite: ENI-TARBES
bloc: identite
nom_officiel: Université de technologie de Tarbes
sigle: UTTOP
siren: 196500482
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP) constitué sous la forme d'une université de technologie
tutelle: introuvable
texte_fondateur: Décret n° 2023-1094 du 24 novembre 2023 relatif à l'Université de technologie de Tarbes, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000048460411
annee_creation: 2023
siege: Tarbes
site_officiel: https://www.uttop.fr
perimetre: doublon
perimetre_motif: Même établissement (SIREN 196500482) que la ligne UTTOP de la liste : le décret n° 2023-1094 du 24 novembre 2023 a transformé l'école en université de technologie.
rattachement: UTTOP
sources:
  - nom_officiel, statut_juridique, texte_fondateur, annee_creation, siege, perimetre, rattachement: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000048460411
  - sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/e6f20f34-a7bc-4bdf-8464-8e9b42979894
  - sigle, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22e6f20f34-a7bc-4bdf-8464-8e9b42979894%22&limit=1
  - nom_officiel: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054870622
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/196500482
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=196500482
  - siren, categorie_juridique, nom_officiel, siege, perimetre, rattachement: https://api-avis-situation-sirene.insee.fr/identification/pdf/19650048200019
  - siren, perimetre, rattachement: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D196500482
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **perimetre, rattachement** : la ligne UTTOP de la liste (« Université de technologie -Tarbes - Occitanie Pyrénées ») désigne l'établissement que l'Ecole nationale d'ingénieurs de Tarbes est devenue. Décret n° 2023-1094 du 24 novembre 2023 (JORFTEXT000048460411), article 1er : « L'Ecole nationale d'ingénieurs de Tarbes est transformée en université de technologie ». Le SIREN 196500482, celui de la fiche UTTOP, porte ce nouveau nom dans Sirene et dans le PLF 2027. Aucune unité publique au nom de l'ancienne école n'a été trouvée dans Sirene.
- **nom_officiel** : nom fixé par le décret ; la liste des ODAC 2023 donne l'ancien nom, « Ecole nationale d'ingénieurs de Tarbes ».
- **annee_creation** : 2023, année du décret qui crée l'université de technologie. L'école transformée avait été créée par un décret du 6 janvier 1964 (JORFTEXT000000849695), abrogé par l'article 9 du décret de 2023.
- **tutelle : introuvable.** Le décret de 2023, l'article D. 711-2 du code de l'éducation et la page de l'annuaire n'en désignent pas ; la fiche UTTOP retient la même valeur.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel » (avis de situation, p. 1). Sirene donne le 1er janvier 1983 comme début d'activité ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
