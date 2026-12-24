---
entite: ENSB
bloc: identite
nom_officiel: École nationale supérieure d'art de Bourges
sigle: 
siren: 180092389
categorie_juridique: 7384
statut_juridique: Établissement public national à caractère administratif
tutelle:
  - Ministre chargé de la culture
texte_fondateur: Décret n° 2002-1514 du 23 décembre 2002 transformant l'Ecole nationale supérieure d'art de Bourges en établissement public national et portant statut de cet établissement, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000005633732
annee_creation: 2002
siege: Bourges
site_officiel: https://www.ensa-bourges.fr/index.php/fr/
perimetre: inclus
perimetre_motif: Établissement public administratif national, inscrit sur la liste des établissements d'enseignement public des arts plastiques à la charge de l'État (code de l'éducation, art. D. 211-13-1) et parmi les opérateurs de l'État du PLF 2027 (programme 361).
rattachement:
sources:
  - nom_officiel, statut_juridique, tutelle, texte_fondateur, annee_creation, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006550548
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000005633732
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048441227
  - siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/0ece10b0-54db-4cdc-8d9e-b5413fb551d3
  - siren, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%220ece10b0-54db-4cdc-8d9e-b5413fb551d3%22&limit=1
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18009238900014
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=180092389
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/180092389
  - siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D180092389
---

## Notes

- **texte_fondateur** : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 2002-1514 du 23 décembre 2002, publié au Journal officiel du 27 décembre 2002 (JORFTEXT000000783047), version consolidée LEGITEXT000005633732, article 1er (LEGIARTI000006550548) : « L'Ecole nationale supérieure d'art de Bourges est un établissement public national à caractère administratif », placé sous la tutelle du ministre chargé de la culture ; « Son siège est à Bourges. »
- **nom_officiel** : nom donné par le décret, l'article D. 211-13-1 du code de l'éducation, l'annuaire, Sirene et le PLF 2027.
- **sigle** : champ laissé vide : ni le décret, ni l'annuaire, ni Sirene ne donnent de sigle. Le site de l'école emploie « Ensa Bourges ».
- **annee_creation** : 2002, année du décret qui transforme l'école en établissement public national ; ses dispositions prennent effet le 1er janvier 2003 (article 30, LEGIARTI000006550580). L'école existait auparavant sans ce statut : l'article 29 (LEGIARTI000006550579) abroge « le décret du 7 octobre 1881 portant création de l'Ecole nationale des beaux-arts de Bourges ». Sirene donne le 1er janvier 2003 comme date de début d'activité, date d'effet du décret.
- **statut_juridique, tutelle** : article 1er du décret, en vigueur depuis le 1er janvier 2003. L'article 2 (LEGIARTI000006550549) la qualifie d'établissement d'enseignement supérieur.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : l'article D. 211-13-1 du code de l'éducation (LEGIARTI000048441227, en vigueur depuis le 22 novembre 2023) cite « Ecole nationale supérieure d'art de Bourges ». Le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN 180092389, sous le libellé « ECOLE NATIONALE SUPERIEURE D'ART DE BOURGES », statut « EPA », catégorie « Ecoles d'art en Région », programme 361, ministère « Culture ». Cette catégorie a sa propre fiche (ECOLESRE). L'établissement ne figure pas sous un autre identifiant de la liste.
