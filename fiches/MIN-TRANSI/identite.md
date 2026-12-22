---
entite: MIN-TRANSI
bloc: identite
nom_officiel: Ministère de la Transition écologique, de la Biodiversité et des Négociations internationales sur le Climat et la Nature
sigle:
siren: 110068012
categorie_juridique: 7113
statut_juridique: Ministère (administration centrale de l'État)
tutelle: aucun
texte_fondateur: Décret n° 2025-1004 du 29 octobre 2025 relatif aux attributions du ministre de la transition écologique, de la biodiversité et des négociations internationales sur le climat et la nature
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052456796
annee_creation: 1971
siege: Paris
site_officiel: https://www.ecologie.gouv.fr/
perimetre: inclus
perimetre_motif: Ministère du Gouvernement en fonctions, recensé comme « Administration centrale (ou Ministère) » par l'annuaire de l'administration (fiche modifiée le 16 décembre 2025) et unité active dans Sirene.
rattachement:
sources:
  - nom_officiel, siege, site_officiel, texte_fondateur, perimetre, statut_juridique: https://lannuaire.service-public.gouv.fr/gouvernement/05f90b6a-e3d9-4a41-a919-2e2f2d77e517
  - statut_juridique: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%2205f90b6a-e3d9-4a41-a919-2e2f2d77e517%22&limit=1
  - siren, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/110068012
  - categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/11006801200050
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=110068012
  - statut_juridique: https://www.insee.fr/fr/statistiques/fichier/2028129/cj_septembre_2022.xls
  - annee_creation: https://www.ecologie.gouv.fr/comite-histoire
---

## Notes

- **categorie_juridique, page lisible** : l'avis de situation au répertoire Sirene de l'Insee pour le siège (SIRET 11006801200050, champ `siege.siret` de l'API), document PDF cité dans les sources, affiche en page 1 la catégorie juridique « 7113 - Ministère ». L'Annuaire des entreprises n'affiche que le libellé, sans le code.
- **siren, categorie_juridique** : l'API Recherche d'entreprises donne, pour le SIREN 110068012, « MINISTERE DE LA TRANSITION ECOLOGIQUE, DE LA BIODIVERSITE ET DES NEGOCIATIONS INTERNATIONALES SUR LE CLIMAT ET LA NATURE », nature juridique 7113, unité active (`etat_administratif` = A), siège à l'hôtel de Roquelaure, 246 boulevard Saint-Germain, 75007 Paris. Les ministres délégués ont leurs propres SIREN (par exemple 933469322, « MINISTERE DELEGUE AUPRES MINISTERE TRANSITION ECOLOGIQUE, CHARGE DE LA TRANSITION ECOLOGIQUE »), non repris ici. Un ministère n'a pas de personnalité morale propre : la personne morale est l'État. La page annuaire-entreprises.data.gouv.fr/entreprise/110068012 renvoie une protection anti-robot aux agents : je ne l'ai pas contournée ; son adresse, formée avec le SIREN lu dans l'API, est citée pour le relecteur humain à côté de l'API (AGENT.md, règle 4).
- **statut_juridique** : dans la nomenclature des catégories juridiques de l'INSEE (fichier `cj_septembre_2022.xls`, publié sur https://www.insee.fr/fr/information/2028129), le code 7113 est « Ministère », au niveau II 71 « Administration de l'état ». L'annuaire de l'administration classe l'entité en `type_organisme` « Administration centrale (ou Ministère) » (enregistrement de données ouvertes cité dans les sources, même identifiant que la page de l'annuaire).
- **tutelle : aucun**. Un ministère n'est pas placé sous la tutelle d'un autre ministère : c'est une administration centrale de l'État dirigée par un membre du Gouvernement. Dans l'enregistrement de données ouvertes de l'annuaire, la hiérarchie du ministère compte 19 liens « Service Fils » et 2 liens « Autre hiérarchie », sans service parent. Les deux liens « Autre hiérarchie » renvoient tous deux à l'Inspection générale de l'environnement et du développement durable (IGEDD), classée « Conseil, comité, commission (organisme consultatif) » et rangée parmi les services du ministère sur la page de l'annuaire : ce n'est pas une autorité de tutelle.
- **texte_fondateur** : l'annuaire de l'administration cite, sous « Textes de loi et références », « Attributions de la ministre de la transition écologique, de la biodiversité et des négociations internationales sur le climat et la nature (décret) », avec le lien https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052456796, repris tel quel dans `texte_fondateur_url`. Légifrance refuse l'accès automatique (403). Texte lu dans les données ouvertes de la DILA : archive `Freemium_jorf_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/JORF/), fichiers `texte/version/JORF/TEXT/00/00/52/45/67/JORFTEXT000052456796.xml` et `texte/struct/JORF/TEXT/00/00/52/45/67/JORFTEXT000052456796.xml`. Identifiant JORFTEXT000052456796, intitulé « Décret n° 2025-1004 du 29 octobre 2025 relatif aux attributions du ministre de la transition écologique, de la biodiversité et des négociations internationales sur le climat et la nature », nature DECRET, numéro 2025-1004, NOR TECX2529146D, daté du 29 octobre 2025, publié au JORF n° 0256 du 30 octobre 2025 ; version consolidée LEGITEXT000052460623 ; quatre articles. Son article 1er : « Le ministre de la transition écologique, de la biodiversité et des négociations internationales sur le climat et la nature prépare et met en œuvre la politique du Gouvernement dans les domaines du développement durable, de l'environnement, du climat, […] ». Ce décret fixe les attributions du ministre en fonctions ; il ne crée pas le ministère.
- **annee_creation** : la page « Comité d'histoire ministériel » du site du ministère (citée dans les sources) écrit qu'« en 1971 [le Président de la République] créait le premier ministère de l'Environnement », et présente les manifestations de 2021 comme la « commémoration des 50 ans du ministère de la Transition écologique » : le ministère date donc lui-même sa création de 1971. Le ministère créé en 1971 portait un autre intitulé, et son périmètre a changé depuis (l'intitulé actuel est celui du décret d'attributions de 2025). Sirene donne le 23 juin 1981 comme date de création de l'unité légale, et l'annuaire le 30 juin 2008 comme date de création de sa fiche : ce ne sont pas des dates de création du ministère.
- **site_officiel** : l'annuaire donne un seul site, https://www.ecologie.gouv.fr/.
- **siege** : hôtel de Roquelaure, 246 boulevard Saint-Germain, 75007 Paris (annuaire et Sirene).
