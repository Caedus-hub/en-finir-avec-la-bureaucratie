---
entite: ECM
bloc: identite
nom_officiel: École centrale de Marseille
sigle: ECM
siren: 191333400
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), école extérieure aux universités
tutelle:
  - Ministère de l'enseignement supérieur et de la recherche
texte_fondateur: Décret n° 2003-929 du 29 septembre 2003 portant création de l'Ecole généraliste d'ingénieurs de Marseille, devenu décret relatif à l'Ecole centrale de Marseille, art. 1
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000033159694
annee_creation: 2003
siege: Marseille
site_officiel: https://www.centrale-mediterranee.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des instituts et écoles extérieurs aux universités du code de l'éducation (art. D. 711-2, 3°, « Ecole centrale de Marseille ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, siege: https://lannuaire.service-public.gouv.fr/gouvernement/035b74eb-84c2-4066-bbbc-c3fd747ec358
  - nom_officiel, siege: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22035b74eb-84c2-4066-bbbc-c3fd747ec358%22&limit=1
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000033159694
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000794748
  - nom_officiel, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054870622
  - statut_juridique, siege, site_officiel: https://www.centrale-mediterranee.fr/fr/informations-legales/mentions-legales
  - annee_creation: https://www.centrale-mediterranee.fr/fr/centrale-mediterranee/ecosysteme/une-histoire-centenaire
  - tutelle, sigle, nom_officiel, statut_juridique: https://www.ccomptes.fr/sites/default/files/2023-10/20230616-S2023-0430-Ecole-Centrale-Marseille.pdf
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/191333400
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=191333400
  - siren, categorie_juridique, nom_officiel, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19133340000015
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D191333400
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **texte_fondateur** : décret n° 2003-929 du 29 septembre 2003 (JORFTEXT000000794748), article 1 d'origine : « Il est créé un établissement public à caractère scientifique, culturel et professionnel qui prend le nom d'Ecole généraliste d'ingénieurs de Marseille ». Le lien de la fiche mène à l'article 1 en vigueur depuis le 29 septembre 2016 (LEGIARTI000033159694), dans le texte consolidé intitulé « relatif à l'Ecole centrale de Marseille » (LEGITEXT000005666166).
- **nom_officiel** : nom donné par le décret n° 2006-1192 du 27 septembre 2006 (JORFTEXT000000427883), repris par le code de l'éducation, l'annuaire et Sirene. « Centrale Méditerranée » est un nom d'usage adopté par le conseil d'administration le 28 avril 2022 (rapport de la Cour des comptes S2023-0430, p. 6 et 39 du PDF ; mentions légales du site).
- **annee_creation** : 2003, année du décret de création et année donnée par le site de l'école. La Cour des comptes écrit « fondée en 2006 » dans sa synthèse (p. 4 du PDF), année du changement de nom.
- **sigle** : « ECM » dans le rapport de la Cour des comptes (p. 4 du PDF). Sirene inscrit « CENTRALE MARSEILLE » comme sigle ; l'annuaire n'en donne pas.
- **statut_juridique** : décret de 2003, art. 1 en vigueur, et code de l'éducation, art. D. 711-2 (LEGIARTI000054870622, en vigueur depuis le 20 septembre 2026).
- **tutelle** : le rapport de la Cour des comptes (p. 57 du PDF) cite, pour le ministère de l'enseignement supérieur et de la recherche, « l'exercice de la tutelle du ministère » sur l'établissement ; l'intitulé est celui de 2023. Le décret de 2003 en vigueur n'emploie pas le mot « tutelle ».
- **site_officiel** : adresse lue dans les mentions légales du site. L'annuaire donne https://www.centrale-marseille.fr/, qui renvoie vers celle-ci.
- **siege** : Marseille selon toutes les sources. Sirene et le site donnent le 38 rue Frédéric Joliot-Curie, l'annuaire le 13 de la même rue.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene donne le 1er octobre 2003 comme date de début d'activité ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « ECOLE CENTRALE DE MARSEILLE », statut « EPSCP », catégorie « Ecoles et formations d'ingénieurs », programme 150, ministère « Enseignement supérieur, recherche et espace ». L'établissement ne figure pas sous un autre identifiant de la liste des entités.
