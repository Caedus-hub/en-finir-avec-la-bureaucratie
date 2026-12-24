---
entite: ENSVA
bloc: identite
nom_officiel: Villa Arson
sigle: 
siren: 190608364
categorie_juridique: 7384
statut_juridique: Établissement public national à caractère administratif
tutelle:
  - Ministre de la culture
texte_fondateur: Décret n° 2002-1518 du 23 décembre 2002 transformant l'école pilote internationale d'art et de recherche de la Villa Arson en établissement public national et portant statut de cet établissement intitulé Villa Arson, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000005633736
annee_creation: 2002
siege: Nice
site_officiel: https://villa-arson.fr/
perimetre: inclus
perimetre_motif: Établissement public administratif national, inscrit sur la liste des établissements d'enseignement public des arts plastiques à la charge de l'État (code de l'éducation, art. D. 211-13-1) et parmi les opérateurs de l'État du PLF 2027 (programme 361).
rattachement:
sources:
  - nom_officiel, statut_juridique, tutelle, texte_fondateur, annee_creation, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006550692
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000005633736
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048441227
  - siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/88c5cf16-4493-4d0a-a2de-4b8df31e8e00
  - siren, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%2288c5cf16-4493-4d0a-a2de-4b8df31e8e00%22&limit=1
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19060836400013
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=190608364
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/190608364
  - siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D190608364
---

## Notes

- **texte_fondateur** : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 2002-1518 du 23 décembre 2002, publié au Journal officiel du 27 décembre 2002 (JORFTEXT000000417685), version consolidée LEGITEXT000005633736, article 1er (LEGIARTI000006550692) : « Il est créé un établissement public national à caractère administratif, placé sous la tutelle du ministre de la culture, dénommé Villa Arson. Son siège est à Nice. »
- **nom_officiel** : « Villa Arson », nom donné par l'article 1er du décret et par l'article D. 211-13-1 du code de l'éducation. L'annuaire de l'administration écrit « École nationale supérieure d'art Villa Arson de Nice » ; Sirene et le PLF 2027 écrivent « EPA VILLA ARSON ».
- **sigle** : champ laissé vide : ni le décret, ni l'annuaire, ni Sirene ne donnent de sigle.
- **annee_creation** : 2002, année du décret, dont l'article 1er dispose « Il est créé un établissement public national » ; ses dispositions prennent effet le 1er janvier 2003 (article 30, LEGIARTI000006550721). L'établissement prend la suite de l'école pilote internationale d'art et de recherche de la Villa Arson, créée par le décret n° 86-579 du 14 mars 1986 (JORFTEXT000000332728), abrogé par l'article 29. Sirene donne le 1er janvier 1982 comme date de début d'activité ; cette date n'est pas reprise.
- **statut_juridique, tutelle** : article 1er du décret. Selon l'article 2 en vigueur (LEGIARTI000038861333, issu du décret n° 2019-785 du 25 juillet 2019), la Villa Arson est « un établissement d'enseignement supérieur associé à un centre d'art contemporain » et un établissement-composante d'Université Côte d'Azur ; elle garde son SIREN.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : l'article D. 211-13-1 du code de l'éducation (LEGIARTI000048441227, en vigueur depuis le 22 novembre 2023) cite « Villa Arson (Nice) ». Le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN 190608364, sous le libellé « EPA VILLA ARSON », statut « EPA », catégorie « Ecoles d'art en Région », programme 361, ministère « Culture ». Cette catégorie a sa propre fiche (ECOLESRE). L'établissement ne figure pas sous un autre identifiant de la liste.
