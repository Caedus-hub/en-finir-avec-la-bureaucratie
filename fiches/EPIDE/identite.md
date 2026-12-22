---
entite: EPIDE
bloc: identite
nom_officiel: Établissement public d'insertion de la défense
sigle: EPIDE
siren: 180092595
categorie_juridique: 7389
statut_juridique: Établissement public de l'État à caractère administratif
tutelle:
  - Ministre de la défense
  - Ministre chargé de l'emploi
  - Ministre chargé de la ville
texte_fondateur: Code de la défense, art. L. 3414-1 à L. 3414-8 et R. 3414-1 et suivants (création par l'ordonnance n° 2005-883 du 2 août 2005)
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000018882509
annee_creation: 2005
siege: Malakoff
site_officiel: https://www.epide.fr/
perimetre: inclus
perimetre_motif: Opérateur de l'État rattaché au programme 102 « Accès et retour à l'emploi », listé dans le jeu de données « PLF 2027 - Opérateurs - Emplois des opérateurs ».
rattachement:
sources:
  - nom_officiel, tutelle, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000018882509
  - statut_juridique: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000024047803
  - annee_creation: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000632314
  - nom_officiel, sigle, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18009259500297
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/180092595
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=180092595
  - site_officiel, siege: https://lannuaire.service-public.gouv.fr/gouvernement/14db4224-f2ce-4885-b957-6077a6eb611f
  - site_officiel, siege: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%2214db4224-f2ce-4885-b957-6077a6eb611f%22
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-operateurs-emplois-des-operateurs/records?where=categorie_d_operateur%20like%20%22%25EPIDE%25%22&limit=5
---

## Notes

- **Textes lus dans les données ouvertes de la DILA** (Légifrance refuse l'accès automatique) : archive LEGI `Freemium_legi_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/LEGI/), complétée par les archives incrémentales LEGI du 8 au 21 décembre 2026, qui ne modifient aucun des articles cités. Les liens Légifrance des sources sont formés avec les identifiants lus dans ces fichiers.
  - **nom_officiel, tutelle, texte_fondateur** : Code de la défense (LEGITEXT000006071307), partie législative, chapitre IV « Établissement public d'insertion de la défense » (LEGISCTA000018882345), article L. 3414-1, identifiant LEGIARTI000018882509, en vigueur depuis le 28 mai 2008 : « L'établissement public d'insertion de la défense est un établissement public de l'Etat placé sous la tutelle du ministre de la défense, du ministre chargé de l'emploi et du ministre chargé de la ville. » Les articles L. 3414-2 à L. 3414-8 du même chapitre complètent ce statut.
  - **statut_juridique** : Code de la défense, partie réglementaire, article R. 3414-1, identifiant LEGIARTI000024047803, en vigueur depuis le 23 mai 2011 : « L'Etablissement public d'insertion de la défense, créé par l'article L. 3414-1, est un établissement public de l'Etat à caractère administratif. »
  - **annee_creation** : ordonnance n° 2005-883 du 2 août 2005 relative à la mise en place au sein des institutions de la défense d'un dispositif d'accompagnement à l'insertion sociale et professionnelle des jeunes en difficulté, identifiant JORFTEXT000000632314, NOR DEFX0500191R, publiée au JORF n° 179 du 3 août 2005 (lue dans l'archive JORF globale de la DILA). Sa notice indique : « CREATION CODE DE LA DEFENSE : articles L. 3414-1 à L. 3414-7 ». Ratifiée par l'article 1 de la loi n° 2008-493 du 26 mai 2008. Le lien Légifrance est celui que donne l'annuaire de l'administration (« Missions de l'EPIDE »). Sirene indique une entreprise « active depuis le 02/08/2005 », ce qui concorde avec la date de l'ordonnance.
- **nom_officiel** : le code de la défense et Sirene donnent « Établissement public d'insertion de la défense ». L'annuaire de l'administration emploie « Établissement public pour l'insertion dans l'emploi » et le jeu de données du PLF 2027 « EPIDE - Etablissement pour l'insertion dans l'emploi » ; aucun texte lu dans LEGI ne contient ces dénominations, je retiens donc celle des textes.
- **siren** : lu dans l'API Recherche d'entreprises (unité active, `etat_administratif` = A, SIRET du siège 18009259500297). La page annuaire-entreprises.data.gouv.fr refuse l'accès automatique (protection anti-robot) : je ne l'ai pas contournée ; l'avis de situation Sirene (PDF, p. 1) affiche le SIREN, le sigle, la catégorie juridique « 7389 - Établissement public national à caractère administratif » et l'adresse du siège (Malakoff).
- **perimetre** : la ligne « EPIDE - Etablissement pour l'insertion dans l'emploi » du jeu de données PLF 2027 relève du programme 102 « Accès et retour à l'emploi » (mission « Travail, emploi et administration des ministères sociaux »), avec 1 142 emplois sous plafond en PLF 2027.
- La liste des entités contient aussi `EPIDE-2` (« Établissement public pour l'insertion dans l'emploi », issu de l'annuaire de l'administration, même identifiant d'annuaire 14db4224-f2ce-4885-b957-6077a6eb611f que celui utilisé ici). Cette fiche ne le traite pas.
