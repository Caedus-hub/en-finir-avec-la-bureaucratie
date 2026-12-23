---
entite: BORDEAUXSCIENCESAGRO
bloc: identite
nom_officiel: École nationale supérieure des sciences agronomiques de Bordeaux Aquitaine
sigle: Bordeaux Sciences Agro
siren: 193302031
categorie_juridique: 7384
statut_juridique: Établissement public à caractère administratif, établissement d'enseignement supérieur agricole public
tutelle:
  - Ministère chargé de l'Agriculture
texte_fondateur: Décret n° 63-637 du 28 juin 1963 créant l'Ecole nationale d'ingénieurs des travaux agricoles de Bordeaux (création, abrogé) ; Code rural et de la pêche maritime, art. D. 812-1, 11° et R. 812-2 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054060176
annee_creation: 1963
siege: Gradignan
site_officiel: https://www.agro-bordeaux.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur agricole, inscrit à l'article D. 812-1, 11° du code rural et de la pêche maritime et parmi les opérateurs de l'État du PLF 2027 (programme 142).
rattachement:
sources:
  - sigle, tutelle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/55869d8b-65ba-4c51-bb5e-059b439c7176
  - sigle, tutelle, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%2255869d8b-65ba-4c51-bb5e-059b439c7176%22&limit=1
  - nom_officiel, sigle, texte_fondateur, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054060176
  - statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000039740435
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000869934
  - nom_officiel, sigle, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000024893007
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/193302031
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=193302031
  - siren, categorie_juridique, nom_officiel, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19330203100011
  - statut_juridique, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D193302031
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Création : décret n° 63-637 du 28 juin 1963 (JORFTEXT000000869934, Journal officiel du 4 juillet 1963), dont la base JORF ne donne qu'un résumé : « créant l'Ecole nationale d'ingénieurs des travaux agricoles de Bordeaux ». Le décret n° 2011-1706 du 30 novembre 2011 (JORFTEXT000024893007) l'a abrogé (art. 2) et a donné à l'école son nom actuel (art. 1er). Statut actuel : code rural et de la pêche maritime, article D. 812-1, 11° (LEGIARTI000054060176, en vigueur depuis le 11 mai 2026) et article R. 812-2 (LEGIARTI000039740435, en vigueur depuis le 28 décembre 2019).
- **statut_juridique** : l'article R. 812-2 dispose que les établissements d'enseignement supérieur agricole publics, à l'exception de ceux des 1° à 6° de l'article D. 812-1, « sont des établissements publics à caractère administratif » ; l'école est au 11°. Le PLF 2027 indique aussi le statut « EPA ». Sirene la classe en 7384, « Autre établissement public national d'enseignement ».
- **nom_officiel** : nom donné par l'article D. 812-1 et par le décret de 2011. L'annuaire de l'administration écrit « École nationale des sciences agronomiques de Bordeaux ».
- **sigle** : « Bordeaux Sciences Agro » est la dénomination abrégée donnée par l'article D. 812-1 et par l'annuaire.
- **tutelle** : l'annuaire indique « sous tutelle du ministère chargé de l'Agriculture ». L'article D. 812-1 range l'école dans l'enseignement supérieur agricole public « relevant du ministre chargé de l'agriculture ».
- **annee_creation** : 1963, année du décret de création. L'annuaire et le site de l'école donnent 1962. Sirene donne le 10 janvier 1967 comme début d'activité ; cette date n'est pas reprise.
- **siren, categorie_juridique** : unité active dans Sirene. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, catégorie « Ecoles d'enseignement supérieur agricole et vétérinaire », programme 142. La catégorie a sa propre fiche (EESAV) ; l'établissement ne figure pas sous un autre identifiant de la liste.
