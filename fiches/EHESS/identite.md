---
entite: EHESS
bloc: identite
nom_officiel: École des hautes études en sciences sociales
sigle: EHESS
siren: 197537426
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), constitué sous la forme d'un grand établissement
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 85-427 du 12 avril 1985 relatif à l'Ecole des hautes études en sciences sociales, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000019056813
annee_creation: 1975
siege: Paris
site_officiel: https://www.ehess.fr/fr
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des grands établissements du code de l'éducation (art. D. 711-3, 6°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/ee6c54a6-acbd-4397-8dae-ae0b9a57ca45
  - nom_officiel, sigle, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22ee6c54a6-acbd-4397-8dae-ae0b9a57ca45%22&limit=1
  - nom_officiel, statut_juridique, texte_fondateur, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000019056813
  - tutelle: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000041436189
  - annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000513290
  - annee_creation: https://www.ehess.fr/jcms/kmo_28600/fr/notre-histoire
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052219585
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/197537426
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=197537426
  - siren, categorie_juridique, sigle, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19753742600011
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D197537426
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 85-427 du 12 avril 1985 relatif à l'Ecole des hautes études en sciences sociales (LEGITEXT000019027947), article 1er en vigueur depuis le 29 décembre 2005 (LEGIARTI000019056813). Ce décret fixe le statut actuel ; il a abrogé le décret n° 75-43 du 23 janvier 1975 (art. 23, LEGIARTI000019057724).
- **statut_juridique** : article 1er du décret, « établissement public à caractère scientifique, culturel et professionnel constitué sous la forme d'un grand établissement au sens de l'article L. 717-1 du code de l'éducation ». L'école figure sur la liste de l'article D. 711-3 de ce code (LEGIARTI000052219585, en vigueur depuis le 10 septembre 2025).
- **tutelle** : article 2 du décret (LEGIARTI000041436189, en vigueur depuis le 1er janvier 2020) : « L'école est placée sous la tutelle du ministre chargé de l'enseignement supérieur ».
- **annee_creation** : 1975, année du décret n° 75-43 du 23 janvier 1975 portant application de la loi d'orientation de l'enseignement supérieur à l'école des hautes études en sciences sociales (JORFTEXT000000513290, Journal officiel du 25 janvier 1975), aujourd'hui abrogé. La base JORF n'en donne pas le texte intégral, seulement un résumé et des mots-clés, dont « création ». Le site de l'école situe sa naissance le 25 janvier 1975, par transformation de la VIe section de l'École pratique des hautes études. Sirene donne le 18 octobre 1967 comme début d'activité ; cette date n'est pas reprise.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, statut « EPSCP », catégorie « Autres opérateurs d'enseignement supérieur et de recherche », programme 150. La catégorie a sa propre fiche (AOESR) ; l'établissement ne figure pas sous un autre identifiant de la liste.
