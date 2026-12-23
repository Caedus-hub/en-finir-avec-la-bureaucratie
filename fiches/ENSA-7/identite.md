---
entite: ENSA-7
bloc: identite
nom_officiel: École nationale supérieure d'architecture de Bretagne
sigle: Ensa
siren: 193500899
categorie_juridique: 7384
statut_juridique: Établissement public administratif
tutelle:
  - Ministre chargé de l'architecture
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 86-390 du 10 mars 1986 érigeant l'école d'architecture de Bretagne en établissement public à caractère administratif ; Code de l'éducation, art. D. 752-5 (2°)
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000521975
annee_creation: 1986
siege: Rennes
site_officiel: https://www.rennes.archi.fr/
perimetre: inclus
perimetre_motif: École nationale supérieure d'architecture citée par le code de l'éducation (art. D. 752-5, 2°) et opérateur de l'État du PLF 2027 (programme 361).
rattachement:
sources:
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000018049356
  - sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/5fd14b74-0e92-406f-8852-084da366263f
  - sigle, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%225fd14b74-0e92-406f-8852-084da366263f%22&limit=1
  - statut_juridique, tutelle: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000036614885
  - nom_officiel, perimetre, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051115102
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000521975
  - nom_officiel, annee_creation: https://www.rennes.archi.fr/ecole/
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/193500899
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=193500899
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19350089900029
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D193500899
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Code de l'éducation, article D. 752-5 (LEGIARTI000051115102, en vigueur depuis le 1er mars 2025). Décret n° 86-390 du 10 mars 1986 érigeant l'école d'architecture de Bretagne en établissement public à caractère administratif (JORFTEXT000000521975, Journal officiel du 14 mars 1986), dont la base ne donne qu'une notice : effet au 1er avril 1986. L'organisation des écoles est fixée par le décret n° 2018-109 du 15 février 2018 relatif aux écoles nationales supérieures d'architecture (LEGITEXT000036612501).
- **annee_creation** : 1986, année du décret qui fait de l'école un établissement public. L'enseignement est plus ancien : selon le site de l'école, l'école d'architecture de Rennes ouvre en 1905, rattachée à l'école régionale des beaux-arts, puis devient unité pédagogique d'architecture à la suite de la réforme de 1968 et école d'architecture de Bretagne en 1984. Le même site indique que l'école acquiert son autonomie d'établissement en 1986 et prend son nom actuel en 2005.
- **nom_officiel** : nom donné par l'article D. 752-5 du code de l'éducation ; l'annuaire écrit « École nationale supérieure d'architecture - Bretagne ». **sigle** : « Ensa » dans l'annuaire et « ENSA » dans Sirene, sigle commun aux écoles nationales supérieures d'architecture ; l'école emploie aussi « ENSAB ».
- **statut_juridique, tutelle** : article R. 752-2 du code de l'éducation (LEGIARTI000036614885, en vigueur depuis le 18 février 2018) : les écoles nationales supérieures d'architecture sont des établissements d'enseignement supérieur et de recherche « constitués sous la forme d'établissement public administratif » qui relèvent du ministre chargé de l'architecture, placés sous la tutelle conjointe de ce ministre et du ministre chargé de l'enseignement supérieur.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement ». Sirene la donne active depuis le 1er août 1966 ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'école, statut « EPA », catégorie « Ecoles d'architecture - Ecoles nationales supérieures d'architecture », programme 361, ministère « Culture ». La catégorie a sa propre ligne dans la liste du projet (EAENS) ; l'école ne figure pas sous un autre identifiant.
- **texte_fondateur, annee_creation** : le numéro, la date et l'objet du décret de création sont aussi repris dans les visas de l'arrêté du 24 janvier 2008 fixant les modalités d'exercice du contrôle financier de l'État sur les écoles nationales supérieures d'architecture (JORFTEXT000018049356, lu dans les données ouvertes de la DILA).
