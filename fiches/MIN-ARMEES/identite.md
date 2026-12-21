---
entite: MIN-ARMEES
bloc: identite
nom_officiel: Ministère des Armées et des Anciens combattants
sigle:
siren: 110090016
categorie_juridique: 7113
statut_juridique: Ministère (administration centrale de l'État)
tutelle: aucun
texte_fondateur: Décret n° 2025-999 du 29 octobre 2025 relatif aux attributions du ministre des armées et des anciens combattants
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052456545
annee_creation: introuvable
siege: Paris
site_officiel: https://www.defense.gouv.fr/
perimetre: inclus
perimetre_motif: Ministère du Gouvernement en fonctions, recensé comme « Administration centrale (ou Ministère) » par l'annuaire de l'administration (fiche modifiée le 2 novembre 2025) et unité active dans Sirene.
rattachement:
sources:
  - nom_officiel, siege, site_officiel, texte_fondateur, perimetre, statut_juridique: https://lannuaire.service-public.gouv.fr/gouvernement/d24d1af2-c506-4b10-82e8-ab92b8e959d2
  - statut_juridique: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22d24d1af2-c506-4b10-82e8-ab92b8e959d2%22&limit=1
  - siren, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/110090016
  - categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/11009001600053
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=110090016
  - statut_juridique: https://www.insee.fr/fr/statistiques/fichier/2028129/cj_septembre_2022.xls
---

## Notes

- **categorie_juridique, page lisible** : l'avis de situation au répertoire Sirene de l'Insee pour le siège (SIRET 11009001600053, champ `siege.siret` de l'API), document PDF cité dans les sources, affiche la catégorie juridique « 7113 - Ministère ». L'Annuaire des entreprises n'affiche que le libellé, sans le code.
- **siren, categorie_juridique** : l'API Recherche d'entreprises donne, pour le SIREN 110090016, « MINISTERE DES ARMEES ET DES ANCIENS COMBATTANTS », nature juridique 7113, unité active (`etat_administratif` = A), siège au 14 rue Saint-Dominique, 75007 Paris. Le ministre délégué a son propre SIREN (130026685, « MINISTERE DELEGUE AUPRES DU MINISTERE DES ARMEES ET DES ANCIENS COMBATTANTS »), non repris ici. Un ministère n'a pas de personnalité morale propre : la personne morale est l'État. La page annuaire-entreprises.data.gouv.fr/entreprise/110090016 renvoie une protection anti-robot aux agents : je ne l'ai pas contournée ; son adresse, formée avec le SIREN lu dans l'API, est citée pour le relecteur humain à côté de l'API (AGENT.md, règle 4).
- **statut_juridique** : dans la nomenclature des catégories juridiques de l'INSEE (fichier `cj_septembre_2022.xls`, publié sur https://www.insee.fr/fr/information/2028129), le code 7113 est « Ministère », au niveau II 71 « Administration de l'état ». L'annuaire de l'administration classe l'entité en `type_organisme` « Administration centrale (ou Ministère) » (enregistrement de données ouvertes cité dans les sources, même identifiant que la page de l'annuaire).
- **tutelle : aucun**. Un ministère n'est pas placé sous la tutelle d'un autre ministère : c'est une administration centrale de l'État dirigée par un membre du Gouvernement. Dans l'enregistrement de données ouvertes de l'annuaire, la hiérarchie du ministère ne compte que des liens « Service Fils » (21), aucun service parent ; la page de l'annuaire le présente comme la tête de ses propres services (secrétariat général pour l'administration, état-major des armées et états-majors d'armée, direction générale de l'armement, direction générale de la sécurité extérieure, direction générale des relations internationales et de la stratégie, etc.).
- **texte_fondateur** : l'annuaire de l'administration cite, sous « Textes de loi et références », « Attributions de la ministre des armées et des anciens combattants (décret) », avec le lien https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052456545, repris tel quel dans `texte_fondateur_url`. Légifrance refuse l'accès automatique (403). Texte lu dans les données ouvertes de la DILA : archive `Freemium_jorf_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/JORF/), fichiers `texte/version/JORF/TEXT/00/00/52/45/65/JORFTEXT000052456545.xml` et `texte/struct/JORF/TEXT/00/00/52/45/65/JORFTEXT000052456545.xml`. Identifiant JORFTEXT000052456545, intitulé « Décret n° 2025-999 du 29 octobre 2025 relatif aux attributions du ministre des armées et des anciens combattants », nature DECRET, numéro 2025-999, NOR ARMX2529251D, daté du 29 octobre 2025, publié au JORF n° 0256 du 30 octobre 2025 ; version consolidée LEGITEXT000052460593 ; deux articles. Son article 1er : « Outre ses attributions en matière de défense, le ministre des armées et des anciens combattants est chargé de la politique du Gouvernement à l'égard des rapatriés. » Le décret ajoute donc une attribution au ministre en fonctions, sans définir ni créer le ministère. C'est le seul texte que l'annuaire donne comme référence.
- **annee_creation : introuvable**. Cherché sur defense.gouv.fr (page « Le ministère », https://www.defense.gouv.fr/ministere : aucune date de création) et par une recherche limitée aux sites officiels (defense.gouv.fr, Service historique de la défense, Archives nationales) : les résultats portent sur les ministères qui l'ont précédé (ministère de la Guerre, de la Défense nationale…), pas sur une date de création de ce ministère, et je ne les ai pas ouverts. Le décret de 2025 ne dit pas quand le ministère a été créé. Sirene donne le 1er juillet 1974 comme date de création de l'unité légale, et l'annuaire le 30 juin 2008 comme date de création de sa fiche : ce ne sont pas des dates de création du ministère.
- **site_officiel** : l'annuaire donne deux sites : https://www.defense.gouv.fr/ (le premier, retenu) et https://www.onac-vg.fr/ (second site, non retenu).
- **siege** : 14 rue Saint-Dominique, 75007 Paris (annuaire et Sirene) ; adresse postale 75700 Paris SP 07 (annuaire).
