---
entite: EPHE
bloc: identite
nom_officiel: École pratique des hautes études
sigle: EPHE
siren: 197534860
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), constitué sous la forme d'un grand établissement
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 2005-1444 du 24 novembre 2005 relatif à l'Ecole pratique des hautes études, art. 1er (statut actuel) ; Décret du 31 juillet 1868 (création)
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006436283
annee_creation: 1868
siege: Paris
site_officiel: http://www.ephe.fr
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des grands établissements du code de l'éducation (art. D. 711-3, 13°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006436283
  - tutelle: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000041436097
  - sigle, texte_fondateur, annee_creation: https://www.ephe.psl.eu/ephe-psl-lecole/histoire-strategie
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000479669
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052219585
  - nom_officiel, sigle, siren, annee_creation, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/c8c849e3-ecb0-47cb-a45b-14ae71626925
  - nom_officiel, sigle, siren, annee_creation, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22c8c849e3-ecb0-47cb-a45b-14ae71626925%22&limit=1
  - nom_officiel, sigle, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19753486000105
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=197534860
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/197534860
  - statut_juridique, siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D197534860
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Statut actuel : décret n° 2005-1444 du 24 novembre 2005 (LEGITEXT000006052739), article 1er (LEGIARTI000006436283, en vigueur depuis le 25 novembre 2005) ; son article 25 (LEGIARTI000006436309) a abrogé le décret n° 86-491 du 14 mars 1986. Création : décret du 31 juillet 1868 (JORFTEXT000000479669), dont la base JORF ne donne que l'intitulé : « IMPERIAL CREANT A PARIS UNE ECOLE PRATIQUE DES HAUTES ETUDES ». Le site de l'école cite ce décret de création à la même date.
- **statut_juridique** : article 1er du décret de 2005, « établissement public à caractère scientifique, culturel et professionnel constitué sous la forme d'un grand établissement au sens de l'article L. 717-1 du code de l'éducation ». L'école figure sur la liste de l'article D. 711-3 de ce code (LEGIARTI000052219585, en vigueur depuis le 10 septembre 2025).
- **tutelle** : article 2 du décret (LEGIARTI000041436097, en vigueur depuis le 1er janvier 2020) : « L'école est placée sous la tutelle du ministre chargé de l'enseignement supérieur ». Le même article en fait un établissement-composante de l'Université Paris sciences et lettres (PSL).
- **annee_creation** : 1868, année du décret de création, donnée aussi par l'annuaire et par le site de l'école. Sirene donne le 22 janvier 1980 comme début d'activité, date du décret n° 80-91 portant statut de l'école (JORFTEXT000000681578) ; cette date n'est pas reprise.
- **site_officiel** : adresse donnée par l'annuaire ; elle ouvre le même site que https://www.ephe.psl.eu/.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN 197534860, statut « EPSCP », catégorie « Autres opérateurs d'enseignement supérieur et de recherche », programme 150. La catégorie a sa propre fiche (AOESR) ; l'établissement ne figure pas sous un autre identifiant de la liste.
