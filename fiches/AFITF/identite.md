---
entite: AFITF
bloc: identite
nom_officiel: Agence de financement des infrastructures de transport de France
sigle: AFITFRANCE
siren: 180092553
categorie_juridique: 7389
statut_juridique: Établissement public national à caractère administratif
tutelle:
  - Ministre chargé des transports
texte_fondateur: Décret n° 2004-1317 du 26 novembre 2004 relatif à l’Agence de financement des infrastructures de transport de France, article 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000805719
annee_creation: 2004
siege: Puteaux
site_officiel: https://www.afit-france.fr/
perimetre: inclus
perimetre_motif: Le PLF 2027 classe l’agence parmi les opérateurs de l’État du programme 203 « Infrastructures et services de transports ».
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000805719
  - statut_juridique, tutelle: https://www.legifrance.gouv.fr/codes/id/LEGISCTA000028996963
  - sigle: https://api-avis-situation-sirene.insee.fr/identification/pdf/18009255300049
  - site_officiel: https://www.afit-france.fr/
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18009255300049
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=180092553
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/180092553
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-liste-d-operateurs-par-programme-et-ministere/
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D180092553
---

## Notes

- Le champ sigle reprend AFITFRANCE, enregistré dans Sirene. L’agence écrit « AFIT France » sur son site et le PLF emploie « AFITF » pour le même SIREN.
- Le décret de 2004 crée l’agence. Son statut et sa tutelle figurent désormais dans le code des transports, article R. 1512-12.
- L’avis Sirene du siège (p. 1) confirme le SIREN, la catégorie juridique et la commune. L’Annuaire des entreprises n’a pas affiché la fiche lors de la consultation automatisée.
