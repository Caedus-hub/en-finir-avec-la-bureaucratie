---
entite: MIN-JUSTIC
bloc: identite
nom_officiel: Ministère de la Justice
sigle:
siren: 110010014
categorie_juridique: 7113
statut_juridique: Ministère (administration centrale de l'État)
tutelle: aucun
texte_fondateur: Décret n° 2025-1007 du 29 octobre 2025 relatif aux attributions du garde des sceaux, ministre de la justice
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052456877
annee_creation: 1791
siege: Paris
site_officiel: https://www.justice.gouv.fr/
perimetre: inclus
perimetre_motif: Ministère du Gouvernement en fonctions, recensé comme « Administration centrale (ou Ministère) » par l'annuaire de l'administration (fiche modifiée le 2 novembre 2025) et unité active dans Sirene.
rattachement:
sources:
  - nom_officiel, siege, site_officiel, texte_fondateur, perimetre, statut_juridique: https://lannuaire.service-public.gouv.fr/gouvernement/7bc12104-b232-46a6-a6d7-85bcf2dfccf1
  - statut_juridique: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%227bc12104-b232-46a6-a6d7-85bcf2dfccf1%22&limit=1
  - siren, categorie_juridique, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/110010014
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=110010014
  - statut_juridique: https://www.insee.fr/fr/statistiques/fichier/2028129/cj_septembre_2022.xls
  - annee_creation: https://www.siv.archives-nationales.culture.gouv.fr/siv/rechercheconsultation/consultation/ir/consultationIR.action?irId=FRAN_IR_002302
---

## Notes

- **siren, categorie_juridique** : l'API Recherche d'entreprises donne, pour le SIREN 110010014, « MINISTERE DE LA JUSTICE », nature juridique 7113, unité active (`etat_administratif` = A), siège à l'hôtel de Bourvallais, 13 place Vendôme, 75001 Paris. Un ministère n'a pas de personnalité morale propre : la personne morale est l'État. La page annuaire-entreprises.data.gouv.fr renvoie une protection anti-robot ; je ne l'ai pas contournée et j'ai cité l'API à la place.
- **statut_juridique** : dans la nomenclature des catégories juridiques de l'INSEE (fichier `cj_septembre_2022.xls`, publié sur https://www.insee.fr/fr/information/2028129), le code 7113 est « Ministère », au niveau II 71 « Administration de l'état ». L'annuaire de l'administration classe l'entité en `type_organisme` « Administration centrale (ou Ministère) » (enregistrement de données ouvertes cité dans les sources, même identifiant que la page de l'annuaire).
- **tutelle : aucun**. Un ministère n'est pas placé sous la tutelle d'un autre ministère : c'est une administration centrale de l'État dirigée par un membre du Gouvernement. Dans l'enregistrement de données ouvertes de l'annuaire, la hiérarchie du ministère ne compte que des liens « Service Fils » (11), aucun service parent ; la page de l'annuaire le présente comme la tête de ses propres services (secrétariat général, direction des services judiciaires, direction des affaires civiles et du sceau, direction des affaires criminelles et des grâces, direction générale de l'administration pénitentiaire, direction de la protection judiciaire de la jeunesse, etc.).
- **texte_fondateur** : l'annuaire de l'administration cite, sous « Textes de loi et références », « Attributions du garde des sceaux, ministre de la justice (décret) », avec le lien https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052456877, repris tel quel dans `texte_fondateur_url`. Légifrance refuse l'accès automatique (403). Texte lu dans les données ouvertes de la DILA : archive `Freemium_jorf_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/JORF/), fichiers `texte/version/JORF/TEXT/00/00/52/45/68/JORFTEXT000052456877.xml` et `texte/struct/JORF/TEXT/00/00/52/45/68/JORFTEXT000052456877.xml`. Identifiant JORFTEXT000052456877, intitulé « Décret n° 2025-1007 du 29 octobre 2025 relatif aux attributions du garde des sceaux, ministre de la justice », nature DECRET, numéro 2025-1007, NOR JUSX2529141D, daté du 29 octobre 2025, publié au JORF n° 0256 du 30 octobre 2025 ; version consolidée LEGITEXT000052460668 ; trois articles. Son article 1er commence par « Outre ses attributions en matière de justice, le garde des sceaux, ministre de la justice, est chargé de coordonner le travail gouvernemental dans le domaine de l'aide aux victimes » : le décret ajoute des attributions au ministre en fonctions, sans définir ni créer le ministère. C'est le seul texte que l'annuaire donne comme référence.
- **annee_creation** : l'inventaire des Archives nationales de la sous-série BB/16 (« Ministère de la justice. Correspondance générale de la division civile », FRAN_IR_002302, cité dans les sources) écrit : « Ce ministère fut créé en vertu du décret du 27 avril 1791, sanctionné le 25 mai. Il se substituait aux bureaux de la Grande Chancellerie. L'office de chancelier de France avait été en effet supprimé par le décret du 27 novembre 1790, sanctionné le 1er décembre. » Je n'ai pas lu ces décrets eux-mêmes. Le site archives-judiciaires.justice.gouv.fr (page « Historique des structures du ministère de la justice ») n'a pas pu être ouvert (nom de domaine non résolu). Sirene donne le 23 juin 1981 comme date de création de l'unité légale, et l'annuaire le 30 juin 2008 comme date de création de sa fiche : ce ne sont pas des dates de création du ministère.
- **site_officiel** : l'annuaire donne un seul site, https://www.justice.gouv.fr/.
- **siege** : 13 place Vendôme, 75001 Paris (annuaire), hôtel de Bourvallais, 13 place Vendôme, 75001 Paris (Sirene).
