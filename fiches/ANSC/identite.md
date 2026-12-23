---
entite: ANSC
bloc: identite
nom_officiel: Agence du numérique de la sécurité civile
sigle: ANSC
siren: 130024417
categorie_juridique: 7389
statut_juridique: Établissement public administratif de l'État
tutelle:
  - Ministre en charge de la sécurité civile
texte_fondateur: Décret n° 2018-856 du 8 octobre 2018 portant création de l'Agence du numérique de la sécurité civile, article 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000037476715
annee_creation: 2018
siege: Paris
site_officiel: https://ansc.interieur.gouv.fr
perimetre: inclus
perimetre_motif: L’ANSC figure parmi les opérateurs de l’État du programme 161 « Sécurité civile » au PLF 2027.
rattachement:
sources:
  - nom_officiel, sigle, siren, siege, site_officiel, statut_juridique, tutelle: https://lannuaire.service-public.gouv.fr/gouvernement/1ff9c0dd-252f-42c8-8650-2f42945e8b84
  - nom_officiel, statut_juridique, tutelle, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000037476715
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13002441700029
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=agence%20numerique%20securite%20civile
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130024417
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-liste-d-operateurs-par-programme-et-ministere/
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130024417
---

## Notes

- nom_officiel : le libellé budgétaire du PLF 2027 ajoute « nationale ». Le décret de création, l’Annuaire de l’administration et Sirene concordent sur le nom sans cet adjectif. Le SIREN permet de rapprocher les deux libellés.
- annee_creation : le décret est entré en vigueur le 1er novembre 2018, date de début d’activité dans Sirene.
- L’avis de situation Sirene du siège (p. 1) confirme le SIREN, le code de catégorie juridique et la commune. L’Annuaire des entreprises n’a pas affiché la fiche dans la réponse automatique.
