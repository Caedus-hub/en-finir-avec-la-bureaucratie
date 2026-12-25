---
entite: INSA-TOULOUSE
bloc: identite
nom_officiel: Institut national des sciences appliquées de Toulouse
sigle: INSA
siren: 193101524
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), institut extérieur aux universités
tutelle:
  - Ministère de l'Enseignement supérieur et de la Recherche
texte_fondateur: Décret n° 61-1302 du 29 novembre 1961 portant création d'instituts nationaux des sciences appliquées à Rennes et à Toulouse
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000028855999
annee_creation: 1961
siege: Toulouse
site_officiel: https://www.insa-toulouse.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des instituts et écoles extérieurs aux universités du code de l'éducation (art. D. 711-2, 10°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000046644445
  - nom_officiel, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054870622
  - texte_fondateur, annee_creation, siege: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000028855999
  - tutelle, texte_fondateur, statut_juridique: https://www.hceres.fr/sites/default/files/media/downloads/a2021-ev-0310152x-dee-etab210020374-031954-rd.pdf
  - tutelle: https://www.cti-commission.fr/wp-content/uploads/2026/03/insa_toulouse_rmad_202601.pdf
  - nom_officiel, sigle, siren, site_officiel: https://data.enseignementsup-recherche.gouv.fr/explore/dataset/fr-esr-principaux-etablissements-enseignement-superieur/download/?format=csv&q=193101524
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=193101524
  - nom_officiel, sigle, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19310152400018
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D193101524
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (base LEGI, archive du 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 61-1302 du 29 novembre 1961 (LEGITEXT000028855999, JORFTEXT000000314486), article 1er (LEGIARTI000028856002) : création de deux instituts nationaux des sciences appliquées, avec siège à Rennes pour l'un et à Toulouse pour l'autre. Le code de l'éducation, article D. 715-3, 3° (LEGIARTI000046644445), cite ce décret comme texte de création de l'institut de Toulouse.
- **statut_juridique** : article D. 711-2, 10° du code de l'éducation (LEGIARTI000054870622, en vigueur depuis le 20 septembre 2026).
- **tutelle** : le rapport d'évaluation du Hcéres sur l'établissement (PDF, p. 6) indique qu'il « est placé sous la tutelle du Mesri » (ministère de l'Enseignement supérieur, de la Recherche et de l'Innovation à la date du rapport, campagne 2019-2020). Le rapport de mission d'audit de la Commission des titres d'ingénieur publié en 2026 écrit « sous tutelle du ministère de l'enseignement supérieur et de la recherche » ; cet intitulé est retenu.
- **annee_creation** : 1961, année du décret de création. Le rapport de la Commission des titres d'ingénieur indique une ouverture en 1963.
- **siege** : Toulouse, selon l'article 1er du décret et l'avis de situation Sirene (p. 1).
- **sigle** : « INSA », donné par l'avis de situation Sirene (p. 1) ; le jeu de données du ministère écrit « INSA Toulouse ».
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, lue dans l'avis de situation (p. 1) et dans l'API Recherche d'entreprises. Sirene donne le 1er janvier 1983 comme début d'activité ; cette date n'est pas reprise pour l'année de création.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN, sous le libellé « INSTITUT NATIONAL DES SCIENCES APPLIQUEES TOULOUSE », statut « EPSCP », programme 150. L'établissement ne figure pas sous un autre identifiant de la liste.
