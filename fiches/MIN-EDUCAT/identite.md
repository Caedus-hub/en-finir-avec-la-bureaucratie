---
entite: MIN-EDUCAT
bloc: identite
nom_officiel: Ministère de l'Éducation nationale
sigle:
siren: 110043015
categorie_juridique: 7113
statut_juridique: Ministère (administration centrale de l'État)
tutelle: aucun
texte_fondateur: Décret n° 2025-1012 du 29 octobre 2025 relatif aux attributions du ministre de l'éducation nationale
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052457013
annee_creation: introuvable
siege: Paris
site_officiel: https://www.education.gouv.fr/
perimetre: inclus
perimetre_motif: Ministère du Gouvernement, classé « Administration centrale (ou Ministère) » par l'annuaire de l'administration et unité légale active dans Sirene (nature juridique 7113, Ministère).
rattachement:
sources:
  - nom_officiel, statut_juridique, siege, site_officiel, texte_fondateur, perimetre: https://lannuaire.service-public.gouv.fr/gouvernement/3ed2f725-e077-4973-a531-498e13fc7861
  - statut_juridique, perimetre: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%223ed2f725-e077-4973-a531-498e13fc7861%22&limit=1
  - siren, categorie_juridique, statut_juridique: https://annuaire-entreprises.data.gouv.fr/entreprise/110043015
  - siren, categorie_juridique, statut_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/11004301500012
  - siren, categorie_juridique, statut_juridique: https://recherche-entreprises.api.gouv.fr/search?q=110043015
---

## Notes

- **siren, categorie_juridique** : l'API Recherche d'entreprises donne, pour le SIREN 110043015, « MINISTERE DE L'EDUCATION NATIONALE », nature juridique 7113 (Ministère), unité active (`etat_administratif` = A), siège à l'Hôtel de Rochechouart, 110 rue de Grenelle, 75007 Paris. Page lisible ajoutée dans les sources pour les mêmes champs : https://annuaire-entreprises.data.gouv.fr/entreprise/110043015, formée avec le SIREN lu dans la réponse de l'API (AGENT.md, règle 4) ; cette page renvoie à un accès automatique une redirection anti-robot (307 vers elle-même), que je n'ai pas contournée. Le code 7113 se lit aussi, avec son libellé, sur l'avis de situation Sirene du siège (SIRET 11004301500012, lu dans le champ `siege.siret` de l'API), page 1 (document d'une seule page) : « Catégorie juridique 7113 - Ministère », « Entreprise active depuis le 23/06/1981 », établissement siège à l'Hôtel de Rochechouart, 110 rue de Grenelle, 75007 Paris ; l'Annuaire des entreprises n'affiche que le libellé. Un ministère n'a pas de personnalité morale propre : la personne morale est l'État. D'autres unités Sirene liées au ministère existent (par exemple 130011935, secrétariat général commun aux ministères de l'éducation nationale et de l'enseignement supérieur et de la recherche, nature 7120) ; elles ne sont pas reprises ici.
- **statut_juridique** : l'annuaire de l'administration classe l'entité en `type_organisme` « Administration centrale (ou Ministère) » (enregistrement de données ouvertes cité dans les sources, même identifiant que la page de l'annuaire, dont il donne l'adresse dans `url_service_public`). Sur cette page, la mention figure dans les métadonnées (`serviceType` : « Administration centrale (ou Ministère) ») et non dans le texte affiché ; Sirene lui donne la nature juridique 7113 « Ministère ».
- **tutelle : aucun**. Un ministère n'est pas placé sous la tutelle d'un autre ministère : c'est une administration centrale de l'État dirigée par un membre du Gouvernement. L'annuaire ne lui donne aucune entité de rattachement et le présente comme la tête de ses propres services (secrétariat général, inspection générale de l'éducation, du sport et de la recherche, direction générale de l'enseignement scolaire, etc.).
- **texte_fondateur** : un ministère n'a pas d'acte de création au sens d'un établissement. Le texte retenu est celui que cite l'annuaire de l'administration sous « Textes de loi et références » : « Attributions du ministre de l'éducation nationale (décret) », avec le lien https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052457013, repris tel quel dans `texte_fondateur_url`. Légifrance refuse l'accès automatique (403). Texte lu dans les données ouvertes de la DILA : archive `Freemium_jorf_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/JORF/), fichier `texte/version/JORF/TEXT/00/00/52/45/70/JORFTEXT000052457013.xml`. Identifiant JORFTEXT000052457013, intitulé « Décret n° 2025-1012 du 29 octobre 2025 relatif aux attributions du ministre de l'éducation nationale », nature DECRET, numéro 2025-1012, NOR MENX2529132D, daté du 29 octobre 2025, publié au JORF n° 0256 du 30 octobre 2025 (texte n° 39). Son article 1er fixe le champ du ministre (enseignement préélémentaire, élémentaire et secondaire) ; son article 2 lui donne autorité sur la direction générale de l'enseignement scolaire et, conjointement avec deux autres ministres, sur le secrétariat général et le bureau des cabinets prévus par le décret n° 2014-133 du 17 février 2014 (organisation de l'administration centrale), que le décret vise. Les textes de 2026 qui citent ce décret dans les mêmes données (décret n° 2026-187 du 18 mars 2026 sur les attributions d'une ministre déléguée, décret n° 2026-305 du 21 avril 2026 pris en application de l'article 2-1 du décret n° 59-178, arrêté du 29 janvier 2026 sur les services statistiques ministériels) ne le remplacent pas.
- **annee_creation : introuvable**. Le décret n° 2025-1012 fixe les attributions du ministre en fonctions et ne dit pas quand le ministère a été créé : 2025 n'est pas une année de création. Les autres dates trouvées ne sont pas des dates de création du ministère : 23 juin 1981 dans Sirene (date de création de l'unité légale, c'est-à-dire d'immatriculation) et 30 juin 2008 dans l'annuaire (création de la fiche de l'annuaire). Je ne les reprends pas. Cherché aussi sur education.gouv.fr (erreur 403 pour un accès automatique, non contournée).
- **siege** : Hôtel de Rochechouart, 110 rue de Grenelle, 75007 Paris (annuaire), même adresse dans Sirene.
- **site_officiel** : seul site donné par l'annuaire.
- **sigle** : laissé vide, faute de sigle officiel dans l'annuaire ou dans le décret.
