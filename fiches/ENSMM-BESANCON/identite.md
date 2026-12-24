---
entite: ENSMM-BESANCON
bloc: identite
nom_officiel: École nationale supérieure de mécanique et des microtechniques
sigle: SUPMICROTECH-ENSMM
siren: 192500825
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), école extérieure aux universités
tutelle:
  - Ministère en charge de l'enseignement supérieur et de la recherche
texte_fondateur: Décret n° 2018-285 du 18 avril 2018 relatif à l'Ecole nationale supérieure de mécanique et des microtechniques, art. 1 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050696380
annee_creation:
siege: Besançon
site_officiel: https://www.supmicrotech.fr/
perimetre: doublon
perimetre_motif: Même établissement (SIREN 192500825) que la ligne SUPMICROTECHENSMM de la liste, issue de l'annuaire de l'administration.
rattachement: SUPMICROTECHENSMM
sources:
  - nom_officiel, statut_juridique, texte_fondateur, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050696380
  - nom_officiel, statut_juridique: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054870622
  - nom_officiel, sigle, siege, site_officiel, perimetre, rattachement: https://lannuaire.service-public.gouv.fr/gouvernement/6a72eda0-e4ff-41e9-ad11-8b48a94ba784
  - nom_officiel, sigle, siege, site_officiel, perimetre, rattachement: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%226a72eda0-e4ff-41e9-ad11-8b48a94ba784%22&limit=1
  - tutelle, statut_juridique: https://www.hceres.fr/sites/default/files/media/publications/rapports_evaluations/pdf/C2023-EV-0250082D-DEE-ETAB230023627-RD.pdf
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/192500825
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=192500825
  - siren, categorie_juridique, nom_officiel, siege, perimetre, rattachement: https://api-avis-situation-sirene.insee.fr/identification/pdf/19250082500026
  - siren, perimetre, rattachement: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D192500825
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **perimetre, rattachement** : la ligne SUPMICROTECHENSMM de la liste, issue de l'annuaire de l'administration, désigne la même école. Sirene ne connaît qu'une unité de ce nom, SIREN 192500825, à Besançon ; c'est le SIREN de la fiche SUPMICROTECHENSMM et celui de l'opérateur dans le PLF 2027. La liste des ODAC 2023 écrit « école nationale supérieure de mécanique et de microtechnique de Besançon ».
- **texte_fondateur** : décret n° 2018-285 du 18 avril 2018, article 1 (LEGIARTI000050696380, en vigueur depuis le 1er décembre 2024). Il fixe le statut actuel d'une école déjà existante.
- **annee_creation** : laissée vide comme dans la fiche SUPMICROTECHENSMM, qui détaille la divergence : 1902 pour le laboratoire d'origine, 1980 pour le nom actuel selon le rapport du Hcéres de 2023 (p. 5 du PDF), 2018 pour le statut.
- **tutelle** : même rapport du Hcéres (p. 5 du PDF).
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel » (avis de situation, p. 1). Sirene donne le 2 mai 1970 comme début d'activité ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
