---
entite: ENSD
bloc: identite
nom_officiel: École nationale supérieure d'art de Dijon
sigle: 
siren: 180092413
categorie_juridique: 7384
statut_juridique: Établissement public national à caractère administratif
tutelle:
  - Ministre chargé de la culture
texte_fondateur: Décret n° 2002-1519 du 23 décembre 2002 transformant l'Ecole nationale supérieure d'art de Dijon en établissement public national et portant statut de cet établissement, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000005633737
annee_creation: 2002
siege: Dijon
site_officiel: https://ensa-dijon.fr
perimetre: inclus
perimetre_motif: Établissement public administratif national, inscrit sur la liste des établissements d'enseignement public des arts plastiques à la charge de l'État (code de l'éducation, art. D. 211-13-1) et parmi les opérateurs de l'État du PLF 2027 (programme 361).
rattachement:
sources:
  - nom_officiel, statut_juridique, tutelle, texte_fondateur, annee_creation, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006550725
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000005633737
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048441227
  - siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/57725320-3653-46b0-a3dc-88c88cbd3774
  - siren, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%2257725320-3653-46b0-a3dc-88c88cbd3774%22&limit=1
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18009241300012
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=180092413
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/180092413
  - siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D180092413
---

## Notes

- **texte_fondateur** : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 2002-1519 du 23 décembre 2002, publié au Journal officiel du 27 décembre 2002 (JORFTEXT000000234353), version consolidée LEGITEXT000005633737, article 1er (LEGIARTI000006550725) : « L'Ecole nationale supérieure d'art de Dijon est un établissement public national à caractère administratif, placé sous la tutelle du ministre chargé de la culture. Son siège est à Dijon. »
- **nom_officiel** : nom donné par le décret, l'article D. 211-13-1 du code de l'éducation, l'annuaire, Sirene et le PLF 2027.
- **sigle** : champ laissé vide : ni le décret, ni l'annuaire, ni Sirene ne donnent de sigle.
- **annee_creation** : 2002, année du décret qui transforme l'école en établissement public national ; ses dispositions prennent effet le 1er janvier 2003 (article 29, LEGIARTI000006550753). L'école existait auparavant sans ce statut ; la date de sa première création n'a pas été trouvée dans les textes lus. Sirene donne le 1er janvier 2003 comme date de début d'activité, date d'effet du décret.
- **statut_juridique, tutelle** : article 1er du décret, en vigueur depuis le 1er janvier 2003. Selon l'article 2 en vigueur (LEGIARTI000050744806, issu du décret n° 2024-1157 du 4 décembre 2024), l'école est un établissement d'enseignement supérieur et un établissement-composante de l'Université Bourgogne Europe ; elle garde son SIREN.
- **site_officiel** : adresse donnée par l'annuaire ; le site n'a pas répondu lors de la vérification (délai dépassé) et son contenu n'a pas été lu.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : l'article D. 211-13-1 du code de l'éducation (LEGIARTI000048441227, en vigueur depuis le 22 novembre 2023) cite « Ecole nationale supérieure d'art de Dijon ». Le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN 180092413, sous le libellé « ECOLE NATIONALE SUPERIEURE D'ART DE DIJON », statut « EPA », catégorie « Ecoles d'art en Région », programme 361, ministère « Culture ». Cette catégorie a sa propre fiche (ECOLESRE). L'établissement ne figure pas sous un autre identifiant de la liste.
