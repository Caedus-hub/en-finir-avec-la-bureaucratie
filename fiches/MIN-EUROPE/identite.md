---
entite: MIN-EUROPE
bloc: identite
nom_officiel: Ministère de l'Europe et des Affaires étrangères
sigle:
siren: 110006012
categorie_juridique: 7113
statut_juridique: Ministère (administration centrale de l'État)
tutelle: aucun
texte_fondateur: Décret n° 2025-1013 du 29 octobre 2025 relatif aux attributions du ministre de l'Europe et des affaires étrangères
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052457024
annee_creation: introuvable
siege: Paris
site_officiel: https://www.diplomatie.gouv.fr/fr/
perimetre: inclus
perimetre_motif: Ministère recensé par l'annuaire de l'administration (fiche modifiée le 8 décembre 2026) et unité active de catégorie « Ministère » dans Sirene.
rattachement:
sources:
  - nom_officiel, siege, site_officiel, texte_fondateur, perimetre: https://lannuaire.service-public.gouv.fr/gouvernement/ac1a7fdb-50f4-4599-b306-ec06b7250965
  - siren, categorie_juridique, statut_juridique, siege, perimetre: https://api-avis-situation-sirene.insee.fr/identification/pdf/11000601200014
  - siren, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/110006012
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=110006012
  - statut_juridique: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000026881250
  - statut_juridique: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22ac1a7fdb-50f4-4599-b306-ec06b7250965%22&limit=1
---

## Notes

- **texte_fondateur** : l'annuaire de l'administration cite, sous « Textes de loi et références », « Attributions du ministre de l'Europe et des affaires étrangères (décret) », avec le lien repris dans `texte_fondateur_url`. Texte lu dans les données ouvertes de la DILA (Légifrance refuse l'accès automatique) : archive Freemium_jorf_global_20261108-140000, JORFTEXT000052457024, décret n° 2025-1013 du 29 octobre 2025, publié au Journal officiel du 30 octobre 2025. Ce décret fixe les attributions du ministre ; il ne crée pas le ministère.
- **statut_juridique** : l'avis de situation Sirene (PDF, p. 1) indique « 7113 - Ministère ». L'annuaire, dans ses données ouvertes, classe l'entité comme « Administration centrale (ou Ministère) ». L'organisation de l'administration centrale est fixée par le décret n° 2012-1511 du 28 décembre 2012, lu dans les données ouvertes de la DILA : archive Freemium_legi_global_20261108-140000, LEGITEXT000026881250, article 1er dans sa version en vigueur depuis le 25 juin 2026 (LEGIARTI000054303068). L'intitulé de ce décret garde le nom « ministère des affaires étrangères ».
- **siren** : un ministère n'a pas de personnalité morale propre, la personne morale est l'État. Le SIREN 110006012 identifie le ministère dans Sirene (unité active, siège au 37 quai d'Orsay, 75007 Paris). Les ministres délégués ont leurs propres SIREN (par exemple 110006020 pour celui chargé de l'Europe), non repris ici. La page de l'Annuaire des entreprises refuse l'accès automatique : son adresse est formée avec le SIREN lu dans l'API et citée pour le relecteur humain.
- **tutelle : aucun**. Un ministère est une administration centrale de l'État, dirigée par un membre du Gouvernement ; il n'est pas placé sous la tutelle d'un autre ministère. Les données ouvertes de l'annuaire ne lui donnent que des services rattachés (22 liens « Service Fils ») et aucun service parent.
- **annee_creation : introuvable**. Aucune page ouverte ne donne l'année de création du ministère lui-même. Les sources officielles datent de 1589 le secrétariat d'État des Affaires étrangères, son prédécesseur sous l'Ancien Régime :
  - site du ministère, page « Les Origines » des archives diplomatiques (https://www.diplomatie.gouv.fr/fr/archives-diplomatiques/a-propos-des-archives-diplomatiques/cinq-siecles-d-histoire/article/les-origines) : « Le secrétariat d'État aux Affaires étrangères est créé en 1589 » ;
  - Archives nationales, notice « Département des Affaires étrangères » : création par un règlement du 1er janvier 1589, suppression en 1624, rétablissement définitif en 1626.
  - Sirene indique une entreprise active depuis le 23 juin 1981 : cette date ne correspond pas à la création du ministère. Cherché aussi sur la page « Le ministère » de diplomatie.gouv.fr et dans les titres des textes de 1789 à 1800 de l'archive LEGI.
