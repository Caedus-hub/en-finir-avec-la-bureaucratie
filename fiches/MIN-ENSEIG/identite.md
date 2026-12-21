---
entite: MIN-ENSEIG
bloc: identite
nom_officiel: Ministère de l'Enseignement supérieur, de la Recherche et de l'Espace
sigle:
siren: 110044013
categorie_juridique: 7113
statut_juridique: Ministère (administration centrale de l'État)
tutelle: aucun
texte_fondateur: Décret n° 2025-1021 du 29 octobre 2025 relatif aux attributions du ministre de l'enseignement supérieur, de la recherche et de l'espace
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052457282
annee_creation: introuvable
siege: Paris
site_officiel: https://www.enseignementsup-recherche.gouv.fr/fr
perimetre: inclus
perimetre_motif: Ministère du Gouvernement, classé « Administration centrale (ou Ministère) » par l'annuaire de l'administration et unité légale active dans Sirene (nature juridique 7113, Ministère).
rattachement:
sources:
  - nom_officiel, siege, site_officiel, texte_fondateur, perimetre, statut_juridique: https://lannuaire.service-public.gouv.fr/gouvernement/4ca60afd-3886-434c-80bb-f6bc55581323
  - statut_juridique, perimetre: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%224ca60afd-3886-434c-80bb-f6bc55581323%22&limit=1
  - siren, categorie_juridique, statut_juridique: https://annuaire-entreprises.data.gouv.fr/entreprise/110044013
  - siren, categorie_juridique, statut_juridique: https://recherche-entreprises.api.gouv.fr/search?q=110044013
---

## Notes

- **nom_officiel** : intitulé donné par l'annuaire de l'administration (« Ministère de l’Enseignement supérieur, de la Recherche et de l'Espace »), avec une apostrophe droite. Sirene donne le même nom en capitales ; le décret n° 2025-1021 désigne le « ministre de l'enseignement supérieur, de la recherche et de l'espace ».
- **siren, categorie_juridique** : l'API Recherche d'entreprises donne, pour le SIREN 110044013, « MINISTERE DE L'ENSEIGNEMENT SUPERIEUR, DE LA RECHERCHE ET DE L'ESPACE », nature juridique 7113 (Ministère), unité active (`etat_administratif` = A), siège à l'Hôtel de Boncourt, 21 rue Descartes, 75005 Paris. Un ministère n'a pas de personnalité morale propre : la personne morale est l'État. D'autres unités Sirene liées au ministère existent (par exemple 130011935, secrétariat général des ministères de l'éducation nationale et de l'enseignement supérieur et de la recherche, nature 7120) ; elles ne sont pas reprises ici.
- **statut_juridique** : l'annuaire de l'administration classe l'entité en `type_organisme` « Administration centrale (ou Ministère) » (enregistrement de données ouvertes cité dans les sources, même identifiant que la page de l'annuaire) ; Sirene lui donne la nature juridique 7113 « Ministère ».
- **tutelle : aucun**. Un ministère n'est pas placé sous la tutelle d'un autre ministère : c'est une administration centrale de l'État dirigée par un membre du Gouvernement. L'annuaire ne lui donne aucune entité de rattachement (pas de « Service Parent » dans sa hiérarchie, seulement des « Service Fils »).
- **texte_fondateur** : un ministère n'a pas d'acte de création au sens d'un établissement. Le texte retenu est celui que cite l'annuaire de l'administration sous « Textes de loi et références » : « Attributions du ministre de l'enseignement supérieur, de la recherche et de l'espace (décret) », avec le lien https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052457282, repris tel quel dans `texte_fondateur_url`. Légifrance refuse l'accès automatique (403). Texte lu dans les données ouvertes de la DILA : archive `Freemium_jorf_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/JORF/), fichier `texte/version/JORF/TEXT/00/00/52/45/72/JORFTEXT000052457282.xml`. Identifiant JORFTEXT000052457282, intitulé « Décret n° 2025-1021 du 29 octobre 2025 relatif aux attributions du ministre de l'enseignement supérieur, de la recherche et de l'espace », nature DECRET, numéro 2025-1021, NOR ESRX2529156D, daté du 29 octobre 2025, publié au JORF n° 0256 du 30 octobre 2025 (texte n° 61). Son article 1er (JORFARTI000052457287) fixe le champ du ministre : enseignement supérieur et vie étudiante, recherche et technologie, préparation des décisions sur la mission interministérielle « Recherche et enseignement supérieur », politique en matière d'espace hors défense nationale. Son article 2 (JORFARTI000052457288) lui donne autorité sur la direction générale de la recherche et de l'innovation et sur la direction générale de l'enseignement supérieur et de l'insertion professionnelle, et, conjointement avec deux autres ministres, sur le secrétariat général et le bureau des cabinets prévus par le décret n° 2014-133 du 17 février 2014 (organisation de l'administration centrale), que le décret vise. Dans les mêmes données, ce décret est cité (lien de type « citation ») par le décret n° 2025-1042 du 31 octobre 2025, l'arrêté du 29 janvier 2026 et le décret n° 2026-588 du 1er juillet 2026 ; je n'ai pas lu ces textes, et l'annuaire cite toujours le décret n° 2025-1021.
- **annee_creation : introuvable**. Le décret n° 2025-1021 fixe les attributions du ministre en fonctions et ne dit pas quand le ministère a été créé : 2025 n'est pas une année de création. Les autres dates trouvées ne sont pas des dates de création du ministère : 19 juillet 1984 dans Sirene (date de création de l'unité légale, c'est-à-dire d'immatriculation) et 9 avril 2014 dans l'annuaire (création de la fiche de l'annuaire). Je ne les reprends pas.
- **siege** : Pavillon Boncourt, 21 rue Descartes, 75005 Paris (annuaire) ; Sirene : Hôtel de Boncourt, 21 rue Descartes, 75005 Paris.
- **site_officiel** : seul site donné par l'annuaire.
- **sigle** : laissé vide, faute de sigle dans l'annuaire (champ `sigle` vide), dans Sirene ou dans le décret.
