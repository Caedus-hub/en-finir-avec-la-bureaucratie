---
entite: ANS-3
bloc: identite
nom_officiel: Agence nationale du sport
sigle: ANS
siren: 130025281
categorie_juridique: 7410
statut_juridique: Groupement d'intérêt public
tutelle:
  - Ministre chargé des sports
texte_fondateur: Loi n° 2019-812 du 1er août 2019 relative à la création de l'Agence nationale du sport et à diverses dispositions relatives à l'organisation des Jeux olympiques et paralympiques de 2024
texte_fondateur_url:
annee_creation: 2019
siege: Ivry-sur-Seine
site_officiel: https://www.agencedusport.fr/
perimetre: inclus
perimetre_motif: Groupement d'intérêt public présenté comme un opérateur du ministère chargé des sports (page de présentation de l'Agence).
rattachement:
sources:
  - nom_officiel, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/904b873e-448e-43bb-9821-e84a58228557
  - nom_officiel, siren, categorie_juridique, statut_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13002528100028
  - nom_officiel, siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=130025281
  - nom_officiel, sigle, statut_juridique, tutelle, annee_creation, perimetre: https://www.agencedusport.fr/presentation-de-lagence
  - statut_juridique, tutelle, annee_creation, perimetre: https://www.sports.gouv.fr/l-agence-nationale-du-sport-est-nee-1132
  - texte_fondateur: https://www.senat.fr/rap/l26-156-331/l26-156-331_mono.html
---

## Notes

- **siren, categorie_juridique, siege** : lus à la page 1 de l'avis de situation Sirene daté du 24/12/2026, dont le texte a été transmis par le relais local ; l'outil de consultation n'a pas pu extraire lui-même le texte du PDF. L'avis donne la dénomination « AGENCE NATIONALE DU SPORT », le SIREN 130 025 281, la catégorie 7410 et un siège à Ivry-sur-Seine. L'API Recherche d'entreprises concorde et indique une unité active. La page de l'Annuaire des entreprises s'est affichée vide à la consultation et n'est donc pas citée.
- **annee_creation** : le ministère chargé des sports date la naissance de l'Agence du 24 avril 2019. L'API Recherche d'entreprises donne le 20 avril 2019 comme date de création de l'unité.
- **texte_fondateur** : l'intitulé de la loi est lu en note de bas de page (note 15) du rapport du Sénat. La note 16 du même rapport cite aussi l'arrêté du 20 avril 2019 portant approbation de la convention constitutive du groupement. L'annuaire de l'administration renvoie, pour la convention constitutive, à un texte d'identifiant JORFTEXT000039184962, qui n'a pas été lu.
- **texte_fondateur_url** : laissé vide. Légifrance a répondu par une erreur 403, et le texte de la loi n'a pas été lu dans les données ouvertes de la DILA.
- **tutelle** : la page de présentation de l'Agence la désigne comme opérateur du ministère chargé des sports, et l'annonce du ministère la dit rattachée à ce ministère. Le rapport du Sénat cite par ailleurs une recommandation de la Cour des comptes (2022) visant à réaffirmer la tutelle stratégique de la direction chargée des sports sur l'Agence.
