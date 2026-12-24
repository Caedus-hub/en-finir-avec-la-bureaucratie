---
entite: ENSI-CAEN
bloc: identite
nom_officiel: École nationale supérieure d'ingénieurs de Caen
sigle: ENSICAEN
siren: 191417203
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), école extérieure aux universités
tutelle:
  - Ministère de l'Enseignement supérieur, de la Recherche et de l'Innovation
texte_fondateur: Décret n° 2017-135 du 6 février 2017 relatif à l'Ecole nationale supérieure d'ingénieurs de Caen, art. 1 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000034012298
annee_creation: 1976
siege: Caen
site_officiel: https://www.ensicaen.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des instituts et écoles extérieurs aux universités du code de l'éducation (art. D. 711-2, 6-3°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000034012298
  - nom_officiel, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054870622
  - tutelle, annee_creation, sigle, statut_juridique: https://www.hceres.fr/sites/default/files/media/publications/rapports_evaluations/pdf/B2022-EV-0141720U-DEE-ETAB220021316-033829-RD.pdf
  - annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000502024
  - nom_officiel, sigle, annee_creation, siege, site_officiel: https://data.enseignementsup-recherche.gouv.fr/api/explore/v2.1/catalog/datasets/fr-esr-principaux-etablissements-enseignement-superieur/records?where=siren%3D%22191417203%22&limit=1
  - siege, site_officiel: https://ressources.campusfrance.org/pratique/etablissements/fr/ing_ensicaen_fr.pdf
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/191417203
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=191417203
  - siren, categorie_juridique, nom_officiel, sigle, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19141720300012
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D191417203
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **texte_fondateur** : décret n° 2017-135 du 6 février 2017 (JORFTEXT000034010781, texte consolidé LEGITEXT000034012293), article 1 (LEGIARTI000034012298, en vigueur depuis le 1er mars 2017) : l'école « est transformée en un établissement public à caractère scientifique, culturel et professionnel ». Il fixe le statut actuel d'une école déjà existante.
- **annee_creation** : 1976. Le rapport du Hcéres (p. 5 du PDF) dit l'école « fondée en 1976 à Caen sous le nom d'Institut des sciences de la matière et du rayonnement » ; le jeu de données du ministère de l'enseignement supérieur donne la même année. Le décret n° 76-1138 du 9 décembre 1976 (JORFTEXT000000502024) porte création de cet institut, école nationale supérieure d'ingénieurs rattachée à l'université de Caen ; il remplace deux écoles nationales supérieures de Caen, l'une de chimie, l'autre d'électronique et d'électromécanique.
- **statut_juridique** : article 1 du décret de 2017 et article D. 711-2, 6-3° du code de l'éducation (LEGIARTI000054870622, en vigueur depuis le 20 septembre 2026), qui lui applique « le statut d'institut et d'école extérieurs aux universités ».
- **tutelle** : rapport du Hcéres publié en 2021 (p. 5 du PDF) : « sous tutelle du ministère de l'Enseignement supérieur, de la Recherche et de l'Innovation (Mesri) ». L'article 1 du décret de 2017 n'en désigne pas.
- **site_officiel** : adresse donnée par le ministère de l'enseignement supérieur et par la fiche de Campus France (p. 1 du PDF, « ensicaen.fr »). Le site n'a pas pu être ouvert lors de la consultation (certificat de sécurité non vérifiable) : son contenu n'a pas été lu.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel » (avis de situation, p. 1). Sirene donne le 7 novembre 1983 comme début d'activité ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « ECOLE NATIONALE SUPERIEURE INGENIEURS DE CAEN », statut « EPSCP », catégorie « Ecoles et formations d'ingénieurs », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre ligne dans la liste du projet (EFI). L'école ne figure pas sous un autre identifiant de la liste.
