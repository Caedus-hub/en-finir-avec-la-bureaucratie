---
entite: ENSPC
bloc: identite
nom_officiel: École nationale supérieure d'art de Cergy
sigle: ENSAPC
siren: 180092405
categorie_juridique: 7384
statut_juridique: Établissement public national à caractère administratif
tutelle:
  - Ministre chargé de la culture
texte_fondateur: Décret n° 2002-1515 du 23 décembre 2002 transformant l'Ecole nationale supérieure d'art de Cergy en établissement public national et portant statut de cet établissement, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000005633733
annee_creation: 2002
siege: Cergy
site_officiel: https://www.ensapc.fr/fr/
perimetre: inclus
perimetre_motif: Établissement public administratif national, inscrit sur la liste des établissements d'enseignement public des arts plastiques à la charge de l'État (code de l'éducation, art. D. 211-13-1) et parmi les opérateurs de l'État du PLF 2027 (programme 361).
rattachement:
sources:
  - nom_officiel, statut_juridique, tutelle, texte_fondateur, annee_creation, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006550593
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000005633733
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048441227
  - site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/5aec34da-5319-4101-8299-a76e4cc4075d
  - siren, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%225aec34da-5319-4101-8299-a76e4cc4075d%22&limit=1
  - sigle, siege: https://www.ensapc.fr/fr/
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18009240500026
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=180092405
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/180092405
  - siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D180092405
---

## Notes

- **texte_fondateur** : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 2002-1515 du 23 décembre 2002, publié au Journal officiel du 27 décembre 2002 (JORFTEXT000000234352), version consolidée LEGITEXT000005633733, article 1er (LEGIARTI000006550593) : « L'Ecole nationale supérieure d'art de Cergy est un établissement public national à caractère administratif, placé sous la tutelle du ministre chargé de la culture. Son siège est à Cergy (Val-d'Oise). »
- **nom_officiel** : nom donné par le décret en vigueur, l'article D. 211-13-1 du code de l'éducation, Sirene et le PLF 2027. L'annuaire écrit « École nationale supérieure d'art de Paris-Cergy » et le site de l'école « École nationale supérieure d'arts de Paris-Cergy ».
- **sigle** : « ENSAPC », sigle employé par le site de l'école ; il correspond au nom d'usage « Paris-Cergy ». Ni le décret, ni Sirene ne donnent de sigle.
- **annee_creation** : 2002, année du décret qui transforme l'école en établissement public national ; ses dispositions prennent effet le 1er janvier 2003 (article 30, LEGIARTI000006550622). L'école existait auparavant sans ce statut : l'article 29 (LEGIARTI000006550621) abroge « le décret du 28 août 1975 portant création d'une école nationale d'art à Cergy-Pontoise ». Sirene donne le 1er janvier 2003 comme date de début d'activité, date d'effet du décret.
- **statut_juridique, tutelle** : article 1er du décret, en vigueur depuis le 1er janvier 2003. L'article 2 (LEGIARTI000006550594) la qualifie d'établissement d'enseignement supérieur.
- **siege** : Cergy selon le décret et Sirene. L'annuaire écrit « Cergy-Pontoise » et donne l'adresse 2 rue des Italiens, comme le site de l'école ; Sirene donne le 1 parc François-Mitterrand, à Cergy. L'annuaire porte encore un ancien numéro SIRET de l'établissement.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : l'article D. 211-13-1 du code de l'éducation (LEGIARTI000048441227, en vigueur depuis le 22 novembre 2023) cite « Ecole nationale supérieure d'art de Cergy ». Le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN 180092405, sous le libellé « ECOLE NATIONALE SUPERIEURE D'ART DE CERGY », statut « EPA », catégorie « Ecoles d'art en Région », programme 361, ministère « Culture ». Cette catégorie a sa propre fiche (ECOLESRE). L'établissement ne figure pas sous un autre identifiant de la liste.
