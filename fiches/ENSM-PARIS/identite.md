---
entite: ENSM-PARIS
bloc: identite
nom_officiel: École nationale supérieure des mines de Paris
sigle: Mines Paris
siren: 197534936
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel constitué sous la forme d'un grand établissement
tutelle:
  - Ministre chargé de l'industrie
texte_fondateur: Décret n° 91-1033 du 8 octobre 1991 relatif à l'Ecole nationale supérieure des mines de Paris (Mines Paris)
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000039633468
annee_creation: 1783
siege: Paris
site_officiel: https://www.minesparis.psl.eu/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur (décret n° 2019-1371 du 16 décembre 2019, art. 3), inscrit parmi les opérateurs de l'État du PLF 2027 (programme 192).
rattachement:
sources:
  - nom_officiel, sigle, statut_juridique, tutelle, perimetre: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000039630764
  - nom_officiel, sigle, texte_fondateur: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000039633468
  - nom_officiel, sigle, siren, statut_juridique, texte_fondateur, siege: https://www.minesparis.psl.eu/mentions-legales/
  - annee_creation: https://www.minesparis.psl.eu/en/mines-paris-psl/our-history/
  - siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/60e842f7-1003-4538-822b-c8926c2b6d88
  - siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%2260e842f7-1003-4538-822b-c8926c2b6d88%22&limit=1
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/197534936
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=197534936
  - siren, categorie_juridique, nom_officiel, sigle, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19753493600012
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D197534936
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **texte_fondateur** : décret n° 91-1033 du 8 octobre 1991 (JORFTEXT000000536908, texte consolidé LEGITEXT000039633468). Il fixe le statut d'une école déjà existante. Le premier alinéa de son article 1er a été remplacé par l'article 3 du décret n° 2019-1371 du 16 décembre 2019 (JORFTEXT000039630764), en vigueur depuis le 1er janvier 2020, qui en donne la rédaction : « établissement public à caractère scientifique, culturel et professionnel constitué sous la forme d'un grand établissement au sens de l'article L. 717-1 du code de l'éducation. L'école est placée sous la tutelle du ministre chargé de l'industrie. »
- **statut_juridique, tutelle** : même article 3 du décret de 2019. La version consolidée de l'article 1er n'a pas été retrouvée dans les données lues. L'école était auparavant un établissement public national à caractère administratif. Elle n'est pas citée à l'article D. 711-3 du code de l'éducation, qui liste des grands établissements.
- **annee_creation** : 1783, année de fondation donnée par le site de l'école (ordre du roi du 19 mars 1783 fondant l'École royale des mines). Le décret de 1991 organise l'école sans la créer.
- **sigle** : « Mines Paris », nom court donné par le décret et par Sirene. L'annuaire écrit encore « Mines Paristech » et le site « Mines Paris - PSL ».
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel » (avis de situation, p. 1). Sirene donne le 3 janvier 1965 comme début d'activité ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « MINES PARIS TECH », statut « EPSCP », catégorie « Groupe Mines Télécom », programme 192, ministère « Économie, finances et souveraineté industrielle, énergétique et numérique ». L'école ne figure pas sous un autre identifiant de la liste.
