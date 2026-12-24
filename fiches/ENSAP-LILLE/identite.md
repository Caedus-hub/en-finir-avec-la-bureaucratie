---
entite: ENSAP-LILLE
bloc: identite
nom_officiel: École nationale supérieure d'architecture et de paysage de Lille
sigle: Ensa
siren: 195903372
categorie_juridique: 7384
statut_juridique: Établissement d'enseignement supérieur et de recherche, constitué sous la forme d'établissement public administratif
tutelle:
  - Ministre chargé de l'architecture
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 79-1080 du 10 décembre 1979 érigeant l'unité pédagogique d'architecture de Lille en établissement public administratif ; Code de l'éducation, art. R. 752-2 et D. 752-5 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000519108
annee_creation: 1979
siege: Villeneuve-d'Ascq
site_officiel: https://www.lille.archi.fr/
perimetre: doublon
perimetre_motif: La ligne de la liste des ODAC et la ligne ENSA-9, issue de l'annuaire de l'administration, désignent la même école, identifiée par le SIREN 195903372.
rattachement: ENSA-9
sources:
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000018049356
  - nom_officiel, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051115102
  - statut_juridique, tutelle, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000036614885
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000519108
  - perimetre, rattachement: https://lannuaire.service-public.gouv.fr/gouvernement/9066b016-122d-49d8-bda7-5ccdee9d5f0e
  - sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/9066b016-122d-49d8-bda7-5ccdee9d5f0e
  - sigle, siren, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%229066b016-122d-49d8-bda7-5ccdee9d5f0e%22&limit=1
  - siren, perimetre, rattachement: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D195903372
  - nom_officiel, sigle, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19590337200017
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=195903372
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/195903372
---

## Notes

- **perimetre, rattachement** : l'annuaire de l'administration donne à la page de l'école, d'où vient la ligne ENSA-9, le SIREN 195903372. Le PLF 2027 et Sirene donnent à ce même SIREN la dénomination « Ecole nationale supérieure d'architecture et de paysage de Lille », celle de la ligne ENSAP-LILLE. Le SIREN de la page de l'annuaire se lit dans ses données ouvertes. Une seule école d'architecture de Lille figure à l'article D. 752-5 du code de l'éducation (5°). La fiche complète est ENSA-9.
- **texte_fondateur, annee_creation** : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 79-1080 du 10 décembre 1979 (JORFTEXT000000519108), qui érige l'école en établissement public administratif ; il est repris dans les visas de l'arrêté du 24 janvier 2008 (JORFTEXT000018049356). Statut actuel : code de l'éducation, articles R. 752-2 (LEGIARTI000036614885) et D. 752-5 (LEGIARTI000051115102).
- **statut_juridique, tutelle** : article R. 752-2 du code de l'éducation : « établissements d'enseignement supérieur et de recherche, constitués sous la forme d'établissement public administratif », « placés sous la tutelle conjointe » du ministre chargé de l'architecture et du ministre chargé de l'enseignement supérieur.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
