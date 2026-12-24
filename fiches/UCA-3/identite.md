---
entite: UCA-3
bloc: identite
nom_officiel: Université Clermont Auvergne
sigle: UCA
siren: 130028061
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel expérimental
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 2020-1527 du 7 décembre 2020 portant création de l'Université Clermont Auvergne et approbation de ses statuts, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000048879291
annee_creation: 2020
siege: Clermont-Ferrand
site_officiel: https://www.uca.fr/
perimetre: doublon
perimetre_motif: Même établissement que la ligne UCA de la liste, issue de l'annuaire de l'administration : même nom, même sigle et même décret de création (n° 2020-1527).
rattachement: UCA
sources:
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000048879291
  - tutelle: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000042621712
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000042620217
  - nom_officiel, sigle, siege, site_officiel, perimetre, rattachement: https://lannuaire.service-public.gouv.fr/gouvernement/571425cc-769f-4140-9182-e6c51893b77f
  - nom_officiel, sigle, siege, site_officiel, perimetre, rattachement: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22571425cc-769f-4140-9182-e6c51893b77f%22&limit=1
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052219589
  - nom_officiel, siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130028061
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130028061
  - nom_officiel, sigle, siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=130028061
  - nom_officiel, sigle, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13002806100013
---

## Notes

- **perimetre, rattachement** : la ligne UCA de la liste vient de la page « Université Clermont Auvergne » (sigle UCA) de l'annuaire de l'administration, qui donne pour texte de référence le décret n° 2020-1527 (JORFTEXT000042620217). C'est ce décret qui crée l'établissement public expérimental désigné par la présente ligne, issue de la liste des ODAC de l'Insee. Sirene et le PLF 2027 ne connaissent qu'une unité active à ce nom, SIREN 130028061. La page de l'annuaire ne donne pas de SIREN.
- **texte_fondateur, statut_juridique, annee_creation** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 2020-1527 du 7 décembre 2020 (version consolidée LEGITEXT000042621653), article 1er (LEGIARTI000048879291, en vigueur depuis le 5 janvier 2024) : « Est créée l'Université Clermont Auvergne, établissement public à caractère scientifique, culturel et professionnel expérimental ». Il est cité à l'article D. 711-6-1 du code de l'éducation (LEGIARTI000052219589, 10°).
- **tutelle** : article 2 du même décret (LEGIARTI000042621712).
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
