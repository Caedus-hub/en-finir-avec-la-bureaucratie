---
entite: EPCC
bloc: identite
nom_officiel: Établissement public Campus Condorcet
sigle:
siren: 130016371
categorie_juridique: 7389
statut_juridique: Établissement public national de coopération à caractère administratif
tutelle:
  - Ministre chargé de l'enseignement supérieur
  - Ministre chargé de la recherche
texte_fondateur: Loi n° 2017-257 du 28 février 2017 relative au statut de Paris et à l'aménagement métropolitain, art. 44 (création, article abrogé) ; Code de la recherche, art. L. 345-1 à L. 345-7 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000042774300
annee_creation: 2017
siege: Aubervilliers
site_officiel: https://www.campus-condorcet.fr/
perimetre: inclus
perimetre_motif: Établissement public national de coopération à caractère administratif, régi par le code de la recherche (art. L. 345-1) et inscrit parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, statut_juridique, tutelle, texte_fondateur, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000042774300
  - nom_officiel, statut_juridique, tutelle, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000034108177
  - nom_officiel, siege: https://www.campus-condorcet.fr/fr/mentions-legales
  - siren, texte_fondateur, annee_creation, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/f444124b-3f4f-413a-b073-fd7f4a81ee6d
  - siren, texte_fondateur, annee_creation, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22f444124b-3f4f-413a-b073-fd7f4a81ee6d%22&limit=1
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13001637100036
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=130016371
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130016371
  - siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130016371
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Loi n° 2017-257 du 28 février 2017, article 44 (LEGIARTI000034108177, abrogé au 1er janvier 2022) ; ses dispositions figurent aujourd'hui dans le code de la recherche, articles L. 345-1 (LEGIARTI000042774300, en vigueur depuis le 1er janvier 2022) à L. 345-7. L'organisation est fixée par les articles D. 345-1 et suivants du même code, en vigueur depuis le 1er janvier 2024 ; ils ont pris la suite du décret n° 2017-1831 du 28 décembre 2017 (LEGITEXT000036440442), abrogé par le décret n° 2023-1321 du 27 décembre 2023 (art. 9).
- **statut_juridique, tutelle** : article L. 345-1 : « établissement public national de coopération à caractère administratif », « placé sous la tutelle conjointe des ministres chargés de l'enseignement supérieur et de la recherche ».
- **annee_creation** : 2017, année de la loi qui institue l'établissement actuel ; l'annuaire écrit « Créé par la loi n° 2017-257 du 28 février 2017 ». Le VI de l'article 44 lui transfère, « dès sa création », les biens, droits et obligations d'un établissement antérieur, l'établissement public de coopération scientifique « Campus Condorcet », créé par le décret n° 2012-286 du 28 février 2012 (LEGITEXT000025420762) et régi par ce texte jusqu'au 1er janvier 2018. Le site de l'établissement (https://www.campus-condorcet.fr/fr/le-campus/etablissement-public) écrit « Créé en 2012 » et Sirene, qui a gardé le même SIREN, donne le 2 mars 2012 ; ces dates se rapportent à l'établissement antérieur.
- **sigle** : laissé vide ; ni l'annuaire, ni Sirene n'en donnent.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7389 (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN 130016371, statut « EPA », catégorie « Autres opérateurs d'enseignement supérieur et de recherche », programme 150. La catégorie a sa propre fiche (AOESR) ; l'établissement ne figure pas sous un autre identifiant de la liste.
