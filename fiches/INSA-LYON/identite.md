---
entite: INSA-LYON
bloc: identite
nom_officiel: Institut national des sciences appliquées de Lyon
sigle: INSA
siren: 196901920
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), institut extérieur aux universités
tutelle: introuvable
texte_fondateur: Loi n° 57-320 du 18 mars 1957 créant à Lyon un institut national des sciences appliquées
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000046644445
annee_creation: 1957
siege: Villeurbanne
site_officiel: https://www.insa-lyon.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des instituts et écoles extérieurs aux universités du code de l'éducation (art. D. 711-2, 8°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000046644445
  - nom_officiel, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054870622
  - annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000692687
  - nom_officiel, siren, siege, site_officiel: https://data.enseignementsup-recherche.gouv.fr/explore/dataset/fr-esr-principaux-etablissements-enseignement-superieur/download/?format=csv&q=196901920
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/196901920
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=196901920
  - nom_officiel, sigle, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19690192000013
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D196901920
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Code de l'éducation, article D. 715-3, 1° (LEGIARTI000046644445, en vigueur depuis le 28 novembre 2022) : « Institut national des sciences appliquées de Lyon créé par la loi n° 57-320 du 18 mars 1957 créant à Lyon un institut national des sciences appliquées ». L'adresse donnée est celle de cet article. La notice de la loi au Journal officiel (JORFTEXT000000692687, publiée le 19 mars 1957) ne contient pas le texte ; elle porte la mention « CREATION DE L'INSTITUT NATIONAL DES SCIENCES APPLIQUEES A LYON ».
- **statut_juridique** : article D. 711-2, 8° du code de l'éducation (LEGIARTI000054870622, en vigueur depuis le 20 septembre 2026), qui applique à l'établissement le statut d'institut et d'école extérieurs aux universités.
- **tutelle : introuvable.** Aucun des textes lus ne désigne de ministre de tutelle : articles D. 711-2, D. 715-3 et L. 715-1 à L. 715-3 du code de l'éducation. L'établissement n'a pas été trouvé dans l'annuaire de l'administration. Le PLF 2027 le rattache au ministère « Enseignement supérieur, recherche et espace », sans parler de tutelle.
- **annee_creation** : 1957, année de la loi qui crée l'institut. Le jeu de données du ministère sur les principaux établissements d'enseignement supérieur donne le 12 novembre 1957.
- **siege** : Villeurbanne (20 avenue Albert Einstein) selon l'avis de situation Sirene (p. 1) ; ce n'est pas la commune de Lyon.
- **site_officiel** : adresse lue dans le jeu de données du ministère (data.enseignementsup-recherche.gouv.fr, champ « url »). Le site lui-même répondait par une erreur 503 à l'accès automatique le 24 décembre 2026 ; ses pages n'ont pas été lues.
- **sigle** : « INSA », donné par l'avis de situation Sirene (p. 1) ; le jeu de données du ministère écrit « INSA Lyon ».
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel », lue dans l'avis de situation (p. 1). Sirene donne le 25 juillet 1996 comme début d'activité ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « INSTITUT NATIONAL DES SCIENCES APPLIQUEES LYON », statut « EPSCP », catégorie « Ecoles et formations d'ingénieurs », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre fiche (EFI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
