---
entite: MIN-PETITE
bloc: identite
nom_officiel: Ministère des petites et moyennes Entreprises, du Commerce, de l'Artisanat, du Tourisme et du Pouvoir d'achat
sigle:
siren: 130009707
categorie_juridique: 7113
statut_juridique: Ministère (administration centrale de l'État)
tutelle: aucun
texte_fondateur: Décret n° 2025-1010 du 29 octobre 2025 relatif aux attributions du ministre des petites et moyennes entreprises, du commerce, de l'artisanat, du tourisme et du pouvoir d'achat
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052456965
annee_creation: introuvable
siege: Paris
site_officiel: https://www.economie.gouv.fr/
perimetre: inclus
perimetre_motif: Ministère du Gouvernement en fonctions, recensé comme « Administration centrale (ou Ministère) » par l'annuaire de l'administration (fiche modifiée le 2 novembre 2025) et unité active dans Sirene.
rattachement:
sources:
  - nom_officiel, siege, site_officiel, texte_fondateur, perimetre, statut_juridique: https://lannuaire.service-public.gouv.fr/gouvernement/d2d5b079-abd0-441a-8abc-cea5a569c15c
  - statut_juridique: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22d2d5b079-abd0-441a-8abc-cea5a569c15c%22&limit=1
  - siren, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/130009707
  - categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/13000970700014
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=130009707
  - statut_juridique: https://www.insee.fr/fr/statistiques/fichier/2028129/cj_septembre_2022.xls
---

## Notes

- **categorie_juridique, page lisible** : l'avis de situation au répertoire Sirene de l'Insee pour le siège (SIRET 13000970700014, champ `siege.siret` de l'API), document PDF cité dans les sources, affiche en page 1 la catégorie juridique « 7113 - Ministère ». L'Annuaire des entreprises n'affiche que le libellé, sans le code.
- **siren, categorie_juridique** : l'API Recherche d'entreprises donne, pour le SIREN 130009707, « MINISTERE DES PETITES ET MOYENNES ENTREPRISES, DU COMMERCE, DE L'ARTISANAT, DU TOURISME ET DU POUVOIR D'ACHAT », nature juridique 7113, unité active (`etat_administratif` = A), siège au 139 rue de Bercy, 75012 Paris. L'API donne le 18 mars 2008 comme date de création de l'unité légale ; l'avis de situation indique (page 1) « Entreprise active depuis le 22/09/2024 ». Ces dates ne renseignent pas sur l'historique des dénominations de l'unité, que je n'ai pas vérifié. Un ministère n'a pas de personnalité morale propre : la personne morale est l'État. La page annuaire-entreprises.data.gouv.fr/entreprise/130009707 renvoie une protection anti-robot aux agents : je ne l'ai pas contournée ; son adresse, formée avec le SIREN lu dans l'API, est citée pour le relecteur humain à côté de l'API (AGENT.md, règle 4).
- **statut_juridique** : dans la nomenclature des catégories juridiques de l'INSEE (fichier `cj_septembre_2022.xls`, publié sur https://www.insee.fr/fr/information/2028129), le code 7113 est « Ministère », au niveau II 71 « Administration de l'état ». L'annuaire de l'administration classe l'entité en `type_organisme` « Administration centrale (ou Ministère) » (enregistrement de données ouvertes cité dans les sources, même identifiant que la page de l'annuaire). Le décret d'attributions (article 4) cite ce ministre parmi les ministres chargés de son application, à côté du ministre de l'économie : c'est un ministre de plein exercice, non un ministre délégué.
- **tutelle : aucun**. Un ministère n'est pas placé sous la tutelle d'un autre ministère : c'est une administration centrale de l'État dirigée par un membre du Gouvernement. Dans l'enregistrement de données ouvertes de l'annuaire, la hiérarchie du ministère ne compte qu'un lien « Service Fils » (son cabinet), aucun service parent. Selon l'article 2 du décret d'attributions, le ministre a autorité sur la direction générale de la concurrence, de la consommation et de la répression des fraudes et sur la direction générale des entreprises « conjointement avec le ministre de l'économie, des finances et de la souveraineté industrielle, énergétique et numérique » : c'est une autorité partagée sur des services, pas une tutelle d'un ministère sur l'autre.
- **texte_fondateur** : l'annuaire de l'administration cite, sous « Textes de loi et références », « Attributions du ministre des petites et moyennes entreprises, du commerce, de l'artisanat, du tourisme et du pouvoir d'achat (décret) », avec le lien https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052456965, repris tel quel dans `texte_fondateur_url`. Légifrance refuse l'accès automatique (403). Texte lu dans les données ouvertes de la DILA : archive `Freemium_jorf_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/JORF/), fichiers `texte/version/JORF/TEXT/00/00/52/45/69/JORFTEXT000052456965.xml` et `texte/struct/JORF/TEXT/00/00/52/45/69/JORFTEXT000052456965.xml`. Identifiant JORFTEXT000052456965, intitulé « Décret n° 2025-1010 du 29 octobre 2025 relatif aux attributions du ministre des petites et moyennes entreprises, du commerce, de l'artisanat, du tourisme et du pouvoir d'achat », nature DECRET, numéro 2025-1010, NOR PMEX2529253D, daté du 29 octobre 2025, publié au JORF n° 0256 du 30 octobre 2025 ; version consolidée LEGITEXT000052460733 ; quatre articles. Son article 1er : « Le ministre des petites et moyennes entreprises, du commerce, de l'artisanat, du tourisme et du pouvoir d'achat prépare et met en œuvre la politique du Gouvernement en matière de petites et moyennes entreprises, de commerce, d'artisanat, de professions libérales, d'activité indépendante, de consommation et de tourisme. » Ce décret fixe les attributions du ministre en fonctions ; il ne crée pas le ministère.
- **annee_creation : introuvable**. Le décret de 2025 ne dit pas quand le ministère a été créé. Une recherche limitée aux sites officiels (economie.gouv.fr, entreprises.gouv.fr, info.gouv.fr, vie-publique.fr, Sénat, Assemblée nationale) n'a pas donné de date de création : les résultats montrent des portefeuilles proches dans d'anciens gouvernements, sous d'autres intitulés et parfois comme ministère délégué, sur des pages que je n'ai pas ouvertes. Sirene (18 mars 2008, création de l'unité légale) et l'annuaire (30 juin 2011, création de la fiche) ne donnent pas de date de création du ministère.
- **site_officiel** : l'annuaire donne un seul site, https://www.economie.gouv.fr/.
- **siege** : 139 rue de Bercy, 75012 Paris (annuaire et Sirene).
