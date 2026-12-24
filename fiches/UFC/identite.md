---
entite: UFC
bloc: identite
nom_officiel: Université Marie et Louis Pasteur
sigle: UMLP
siren: 938106564
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel expérimental
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 2024-1082 du 29 novembre 2024 portant création de l'Université Marie et Louis Pasteur et approbation de ses statuts, art. 1
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050692801
annee_creation: 2024
siege: Besançon
site_officiel: https://www.umlp.fr
perimetre: inclus
perimetre_motif: Établissement public expérimental d'enseignement supérieur, cité à l'article D. 711-6-1 du code de l'éducation (19°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/501d5ee2-f1dd-4637-a3cd-f2efa837015e
  - siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22501d5ee2-f1dd-4637-a3cd-f2efa837015e%22&limit=1
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050692801
  - nom_officiel, statut_juridique, tutelle, texte_fondateur, annee_creation, siege: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000050685936
  - tutelle: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050692803
  - nom_officiel, statut_juridique, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050692839
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052219589
  - nom_officiel, siege: https://www.umlp.fr/presentation-de-luniversite
  - nom_officiel: https://www.umlp.fr
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D192512150
  - perimetre: https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1128257/file/PAP%202027%20-%20Recherche%20et%20enseignement%20sup%C3%A9rieur.pdf
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/938106564
  - siren, categorie_juridique, siege, sigle: https://recherche-entreprises.api.gouv.fr/search?q=938106564
  - siren, categorie_juridique, siege, sigle: https://api-avis-situation-sirene.insee.fr/identification/pdf/93810656400017
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **texte_fondateur** : décret n° 2024-1082 du 29 novembre 2024 (JORFTEXT000050685936, JO du 30 novembre 2024), article 1 (LEGIARTI000050692801, en vigueur depuis le 1er décembre 2024) : « Est créée l'Université Marie et Louis Pasteur, établissement public à caractère scientifique, culturel et professionnel expérimental au sens de l'article 1er de l'ordonnance du 12 décembre 2018 susvisée. »
- **annee_creation** : 2024, année du décret qui crée l'établissement actuel, le 1er décembre 2024, date que donne aussi Sirene. Il se substitue à compter du 1er janvier 2025 à l'université de Besançon et à la communauté d'universités et établissements Université Bourgogne-Franche-Comté (art. 3, 7 et 17). L'université de Besançon avait été érigée en établissement public à compter du 1er janvier 1971 par le décret n° 70-1174 du 17 décembre 1970, dans sa version d'origine (LEGIARTI000031149574).
- **nom_officiel** : nom du décret et de Sirene. L'annuaire écrit « Université de Marie et Louis Pasteur - Besançon ».
- **sigle** : « UMLP » dans Sirene. L'annuaire donne « UFC ».
- **tutelle** : article 2 du décret (LEGIARTI000050692803, en vigueur depuis le 1er décembre 2024) : « L'Université Marie et Louis Pasteur est placée sous la tutelle du ministre chargé de l'enseignement supérieur. » Le recteur de la région académique en assure le contrôle administratif et budgétaire.
- **siege** : « Son siège est fixé à Besançon » (article 1er des statuts annexés au décret, LEGIARTI000050692839) ; l'annuaire et Sirene donnent le 1 rue Claude-Goudimel.
- **site_officiel** : l'annuaire renvoie à la page « presentation-de-luniversite » de ce site.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383. L'unité 192512150, celle de l'ancienne université, est fermée dans Sirene depuis le 1er janvier 2025. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient « Université Marie et Louis Pasteur », statut « EPSCP », catégorie « Universités et assimilés », programme 150, avec l'ancien SIREN 192512150. Le projet annuel de performances 2027 cite l'université parmi les établissements expérimentaux de cette catégorie (« succède à l'université de Besançon », p. 118 du PDF). La catégorie a sa propre fiche (UNIVERSI). La communauté d'universités et établissements remplacée au 1er janvier 2025 figure dans la liste sous un autre identifiant (CUBF-COMTE) ; c'était une personne morale distincte.
