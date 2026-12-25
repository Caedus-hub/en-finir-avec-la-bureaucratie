---
entite: UBE
bloc: identite
nom_officiel: Université Bourgogne Europe
sigle: UBE
siren: 938230612
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel expérimental
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 2024-1157 du 4 décembre 2024 portant création de l'Université Bourgogne Europe et approbation de ses statuts
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000050733030
annee_creation: 2024
siege: Dijon
site_officiel: https://www.ube.fr/
perimetre: inclus
perimetre_motif: Établissement public national créé par décret et placé sous la tutelle du ministre chargé de l'enseignement supérieur.
rattachement:
sources:
  - nom_officiel, statut_juridique, tutelle, texte_fondateur, annee_creation, perimetre: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000050733030
  - sigle: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054757264
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/93823061200013
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=938230612
  - nom_officiel, siege, site_officiel, texte_fondateur: https://lannuaire.service-public.gouv.fr/gouvernement/33ba45ff-b188-4a9b-90d9-ce59b2f5e1d4
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (base LEGI, archive du 8 novembre 2026), Légifrance refusant l'accès automatique : décret n° 2024-1157 du 4 décembre 2024 (JORFTEXT000050733030, texte consolidé LEGITEXT000050738483), modifié par le décret n° 2026-825 du 25 août 2026 (JORFTEXT000054754965). La page de l'annuaire de l'administration renvoie au même texte.
- **nom_officiel, statut_juridique** : article 1er du décret (LEGIARTI000050738517) : « Est créée l'« Université Bourgogne Europe », établissement public à caractère scientifique, culturel et professionnel expérimental ».
- **tutelle** : article 2 du décret (LEGIARTI000050738519) : « placée sous la tutelle du ministre chargé de l'enseignement supérieur ».
- **sigle** : « UBE », préambule des statuts annexés au décret (LEGIARTI000054757264).
- **annee_creation** : 2024, année du décret de création. Certains articles sont entrés en vigueur le 1er janvier 2025 (art. 16, LEGIARTI000050738548). Sirene indique une activité depuis le 6 décembre 2024.
- **siren, categorie_juridique, siege** : avis de situation Sirene du siège, p. 1 (catégorie 7383, commune de Dijon).
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère », interrogé sur le SIREN 938230612, ne donne aucune ligne.
