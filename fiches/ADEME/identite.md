---
entite: ADEME
bloc: identite
nom_officiel: Agence de l'environnement et de la maîtrise de l'énergie
sigle: ADEME
siren: 385290309
categorie_juridique: 4110
statut_juridique: Établissement public de l'État à caractère industriel et commercial
tutelle:
  - Ministre chargé de l'environnement
  - Ministre chargé de l'énergie
  - Ministre chargé de la recherche
texte_fondateur: Code de l'environnement, art. L. 131-3 à L. 131-7 et R. 131-1 et suivants (création par la loi n° 90-1130 du 19 décembre 1990)
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000047303590
annee_creation: 1990
siege: Angers
site_officiel: https://www.ademe.fr
perimetre: inclus
perimetre_motif: Opérateur de l'État rattaché au programme 181 « Prévention des risques », listé dans le jeu de données « PLF 2027 - Opérateurs - Emplois des opérateurs ».
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000047303590
  - tutelle: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000020686155
  - annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000525387
  - siren, sigle, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/38529030900454
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/385290309
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=385290309
  - site_officiel, siege: https://lannuaire.service-public.gouv.fr/gouvernement/98505403-46c6-4d6c-9766-6c58bce9a221
  - site_officiel, siege: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=siret%3D%2238529030900454%22&limit=1
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-operateurs-emplois-des-operateurs/records?where=search(%22ADEME%22)&limit=5
---

## Notes

- **Textes lus dans les données ouvertes de la DILA** (Légifrance refuse l'accès automatique) : archive `Freemium_legi_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/LEGI/). Les liens Légifrance des sources sont formés avec les identifiants lus dans ces fichiers.
  - **nom_officiel, statut_juridique, texte_fondateur** : Code de l'environnement (LEGITEXT000006074220), article L. 131-3, identifiant LEGIARTI000047303590, version en vigueur depuis le 12 mars 2023 : « I.-L'Agence de l'environnement et de la maîtrise de l'énergie est un établissement public de l'Etat à caractère industriel et commercial. » Les articles L. 131-4 à L. 131-7 et R. 131-1 et suivants du même code complètent ce statut.
  - **tutelle** : Code de l'environnement, article R. 131-1, identifiant LEGIARTI000020686155, en vigueur depuis le 31 mai 2009 : « L'Agence de l'environnement et de la maîtrise de l'énergie, ci-après dénommée " l'agence ", est placée sous la tutelle des ministres chargés de l'environnement, de l'énergie et de la recherche. »
  - **annee_creation** : loi n° 90-1130 du 19 décembre 1990 portant création de l'Agence de l'environnement et de la maîtrise de l'énergie, identifiant JORFTEXT000000525387 (version consolidée LEGITEXT000006076910), NOR INDX9000137L, publiée le 22 décembre 1990. Article 1 (LEGIARTI000006848034, abrogé le 21 septembre 2000 lors de la codification par l'ordonnance n° 2000-914 du 18 septembre 2000) : « Il est créé un établissement public de l'Etat à caractère industriel et commercial dénommé " Agence de l'environnement et de la maîtrise de l'énergie " ». L'article L. 131-3 renvoie à cet article 1 comme à sa source (lien de concordance).
- **annee_creation** : Sirene indique une unité légale « active depuis le 28/07/1991 » : c'est une date d'immatriculation, je ne la reprends pas.
- **siren, sigle, categorie_juridique, siege** : lus sur l'avis de situation Sirene du siège (SIRET 38529030900454) : dénomination « AGENCE DE L ENVIRONNEMENT ET DE LA MAITRISE DE L ENERGIE », sigle « ADEME », catégorie juridique « 4110 - Établissement public national à caractère industriel ou commercial doté d'un comptable public », siège au 20 avenue du Grésillé, 49000 Angers. L'API Recherche d'entreprises donne le même SIREN, la nature juridique 4110 et une unité active (`etat_administratif` = A). La page annuaire-entreprises.data.gouv.fr/entreprise/385290309 m'a renvoyé une protection anti-robot ; je ne l'ai pas contournée.
- **nom_officiel** : l'annuaire de l'administration intitule la fiche « ADEME - Agence de la transition écologique » ; le nom retenu est celui du code de l'environnement (art. L. 131-3).
- **site_officiel, siege** : l'annuaire de l'administration donne le site https://www.ademe.fr/ et l'adresse 20, avenue du Grésillé, 49000 Angers. Le site www.ademe.fr refuse l'accès automatique (403) ; je ne l'ai pas consulté.
- **perimetre** : le jeu de données « PLF 2027 - Opérateurs - Emplois des opérateurs » (data.economie.gouv.fr) contient la ligne « ADEME - Agence de l'environnement et de la maîtrise de l'énergie », mission « Écologie, développement et mobilité durables », programme 181 « Prévention des risques », 1 054 emplois sous plafond au PLF 2027. Sur la page du jeu de données, rechercher « ADEME ».
