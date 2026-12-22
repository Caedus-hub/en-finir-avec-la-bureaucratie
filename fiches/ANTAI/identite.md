---
entite: ANTAI
bloc: identite
nom_officiel: Agence nationale de traitement automatisé des infractions
sigle: ANTAI
siren: 130014541
categorie_juridique: 7389
statut_juridique: Établissement public administratif de l'État
tutelle:
  - Ministre de l'intérieur
texte_fondateur: Décret n° 2011-348 du 29 mars 2011 portant création de l'Agence nationale de traitement automatisé des infractions
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000023791865
annee_creation: 2011
siege: Rennes
site_officiel: https://www.antai.gouv.fr/
perimetre: inclus
perimetre_motif: Le PLF 2027 classe l’ANTAI parmi les opérateurs de l’État au programme 753 de la mission « Contrôle de la circulation et du stationnement routiers ».
rattachement:
sources:
  - nom_officiel, statut_juridique, tutelle, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000023791865
  - nom_officiel, siren, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/4b5e336d-feca-471b-86bd-8634e79e78b0
  - siren, sigle, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13001454100010
  - siren, categorie_juridique, sigle: https://recherche-entreprises.api.gouv.fr/search?q=agence%20nationale%20traitement%20automatise%20infractions
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130014541
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-liste-d-operateurs-par-programme-et-ministere/
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130014541
---

## Notes

- L’article 1er du décret du 29 mars 2011 crée l’agence et fixe son statut et sa tutelle.
- L’avis de situation Sirene (p. 1) donne le sigle, le SIREN, le code 7389 et la commune du siège. L’adresse postale publiée dans l’annuaire de l’administration concerne le service de contestation. L’Annuaire des entreprises n’a pas affiché les données dans la réponse automatique.
