---
entite: MIN-AMENAG
bloc: identite
nom_officiel: Ministère de l’Aménagement du Territoire et de la Décentralisation
sigle:
siren: 130016728
categorie_juridique: 7113
statut_juridique: Ministère (administration centrale de l'État)
tutelle: aucun
texte_fondateur: Décret n° 2025-1019 du 29 octobre 2025 relatif aux attributions du ministre de l'aménagement du territoire et de la décentralisation
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052457190
annee_creation: introuvable
siege: Paris
site_officiel: https://www.ecologie.gouv.fr/
perimetre: inclus
perimetre_motif: Ministère du Gouvernement, classé « Administration centrale (ou Ministère) » par l'annuaire de l'administration et unité légale active dans Sirene (nature juridique 7113, Ministère).
rattachement:
sources:
  - nom_officiel, siege, site_officiel, texte_fondateur, perimetre, statut_juridique: https://lannuaire.service-public.gouv.fr/gouvernement/7b9ab6ab-c8e4-4cfd-a63b-02416d0d5551
  - statut_juridique, perimetre: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%227b9ab6ab-c8e4-4cfd-a63b-02416d0d5551%22&limit=1
  - siren, categorie_juridique, statut_juridique: https://annuaire-entreprises.data.gouv.fr/entreprise/130016728
  - siren, categorie_juridique, statut_juridique: https://recherche-entreprises.api.gouv.fr/search?q=130016728
---

## Notes

- **siren, categorie_juridique** : l'API Recherche d'entreprises donne, pour le SIREN 130016728, « MINISTERE DE L'AMENAGEMENT DU TERRITOIRE ET DE LA DECENTRALISATION », nature juridique 7113 (Ministère), unité active (`etat_administratif` = A), siège à l'Hôtel de Roquelaure, 246 boulevard Saint-Germain, 75007 Paris (SIRET 13001672800011). Un ministère n'a pas de personnalité morale propre : la personne morale est l'État. La même recherche fait apparaître d'autres unités Sirene : 130022114 (ministère délégué auprès du ministère de l'aménagement du territoire et de la décentralisation, chargé de la ruralité, active), 130031230 (ministère délégué, chargé de la ville, cessée) et 130006794 (« Ministère espace rural et aménagement territoire », cessée) ; elles ne sont pas reprises ici.
- **statut_juridique** : l'annuaire de l'administration classe l'entité en `type_organisme` « Administration centrale (ou Ministère) » (enregistrement de données ouvertes cité dans les sources, même identifiant que la page de l'annuaire) ; Sirene lui donne la nature juridique 7113 « Ministère ».
- **tutelle : aucun**. Un ministère n'est pas placé sous la tutelle d'un autre ministère : c'est une administration centrale de l'État dirigée par un membre du Gouvernement. L'annuaire ne lui donne aucune entité de rattachement (sa hiérarchie ne liste que des services « fils »).
- **texte_fondateur** : un ministère n'a pas d'acte de création au sens d'un établissement. Le texte retenu est celui que cite l'annuaire de l'administration sous « Textes de loi et références » : « Attributions du ministre de l'aménagement du territoire et de la décentralisation (décret) », avec le lien https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052457190, repris tel quel dans `texte_fondateur_url`. Légifrance refuse l'accès automatique (403). Texte lu dans les données ouvertes de la DILA : archive `Freemium_jorf_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/JORF/), fichiers `texte/version/JORF/TEXT/00/00/52/45/71/JORFTEXT000052457190.xml` et articles JORFARTI000052457196 à JORFARTI000052457201. Identifiant JORFTEXT000052457190, intitulé « Décret n° 2025-1019 du 29 octobre 2025 relatif aux attributions du ministre de l'aménagement du territoire et de la décentralisation », nature DECRET, numéro 2025-1019, NOR ATDX2529234D, daté du 29 octobre 2025, publié au JORF n° 0256 du 30 octobre 2025 (texte n° 54) ; version consolidée en vigueur depuis le 31 octobre 2025 sous LEGITEXT000052460857. Son article 1er fixe le champ du ministre (aménagement du territoire, décentralisation, cohésion des territoires, ruralité) ; son article 2 détaille ses attributions ; son article 3 lui donne autorité, conjointement avec d'autres ministres, sur la direction générale des collectivités locales et sur la direction générale de l'aménagement, du logement et de la nature, et énumère les services dont il dispose.
- **annee_creation : introuvable**. Le décret n° 2025-1019 fixe les attributions du ministre en fonctions et ne dit pas quand le ministère a été créé : 2025 n'est pas une année de création. Les autres dates trouvées ne sont pas des dates de création du ministère : 21 juin 2012 dans Sirene (date de création de l'unité légale, c'est-à-dire d'immatriculation) et 25 septembre 2024 dans l'annuaire (création de la fiche de l'annuaire). Je ne les reprends pas.
- **siege** : Hôtel de Roquelaure, 246 boulevard Saint-Germain, 75007 Paris (annuaire), même adresse dans Sirene.
- **site_officiel** : seul site donné par l'annuaire. C'est le site www.ecologie.gouv.fr, que l'annuaire donne aussi pour d'autres ministères (par exemple MIN-TRANSI et MIN-TRANSP dans `data/entites.json`) ; l'annuaire n'en donne pas d'autre pour ce ministère.
- **sigle** : laissé vide, faute de sigle officiel dans l'annuaire ou dans le décret.
