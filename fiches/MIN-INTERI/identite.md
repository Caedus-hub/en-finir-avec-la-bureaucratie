---
entite: MIN-INTERI
bloc: identite
nom_officiel: Ministère de l'Intérieur
sigle:
siren: 110014016
categorie_juridique: 7113
statut_juridique: Ministère (administration centrale de l'État)
tutelle: aucun
texte_fondateur: Décret n° 2025-995 du 29 octobre 2025 relatif aux attributions du ministre de l'intérieur
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052456202
annee_creation: 1790
siege: Paris
site_officiel: https://www.interieur.gouv.fr
perimetre: inclus
perimetre_motif: Ministère du Gouvernement en fonctions, recensé comme « Administration centrale (ou Ministère) » par l'annuaire de l'administration (fiche modifiée le 28 août 2026) et unité active dans Sirene.
rattachement:
sources:
  - nom_officiel, siege, site_officiel, texte_fondateur, perimetre, statut_juridique: https://lannuaire.service-public.gouv.fr/gouvernement/fa33b07a-3f71-46d4-b682-569c9faf211e
  - statut_juridique: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22fa33b07a-3f71-46d4-b682-569c9faf211e%22&limit=1
  - siren, categorie_juridique, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/110014016
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=110014016
  - statut_juridique: https://www.insee.fr/fr/statistiques/fichier/2028129/cj_septembre_2022.xls
  - annee_creation: https://www.siv.archives-nationales.culture.gouv.fr/siv/rechercheconsultation/consultation/ir/consultationIR.action?irId=FRAN_IR_041027
---

## Notes

- **siren, categorie_juridique** : l'API Recherche d'entreprises donne, pour le SIREN 110014016, « MINISTERE DE L'INTERIEUR », nature juridique 7113, unité active (`etat_administratif` = A), siège à l'hôtel de Beauvau, place Beauvau, 75008 Paris. Un ministère n'a pas de personnalité morale propre : la personne morale est l'État. La page annuaire-entreprises.data.gouv.fr/entreprise/110014016 renvoie une protection anti-robot (redirections en boucle) ; je ne l'ai pas contournée et j'ai cité l'API à la place.
- **statut_juridique** : dans la nomenclature des catégories juridiques de l'INSEE (fichier `cj_septembre_2022.xls`, publié sur https://www.insee.fr/fr/information/2028129), le code 7113 est « Ministère », au niveau II 71 « Administration de l'état ». L'annuaire de l'administration classe l'entité en `type_organisme` « Administration centrale (ou Ministère) » (enregistrement de données ouvertes cité dans les sources, même identifiant que la page de l'annuaire).
- **tutelle : aucun**. Un ministère n'est pas placé sous la tutelle d'un autre ministère : c'est une administration centrale de l'État dirigée par un membre du Gouvernement. Dans l'enregistrement de données ouvertes de l'annuaire, la hiérarchie du ministère ne compte que des liens « Service Fils » (13), aucun service parent ; la page de l'annuaire le présente comme la tête de ses propres services (secrétariat général, DGPN, DGSI, DGGN, DGEF, DGSCGC, délégation à la sécurité routière, etc.).
- **texte_fondateur** : l'annuaire de l'administration cite, sous « Textes de loi et références », « Attributions du ministre de l'intérieur (décret) », avec le lien https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052456202, repris tel quel dans `texte_fondateur_url`. Légifrance refuse l'accès automatique (403). Texte lu dans les données ouvertes de la DILA : archive `Freemium_jorf_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/JORF/), fichiers `texte/version/JORF/TEXT/00/00/52/45/62/JORFTEXT000052456202.xml` et `texte/struct/JORF/TEXT/00/00/52/45/62/JORFTEXT000052456202.xml`. Identifiant JORFTEXT000052456202, intitulé « Décret n° 2025-995 du 29 octobre 2025 relatif aux attributions du ministre de l'intérieur », nature DECRET, numéro 2025-995, NOR INTX2529134D, daté du 29 octobre 2025, publié au JORF n° 0256 du 30 octobre 2025 ; version consolidée LEGITEXT000052460576 en vigueur depuis le 31 octobre 2025. L'article 1er fixe les domaines du ministre (sécurité intérieure, libertés publiques, immigration, asile, intégration des étrangers, lutte contre le séparatisme, sécurité civile, sécurité routière, administration territoriale de l'État) ; l'article 4 lui donne autorité sur les services mentionnés aux articles 1er et 2 du décret du 12 août 2013 (organisation de l'administration centrale, que je n'ai pas lu), sauf la direction générale des outre-mer et la direction générale des collectivités locales, avec une autorité conjointe avec le ministre des outre-mer sur le secrétariat général. Ce décret fixe les attributions du ministre en fonctions : il ne crée pas le ministère, mais c'est le texte que l'annuaire donne comme référence et qui fixe aujourd'hui son champ.
- **annee_creation** : l'inventaire des Archives nationales de la sous-série F/14 (FRAN_IR_041027, cité dans les sources) écrit : « Le Ministère de l'Intérieur ayant été créé, le 7 août 1790, et organisé dans le courant de l'année suivante ». Un autre inventaire des Archives nationales (sous-série F/17, FRAN_IR_041030, https://www.siv.archives-nationales.culture.gouv.fr/siv/rechercheconsultation/consultation/ir/consultationIR.action?irId=FRAN_IR_041030) cite le « Décret du 27 avril 1791, relatif à l'organisation du ministère » et précise qu'en 1791 sa création « n'avait été qu'un changement de nom » de l'ancien département de la Maison du Roi. 1790 est donc l'année de création, 1791 celle de l'organisation. Je n'ai pas lu les décrets de 1790 et 1791 eux-mêmes. Le site du ministère (interieur.gouv.fr, page « L'histoire du ministère ») renvoie 403 aux agents : je ne l'ai pas consulté. Sirene donne le 1er mars 1983 comme date de création de l'unité légale, et l'annuaire le 30 juin 2008 comme date de création de sa fiche : ce ne sont pas des dates de création du ministère.
- **site_officiel** : l'annuaire donne un seul site, https://www.interieur.gouv.fr.
- **siege** : place Beauvau, 75008 Paris (annuaire), hôtel de Beauvau, place Beauvau, 75008 Paris (Sirene).
