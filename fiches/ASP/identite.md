---
entite: ASP
bloc: identite
nom_officiel: Agence de services et de paiement
sigle: ASP
siren: 130006372
categorie_juridique: 7389
statut_juridique: Établissement public à caractère administratif de l'État
tutelle:
  - Ministre chargé de l'agriculture
  - Ministre chargé de l'emploi
texte_fondateur: Code rural et de la pêche maritime, art. L. 313-1 à L. 313-7 (rédaction issue de l'ordonnance n° 2009-325 du 25 mars 2009) et art. D. 313-13
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000020445160
annee_creation: 2009
siege: Limoges
site_officiel: https://www.asp.gouv.fr/
perimetre: inclus
perimetre_motif: Opérateur de l'État rattaché au programme 149 « Compétitivité et durabilité de l'agriculture et de l'agroalimentaire », listé dans les données « Opérateurs de l'État – emplois » du PLF 2027.
rattachement:
sources:
  - nom_officiel, sigle, siren, site_officiel, siege: https://lannuaire.service-public.gouv.fr/gouvernement/ad62e94e-9e91-470c-a803-5e2df77930d8
  - nom_officiel, sigle, siren, site_officiel, siege: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22ad62e94e-9e91-470c-a803-5e2df77930d8%22
  - siren, nom_officiel: https://annuaire-entreprises.data.gouv.fr/entreprise/130006372
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=agence%20de%20services%20et%20de%20paiement
  - categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/13000637200010
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000020445160
  - tutelle, siege: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000033668698
  - annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000020439776
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-operateurs-emplois-des-operateurs/records?where=search(%22services%20et%20de%20paiement%22)&limit=5
---

## Notes

- **Textes lus dans les données ouvertes de la DILA** (Légifrance refuse l'accès automatique) :
  - archive LEGI `Freemium_legi_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/LEGI/), code rural et de la pêche maritime (LEGITEXT000006071367), chapitre III du titre Ier du livre III de la partie législative, « L'Agence de services et de paiement » (LEGISCTA000020445186) :
    - art. L. 313-1 (LEGIARTI000020445160, en vigueur depuis le 28 mars 2009, rédaction issue de l'article 1er de l'ordonnance n° 2009-325) : « L'Agence de services et de paiement est un établissement public à caractère administratif placé sous la tutelle de l'Etat. » Les articles L. 313-1 à L. 313-7 fixent ses missions, son conseil d'administration, ses ressources et ses personnels ;
    - art. D. 313-13 (LEGIARTI000033668698, créé par le décret n° 2016-1801 du 20 décembre 2016, art. 1er) : « L'agence de services et de paiement est placée sous la tutelle des ministres chargés de l'agriculture et de l'emploi. Son siège est à Limoges. »
  - archive JORF `Freemium_jorf_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/JORF/), identifiant JORFTEXT000020439776 : « Ordonnance n° 2009-325 du 25 mars 2009 relative à la création de l'Agence de services et de paiement et de l'Etablissement national des produits de l'agriculture et de la mer », NOR AGRS0904078R, publiée au JORF n° 0073 du 27 mars 2009 (p. 5467 à 5471).
- **texte_fondateur_url** : lien Légifrance formé avec l'identifiant de l'article L. 313-1 lu dans l'archive LEGI. L'annuaire de l'administration cite, sous « Textes de référence », « Compétences de l'Agence de services et de paiement (Code rural) », avec un lien Légifrance ancien format vers la même section du code (LEGISCTA000020445186).
- **annee_creation** : 2009, année de l'ordonnance de création citée ci-dessus. Sirene indique pour le siège « Etablissement actif depuis le 01/04/2009 » (avis de situation) : cohérent, mais c'est une date d'immatriculation, non reprise comme source.
- **siren, categorie_juridique** : l'API Recherche d'entreprises donne le SIREN 130006372, « AGENCE DE SERVICES ET DE PAIEMENT (ASP) », nature juridique 7389, unité active (`etat_administratif` = A), siège 2 rue du Maupas, 87000 Limoges (SIRET 13000637200010). L'avis de situation Sirene de ce SIRET affiche « 7389 - Établissement public national à caractère administratif ».
- **siege** : Limoges, selon l'article D. 313-13 ; l'annuaire de l'administration et Sirene donnent la même adresse (2 rue du Maupas, 87000 Limoges).
- **site_officiel** : https://www.asp.gouv.fr/, site donné par l'annuaire de l'administration. Le site lui-même n'a pas pu être lu automatiquement (page de vérification JavaScript) ; il n'a pas été utilisé comme source.
- **perimetre** : l'ASP figure dans le jeu de données « PLF 2027 – Opérateurs – emplois des opérateurs » (data.economie.gouv.fr), mission « Agriculture et alimentation », programme 149, catégorie d'opérateur « ASP - Agence de services et de paiement », 1 760 emplois sous plafond au PLF 2027.
- La liste des entités contient aussi `ASP-2` (même nom, issu de l'annuaire de l'administration, identifiant ad62e94e-9e91-470c-a803-5e2df77930d8) : c'est la même entité que celle de cette fiche, qui provient du jaune « Opérateurs » du PLF 2027.
