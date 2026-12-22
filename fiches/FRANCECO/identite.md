---
entite: FRANCECO
bloc: identite
nom_officiel: France compétences
sigle:
siren: 130024565
categorie_juridique: 7389
statut_juridique: Établissement public national à caractère administratif
tutelle:
  - Ministre chargé de la formation professionnelle
texte_fondateur: Code du travail, article R. 6123-5
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000038042975/2026-04-10
annee_creation: 2019
siege: Courbevoie
site_officiel: https://www.francecompetences.fr/
perimetre: inclus
perimetre_motif: Le PLF 2027 identifie France compétences comme opérateur de l’État du programme 103 « Accompagnement des mutations économiques et développement de l’emploi ».
rattachement:
sources:
  - nom_officiel, statut_juridique, tutelle, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000038042975/2026-04-10
  - annee_creation, site_officiel: https://www.francecompetences.fr/offres-demplois/
  - statut_juridique, annee_creation: https://api-avis-situation-sirene.insee.fr/identification/pdf/13002456500025
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13002456500025
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=130024565
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130024565
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-liste-d-operateurs-par-programme-et-ministere/
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130024565
---

## Notes

- Le PLF 2027 indique « sui generis » dans la colonne statut. La fiche retient la qualification explicite de l’article R. 6123-5 du code du travail, confirmée par Sirene.
- France compétences date sa création du 1er janvier 2019, en application de la loi du 5 septembre 2018.
- L’avis Sirene du siège (p. 1) confirme le SIREN, la catégorie juridique et la commune. L’Annuaire des entreprises n’a pas affiché la fiche lors de la consultation automatisée.
