---
entite: ENS-4
bloc: identite
nom_officiel: École normale supérieure de Rennes
sigle: ENS
siren: 130018484
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP)
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 2013-924 du 17 octobre 2013 portant création de l'Ecole normale supérieure de Rennes, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000046644402
annee_creation: 2013
siege: Bruz
site_officiel: https://www.ens-rennes.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des écoles normales supérieures du code de l'éducation (art. D. 711-5, 4°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000046644402
  - tutelle: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000041435891
  - nom_officiel, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000028081296
  - annee_creation: https://www.ens-rennes.fr/ecole
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000038106667
  - nom_officiel, siren, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/2116cf88-b7de-4683-8b30-eb68b5fa6591
  - nom_officiel, sigle, siren, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%222116cf88-b7de-4683-8b30-eb68b5fa6591%22&limit=1
  - nom_officiel, sigle, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13001848400019
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=130018484
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130018484
  - statut_juridique, siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130018484
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 2013-924 du 17 octobre 2013, publié au Journal officiel du 18 octobre 2013 (JORFTEXT000028081296, version consolidée LEGITEXT000028082201) ; article 1er dans sa version en vigueur depuis le 28 novembre 2022 (LEGIARTI000046644402).
- **statut_juridique** : article 1er du décret, « établissement public à caractère scientifique, culturel et professionnel au sens de l'article L. 716-1 du code de l'éducation ». L'école figure sur la liste de l'article D. 711-5 de ce code (LEGIARTI000038106667, en vigueur depuis le 8 février 2019). L'article 1er en fait aussi un établissement-composante de l'Université de Rennes.
- **tutelle** : article 2 du décret (LEGIARTI000041435891, en vigueur depuis le 1er janvier 2020) : « L'école est placée sous la tutelle du ministre chargé de l'enseignement supérieur ».
- **annee_creation** : 2013, année du décret de création. Le site de l'école donne la même année et rappelle que l'établissement résulte de la transformation de l'antenne de Bretagne de l'École normale supérieure de Cachan. Sirene donne le 19 octobre 2013 comme début d'activité.
- **siege** : fixé à Bruz par l'article 1er du décret.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN 130018484, statut « EPSCP », catégorie « Autres opérateurs d'enseignement supérieur et de recherche », programme 150. La catégorie a sa propre fiche (AOESR) ; l'établissement ne figure pas sous un autre identifiant de la liste.
