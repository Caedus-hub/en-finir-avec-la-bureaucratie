---
entite: ONERA
bloc: identite
nom_officiel: Office national d'études et de recherches aérospatiales
sigle: ONERA
siren: 775722879
categorie_juridique: 4110
statut_juridique: Établissement public à caractère industriel et commercial
tutelle:
  - Ministre de la défense
texte_fondateur: Code de la défense, art. R. 3423-1 à R. 3423-35
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000019839554
annee_creation: 1946
siege: Palaiseau
site_officiel: https://www.onera.fr/fr
perimetre: inclus
perimetre_motif: Opérateur de l'État rattaché au programme 144 « Environnement et prospective de la politique de défense », listé dans le jaune « Opérateurs de l'État » du PLF 2027.
rattachement:
sources:
  - nom_officiel, statut_juridique, tutelle, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000019839554
  - nom_officiel, sigle, siege, site_officiel, texte_fondateur: https://lannuaire.service-public.gouv.fr/gouvernement/ba48a5ff-0b92-4e01-9511-e726cac619b1
  - nom_officiel, siren, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22ba48a5ff-0b92-4e01-9511-e726cac619b1%22&limit=1
  - siren, sigle, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=775722879
  - siren, sigle, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/775722879
  - siren, sigle, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/77572287900084
  - annee_creation: https://www.onera.fr/fr/histoire/naissance-onera-les-evenements-qui-ont-preside-a-sa-creation
  - annee_creation: https://www.senat.fr/rap/r23-650/r23-6504.html
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-operateurs-emplois-des-operateurs/records?where=search(%22ONERA%22)&limit=5
---

## Notes

- nom_officiel, statut_juridique, tutelle et texte_fondateur : article R. 3423-1 du code de la défense (« L'Office national d'études et de recherches aérospatiales est un établissement public à caractère industriel et commercial, doté de l'autonomie financière et placé sous l'autorité du ministre de la défense »). Lu dans les données ouvertes de la DILA : archive LEGI globale `Freemium_legi_global_20261108-140000.tar.gz`, code de la défense LEGITEXT000006071307, article LEGIARTI000019839554 (en vigueur depuis le 28 novembre 2008), partie réglementaire, partie 3, livre IV, titre II, chapitre III « L'office national d'études et de recherches aérospatiales » (articles R. 3423-1 à R. 3423-35). Aucune des 47 archives LEGI quotidiennes publiées du 8 novembre au 21 décembre 2026 (`LEGI_20261108-210452` à `LEGI_20261221-220843`) ne contient cet article ni sa section. L'annuaire de l'administration renvoie au même article (« Statut, missions et organisation de l'ONERA »).
- tutelle : le code dit « placé sous l'autorité du ministre de la défense » ; le jaune « Opérateurs de l'État » du PLF 2027 classe l'ONERA sous le ministère « Armées et anciens combattants ». Le conseil d'administration comprend aussi des représentants des ministres chargés des transports, de la recherche et du budget (art. R. 3423-6), ce qui n'en fait pas des tutelles au sens de l'article R. 3423-1.
- annee_creation : la page d'histoire du site de l'ONERA indique que sa naissance « sera actée, le 3 mai 1946, par une loi votée à l'unanimité par l'assemblée nationale constituante ». Le rapport n° 650 (2023-2024) de l'Office parlementaire d'évaluation des choix scientifiques et technologiques, « Décarbonation du secteur de l'aéronautique », publié sur le site du Sénat, écrit aussi, dans le passage consacré à l'ONERA : « Créé en 1946, l'Office national d'études et de recherches aérospatiales (ONERA) est un établissement public de recherche […] ». Je n'ai pas lu cette loi de 1946 dans les données ouvertes de la DILA ; elle n'est donc pas citée comme texte fondateur, et son numéro n'est pas donné. Sirene indique une entreprise active depuis le 1er septembre 1982 : c'est la date de l'unité légale au répertoire, pas celle de la création de l'office.
- siren, categorie_juridique, siege : l'avis de situation Sirene du siège (SIRET 77572287900084), page 1, donne la dénomination « OFF NAT ETUDES RECHERCHES AEROSPATIALES », le sigle ONERA, la catégorie juridique « 4110 - Établissement public national à caractère industriel ou commercial doté d'un comptable public » et l'adresse du siège à Palaiseau (91120). L'API Sirene donne l'unité comme active (`etat_administratif` = A). La page de l'Annuaire des entreprises a refusé mon accès automatique (403) : elle est indiquée pour le relecteur humain, et l'information se lit aussi sur l'avis de situation.
- siege : l'annuaire de l'administration donne une adresse à Palaiseau (91120), différente de celle de Sirene mais dans la même commune.
- perimetre : le jeu de données « PLF 2027 - Opérateurs - Emplois des opérateurs » (data.economie.gouv.fr) contient la ligne « ONERA - Office national d'études et de recherches aérospatiales », mission Défense, programme 144.
