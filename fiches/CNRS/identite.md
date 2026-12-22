---
entite: CNRS
bloc: identite
nom_officiel: Centre national de la recherche scientifique
sigle: CNRS
siren: 180089013
categorie_juridique: 7389
statut_juridique: Établissement public national à caractère scientifique et technologique
tutelle:
  - Ministre chargé de la recherche
texte_fondateur: Code de la recherche, art. R. 322-1 et suivants (issus du décret n° 2023-1321 du 27 décembre 2023)
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048770314
annee_creation: 1939
siege: Paris
site_officiel: https://www.cnrs.fr/fr
perimetre: inclus
perimetre_motif: Opérateur de l'État rattaché au programme 172 « Recherches scientifiques et technologiques pluridisciplinaires », listé dans les emplois des opérateurs du PLF 2027.
rattachement:
sources:
  - nom_officiel, sigle, statut_juridique, tutelle, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048770314
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/180089013
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=centre%20national%20de%20la%20recherche%20scientifique
  - siren, sigle, categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/18008901303720
  - nom_officiel, sigle, statut_juridique, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/35a8a489-89b3-40ea-9838-803dcd5f7d18
  - annee_creation: https://www.cnrs.fr/fr/presse/depuis-80-ans-le-cnrs-batit-de-nouveaux-mondes
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/
---

## Notes

- **texte_fondateur, tutelle, statut_juridique** : Légifrance refuse l'accès automatique (403). Texte lu dans les données ouvertes de la DILA : archive `Freemium_legi_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/LEGI/), code de la recherche (LEGITEXT000006071190), partie réglementaire, livre III, titre II, chapitre II « Centre national de la recherche scientifique (CNRS) », article R. 322-1 (identifiant LEGIARTI000048770314, en vigueur depuis le 1er janvier 2024, créé par le décret n° 2023-1321 du 27 décembre 2023, JORFTEXT000048709359, NOR ESRJ2227040D) : « Le Centre national de la recherche scientifique (CNRS) est un établissement public national à caractère scientifique et technologique. Il est placé sous la tutelle du ministre chargé de la recherche. » Les missions et l'organisation de l'établissement suivent aux articles R. 322-2 et suivants du même chapitre.
- **texte_fondateur** : l'annuaire de l'administration cite encore, sous « Textes de loi et références », le décret « Organisation et fonctionnement du CNRS » (https://www.legifrance.gouv.fr/affichTexte.do?cidTexte=JORFTEXT000000884328). Lu dans la même archive LEGI (LEGITEXT000006063967) : « Décret n° 82-993 du 24 novembre 1982 portant organisation et fonctionnement du Centre national de la recherche scientifique », état ABROGE depuis le 1er janvier 2024, abrogé par le décret n° 2023-1321 du 27 décembre 2023 (art. 9). D'où le choix des articles du code de la recherche qui l'ont remplacé.
- **tutelle** : l'annuaire de l'administration écrit que le CNRS est « placé sous la tutelle des ministères chargé de l'Éducation nationale, de l'Enseignement supérieur, de la Recherche ». La fiche retient la formulation de l'article R. 322-1 du code de la recherche, qui ne nomme que le ministre chargé de la recherche.
- **statut_juridique / categorie_juridique** : Sirene classe l'unité légale en 7389 « Établissement public national à caractère administratif » (avis de situation Sirene, p. 1). L'article L. 311-1 du code de la recherche (LEGIARTI000027748498, lu dans la même archive) précise que « les établissements publics à caractère scientifique et technologique ont un caractère administratif ».
- **annee_creation** : le site du CNRS date la création de l'organisme d'un décret du 19 octobre 1939. Je n'ai pas lu ce décret de 1939 lui-même. Sirene donne le 17 février 1965 comme date de création de l'unité légale : c'est une date d'immatriculation, non reprise ici.
- **siren, categorie_juridique** : lus dans l'API Sirene (SIREN 180089013, nature juridique 7389, état administratif A, siège SIRET 18008901303720, 3 rue Michel-Ange 75016 Paris) et dans l'avis de situation Sirene. La page de l'Annuaire des entreprises a refusé l'accès automatique lors de la rédaction (page de blocage) ; son adresse est formée avec le SIREN lu dans l'API, comme le prévoit le guide.
- **siege** : 3 rue Michel-Ange, 75016 Paris, selon l'annuaire de l'administration et Sirene.
- **perimetre** : le jeu de données « PLF 2027 – emplois des opérateurs » (data.economie.gouv.fr) contient la ligne « CNRS - Centre national de la recherche scientifique », programme 172, mission « Recherche et enseignement supérieur », ministère « Enseignement supérieur, recherche et espace », avec 25 260 emplois sous plafond prévus au PLF 2027.
- L'annuaire de l'administration recense aussi les délégations régionales du CNRS, qui sont des établissements (SIRET) de la même unité légale.
