---
entite: UPHF
bloc: identite
nom_officiel: Université Polytechnique Hauts-de-France
sigle: UPHF
siren: 130025745
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), constitué sous la forme d'un grand établissement
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 2019-942 du 9 septembre 2019 portant création et approbation des statuts de l'Université Polytechnique Hauts-de-France et création de l'Institut national des sciences appliquées Hauts-de-France, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000052219519
annee_creation: 2019
siege: Valenciennes
site_officiel: https://www.uphf.fr
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des grands établissements du code de l'éducation (art. D. 711-3, 36°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/17beb4cd-c9cc-4306-b4bf-ae05fe137c17
  - nom_officiel, sigle, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%2217beb4cd-c9cc-4306-b4bf-ae05fe137c17%22&limit=1
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000052219516
  - tutelle: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000052219514
  - sigle, statut_juridique, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000052219852
  - texte_fondateur: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000052219519
  - annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000039070284
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052219585
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130025745
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=130025745
  - siren, categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/13002574500014
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130025745
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 2019-942 du 9 septembre 2019, publié au Journal officiel du 10 septembre 2019 sous l'intitulé « portant création de l'Université Polytechnique Hauts-de-France et de l'Institut national des sciences appliquées Hauts-de-France et approbation des statuts de l'établissement expérimental » (JORFTEXT000039070284) ; version en vigueur depuis le 10 septembre 2025, avec l'intitulé repris dans la fiche (LEGITEXT000052219519).
- **statut_juridique** : article 1er en vigueur du décret (LEGIARTI000052219516) et article 1er des statuts annexés (LEGIARTI000052219852). L'établissement a été créé comme EPSCP expérimental ; le décret n° 2025-928 du 8 septembre 2025 (JORFTEXT000052210975, art. 3) en a fait un grand établissement au sens de l'article L. 717-1 du code de l'éducation. Il figure depuis sur la liste de l'article D. 711-3 de ce code (LEGIARTI000052219585).
- **tutelle** : article 2 du décret (LEGIARTI000052219514, en vigueur depuis le 10 septembre 2025) : « placée sous la tutelle du ministre chargé de l'enseignement supérieur ». Le même article confie au recteur de la région académique Hauts-de-France le contrôle administratif et budgétaire.
- **annee_creation** : 2019, année du décret, dont l'article 1er d'origine dispose « Est créée l'Université Polytechnique Hauts-de-France ». Selon son article 3 d'origine, elle assure avec l'Institut national des sciences appliquées Hauts-de-France l'ensemble des activités de l'université de Valenciennes. Celle-ci était issue de la transformation du centre universitaire de Valenciennes par le décret n° 78-1233 du 26 décembre 1978 (JORFTEXT000000519206), abrogé en 2019.
- **siege** : Valenciennes selon les statuts et l'annuaire. Sirene donne pour le siège la commune d'Aulnoy-lez-Valenciennes, à l'adresse du Mont Houy.
- **nom_officiel** : l'annuaire ajoute la ville au nom (« Université Polytechnique Hauts-de-France - Valenciennes ») ; le nom retenu est celui du décret.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene donne le 11 septembre 2019 comme date de début d'activité ; cette date n'est pas reprise pour l'année de création. Une unité de même nom, SIREN 195932793, est fermée dans Sirene. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « UNIVERSITE POLYTECHNIQUE HAUTS DE France - établissement expérimental », statut « EPSCP », catégorie « Universités et assimilés », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste. Ce libellé mentionne encore le statut antérieur à septembre 2025.
