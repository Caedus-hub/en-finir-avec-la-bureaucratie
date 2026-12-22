---
entite: IFPEN
bloc: identite
nom_officiel: IFP Energies nouvelles
sigle: IFPEN
siren: 775729155
categorie_juridique: 4120
statut_juridique: Établissement public de l'État à caractère industriel et commercial
tutelle:
  - Ministre chargé de l'énergie
texte_fondateur: Code de l'énergie, art. L. 144-2 à L. 144-7 et R. 144-2 à R. 144-23
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000023986124
annee_creation:
siege: Rueil-Malmaison
site_officiel: https://www.ifpenergiesnouvelles.fr
perimetre: inclus
perimetre_motif: Opérateur de l'État rattaché au programme 190 « Recherche dans les domaines de l'énergie, du développement et de la mobilité durables », listé dans les données « Opérateurs de l'État – emplois » du PLF 2027.
rattachement:
sources:
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/77572915500017
  - siren, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/775729155
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=IFP%20energies%20nouvelles
  - nom_officiel, sigle, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000023986124
  - statut_juridique, tutelle, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000031747853
  - siren, siege: https://lannuaire.service-public.gouv.fr/gouvernement/b082c136-b4d3-48dc-b172-b8f5bd32b9e1
  - siren, siege: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22b082c136-b4d3-48dc-b172-b8f5bd32b9e1%22
  - nom_officiel, site_officiel, statut_juridique, siege: https://www.ifpenergiesnouvelles.fr/mentions-legales
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-operateurs-emplois-des-operateurs/records?where=search(%22IFP%22)&limit=5
---

## Notes

- **Textes lus dans les données ouvertes de la DILA** (Légifrance refuse l'accès automatique), archive LEGI `Freemium_legi_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/LEGI/), code de l'énergie (LEGITEXT000023983208) :
  - art. L. 144-2 (LEGIARTI000023986124, en vigueur depuis le 1er juin 2011) : « L'établissement public national à caractère industriel et commercial, dénommé " IFP Energies nouvelles " ou " IFPEN ", a pour objet, dans les domaines de l'énergie, du transport et de l'environnement […] ». Les articles L. 144-3 à L. 144-6 fixent la composition du conseil d'administration, les ressources et les règles de gestion ; l'article L. 144-7 renvoie à un décret en Conseil d'État (articles R. 144-2 à R. 144-23) ;
  - art. R. 144-2 (LEGIARTI000031747853, en vigueur depuis le 1er janvier 2016) : « IFP Energies nouvelles est un établissement public de l'Etat à caractère industriel et commercial, placé sous la tutelle du ministre chargé de l'énergie. »
  - Les archives LEGI quotidiennes publiées du 8 au 21 décembre 2026 (`LEGI_20261108-210452` à `LEGI_20261221-220843`) ne modifient aucun de ces articles.
- **Historique** (même archive LEGI, loi n° 2005-781 du 13 juillet 2005 de programme fixant les orientations de la politique énergétique, JORFTEXT000000813253, https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000813253) : l'article 95, dans sa version du 14 juillet 2005 (LEGIARTI000006628682), transforme « l'établissement professionnel dénommé " Institut français du pétrole ", créé en application du titre III de l'acte dit " loi n° 43-612 du 17 novembre 1943 " sur la gestion des intérêts professionnels » en établissement public national à caractère industriel et commercial ; dans sa version du 14 juillet 2010 (LEGIARTI000022494541), il le renomme « IFP Energies nouvelles » ou « IFPEN ». Cet article a été abrogé le 1er juin 2011, ses dispositions figurant depuis dans le code de l'énergie (art. L. 144-2 et suivants).
- **annee_creation** laissé vide : les sources ne donnent pas une même date. L'établissement professionnel d'origine a été créé en application de la loi n° 43-612 du 17 novembre 1943, sans que la date de sa création se lise dans les textes consultés ; l'établissement public industriel et commercial actuel résulte de la transformation prévue par la loi n° 2005-781 du 13 juillet 2005 (art. 95) ; le nom actuel date de 2010. Le site d'IFPEN écrit « Plus de 30 entreprises créées par IFPEN depuis 1944 » (https://www.ifpenergiesnouvelles.fr/ifpen/presentation) et, dans un article du 17 septembre 2024, qu'IFPEN « fête ses 80 ans cette année » et est « Né Institut français du pétrole (IFP) à la fin de la Seconde Guerre mondiale » (https://www.ifpenergiesnouvelles.fr/article/ifpen-80-ans-dinnovation-avenir-durable). Sirene donne comme date de création de l'unité légale le 1er janvier 1900, valeur conventionnelle non reprise.
- **texte_fondateur** : l'annuaire de l'administration cite sous « Textes de référence » l'« Arrêté du 21 mai 2004 fixant les nouveaux statuts de l'Institut français du pétrole » (JORFTEXT000000443078, JORF n° 165 du 18 juillet 2004), antérieur à la transformation en établissement public industriel et commercial ; les statuts actuels sont ceux du code de l'énergie cités ci-dessus.
- **siren, categorie_juridique** : l'API Recherche d'entreprises donne le SIREN 775729155, « IFP ENERGIES NOUVELLES (IFP) », nature juridique 4120, unité active (`etat_administratif` = A), siège 1 avenue de Bois-Préau, 92500 Rueil-Malmaison (SIRET 77572915500017). L'avis de situation Sirene de ce SIRET affiche « 4120 - Établissement public national à caractère industriel ou commercial non doté d'un comptable public ». La page de l'Annuaire des entreprises a refusé l'accès automatique (403) ; elle est donnée comme page lisible équivalente à l'API, conformément à la règle 4 du guide.
- **siege** : Rueil-Malmaison, selon Sirene (1 avenue de Bois-Préau, 92500), l'annuaire de l'administration et les mentions légales du site (1-4 avenue de Bois-Préau, 92852 Rueil-Malmaison). L'article R. 144-8 du code de l'énergie prévoit que le conseil d'administration fixe le siège.
- **site_officiel** : l'annuaire de l'administration ne donne pas de site ; les mentions légales de https://www.ifpenergiesnouvelles.fr indiquent que ce site « est la propriété d'IFP Energies nouvelles (IFPEN) » et donnent la forme juridique « Établissement public de l'État à caractère industriel et commercial ».
- **perimetre** : IFPEN figure dans le jeu de données « PLF 2027 – Opérateurs – emplois des opérateurs » (data.economie.gouv.fr), mission « Recherche et enseignement supérieur », programme 190, catégorie d'opérateur « IFPEN - IFP Energies Nouvelles », 1 611 emplois sous plafond au PLF 2027.
- La liste des entités contient aussi `IEN` (« IFPEN (IFP Énergies nouvelles) », issu de l'annuaire de l'administration, identifiant b082c136-b4d3-48dc-b172-b8f5bd32b9e1) : c'est la même entité que celle de cette fiche (même SIREN 775729155), qui provient du jaune « Opérateurs » du PLF 2027.
