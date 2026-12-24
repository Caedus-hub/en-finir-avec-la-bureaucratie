---
entite: ENSAL-AUBUSSON
bloc: identite
nom_officiel: École nationale supérieure d'art et de design de Limoges
sigle: Ensad
siren: 180092397
categorie_juridique: 7384
statut_juridique: Établissement public national à caractère administratif
tutelle:
  - Ministre chargé de la culture
texte_fondateur: Décret n° 2002-1516 du 23 décembre 2002 transformant l'Ecole nationale supérieure d'art et de design de Limoges en établissement public national et portant statut de cet établissement, art. 2
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000048441156
annee_creation: 2002
siege: Limoges
site_officiel: https://www.ensa-limoges.fr/
perimetre: doublon
perimetre_motif: La ligne porte l'ancien nom de l'École nationale supérieure d'art et de design de Limoges, déjà présente sous l'identifiant ENSAD-2 et identifiée par le SIREN 180092397.
rattachement: ENSAD-2
sources:
  - nom_officiel, statut_juridique, tutelle, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000048441154
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000048441156
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000048431060
  - sigle, siege, site_officiel, rattachement: https://lannuaire.service-public.gouv.fr/gouvernement/c3813983-7926-4f92-b3e1-92814ded748b
  - sigle, siren, siege, site_officiel, rattachement: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22c3813983-7926-4f92-b3e1-92814ded748b%22&limit=1
  - siren, perimetre, rattachement: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D180092397
  - nom_officiel, sigle, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18009239700017
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=180092397
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/180092397
---

## Notes

- **perimetre, rattachement** : le décret n° 2023-1066 du 20 novembre 2023 (JORFTEXT000048431060, art. 1er) a remplacé le nom « Ecole nationale supérieure d'art de Limoges-Aubusson », celui de la ligne ENSAL-AUBUSSON, par « Ecole nationale supérieure d'art et de design de Limoges ». Le PLF 2027 emploie encore l'ancien nom pour le SIREN 180092397, que l'annuaire de l'administration donne à la page de l'école, d'où vient la ligne ENSAD-2. La fiche complète est ENSAD-2.
- **texte_fondateur, annee_creation** : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 2002-1516 du 23 décembre 2002 (LEGITEXT000048441156), article 2 (LEGIARTI000048441154) ; 2002 est l'année du décret qui transforme l'école en établissement public national. Sirene donne le 1er janvier 2003 comme début d'activité.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
