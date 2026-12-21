---
entite: MIN-OUTREM
bloc: identite
nom_officiel: Ministère des Outre-mer
sigle:
siren: 110019015
categorie_juridique: 7113
statut_juridique: Ministère (administration centrale de l'État)
tutelle: aucun
texte_fondateur: Décret n° 2025-1018 du 29 octobre 2025 relatif aux attributions du ministre des outre-mer
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052457177
annee_creation: introuvable
siege: Paris
site_officiel: https://www.outre-mer.gouv.fr/
perimetre: inclus
perimetre_motif: Ministère du Gouvernement, classé « Administration centrale (ou Ministère) » par l'annuaire de l'administration et unité légale active dans Sirene (nature juridique 7113, Ministère).
rattachement:
sources:
  - nom_officiel, siege, site_officiel, texte_fondateur, statut_juridique, perimetre: https://lannuaire.service-public.gouv.fr/gouvernement/0dd547d8-44fb-4af8-8768-dc8a95614f0d
  - statut_juridique, perimetre: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%220dd547d8-44fb-4af8-8768-dc8a95614f0d%22&limit=1
  - texte_fondateur: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052457177
  - siren, categorie_juridique, statut_juridique, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/110019015
  - siren, categorie_juridique, statut_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=110019015
---

## Notes

- **siren, categorie_juridique** : l'API Recherche d'entreprises (recherche par « ministere des outre-mer », puis par 110019015) donne l'unité légale 110019015 « MINISTERE DES OUTRE-MER », nature juridique 7113 (Ministère), active (`etat_administratif` = A), siège Hôtel de Montmorin, 27 rue Oudinot, 75007 Paris. Un ministère n'a pas de personnalité morale propre : la personne morale est l'État. La page https://annuaire-entreprises.data.gouv.fr/entreprise/110019015 est formée avec le SIREN lu dans l'API (AGENT.md, règle 4) ; à l'accès automatique, elle renvoie une boucle de redirections, que je n'ai pas cherché à contourner.
- **statut_juridique** : l'annuaire de l'administration classe l'entité en `type_organisme` « Administration centrale (ou Ministère) » (enregistrement de données ouvertes cité dans les sources, même identifiant que la page de l'annuaire) ; Sirene lui donne la nature juridique 7113 « Ministère ».
- **tutelle : aucun**. Un ministère n'est pas placé sous la tutelle d'un autre ministère : c'est une administration centrale de l'État dirigée par un membre du Gouvernement. L'annuaire ne lui donne aucune entité de rattachement et le présente comme la tête de ses propres services (direction générale des outre-mer, notamment). Le décret cité ci-dessous (art. 2) lui donne autorité sur la direction générale des outre-mer et, conjointement avec le ministre de l'intérieur, sur le secrétariat général du ministère de l'intérieur : c'est un partage de services, pas une tutelle.
- **texte_fondateur** : un ministère n'a pas d'acte de création au sens d'un établissement. Le texte retenu est celui que cite l'annuaire de l'administration sous l'intitulé « Attributions de la ministre des Outre-mer (décret) », avec le lien https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052457177, repris tel quel dans `texte_fondateur_url`. Légifrance refuse l'accès automatique (403) : texte lu dans les données ouvertes de la DILA, archive `Freemium_jorf_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/JORF/), fichier `texte/version/JORF/TEXT/00/00/52/45/71/JORFTEXT000052457177.xml` et articles JORFARTI000052457182 à JORFARTI000052457184. Identifiant JORFTEXT000052457177 : « Décret n° 2025-1018 du 29 octobre 2025 relatif aux attributions du ministre des outre-mer », nature DECRET, numéro 2025-1018, NOR MOMX2529167D, daté du 29 octobre 2025, publié au JORF n° 0256 du 30 octobre 2025. L'article 1er fixe les attributions du ministre (coordination de l'action du Gouvernement dans les collectivités régies par l'article 73 de la Constitution ; politique du Gouvernement à Saint-Barthélemy, Saint-Martin, Saint-Pierre-et-Miquelon, en Polynésie française, à Wallis-et-Futuna, dans les Terres australes et antarctiques françaises et en Nouvelle-Calédonie ; administration de l'île de Clipperton) ; l'article 2 ses services. Le décret vise le décret n° 2013-728 du 12 août 2013 portant organisation de l'administration centrale du ministère de l'intérieur et du ministère des outre-mer.
- **annee_creation : introuvable**. Le décret n° 2025-1018 fixe les attributions du ministre en fonctions et ne dit pas quand le ministère a été créé : 2025 n'est pas une année de création. Les autres dates trouvées ne sont pas des dates de création du ministère : 1er octobre 1989 dans Sirene (date de création de l'unité légale, c'est-à-dire d'immatriculation) et 18 mai 2012 dans l'annuaire (création de la fiche de l'annuaire). Je ne les reprends pas. Cherché aussi sur outre-mer.gouv.fr (erreur 403 pour un accès automatique, non contournée).
- **siege** : Hôtel de Montmorin, 27 rue Oudinot, 75007 Paris (annuaire), même adresse dans Sirene.
- **site_officiel** : seul site donné par l'annuaire.
- **sigle** : laissé vide, faute de sigle officiel dans l'annuaire ou dans le décret.
