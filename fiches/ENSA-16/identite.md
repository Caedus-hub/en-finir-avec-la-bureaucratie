---
entite: ENSA-16
bloc: identite
nom_officiel: École nationale supérieure d'architecture de La Réunion
sigle: Ensa
siren: 940431091
categorie_juridique: 7384
statut_juridique: Établissement public administratif
tutelle:
  - Ministre chargé de l'architecture
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 2025-95 du 30 janvier 2025 portant création de l'Ecole nationale supérieure d'architecture de La Réunion
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000051106341
annee_creation: 2025
siege: Le Port
site_officiel: https://www.lareunion-archi.fr/
perimetre: inclus
perimetre_motif: École nationale supérieure d'architecture citée par le code de l'éducation (art. D. 752-5, 21°) et opérateur de l'État du PLF 2027 (programme 361).
rattachement:
sources:
  - sigle, siren, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/a0fcc1db-1466-44a3-8b7f-bc91af1c523a
  - sigle, siren, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22a0fcc1db-1466-44a3-8b7f-bc91af1c523a%22&limit=1
  - statut_juridique, tutelle: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000036614885
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051115102
  - nom_officiel, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000051106341
  - nom_officiel, annee_creation: https://www.lareunion-archi.fr/lecole/presentation/
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/940431091
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=940431091
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/94043109100013
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D940431091
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 2025-95 du 30 janvier 2025 portant création de l'Ecole nationale supérieure d'architecture de La Réunion (JORFTEXT000051106341). Il ajoute l'école à la liste de l'article D. 752-5 du code de l'éducation (LEGIARTI000051115102, en vigueur depuis le 1er mars 2025) et insère les articles 27-3 et 27-4 dans le décret n° 2018-109 du 15 février 2018 relatif aux écoles nationales supérieures d'architecture (LEGITEXT000036612501).
- **annee_creation** : 2025, année de ce décret ; le site de l'école date son autonomie du 1er mars 2025. Une antenne de l'École nationale supérieure d'architecture de Montpellier existait à La Réunion depuis 1988, selon le même site ; le décret substitue la nouvelle école à celle de Montpellier dans les biens, droits et obligations correspondants (article 3, VI).
- **nom_officiel** : nom donné par l'article D. 752-5 du code de l'éducation ; l'annuaire écrit « École nationale supérieure d'architecture - La Réunion ». **sigle** : « Ensa » dans l'annuaire et « ENSA » dans Sirene, sigle commun aux écoles nationales supérieures d'architecture ; l'école emploie aussi « ENSA-La Réunion ».
- **statut_juridique, tutelle** : article R. 752-2 du code de l'éducation (LEGIARTI000036614885, en vigueur depuis le 18 février 2018) : les écoles nationales supérieures d'architecture sont des établissements d'enseignement supérieur et de recherche « constitués sous la forme d'établissement public administratif » qui relèvent du ministre chargé de l'architecture, placés sous la tutelle conjointe de ce ministre et du ministre chargé de l'enseignement supérieur.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement ». Sirene la donne active depuis le 1er mars 2025 ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'école, statut « EPA », catégorie « Ecoles d'architecture - Ecoles nationales supérieures d'architecture », programme 361, ministère « Culture ». La catégorie a sa propre ligne dans la liste du projet (EAENS) ; l'école ne figure pas sous un autre identifiant.
