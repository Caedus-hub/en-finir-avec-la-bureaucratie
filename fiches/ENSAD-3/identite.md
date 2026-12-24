---
entite: ENSAD-3
bloc: identite
nom_officiel: École nationale supérieure d'art et de design de Nancy
sigle: Ensad
siren: 180092371
categorie_juridique: 7384
statut_juridique: Établissement public national à caractère administratif
tutelle:
  - Ministre chargé de la culture
texte_fondateur: Décret n° 2002-1517 du 23 décembre 2002 transformant l'Ecole nationale supérieure d'art de Nancy en établissement public national et portant statut de cet établissement, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000005633735
annee_creation: 2002
siege: Nancy
site_officiel: https://ensad-nancy.eu/
perimetre: inclus
perimetre_motif: Établissement public administratif national, inscrit sur la liste des établissements d'enseignement public des arts plastiques à la charge de l'État (code de l'éducation, art. D. 211-13-1) et parmi les opérateurs de l'État du PLF 2027 (programme 361).
rattachement:
sources:
  - nom_officiel, statut_juridique, tutelle, texte_fondateur, annee_creation, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000038316468
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000005633735
  - perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048441227
  - sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/aee60eae-5e41-4e4d-9355-ace32df25f08
  - sigle, siren, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22aee60eae-5e41-4e4d-9355-ace32df25f08%22&limit=1
  - nom_officiel: https://ensad-nancy.eu/
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18009237100020
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=180092371
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/180092371
  - siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D180092371
---

## Notes

- **texte_fondateur** : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 2002-1517 du 23 décembre 2002, publié au Journal officiel du 27 décembre 2002 (JORFTEXT000000417684), version consolidée LEGITEXT000005633735, article 1er (LEGIARTI000038316468) : « L'Ecole nationale supérieure d'art et de design de Nancy est un établissement public national à caractère administratif, placé sous la tutelle du ministre chargé de la culture. Son siège est à Nancy. »
- **nom_officiel** : nom donné par l'article 1er en vigueur du décret (version issue du décret n° 2019-240 du 27 mars 2019, JORFTEXT000038284237), par Sirene et par le site de l'école. L'intitulé du décret, l'article D. 211-13-1 du code de l'éducation et le PLF 2027 emploient encore « Ecole nationale supérieure d'art de Nancy ». L'annuaire écrit « École nationale supérieure d'art et de design - Nancy ».
- **sigle** : « Ensad » selon l'annuaire, « ENSAD » selon Sirene. Le même sigle sert à l'École nationale supérieure des arts décoratifs et à l'école de Limoges.
- **annee_creation** : 2002, année du décret qui transforme l'école en établissement public national ; ses dispositions prennent effet le 1er janvier 2003 (article 29, LEGIARTI000006550688). L'école existait auparavant sans ce statut ; la date de sa première création n'a pas été trouvée dans les textes lus. Sirene donne le 1er janvier 2003 comme date de début d'activité, date d'effet du décret.
- **statut_juridique, tutelle** : article 1er du décret, version en vigueur depuis le 30 mars 2019. L'article 2 (LEGIARTI000038316465) la qualifie d'établissement d'enseignement supérieur.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : l'article D. 211-13-1 du code de l'éducation (LEGIARTI000048441227, en vigueur depuis le 22 novembre 2023) cite « Ecole nationale supérieure d'art de Nancy ». Le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN 180092371, sous le libellé « ECOLE NATIONALE SUPERIEURE D'ART DE NANCY », statut « EPA », catégorie « Ecoles d'art en Région », programme 361, ministère « Culture ». Cette catégorie a sa propre fiche (ECOLESRE). L'établissement ne figure pas sous un autre identifiant de la liste.
