---
entite: ENSAP
bloc: identite
nom_officiel: École nationale supérieure d'architecture de Paris-Val de Seine
sigle: ENSA
siren: 180092207
categorie_juridique: 7384
statut_juridique: Établissement d'enseignement supérieur et de recherche, constitué sous la forme d'établissement public administratif
tutelle:
  - Ministre chargé de l'architecture
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 2001-21 du 9 janvier 2001 portant création de l'école d'architecture de Paris-Val de Seine et suppression des écoles d'architecture de Paris-Conflans, Paris-la-Seine et Paris-Villemin ; Code de l'éducation, art. R. 752-2 et D. 752-5 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000220735
annee_creation: 2001
siege: Paris
site_officiel: https://www.paris-valdeseine.archi.fr/accueil.html
perimetre: inclus
perimetre_motif: Établissement public administratif national inscrit sur la liste des écoles nationales supérieures d'architecture du code de l'éducation (art. D. 752-5, 16°) et parmi les opérateurs de l'État du PLF 2027 (programme 361).
rattachement:
sources:
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000018049356
  - nom_officiel, texte_fondateur, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051115102
  - statut_juridique, tutelle, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000036614885
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000220735
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000005630477
  - annee_creation: https://www.paris-valdeseine.archi.fr/ecole-nationale-superieure-darchitecture-paris-val-de-seine/decouvrir-lecole-darchitecture/histoire-du-batiment.html
  - nom_officiel: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000786626
  - siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/e992f97d-0a23-4c5c-a295-c393f15422ac
  - siren, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22e992f97d-0a23-4c5c-a295-c393f15422ac%22&limit=1
  - nom_officiel, sigle, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18009220700026
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=180092207
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/180092207
  - siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D180092207
---

## Notes

- **texte_fondateur** : textes lus dans les données ouvertes de la DILA (bases JORF et LEGI, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 2001-21 du 9 janvier 2001, publié au Journal officiel du 10 janvier 2001 (JORFTEXT000000220735 ; version consolidée LEGITEXT000005630477, article 1er LEGIARTI000006549318, en vigueur). Le statut actuel est fixé par le code de l'éducation : article R. 752-2 (LEGIARTI000036614885, en vigueur depuis le 18 février 2018) et article D. 752-5, 16° (LEGIARTI000051115102, en vigueur depuis le 1er mars 2025). L'organisation des écoles est fixée par le décret n° 2018-109 du 15 février 2018 (LEGITEXT000036612501).
- **texte_fondateur, annee_creation** : le numéro, la date et l'objet du décret de création sont aussi repris dans les visas de l'arrêté du 24 janvier 2008 fixant les modalités d'exercice du contrôle financier de l'État sur les écoles nationales supérieures d'architecture (JORFTEXT000018049356, lu dans les données ouvertes de la DILA).
- **nom_officiel** : nom donné par l'article D. 752-5 du code de l'éducation. Le décret de 2001 crée l'établissement sous le nom d'« école d'architecture de Paris-Val de Seine » ; l'annexe ajoutée par le décret n° 2005-1113 du 30 août 2005 (JORFTEXT000000786626, art. 10) porte le nom actuel. L'annuaire de l'administration écrit « École nationale supérieure d'architecture - Paris-Val de Seine ».
- **sigle** : « ENSA », sigle donné par Sirene (avis de situation) et commun aux écoles nationales supérieures d'architecture ; l'annuaire n'en donne pas. Le site de l'école emploie « ENSAPVS ».
- **annee_creation** : 2001, année du décret dont l'article 1er dispose : « Il est créé sous le nom d'école d'architecture de Paris-Val de Seine un établissement public national à caractère administratif ». Le site de l'école donne la même année ; il parle de « la fusion de quatre écoles d'architecture », alors que l'intitulé du décret supprime trois écoles (Paris-Conflans, Paris-la-Seine et Paris-Villemin). Sirene donne aussi le 9 janvier 2001 comme date de début d'activité.
- **statut_juridique, tutelle** : article R. 752-2 du code de l'éducation : « établissements d'enseignement supérieur et de recherche, constitués sous la forme d'établissement public administratif », « placés sous la tutelle conjointe » du ministre chargé de l'architecture et du ministre chargé de l'enseignement supérieur. L'article 1er du décret de 2001 ne cite que la tutelle du ministre chargé de la culture ; la règle retenue est celle du code, plus récente.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN 180092207, sous le libellé « ECOLE NATIONALE SUPERIEURE D ARCHITECTURE DE PARIS VAL DE SEINE », statut « EPA », programme 361, ministère « Culture ». La catégorie « Ecoles d'architecture - Ecoles nationales supérieures d'architecture » a sa propre fiche (EAENS) ; l'établissement ne figure pas sous un autre identifiant de la liste.
