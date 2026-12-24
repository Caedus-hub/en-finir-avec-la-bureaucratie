---
entite: ENSCP
bloc: identite
nom_officiel: École nationale supérieure de chimie de Paris
sigle: ENSCP
siren: 130021421
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), école extérieure aux universités
tutelle:
  - Ministère de l'Enseignement Supérieur et de la Recherche
texte_fondateur: Décret n° 2015-1286 du 14 octobre 2015 relatif à l'Ecole nationale supérieure de chimie de Paris, art. 1 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000031322191
annee_creation:
siege: Paris
site_officiel: https://www.chimieparistech.psl.eu/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des instituts et écoles extérieurs aux universités du code de l'éducation (art. D. 711-2, 6-1°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/7631094d-88ae-4970-8388-b8da1b85c48b
  - nom_officiel, sigle, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%227631094d-88ae-4970-8388-b8da1b85c48b%22&limit=1
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000031322191
  - nom_officiel, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054870622
  - nom_officiel, sigle, statut_juridique, texte_fondateur, siege: https://www.chimieparistech.psl.eu/wp-content/uploads/2026/07/statuts-ca-14avril2016-actualises-le-10dec2020.pdf
  - tutelle: https://www.chimieparistech.psl.eu/wp-content/uploads/2025/04/fiche-de-poste-ingenieur-e-en-analyse-chimique-b2a41-1.pdf
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130021421
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=130021421
  - siren, categorie_juridique, nom_officiel, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13002142100016
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130021421
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **texte_fondateur** : décret n° 2015-1286 du 14 octobre 2015 relatif à l'Ecole nationale supérieure de chimie de Paris (JORFTEXT000031319601, texte consolidé LEGITEXT000031322181), article 1 (LEGIARTI000031322191, en vigueur depuis le 1er novembre 2015) : l'école « est transformée en un établissement public à caractère scientifique, culturel et professionnel ». Il fixe le statut actuel d'une école déjà existante.
- **annee_creation** : laissée vide, les sources divergent et aucun texte lu ne crée expressément l'école. L'historique publié par l'école (https://www.chimieparistech.psl.eu/ecole/un-peu-d-histoire/) donne 1896, avec un arrêté ministériel de création du 29 avril 1896 pour un laboratoire de la faculté des sciences de Paris. Le rapport du Hcéres publié en 2018 (https://www.hceres.fr/sites/default/files/media/publications/depot-evaluations/D2019-EV-0753375L-DEE-ETAB190016753-025319-RD.pdf, p. 5 du PDF) la dit « née en 1948 » de ce laboratoire, établissement public administratif rattaché à une université en 1986, puis EPSCP en 2015. L'arrêté de 1896 n'a pas été lu.
- **statut_juridique** : article 1 du décret de 2015 et article D. 711-2, 6-1° du code de l'éducation (LEGIARTI000054870622, en vigueur depuis le 20 septembre 2026), qui lui applique « le statut d'institut et d'école extérieurs aux universités ». Selon l'article 1 de ses statuts (p. 4 du PDF), l'école est un établissement-composante de l'Université Paris sciences et lettres (PSL).
- **tutelle** : fiche de poste publiée par l'école en 2025 (p. 1 du PDF) : l'établissement est « placé sous la tutelle du ministère de l'Enseignement Supérieur et de la Recherche ». Le décret de 2015 n'emploie pas le mot « tutelle ».
- **nom_officiel** : nom du décret, du code, de l'annuaire et des statuts. L'école emploie aussi « Chimie ParisTech - PSL » sur son site.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene donne le 14 octobre 2015, date du décret, comme début d'activité. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation (p. 1).
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'école, statut « EPSCP », catégorie « Ecoles et formations d'ingénieurs », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre ligne dans la liste du projet (EFI). L'école ne figure pas sous un autre identifiant de la liste.
