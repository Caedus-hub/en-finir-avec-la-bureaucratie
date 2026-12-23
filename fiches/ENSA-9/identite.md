---
entite: ENSA-9
bloc: identite
nom_officiel: École nationale supérieure d'architecture et de paysage de Lille
sigle: Ensa
siren: 195903372
categorie_juridique: 7384
statut_juridique: Établissement d'enseignement supérieur et de recherche, constitué sous la forme d'établissement public administratif
tutelle:
  - Ministre chargé de l'architecture
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 79-1080 du 10 décembre 1979 érigeant l'unité pédagogique d'architecture de Lille en établissement public administratif ; Code de l'éducation, art. R. 752-2 et D. 752-5 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000519108
annee_creation: 1979
siege: Villeneuve-d'Ascq
site_officiel: https://www.lille.archi.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, cité à l'article D. 752-5 (5°) du code de l'éducation et parmi les opérateurs de l'État du PLF 2027 (programme 361).
rattachement:
sources:
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000018049356
  - nom_officiel, texte_fondateur, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051115102
  - statut_juridique, tutelle, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000036614885
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000519108
  - nom_officiel: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000786626
  - sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/9066b016-122d-49d8-bda7-5ccdee9d5f0e
  - sigle, siren, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%229066b016-122d-49d8-bda7-5ccdee9d5f0e%22&limit=1
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19590337200017
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=195903372
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/195903372
  - siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D195903372
---

## Notes

- **texte_fondateur** : textes lus dans les données ouvertes de la DILA (bases JORF et LEGI, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 79-1080 du 10 décembre 1979, publié au Journal officiel du 14 décembre 1979 (JORFTEXT000000519108) : la base en donne l'intitulé, sans le texte des articles. Le statut actuel est fixé par le code de l'éducation : article R. 752-2 (LEGIARTI000036614885, en vigueur depuis le 18 février 2018) et article D. 752-5, 5° (LEGIARTI000051115102, en vigueur depuis le 1er mars 2025). L'organisation des écoles est fixée par le décret n° 2018-109 du 15 février 2018 (LEGITEXT000036612501).
- **nom_officiel** : nom donné par l'article D. 752-5 du code de l'éducation. Le décret n° 2005-1113 du 30 août 2005 (JORFTEXT000000786626, art. 2 et 10) a remplacé l'appellation « unité pédagogique d'architecture » par « école nationale supérieure d'architecture » et porte déjà l'école sous son nom actuel. L'annuaire de l'administration écrit « École nationale supérieure d'architecture - Lille », sans « et de paysage ».
- **sigle** : « Ensa », sigle donné par l'annuaire et commun aux écoles nationales supérieures d'architecture. Le site de l'école emploie « ENSAPL ».
- **annee_creation** : 1979, année du décret qui érige l'école en établissement public administratif. L'école existait auparavant sans ce statut : son site indique une ouverture à Villeneuve-d'Ascq en 1977. Le décret n° 80-999 du 8 décembre 1980 (JORFTEXT000000507398) a reporté la mise en place de la gestion financière. Sirene donne le 25 juillet 1966 comme date de début d'activité ; cette date n'est pas reprise.
- **statut_juridique, tutelle** : article R. 752-2 du code de l'éducation : « établissements d'enseignement supérieur et de recherche, constitués sous la forme d'établissement public administratif », « placés sous la tutelle conjointe » du ministre chargé de l'architecture et du ministre chargé de l'enseignement supérieur. L'article D. 752-5 précise que l'école est établissement-composante de l'Université de Lille ; elle garde son SIREN propre.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN 195903372, sous le libellé « ECOLE NATIONALE SUPERIEURE D ARCHITECTURE ET DE PAYSAGE DE LILLE », statut « EPA », programme 361, ministère « Culture ». La catégorie « Ecoles d'architecture - Ecoles nationales supérieures d'architecture » a sa propre fiche (EAENS).
- **perimetre** (autre ligne de la liste) : la liste du projet contient deux lignes pour cette école : ENSA-9, issue de l'annuaire de l'administration, et ENSAP-LILLE (« Ecole nationale supérieure d'architecture et de paysage de Lille »), issue de la liste des ODAC 2023 de l'Insee, sans SIREN. Le rapprochement se fait par le nom : la fiche de l'annuaire porte le SIREN 195903372, dont la dénomination dans Sirene et dans le PLF 2027 est celle de la ligne ENSAP-LILLE.
- **texte_fondateur, annee_creation** : le numéro, la date et l'objet du décret de création sont aussi repris dans les visas de l'arrêté du 24 janvier 2008 fixant les modalités d'exercice du contrôle financier de l'État sur les écoles nationales supérieures d'architecture (JORFTEXT000018049356, lu dans les données ouvertes de la DILA).
