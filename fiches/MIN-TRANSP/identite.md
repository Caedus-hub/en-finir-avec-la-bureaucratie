---
entite: MIN-TRANSP
bloc: identite
nom_officiel: Ministère des Transports
sigle:
siren: 110060035
categorie_juridique: 7113
statut_juridique: Ministère (administration centrale de l'État)
tutelle: aucun
texte_fondateur: Décret n° 2025-1024 du 29 octobre 2025 relatif aux attributions du ministre des transports
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052457484
annee_creation: introuvable
siege: Paris
site_officiel: https://www.ecologie.gouv.fr/
perimetre: inclus
perimetre_motif: Ministère du Gouvernement en fonctions, recensé comme « Administration centrale (ou Ministère) » par l'annuaire de l'administration (fiche modifiée le 5 janvier 2026) et unité active dans Sirene.
rattachement:
sources:
  - nom_officiel, siege, site_officiel, texte_fondateur, perimetre, statut_juridique: https://lannuaire.service-public.gouv.fr/gouvernement/0c78ef90-614a-4fcb-b7af-449f6c66f6b6
  - statut_juridique: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%220c78ef90-614a-4fcb-b7af-449f6c66f6b6%22&limit=1
  - siren, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/110060035
  - categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/11006003500018
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=110060035
  - statut_juridique: https://www.insee.fr/fr/statistiques/fichier/2028129/cj_septembre_2022.xls
---

## Notes

- **categorie_juridique, page lisible** : l'avis de situation au répertoire Sirene de l'Insee pour le siège (SIRET 11006003500018, champ `siege.siret` de l'API), document PDF cité dans les sources, affiche la catégorie juridique « 7113 - Ministère ». L'Annuaire des entreprises n'affiche que le libellé, sans le code.
- **siren, categorie_juridique** : l'API Recherche d'entreprises donne, pour le SIREN 110060035, « MINISTERE DES TRANSPORTS », nature juridique 7113, unité active (`etat_administratif` = A), siège au 246 boulevard Saint-Germain, 75007 Paris. Un autre SIREN, 110060019 (« MINISTERE DES TRANSPORTS ET DE LA MER »), est cessé (`etat_administratif` = C). Un ministère n'a pas de personnalité morale propre : la personne morale est l'État. La page annuaire-entreprises.data.gouv.fr/entreprise/110060035 renvoie une protection anti-robot aux agents : je ne l'ai pas contournée ; son adresse, formée avec le SIREN lu dans l'API, est citée pour le relecteur humain à côté de l'API (AGENT.md, règle 4).
- **statut_juridique** : dans la nomenclature des catégories juridiques de l'INSEE (fichier `cj_septembre_2022.xls`, publié sur https://www.insee.fr/fr/information/2028129), le code 7113 est « Ministère », au niveau II 71 « Administration de l'état ». L'annuaire de l'administration classe l'entité en `type_organisme` « Administration centrale (ou Ministère) » (enregistrement de données ouvertes cité dans les sources, même identifiant que la page de l'annuaire).
- **tutelle : aucun**. Un ministère n'est pas placé sous la tutelle d'un autre ministère : c'est une administration centrale de l'État dirigée par un membre du Gouvernement. Dans l'enregistrement de données ouvertes de l'annuaire, la hiérarchie du ministère ne compte que des liens « Service Fils » (4), aucun service parent ; la page de l'annuaire le présente comme la tête de ses propres services (cabinet, direction générale de l'aviation civile, direction générale des infrastructures, des transports et des mobilités, services sous autorité conjointe).
- **texte_fondateur** : l'annuaire de l'administration cite, sous « Textes de loi et références », « Attributions du ministre des transports (décret) », avec le lien https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052457484, repris tel quel dans `texte_fondateur_url`. Légifrance refuse l'accès automatique (403). Texte lu dans les données ouvertes de la DILA : archive `Freemium_jorf_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/JORF/), fichiers `texte/version/JORF/TEXT/00/00/52/45/74/JORFTEXT000052457484.xml` et `texte/struct/JORF/TEXT/00/00/52/45/74/JORFTEXT000052457484.xml`. Identifiant JORFTEXT000052457484, intitulé « Décret n° 2025-1024 du 29 octobre 2025 relatif aux attributions du ministre des transports », nature DECRET, numéro 2025-1024, NOR TRAX2529228D, daté du 29 octobre 2025, publié au JORF n° 0256 du 30 octobre 2025 ; version consolidée LEGITEXT000052461128 ; trois articles. Son article 1er : « Le ministre des transports prépare et met en œuvre la politique en matière de transports, d'infrastructures et de mobilités, d'équipement, et de sécurité et de sûreté des infrastructures et des transports. » Ce décret fixe les attributions du ministre en fonctions ; il ne crée pas le ministère.
- **annee_creation : introuvable**. Une recherche limitée aux sites officiels (ecologie.gouv.fr, Archives nationales, Sénat, Assemblée nationale) n'a fait ressortir que l'histoire des ministères qui l'ont précédé (Travaux publics, Équipement…), dont les dates ne désignent pas ce ministère ; je n'ai pas ouvert ces pages et ne reprends aucune date. Le décret de 2025 ne dit pas quand le ministère a été créé. Sirene (19 mai 1995, création de l'unité légale) et l'annuaire (7 juillet 2022, création de la fiche) ne donnent pas de date de création du ministère.
- **site_officiel** : l'annuaire donne un seul site, https://www.ecologie.gouv.fr/, qui est aussi le site du ministère de la Transition écologique (même adresse dans sa fiche de l'annuaire).
- **siege** : 246 boulevard Saint-Germain, 75007 Paris (annuaire et Sirene), même adresse que le ministère de la Transition écologique.
