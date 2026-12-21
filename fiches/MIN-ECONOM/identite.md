---
entite: MIN-ECONOM
bloc: identite
nom_officiel: Ministère de l’Économie, des Finances et de la Souveraineté industrielle, énergétique et numérique
sigle:
siren: 110020013
categorie_juridique: 7113
statut_juridique: Administration centrale de l'État (ministère)
tutelle: aucun
texte_fondateur: Décret n° 2025-1009 du 29 octobre 2025 relatif aux attributions du ministre de l'économie, des finances et de la souveraineté industrielle, énergétique et numérique
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052456919
annee_creation: introuvable
siege: Paris
site_officiel: https://www.economie.gouv.fr
perimetre: inclus
perimetre_motif: Ministère du Gouvernement en fonctions, recensé comme « Administration centrale (ou Ministère) » par l'annuaire de l'administration (fiche modifiée le 27 février 2026) et unité active dans Sirene.
rattachement:
sources:
  - nom_officiel, siege, site_officiel, texte_fondateur, perimetre, statut_juridique: https://lannuaire.service-public.gouv.fr/gouvernement/c4195774-f535-4d82-b03f-d5f0c6b08635
  - statut_juridique, perimetre: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22c4195774-f535-4d82-b03f-d5f0c6b08635%22&limit=1
  - siren, categorie_juridique: https://annuaire-entreprises.data.gouv.fr/entreprise/110020013
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=110020013
---

## Notes

- **siren, categorie_juridique** : l'API Recherche d'entreprises donne, pour le SIREN 110020013, « MINISTERE DE L'ECONOMIE, DES FINANCES ET DE LA SOUVERAINETE INDUSTRIELLE, ENERGETIQUE ET NUMERIQUE », nature juridique 7113 (Ministère), unité active (`etat_administratif` = A), siège au 139 rue de Bercy, 75012 Paris. Un ministère n'a pas de personnalité morale propre : la personne morale est l'État. La page annuaire-entreprises.data.gouv.fr/entreprise/110020013 renvoie une protection anti-robot ; je ne l'ai pas contournée et j'ai cité l'API à côté.
- **statut_juridique** : l'annuaire de l'administration classe l'entité en `type_organisme` « Administration centrale (ou Ministère) » (enregistrement de données ouvertes cité dans les sources, même identifiant que la page de l'annuaire).
- **tutelle : aucun**. Un ministère n'est pas placé sous la tutelle d'un autre ministère : c'est une administration centrale de l'État dirigée par un membre du Gouvernement. L'annuaire ne lui donne aucune entité de rattachement (ses liens de hiérarchie sont tous de type « Service Fils », c'est-à-dire ses propres services).
- **texte_fondateur** : l'annuaire de l'administration cite, sous « Textes de loi et références », « Attributions du ministre de l'économie, des finances et de la souveraineté industrielle, énergétique et numérique (décret) », avec le lien https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052456919, repris tel quel dans `texte_fondateur_url`. Légifrance refuse l'accès automatique ; texte lu dans les données ouvertes de la DILA : archive `Freemium_jorf_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/JORF/), fichier `texte/version/JORF/TEXT/00/00/52/45/69/JORFTEXT000052456919.xml`. Identifiant JORFTEXT000052456919, intitulé « Décret n° 2025-1009 du 29 octobre 2025 relatif aux attributions du ministre de l'économie, des finances et de la souveraineté industrielle, énergétique et numérique », nature DECRET, numéro 2025-1009, NOR ECOX2529153D, daté du 29 octobre 2025, publié au Journal officiel n° 0256 du 30 octobre 2025. Ce décret fixe les attributions du ministre en fonctions ; il ne crée pas le ministère au sens historique.
- **annee_creation : introuvable**. Le décret n° 2025-1009 fixe les attributions du ministre en fonctions et ne dit pas quand le ministère a été créé : 2025 n'est donc pas une année de création. Les autres dates trouvées ne sont pas des dates de création du ministère : 1er mars 1983 dans Sirene (date d'immatriculation de l'unité légale), 30 juin 2008 dans l'annuaire de l'administration (création de la fiche de l'annuaire). Je ne les reprends pas.
- **site_officiel** : https://www.economie.gouv.fr, seul site donné par l'annuaire de l'administration.
- **siege** : Bâtiment Colbert, 139 rue de Bercy, 75012 Paris (annuaire) ; même adresse dans Sirene.
