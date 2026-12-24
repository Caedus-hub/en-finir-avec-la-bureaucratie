---
entite: ENSAM-VALLEE
bloc: identite
nom_officiel: École nationale supérieure d'architecture de Paris-Est
sigle: Ensa
siren: 199322306
categorie_juridique: 7384
statut_juridique: Établissement d'enseignement supérieur et de recherche, constitué sous la forme d'établissement public administratif
tutelle:
  - Ministre chargé de l'architecture
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 98-723 du 18 août 1998 relatif à la création de l'école d'architecture de Marne-la-Vallée ; Code de l'éducation, art. R. 752-2 et D. 752-5 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006544059
annee_creation: 1998
siege: Champs-sur-Marne
site_officiel: https://paris-est.archi.fr/
perimetre: doublon
perimetre_motif: La ligne porte l'ancien nom de l'école aujourd'hui dénommée École nationale supérieure d'architecture de Paris-Est, déjà présente sous l'identifiant ENSA-3 et identifiée par le SIREN 199322306.
rattachement: ENSA-3
sources:
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000018049356
  - nom_officiel, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051115102
  - statut_juridique, tutelle, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000036614885
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006544059
  - perimetre: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000786626
  - perimetre, rattachement: https://lannuaire.service-public.gouv.fr/gouvernement/c1b9c4d2-1a83-4405-9f3d-4b8ff4a7692f
  - sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/c1b9c4d2-1a83-4405-9f3d-4b8ff4a7692f
  - sigle, siren, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22c1b9c4d2-1a83-4405-9f3d-4b8ff4a7692f%22&limit=1
  - siren, perimetre, rattachement: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D199322306
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19932230600028
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=199322306
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/199322306
---

## Notes

- **perimetre, rattachement** : l'annuaire de l'administration donne à la page de l'école Paris-Est, d'où vient la ligne ENSA-3, le SIREN 199322306. Ce SIREN se lit dans les données ouvertes de l'annuaire. Le PLF 2027 désigne ce même SIREN par l'ancien nom, « ECOLE NATIONALE SUPERIEURE D ARCHITECTURE DE MARNE-VALLEE ». Le décret n° 2005-1113 du 30 août 2005 (JORFTEXT000000786626) nommait l'école « Ecole nationale supérieure d'architecture de Marne-la-Vallée » ; l'article D. 752-5 du code de l'éducation (13°) la nomme « Paris-Est ». La fiche complète est ENSA-3.
- **texte_fondateur, annee_creation** : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 98-723 du 18 août 1998, article 1er (LEGIARTI000006544059), qui crée l'école d'architecture de Marne-la-Vallée ; il est repris dans les visas de l'arrêté du 24 janvier 2008 (JORFTEXT000018049356). Statut actuel : code de l'éducation, articles R. 752-2 (LEGIARTI000036614885) et D. 752-5 (LEGIARTI000051115102).
- **statut_juridique, tutelle** : article R. 752-2 du code de l'éducation : « établissements d'enseignement supérieur et de recherche, constitués sous la forme d'établissement public administratif », « placés sous la tutelle conjointe » du ministre chargé de l'architecture et du ministre chargé de l'enseignement supérieur.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
