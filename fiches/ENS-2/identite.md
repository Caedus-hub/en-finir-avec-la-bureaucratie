---
entite: ENS-2
bloc: identite
nom_officiel: École normale supérieure
sigle: ENS
siren: 197534597
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP)
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 2013-1140 du 9 décembre 2013 relatif à l'Ecole normale supérieure, art. 1er (statut actuel) ; Décret n° 85-789 du 24 juillet 1985, art. 2 (création, abrogé)
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000028315159
annee_creation: 1985
siege: Paris
site_officiel: https://www.ens.psl.eu
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des écoles normales supérieures du code de l'éducation (art. D. 711-5, 1°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000028315159
  - tutelle: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000041435885
  - nom_officiel, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000025852202
  - nom_officiel, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000038106652
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000038106667
  - nom_officiel, sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/8ddb7c62-d05d-4b05-9d1f-f76f76bc13a1
  - nom_officiel, sigle, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%228ddb7c62-d05d-4b05-9d1f-f76f76bc13a1%22&limit=1
  - nom_officiel, sigle, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19753459700012
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=197534597
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/197534597
  - statut_juridique, siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D197534597
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Statut actuel : décret n° 2013-1140 du 9 décembre 2013 (LEGITEXT000028315126), article 1er (LEGIARTI000028315159, en vigueur depuis le 12 décembre 2013). Création : décret n° 85-789 du 24 juillet 1985 portant création d'établissements publics à caractère scientifique, culturel et professionnel (JORFTEXT000000886989 ; version consolidée LEGITEXT000021449157, abrogée), article 2 (LEGIARTI000025852202) : « Il est créé : 1° L'Ecole normale supérieure ».
- **statut_juridique** : article 1er du décret, « établissement public à caractère scientifique, culturel et professionnel au sens de l'article L. 716-1 du code de l'éducation ». L'école figure sur la liste de l'article D. 711-5 de ce code (LEGIARTI000038106667, en vigueur depuis le 8 février 2019).
- **tutelle** : article 2 du décret (LEGIARTI000041435885, en vigueur depuis le 1er janvier 2020) : « L'école est placée sous la tutelle du ministre chargé de l'enseignement supérieur ». Le même article en fait un établissement-composante de l'Université Paris sciences et lettres (PSL).
- **annee_creation** : 1985, année du décret qui crée l'établissement actuel. L'article 3 de ce décret (LEGIARTI000025852330) précise qu'il regroupe les formations de l'École normale supérieure de la rue d'Ulm et de l'École normale supérieure de jeunes filles. L'origine de l'école est plus ancienne : son site la fait remonter à 1794 (https://www.ens.psl.eu/l-ecole-normale-superieure-psl/deux-siecles-d-histoire). Sirene donne le 1er août 1965 comme début d'activité ; cette date n'est pas reprise.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN 197534597, statut « EPSCP », catégorie « Autres opérateurs d'enseignement supérieur et de recherche », programme 150. La catégorie a sa propre fiche (AOESR) ; l'établissement ne figure pas sous un autre identifiant de la liste.
