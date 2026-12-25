---
entite: INSA-ROUEN
bloc: identite
nom_officiel: Institut national des sciences appliquées de Rouen
sigle: INSA
siren: 197601651
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), institut extérieur aux universités
tutelle:
  - Ministère chargé de l'enseignement supérieur
texte_fondateur: Décret n° 85-719 du 16 juillet 1985 portant création d'un Institut national des sciences appliquées
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000028842176
annee_creation: 1985
siege: Saint-Étienne-du-Rouvray
site_officiel: https://www.insa-rouen.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des instituts et écoles extérieurs aux universités du code de l'éducation (art. D. 711-2, 11°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000046644445
  - texte_fondateur, annee_creation, statut_juridique: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000028842176
  - nom_officiel, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054870622
  - tutelle, statut_juridique, annee_creation: https://www.hceres.fr/sites/default/files/media/publications/rapports_evaluations/pdf/B2022-EV-0760165S-DEE-ETAB220021729-034799-RD.pdf
  - nom_officiel, siren, siege, site_officiel: https://data.enseignementsup-recherche.gouv.fr/explore/dataset/fr-esr-principaux-etablissements-enseignement-superieur/download/?format=csv&q=197601651
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/197601651
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=197601651
  - nom_officiel, sigle, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19760165100023
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D197601651
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (base LEGI, archive du 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 85-719 du 16 juillet 1985 (LEGITEXT000028842176, JORFTEXT000000689010), article 1er : « Il est créé à Rouen un Institut national des sciences appliquées (INSA) qui prend la succession de l'Institut national supérieur de chimie industrielle de Rouen (INSCIR) ». Le code de l'éducation, article D. 715-3, 4°, cite ce décret comme texte de création.
- **nom_officiel** : forme du code de l'éducation (art. D. 715-3). L'établissement emploie aujourd'hui « INSA Rouen Normandie ».
- **tutelle** : rapport d'évaluation du Hcéres sur l'établissement (campagne 2021-2022), partie « Présentation de l'établissement » : « sous la tutelle du ministère de l'Enseignement supérieur, de la Recherche et de l'innovation (Mesri) ». L'intitulé du ministère a changé depuis ; le PLF 2027 rattache l'établissement au ministère « Enseignement supérieur, recherche et espace ».
- **annee_creation** : 1985, année du décret qui crée l'institut. L'école qu'il a remplacée (INSCIR) était antérieure ; sa date de fondation n'a pas été recherchée comme année de l'INSA.
- **siege** : Saint-Étienne-du-Rouvray selon l'avis de situation Sirene (p. 1) ; ce n'est pas la commune de Rouen.
- **siren, categorie_juridique** : unité active, catégorie 7383, lue dans l'avis de situation Sirene (p. 1). La page de l'Annuaire des entreprises n'a pas été ouverte : valeurs lues dans l'API Recherche d'entreprises et dans l'avis de situation. La date de début d'activité de Sirene (1er mars 1983) précède le décret de création ; elle n'est pas reprise.
- **perimetre** : le jeu « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN de l'établissement, statut « EPSCP », programme 150. La catégorie « Écoles et formations d'ingénieurs » a sa propre fiche (EFI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
