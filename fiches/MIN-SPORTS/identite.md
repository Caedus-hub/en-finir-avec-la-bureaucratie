---
entite: MIN-SPORTS
bloc: identite
nom_officiel: Ministère des Sports, de la Jeunesse et de la Vie associative
sigle:
siren: 130016587
categorie_juridique: 7113
statut_juridique: Ministère (administration centrale de l'État)
tutelle: aucun
texte_fondateur: Décret n° 2025-1022 du 29 octobre 2025 relatif aux attributions du ministre des sports, de la jeunesse et de la vie associative
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052457420
annee_creation: introuvable
siege: Paris
site_officiel: https://www.sports.gouv.fr/
perimetre: inclus
perimetre_motif: Ministère du Gouvernement en fonctions, recensé comme « Administration centrale (ou Ministère) » par l'annuaire de l'administration (fiche modifiée le 3 novembre 2025) et unité active dans Sirene.
rattachement:
sources:
  - nom_officiel, siege, site_officiel, texte_fondateur, perimetre, statut_juridique: https://lannuaire.service-public.gouv.fr/gouvernement/2fd089d2-669f-4a91-80b2-b345db391349
  - statut_juridique: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%222fd089d2-669f-4a91-80b2-b345db391349%22&limit=1
  - siren, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/130016587
  - categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/13001658700011
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=130016587
  - statut_juridique: https://www.insee.fr/fr/statistiques/fichier/2028129/cj_septembre_2022.xls
---

## Notes

- **categorie_juridique, page lisible** : l'avis de situation au répertoire Sirene de l'Insee pour le siège (SIRET 13001658700011, champ `siege.siret` de l'API), document PDF cité dans les sources, affiche la catégorie juridique « 7113 - Ministère ». L'Annuaire des entreprises n'affiche que le libellé, sans le code.
- **siren, categorie_juridique** : l'API Recherche d'entreprises donne, pour le SIREN 130016587, « MINISTERE DES SPORTS, DE LA JEUNESSE ET DE LA VIE ASSOCIATIVE », nature juridique 7113, unité active (`etat_administratif` = A), siège au 95 avenue de France, 75013 Paris. Sirene date cette unité légale du 16 mai 2012 : le même SIREN a donc porté d'autres intitulés auparavant (je n'ai pas vérifié lesquels). Un autre SIREN, 110041019 (« MINISTERE DE LA JEUNESSE ET DES SPORTS »), est cessé (`etat_administratif` = C). Un ministère n'a pas de personnalité morale propre : la personne morale est l'État. La page annuaire-entreprises.data.gouv.fr/entreprise/130016587 renvoie une protection anti-robot aux agents : je ne l'ai pas contournée ; son adresse, formée avec le SIREN lu dans l'API, est citée pour le relecteur humain à côté de l'API (AGENT.md, règle 4).
- **statut_juridique** : dans la nomenclature des catégories juridiques de l'INSEE (fichier `cj_septembre_2022.xls`, publié sur https://www.insee.fr/fr/information/2028129), le code 7113 est « Ministère », au niveau II 71 « Administration de l'état ». L'annuaire de l'administration classe l'entité en `type_organisme` « Administration centrale (ou Ministère) » (enregistrement de données ouvertes cité dans les sources, même identifiant que la page de l'annuaire).
- **tutelle : aucun**. Un ministère n'est pas placé sous la tutelle d'un autre ministère : c'est une administration centrale de l'État dirigée par un membre du Gouvernement. Dans l'enregistrement de données ouvertes de l'annuaire, la hiérarchie du ministère ne compte que des liens « Service Fils » (8), aucun service parent ; la page de l'annuaire le présente comme la tête de ses propres services (direction des sports, direction de la jeunesse, de l'éducation populaire et de la vie associative, etc.).
- **texte_fondateur** : l'annuaire de l'administration cite deux textes sous « Textes de loi et références ». J'ai retenu « Attributions du ministre des sports, de la jeunesse et de la vie associative (décret) », avec le lien https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052457420, repris tel quel dans `texte_fondateur_url`. Légifrance refuse l'accès automatique (403). Texte lu dans les données ouvertes de la DILA : archive `Freemium_jorf_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/JORF/), fichiers `texte/version/JORF/TEXT/00/00/52/45/74/JORFTEXT000052457420.xml` et `texte/struct/JORF/TEXT/00/00/52/45/74/JORFTEXT000052457420.xml`. Identifiant JORFTEXT000052457420, intitulé « Décret n° 2025-1022 du 29 octobre 2025 relatif aux attributions du ministre des sports, de la jeunesse et de la vie associative », nature DECRET, numéro 2025-1022, NOR SPOX2529160D, daté du 29 octobre 2025, publié au JORF n° 0256 du 30 octobre 2025 ; version consolidée LEGITEXT000052461053 ; trois articles. Son article 1er : « Le ministre des sports, de la jeunesse et de la vie associative prépare et met en œuvre la politique du Gouvernement relative à la promotion, l'organisation et l'accès à la pratique des activités physiques et sportives. » Ce décret fixe les attributions du ministre en fonctions ; il ne crée pas le ministère. Le second texte cité par l'annuaire, « Organisation de l'administration centrale des ministères de l'éducation nationale, de la jeunesse et des sports et de l'enseignement supérieur et de la recherche (décret) » (article LEGIARTI000042892679), n'a pas été lu (archive LEGI non téléchargée) : je ne le reprends pas.
- **annee_creation : introuvable**. Cherché sur sports.gouv.fr : la page « Repères historiques » du comité d'histoire (https://www.sports.gouv.fr/reperes-historiques-669) ne donne pas de date de création du ministère dans son texte (elle renvoie à des fiches que je n'ai pas lues). Une recherche limitée aux sites officiels (sports.gouv.fr, jeunesse.gouv.fr, education.gouv.fr) signale une première structure en 1928, un sous-secrétariat d'État et non un ministère, sur des pages que je n'ai pas ouvertes. Le décret de 2025 ne dit pas quand le ministère a été créé. Sirene (16 mai 2012) et l'annuaire (30 juin 2008, création de la fiche) ne donnent pas de date de création du ministère.
- **site_officiel** : l'annuaire donne un seul site, https://www.sports.gouv.fr/.
- **siege** : 95 avenue de France, 75013 Paris (annuaire et Sirene).
