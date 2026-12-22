---
entite: EPMQB
bloc: identite
nom_officiel: Etablissement public du musée du quai Branly
sigle: EPMQB
siren: 180092140
categorie_juridique: 7389
statut_juridique: Établissement public national à caractère administratif
tutelle:
  - Ministre chargé de l'enseignement supérieur
  - Ministre chargé de la recherche
  - Ministre chargé de la culture
texte_fondateur: Décret n° 98-1191 du 23 décembre 1998 portant création de l'Etablissement public du musée du quai Branly
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000392795/
annee_creation: 1998
siege: Paris
site_officiel: https://www.quaibranly.fr/fr/
perimetre: doublon
perimetre_motif: La ligne EPMQB du PLF 2027 et la fiche de l’annuaire associée à MQBJC portent le même SIREN 180092140. Le décret de 2016 modifie la dénomination de cet établissement.
rattachement: MQBJC
sources:
  - nom_officiel, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000392795/
  - statut_juridique, tutelle: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000809421/
  - perimetre, rattachement: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000032729699
  - siren, siege, site_officiel, perimetre, rattachement: https://lannuaire.service-public.gouv.fr/gouvernement/bb964aa7-2011-40ea-b54e-64543c567768
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18009214000037
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=180092140
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/180092140
  - nom_officiel, sigle, perimetre, rattachement: https://data.economie.gouv.fr/explore/dataset/plf-2027-liste-d-operateurs-par-programme-et-ministere/
  - nom_officiel, sigle, perimetre, rattachement: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D180092140
---

## Notes

- Le champ nom_officiel reprend la dénomination du décret de création et de la ligne budgétaire EPMQB du programme 175. Le décret n° 2016-818 du 20 juin 2016 a ajouté un nom de personne à cette dénomination. La forme actuelle figure dans l’annuaire et dans Sirene.
- Le rattachement MQBJC correspond dans data/entites.json à l’identifiant DILA bb964aa7-2011-40ea-b54e-64543c567768. Le SIREN de cette page correspond à celui du PLF. Le décret n° 2004-1350 du 9 décembre 2004, article 1er en vigueur, précise le statut et les trois tutelles.
- L’avis Sirene (p. 1) confirme le SIREN, le code 7389 et le siège à Paris. L’Annuaire des entreprises n’a pas affiché les données dans la réponse automatique.
