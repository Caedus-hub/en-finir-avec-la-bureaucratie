---
entite: ENSA-8
bloc: identite
nom_officiel: École nationale supérieure d'architecture de Grenoble
sigle: Ensa
siren: 193801412
categorie_juridique: 7384
statut_juridique: Établissement public administratif
tutelle:
  - Ministre chargé de l'architecture
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 86-392 du 10 mars 1986 érigeant l'école d'architecture de Grenoble en établissement public à caractère administratif ; Code de l'éducation, art. D. 752-5 (4°)
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000333649
annee_creation: 1986
siege: Grenoble
site_officiel: https://www.grenoble.archi.fr/
perimetre: inclus
perimetre_motif: École nationale supérieure d'architecture citée par le code de l'éducation (art. D. 752-5, 4°) et opérateur de l'État du PLF 2027 (programme 361).
rattachement:
sources:
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000018049356
  - sigle, siren, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/d98162db-4eec-455d-9455-6aaa4b83fd9c
  - sigle, siren, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22d98162db-4eec-455d-9455-6aaa4b83fd9c%22&limit=1
  - statut_juridique, tutelle: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000036614885
  - nom_officiel, perimetre, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051115102
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000333649
  - nom_officiel, statut_juridique: https://www.grenoble.archi.fr/presentation/
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/193801412
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=193801412
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19380141200019
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D193801412
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Code de l'éducation, article D. 752-5 (LEGIARTI000051115102, en vigueur depuis le 1er mars 2025). Décret n° 86-392 du 10 mars 1986 érigeant l'école d'architecture de Grenoble en établissement public à caractère administratif (JORFTEXT000000333649, Journal officiel du 14 mars 1986), dont la base ne donne qu'une notice : effet au 1er avril 1986. L'organisation des écoles est fixée par le décret n° 2018-109 du 15 février 2018 relatif aux écoles nationales supérieures d'architecture (LEGITEXT000036612501).
- **annee_creation** : 1986, année du décret qui fait de l'école un établissement public. Le livret de présentation publié sur le site de l'école la dit « créée en 1927 ».
- **nom_officiel** : nom donné par l'article D. 752-5 du code de l'éducation ; l'annuaire écrit « École nationale supérieure d'architecture - Grenoble ». **sigle** : « Ensa » dans l'annuaire et « ENSA » dans Sirene, sigle commun aux écoles nationales supérieures d'architecture ; l'école emploie aussi « ENSAG - UGA ».
- **Lien avec une université** : l'école est un établissement-composante de l'Université Grenoble Alpes (code de l'éducation, article D. 752-5, 4° ; décret n° 2018-109, article 27-1, LEGIARTI000053821664). Elle garde son statut d'établissement public et son propre SIREN ; le champ rattachement est donc laissé vide.
- **statut_juridique, tutelle** : article R. 752-2 du code de l'éducation (LEGIARTI000036614885, en vigueur depuis le 18 février 2018) : les écoles nationales supérieures d'architecture sont des établissements d'enseignement supérieur et de recherche « constitués sous la forme d'établissement public administratif » qui relèvent du ministre chargé de l'architecture, placés sous la tutelle conjointe de ce ministre et du ministre chargé de l'enseignement supérieur.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement ». Sirene la donne active depuis le 28 juillet 1966 ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'école, statut « EPA », catégorie « Ecoles d'architecture - Ecoles nationales supérieures d'architecture », programme 361, ministère « Culture ». La catégorie a sa propre ligne dans la liste du projet (EAENS) ; l'école ne figure pas sous un autre identifiant.
- **texte_fondateur, annee_creation** : le numéro, la date et l'objet du décret de création sont aussi repris dans les visas de l'arrêté du 24 janvier 2008 fixant les modalités d'exercice du contrôle financier de l'État sur les écoles nationales supérieures d'architecture (JORFTEXT000018049356, lu dans les données ouvertes de la DILA).
