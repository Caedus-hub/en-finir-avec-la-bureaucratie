---
entite: ANR-URBAINE
bloc: identite
nom_officiel: Agence nationale pour la rénovation urbaine
sigle: ANRU
siren: 453678252
categorie_juridique: 4110
statut_juridique: Établissement public national à caractère industriel et commercial
tutelle:
  - Ministre chargé de la politique de la ville
texte_fondateur: Loi n° 2003-710 du 1er août 2003 d'orientation et de programmation pour la ville et la rénovation urbaine, art. 10
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006826515
annee_creation: 2003
siege: Pantin
site_officiel: https://www.anru.fr
perimetre: inclus
perimetre_motif: Établissement public national créé par la loi (loi n° 2003-710, art. 10) et recensé par l'annuaire de l'administration.
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur, annee_creation, perimetre: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006826515
  - nom_officiel, tutelle, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006228518
  - nom_officiel, sigle, siege, site_officiel, perimetre: https://lannuaire.service-public.gouv.fr/gouvernement/53324d8a-173d-49d1-bb52-76d348e4f2bc
  - nom_officiel, sigle, siren, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%2253324d8a-173d-49d1-bb52-76d348e4f2bc%22&limit=1
  - nom_officiel, sigle, site_officiel: https://www.anru.fr
  - sigle, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/45367825200025
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=453678252
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/453678252
---

## Notes

- **texte_fondateur** : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Loi n° 2003-710 du 1er août 2003, article 10 (LEGIARTI000006826515, en vigueur) : « Il est créé un établissement public national à caractère industriel et commercial dénommé "Agence nationale pour la rénovation urbaine". »
- **annee_creation** : 2003, année de la loi qui crée l'agence. L'annuaire écrit « Créé en 2004 », année du décret d'organisation n° 2004-123 du 9 février 2004 ; Sirene donne le 12 février 2004 comme début d'activité.
- **tutelle** : décret n° 2004-123 du 9 février 2004, article 1er (LEGIARTI000006228518, en vigueur) : l'établissement public « est placé sous la tutelle du ministre chargé de la politique de la ville ».
- **perimetre** : aucune autre ligne de la liste ne porte ce nom, ce sigle ou ce SIREN ; ce n'est donc pas un doublon. La liste des opérateurs du PLF 2027 ne contient pas ce SIREN.
- **siren, categorie_juridique** : avis de situation Sirene du siège (p. 1), lu le 24 décembre 2026 : SIREN 453 678 252, catégorie 4110, unité active, siège à Pantin. L'API donne aussi une autre unité du même nom, 130019953, dont le seul établissement est fermé ; l'annuaire de l'administration retient 453678252. La page de l'Annuaire des entreprises, qui refuse les robots, n'a pas été ouverte.
