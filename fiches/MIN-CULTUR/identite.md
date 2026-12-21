---
entite: MIN-CULTUR
bloc: identite
nom_officiel: Ministère de la Culture
sigle:
siren: 110046018
categorie_juridique: 7113
statut_juridique: Ministère (administration centrale de l'État)
tutelle: aucun
texte_fondateur: Décret n° 59-889 du 24 juillet 1959 portant organisation du ministère chargé des affaires culturelles
texte_fondateur_url:
annee_creation: 1959
siege: Paris
site_officiel: https://www.culture.gouv.fr/
perimetre: inclus
perimetre_motif: Ministère du Gouvernement en fonctions, recensé comme « Administration centrale (ou Ministère) » par l'annuaire de l'administration (fiche modifiée le 27 février 2026) et unité active dans Sirene.
rattachement:
sources:
  - nom_officiel, siege, site_officiel, perimetre, statut_juridique: https://lannuaire.service-public.gouv.fr/gouvernement/da1d6275-6710-485d-a249-282cac69dfe7
  - statut_juridique: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22da1d6275-6710-485d-a249-282cac69dfe7%22&limit=1
  - siren, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/110046018
  - categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/11004601800013
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=110046018
  - statut_juridique: https://www.insee.fr/fr/statistiques/fichier/2028129/cj_septembre_2022.xls
  - texte_fondateur, annee_creation: https://www.culture.gouv.fr/Media/medias-creation-rapide/ministere-de-la-culture-60-ans-d-action-en-500-dates
  - annee_creation: https://www.culture.gouv.fr/nous-connaitre/decouvrir-le-ministere/histoire-du-ministere/l-histoire-du-ministere/creation-du-ministere
---

## Notes

- **categorie_juridique, page lisible** : l'avis de situation au répertoire Sirene de l'Insee pour le siège (SIRET 11004601800013, champ `siege.siret` de l'API), document PDF cité dans les sources, affiche la catégorie juridique « 7113 - Ministère ». L'Annuaire des entreprises n'affiche que le libellé, sans le code.
- **siren, categorie_juridique** : l'API Recherche d'entreprises donne, pour le SIREN 110046018, « MINISTERE DE LA CULTURE », nature juridique 7113, unité active (`etat_administratif` = A), siège au 182 rue Saint-Honoré, 75001 Paris. Un ministère n'a pas de personnalité morale propre : la personne morale est l'État. Une autre unité légale nommée « MINISTERE DE LA CULTURE » (SIREN 899913115, nature juridique 3220, siège à Taïwan, cessée) n'a rien à voir avec le ministère. La page annuaire-entreprises.data.gouv.fr renvoie une protection anti-robot ; je ne l'ai pas contournée et j'ai cité l'API à la place.
- **statut_juridique** : dans la nomenclature des catégories juridiques de l'INSEE (fichier `cj_septembre_2022.xls`, publié sur https://www.insee.fr/fr/information/2028129), le code 7113 est « Ministère », au niveau II 71 « Administration de l'état ». L'annuaire de l'administration classe l'entité en `type_organisme` « Administration centrale (ou Ministère) » (enregistrement de données ouvertes cité dans les sources, même identifiant que la page de l'annuaire).
- **tutelle : aucun**. Un ministère n'est pas placé sous la tutelle d'un autre ministère : c'est une administration centrale de l'État dirigée par un membre du Gouvernement. Dans l'enregistrement de données ouvertes de l'annuaire, la hiérarchie du ministère ne compte que des liens « Service Fils » (12), aucun service parent ; la page de l'annuaire le présente comme la tête de ses propres services (secrétariat général, direction générale des patrimoines et de l'architecture, direction générale de la création artistique, direction générale des médias et des industries culturelles, DGLFLF, direction générale de la démocratie culturelle, des enseignements et de la recherche).
- **texte_fondateur** (corrigé après relecture) : le texte qui crée le ministère est le décret du 24 juillet 1959. La chronologie officielle du ministère, « Ministère de la Culture : 60 ans d'action en 500 dates » (https://www.culture.gouv.fr/Media/medias-creation-rapide/ministere-de-la-culture-60-ans-d-action-en-500-dates, document PDF publié par le ministère), écrit à la date du 24 juillet 1959 : « Un décret fondateur pour le ministère chargé des Affaires culturelles. Selon l'article 1er du décret n°59-889 du 24 juillet 1959 portant organisation du ministère chargé des Affaires culturelles : " Le ministère chargé des Affaires culturelles a pour mission de rendre accessibles les oeuvres capitales de l'humanité […] " ». Je n'ai pas trouvé l'identifiant Légifrance de ce décret dans une source que je peux ouvrir : `texte_fondateur_url` reste vide plutôt que de deviner un lien.
- Textes cités par l'annuaire de l'administration (ils ne créent pas le ministère) : l'annuaire de l'administration cite trois textes sous « Textes de loi et références ». Le premier, « Attributions de la ministre de la culture (décret) », lien https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052457068, était retenu dans la première version de cette fiche. Légifrance refuse l'accès automatique (403). Texte lu dans les données ouvertes de la DILA : archive `Freemium_jorf_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/JORF/), fichiers `texte/version/JORF/TEXT/00/00/52/45/70/JORFTEXT000052457068.xml` et `texte/struct/JORF/TEXT/00/00/52/45/70/JORFTEXT000052457068.xml`. Identifiant JORFTEXT000052457068, intitulé « Décret n° 2025-1016 du 29 octobre 2025 relatif aux attributions du ministre de la culture », nature DECRET, numéro 2025-1016, NOR MICX2529325D, daté du 29 octobre 2025, publié au JORF n° 0256 du 30 octobre 2025 ; version consolidée LEGITEXT000052460811. Son article 1er : « Le ministre de la culture a pour mission de rendre accessibles au plus grand nombre les œuvres capitales de l'humanité et d'abord de la France. Il prépare et met en œuvre la politique du Gouvernement en matière de culture et de communication. » Ce décret fixe les attributions du ministre en fonctions ; il ne crée pas le ministère.
  - Deuxième texte cité par l'annuaire : « Composition du gouvernement (décret) », https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000053586369. Lu dans la même archive : « Décret du 26 février 2026 relatif à la composition du Gouvernement » (NOR HRUX2605723D, JORF n° 0050 du 27 février 2026). Il nomme les membres du Gouvernement et ne fixe pas le statut du ministère.
  - Troisième texte cité par l'annuaire : « Missions et à l'organisation de l'administration centrale du ministère de la Culture (décret) », lien vers l'article LEGIARTI000042982002. Je ne l'ai pas lu (article de l'archive LEGI, non téléchargée) : je ne le reprends pas.
- **annee_creation** : la page « Création du ministère » du site du ministère (citée dans les sources) écrit : « Malgré quelques tentatives vite interrompues durant les régimes précédents, le ministère des Affaires culturelles est véritablement né en France avec la Ve République », puis « Par cette création, actée le 3 février 1959, d'un ministère de plein exercice […] » et « Le décret fondateur du 24 juillet 1959 […] donne à ce ministère la "mission de rendre accessibles les œuvres capitales de l'humanité…" ». Je n'ai pas lu ces décrets de 1959 eux-mêmes. Sirene donne le 23 juin 1981 comme date de création de l'unité légale, et l'annuaire le 30 juin 2008 comme date de création de sa fiche : ce ne sont pas des dates de création du ministère.
- **site_officiel** : l'annuaire donne deux sites : https://www.culture.gouv.fr/ (le premier, retenu) et https://mes-demarches.culturecommunication.gouv.fr (démarches en ligne).
- **siege** : 182 rue Saint-Honoré, 75001 Paris (annuaire et Sirene) ; l'adresse postale donnée par l'annuaire est rue de Valois, 75033 Paris Cedex 01.
