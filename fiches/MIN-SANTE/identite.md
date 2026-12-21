---
entite: MIN-SANTE
bloc: identite
nom_officiel: Ministère de la Santé, des Familles, de l’Autonomie et des Personnes handicapées
sigle:
siren: 130016538
categorie_juridique: 7113
statut_juridique: Ministère (administration centrale de l'État)
tutelle: aucun
texte_fondateur: Décret n° 2025-1017 du 29 octobre 2025 relatif aux attributions du ministre de la santé, des familles, de l'autonomie et des personnes handicapées
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052457091
annee_creation:
siege: Paris
site_officiel: https://sante.gouv.fr/ministere/
perimetre: inclus
perimetre_motif: Ministère du Gouvernement en fonctions, recensé comme « Administration centrale (ou Ministère) » par l'annuaire de l'administration (fiche modifiée le 4 novembre 2026) et unité active dans Sirene.
rattachement:
sources:
  - nom_officiel, siege, site_officiel, texte_fondateur, perimetre, statut_juridique: https://lannuaire.service-public.gouv.fr/gouvernement/d46810a3-6ed7-4a94-b950-1be135e43ad3
  - statut_juridique: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22d46810a3-6ed7-4a94-b950-1be135e43ad3%22&limit=1
  - siren, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/130016538
  - categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/13001653800014
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=130016538
  - statut_juridique: https://www.insee.fr/fr/statistiques/fichier/2028129/cj_septembre_2022.xls
---

## Notes

- **categorie_juridique, page lisible** : l'avis de situation au répertoire Sirene de l'Insee pour le siège (SIRET 13001653800014, champ `siege.siret` de l'API), document PDF cité dans les sources, affiche la catégorie juridique « 7113 - Ministère ». L'Annuaire des entreprises n'affiche que le libellé, sans le code.
- **siren, categorie_juridique** : l'API Recherche d'entreprises donne, pour le SIREN 130016538, « MINISTERE DE LA SANTE, DES FAMILLES, DE L'AUTONOMIE ET DES PERSONNES HANDICAPEES », nature juridique 7113, unité active (`etat_administratif` = A), siège au 14 avenue Duquesne, 75007 Paris. Sirene date cette unité légale du 16 mai 2012 : c'est une date d'immatriculation, pas une date de création du ministère. Un ministère n'a pas de personnalité morale propre : la personne morale est l'État. La page annuaire-entreprises.data.gouv.fr renvoie une protection anti-robot ; je ne l'ai pas contournée et j'ai cité l'API à la place.
- **statut_juridique** : dans la nomenclature des catégories juridiques de l'INSEE (fichier `cj_septembre_2022.xls`, publié sur https://www.insee.fr/fr/information/2028129), le code 7113 est « Ministère », au niveau II 71 « Administration de l'état ». L'annuaire de l'administration classe l'entité en `type_organisme` « Administration centrale (ou Ministère) » (enregistrement de données ouvertes cité dans les sources, même identifiant que la page de l'annuaire).
- **tutelle : aucun**. Un ministère n'est pas placé sous la tutelle d'un autre ministère : c'est une administration centrale de l'État dirigée par un membre du Gouvernement. Dans l'enregistrement de données ouvertes de l'annuaire, la hiérarchie du ministère compte 14 liens « Service Fils » et 2 liens « Autre hiérarchie », sans service parent. Les deux liens « Autre hiérarchie » renvoient au secrétariat général des ministères chargés des affaires sociales et à la direction générale de la cohésion sociale, deux administrations centrales que la page de l'annuaire range parmi les services de ce ministère : ce sont des services partagés, pas des autorités de tutelle.
- **texte_fondateur** : l'annuaire de l'administration cite, sous « Textes de loi et références », « Attributions du ministre de la santé, des familles, de l'autonomie et des personnes handicapées (décret) », avec le lien https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052457091, repris tel quel dans `texte_fondateur_url`. Légifrance refuse l'accès automatique (403). Texte lu dans les données ouvertes de la DILA : archive `Freemium_jorf_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/JORF/), fichiers `texte/version/JORF/TEXT/00/00/52/45/70/JORFTEXT000052457091.xml` et `texte/struct/JORF/TEXT/00/00/52/45/70/JORFTEXT000052457091.xml`. Identifiant JORFTEXT000052457091, intitulé « Décret n° 2025-1017 du 29 octobre 2025 relatif aux attributions du ministre de la santé, des familles, de l'autonomie et des personnes handicapées », nature DECRET, numéro 2025-1017, NOR SFHX2529163D, daté du 29 octobre 2025, publié au JORF n° 0256 du 30 octobre 2025 ; version consolidée LEGITEXT000052460838 ; quatre articles. Son article 1er : « Le ministre de la santé, des familles, de l'autonomie et des personnes handicapées prépare et met en œuvre la politique du Gouvernement dans les domaines de la santé publique et de l'organisation du système de santé, de la protection sociale, de la famille et de l'enfance, de l'autonomie et du handicap. » Ce décret fixe les attributions du ministre en fonctions ; il ne crée pas le ministère.
- **annee_creation** : laissé vide, car les sources ne désignent pas la même chose. Le ministère sous son intitulé et son périmètre actuels correspond au décret d'attributions du 29 octobre 2025, qui ne parle pas de création. Les Archives nationales (inventaire FRAN_IR_050321, https://www.siv.archives-nationales.culture.gouv.fr/siv/rechercheconsultation/consultation/ir/consultationIR.action?irId=FRAN_IR_050321) mentionnent « le 13 juillet 1920, date de la création du ministère de l'hygiène de l'assistance et de la prévoyance sociales », premier ministère chargé de la santé, sous un autre nom et avec un autre périmètre. Je n'ai pas trouvé de page du ministère qui fixe une date de création. Sirene (16 mai 2012) et l'annuaire (24 décembre 2024, création de la fiche) ne donnent pas de date de création du ministère.
- **site_officiel** : l'annuaire donne un seul site, https://sante.gouv.fr/ministere/.
- **siege** : 14, avenue Duquesne, 75007 Paris (annuaire et Sirene).
