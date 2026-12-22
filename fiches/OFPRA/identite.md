---
entite: OFPRA
bloc: identite
nom_officiel: Office français de protection des réfugiés et apatrides
sigle: OFPRA
siren: 180006033
categorie_juridique: 7389
statut_juridique: Établissement public administratif de l'État
tutelle:
  - Ministre chargé de l'asile
texte_fondateur: Code de l'entrée et du séjour des étrangers et du droit d'asile, art. L. 121-7 (création par la loi n° 52-893 du 25 juillet 1952)
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000042777579
annee_creation: 1952
siege: Fontenay-sous-Bois
site_officiel: https://www.ofpra.gouv.fr
perimetre: inclus
perimetre_motif: Opérateur de l'État rattaché au programme 303 « Immigration et asile », listé dans le jeu de données « PLF 2027 - Opérateurs - Emplois des opérateurs ».
rattachement:
sources:
  - nom_officiel, tutelle, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000042777579
  - annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000314167
  - nom_officiel, sigle, statut_juridique, annee_creation, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/3dc7694e-e10b-4620-b38f-636e56af268d
  - nom_officiel, sigle, statut_juridique, annee_creation, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%223dc7694e-e10b-4620-b38f-636e56af268d%22
  - siren, sigle, categorie_juridique, statut_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18000603300039
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/180006033
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=office%20francais%20de%20protection%20des%20refugies%20et%20apatrides
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-operateurs-emplois-des-operateurs/records?where=search(%22OFPRA%22)&limit=5
---

## Notes

- **Textes lus dans les données ouvertes de la DILA** (Légifrance refuse l'accès automatique) : archive `Freemium_legi_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/LEGI/). Les liens Légifrance des sources sont formés avec les identifiants lus dans ces fichiers.
  - **nom_officiel, tutelle, texte_fondateur** : Code de l'entrée et du séjour des étrangers et du droit d'asile (LEGITEXT000006070158), article L. 121-7, identifiant LEGIARTI000042777579, en vigueur depuis le 1er mai 2021 : « L'Office français de protection des réfugiés et apatrides est un établissement public doté de la personnalité civile et de l'autonomie financière et administrative placé auprès du ministre chargé de l'asile. » Le texte emploie « placé auprès du » et non « sous la tutelle de » ; le jeu de données du PLF 2027 rattache l'office au ministère de l'Intérieur (programme 303).
  - **annee_creation** : loi n° 52-893 du 25 juillet 1952 portant création d'un office français de protection des réfugiés et apatrides, identifiant JORFTEXT000000314167 (version consolidée LEGITEXT000006068113, intitulée « Loi n° 52-893 du 25 juillet 1952 relative au droit d'asile »), publiée le 27 juillet 1952. Article 1 dans sa version initiale (LEGIARTI000006336127, en vigueur du 27 juillet 1952 au 12 mai 1998) : « Il est créé auprès du ministre des affaires étrangères, sous le nom d'"office français de protection des réfugiés et apatrides", un établissement public doté de la personnalité civile et de l'autonomie financière et administrative. » Sa version suivante (LEGIARTI000006336128, de même rédaction) a l'état « abrogé » au 1er mars 2005. L'annuaire de l'administration donne le même lien Légifrance (« Création de l'Ofpra (loi) ») et indique que l'office « est un établissement public administratif créé par la loi du 25 juillet 1952 ».
- **statut_juridique** : l'article L. 121-7 dit « établissement public » sans préciser sa nature ; la qualification d'établissement public administratif se lit dans l'annuaire de l'administration (« L'Ofpra est un établissement public administratif ») et dans l'avis de situation Sirene (catégorie juridique 7389, « Établissement public national à caractère administratif »).
- **annee_creation** : Sirene indique une unité légale « active depuis le 01/01/1982 » : c'est une date d'immatriculation, je ne la reprends pas.
- **siege** : 201 rue Carnot, 94120 Fontenay-sous-Bois, d'après l'avis de situation Sirene (SIRET du siège 18000603300039) et l'annuaire de l'administration.
- **perimetre** : la liste des entités contient aussi une ligne `OFPRA-2`, issue de l'annuaire de l'administration (identifiant 3dc7694e-e10b-4620-b38f-636e56af268d), qui désigne le même office (même nom, même sigle). La présente fiche correspond à la ligne `OFPRA`, issue du jaune « Opérateurs » du PLF 2027.
