---
entite: IEP-TOULOUSE
bloc: identite
nom_officiel: Institut d'études politiques de Toulouse
sigle: IEP
siren: 193113867
categorie_juridique: 7384
statut_juridique: Établissement public à caractère administratif doté de la personnalité morale et de l'autonomie financière, établissement-composante de l'Université Toulouse Capitole
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Code de l'éducation, art. D. 741-9
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048388699
annee_creation: 1948
siege: Toulouse
site_officiel: https://www.sciencespo-toulouse.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des instituts d'études politiques du code de l'éducation (art. D. 741-9, 5°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, statut_juridique, tutelle, perimetre, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048388699
  - annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000036921250
  - annee_creation: https://www.sciencespo-toulouse.fr/fr/presentation
  - siege, site_officiel: https://www.sciencespo-toulouse.fr/fr/mentions-legales
  - nom_officiel, siren, siege, site_officiel: https://data.enseignementsup-recherche.gouv.fr/explore/dataset/fr-esr-principaux-etablissements-enseignement-superieur/download/?format=csv&q=193113867
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/193113867
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=193113867
  - sigle, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19311386700025
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D193113867
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Code de l'éducation, article D. 741-9 (LEGIARTI000048388699, en vigueur depuis le 12 novembre 2023), qui donne à l'institut son statut actuel et renvoie, pour ses règles, au décret n° 89-902 du 18 décembre 1989 (LEGITEXT000048388693). L'institut a été créé auparavant par le décret n° 48-780 du 4 mai 1948 (JORFTEXT000000867287), dont la notice porte l'intitulé « portant création de l'institut d'études politiques de l'université de Toulouse » ; le texte lui-même n'est pas dans ces bases.
- **statut_juridique, tutelle** : article D. 741-9 du code de l'éducation, 5° (« Institut d'études politiques de Toulouse, établissement-composante de l'Université Toulouse Capitole »). Le même article dispose que les instituts d'études politiques « sont placés sous la tutelle du ministre chargé de l'enseignement supérieur ».
- **annee_creation** : 1948, année du décret de création : visas de l'arrêté du 16 avril 2018 portant création du comité technique de l'institut (JORFTEXT000036921250) : « Vu le décret n° 48-780 du 4 mai 1948 portant création de l'Institut d'études politiques de l'université de Toulouse ». Le site de l'institut donne la même année. L'institut a reçu ensuite le statut d'établissement public administratif par les décrets n° 89-901 et n° 89-902 du 18 décembre 1989.
- **siege** : Toulouse (21 allée de Brienne) selon l'avis de situation Sirene (p. 1) et les mentions légales du site.
- **sigle** : « IEP », donné par l'avis de situation Sirene (p. 1). Le site emploie le nom d'usage « Sciences Po Toulouse ».
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement », lue dans l'avis de situation (p. 1). Sirene donne le 18 décembre 1989 comme début d'activité ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « INSTITUT D'ETUDES POLITIQUES - TOULOUSE », statut « EPA », catégorie « Autres opérateurs d'enseignement supérieur et de recherche », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre fiche (AOESR) ; l'établissement ne figure pas sous un autre identifiant de la liste.
