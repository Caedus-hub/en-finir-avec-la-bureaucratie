---
entite: CEA
bloc: identite
nom_officiel: Commissariat à l'énergie atomique et aux énergies alternatives
sigle: CEA
siren: 775685019
categorie_juridique: 4120
statut_juridique: Établissement public national à caractère industriel ou commercial
tutelle:
  - Ministre chargé de l'énergie
  - Ministre chargé de la recherche
  - Ministre chargé de l'industrie
  - Ministre chargé de la défense
texte_fondateur: Code de la recherche, art. L. 332-1 à L. 332-7 et R. 332-1 à R. 332-14
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000021948612
annee_creation: 1945
siege: Paris
site_officiel: https://www.cea.fr
perimetre: inclus
perimetre_motif: Opérateur de l'État rattaché au programme 172, listé dans les emplois des opérateurs du PLF 2027.
rattachement:
sources:
  - nom_officiel, sigle, site_officiel, siege, texte_fondateur: https://lannuaire.service-public.gouv.fr/gouvernement/ba5b2f74-2e09-4a35-a6b7-086cd3064cca
  - nom_officiel, sigle, site_officiel, siege, texte_fondateur: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22ba5b2f74-2e09-4a35-a6b7-086cd3064cca%22
  - siren, sigle, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/775685019
  - siren, categorie_juridique, statut_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/77568501900587
  - siren, categorie_juridique, sigle, siege: https://recherche-entreprises.api.gouv.fr/search?q=775685019
  - nom_officiel, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000021948612
  - tutelle: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048770828
  - annee_creation: https://www.cea.fr/Pages/le-cea/missions.aspx
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/table/?q=CEA
---

## Notes

- Textes lus dans les données ouvertes de la DILA, archive `Freemium_legi_global_20261108-140000.tar.gz` (LEGI), code de la recherche (LEGITEXT000006071190), articles en vigueur :
  - art. L. 332-1 (LEGIARTI000021948612, en vigueur depuis le 11 mars 2010) : « Le Commissariat à l'énergie atomique et aux énergies alternatives est un établissement à caractère scientifique, technique et industriel, doté de la personnalité morale ainsi que de l'autonomie administrative et financière. » ;
  - art. R. 332-1 (LEGIARTI000048770828, en vigueur depuis le 1er janvier 2024) : « Le Commissariat à l'énergie atomique et aux énergies alternatives (CEA) est placé sous la tutelle des ministres chargés de l'énergie, de la recherche, de l'industrie et de la défense. » (source de `tutelle`).
- L'annuaire de l'administration cite aussi, comme texte d'organisation, le décret n° 2016-311 du 17 mars 2016 relatif à l'organisation et au fonctionnement du Commissariat à l'énergie atomique et aux énergies alternatives (JORFTEXT000032242719, lu dans les données ouvertes de la DILA, archive `Freemium_jorf_global_20261108-140000.tar.gz`). Dans cette archive, sa version consolidée (LEGITEXT000032255003) est marquée abrogée depuis le 1er janvier 2024, date d'entrée en vigueur des articles R. 332-1 et suivants du code de la recherche : c'est pourquoi `texte_fondateur` renvoie au code de la recherche.
- `statut_juridique` : libellé de la catégorie juridique Sirene 4120 tel qu'il figure sur l'avis de situation (« Établissement public national à caractère industriel ou commercial non doté d'un comptable public »). L'article L. 332-1 du code de la recherche le qualifie d'« établissement à caractère scientifique, technique et industriel ».
- `annee_creation` : la page « Les missions du CEA » du site du CEA indique « Créé en 1945 ». Le texte de création de 1945 n'a pas été lu (il ne figure pas dans les articles en vigueur du code de la recherche). Sirene donne le 1er janvier 1900 comme date de création de l'unité légale : c'est une date conventionnelle, non reprise.
- `siege` : Sirene et l'annuaire de l'administration donnent le siège au 25 rue Leblanc, 75015 Paris.
- `perimetre` : la ligne « CEA - Commissariat à l'énergie atomique et aux énergies alternatives » du jeu de données « PLF 2027 - Opérateurs - emplois des opérateurs » (programme 172, mission « Recherche et enseignement supérieur ») donne 17 536 emplois sous plafond pour 2027.
- La page de l'Annuaire des entreprises refuse les accès automatiques (protection anti-robot) : le SIREN, le sigle et le siège y ont été vérifiés par l'API recherche-entreprises (même SIREN, unité active) et par l'avis de situation Sirene.
