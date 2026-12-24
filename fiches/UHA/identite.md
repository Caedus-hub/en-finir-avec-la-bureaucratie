---
entite: UHA
bloc: identite
nom_officiel: Université de Haute-Alsace
sigle: UHA
siren: 196811665
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), université
tutelle: introuvable
texte_fondateur: Décret n° 75-912 du 8 octobre 1975 portant création de l'université du Haut-Rhin
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000853574
annee_creation: 1975
siege: Mulhouse
site_officiel: http://www.uha.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des universités du code de l'éducation (art. D. 711-1, 41°, « Mulhouse ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/7ef60b5d-8466-4793-a8e1-ba11e0424094
  - nom_officiel, sigle, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%227ef60b5d-8466-4793-a8e1-ba11e0424094%22&limit=1
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000853574
  - nom_officiel, annee_creation: https://www.50ans.uha.fr/50-ans-dhistoire/
  - sigle, annee_creation: https://www.hceres.fr/sites/default/files/media/publications/depot-evaluations/C2018-EV-0681166Y-DEE-ETAB180014209-020431-RD.pdf
  - statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/196811665
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=196811665
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19681166500013
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D196811665
---

## Notes

- **nom_officiel** : l'annuaire ajoute la ville (« Université de Haute-Alsace - Mulhouse »). Le code de l'éducation emploie « Mulhouse », le PLF 2027 « UNIVERSITE DE MULHOUSE ». L'établissement a été créé sous le nom d'université du Haut-Rhin et a pris son nom actuel par décision de son conseil d'administration du 17 octobre 1977 (site des 50 ans de l'université).
- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 75-912 du 8 octobre 1975 portant création de l'université du Haut-Rhin, publié au Journal officiel du 9 octobre 1975 (JORFTEXT000000853574) ; la base en donne l'intitulé et les références, sans le texte des articles. Il a été complété par le décret n° 77-384 du 5 avril 1977 (JORFTEXT000000329300).
- **annee_creation** : 1975, année du décret, reprise par le rapport d'évaluation du Hcéres (« créée en 1975 (décret 75-912 du 8 octobre 1975) ») et par le site des 50 ans de l'université. Un centre universitaire du Haut-Rhin avait été érigé en établissement public par le décret n° 70-924 du 6 octobre 1970 (JORFTEXT000000498928).
- **statut_juridique** : code de l'éducation, art. D. 711-1 (LEGIARTI000051247194, en vigueur depuis le 1er mars 2025), qui cite « Mulhouse » (41°) parmi les EPSCP auxquels s'applique le statut d'université.
- **tutelle : introuvable.** La notice du décret de 1975 ne désigne pas d'autorité de tutelle. Sa page de l'annuaire de l'administration n'indique pas de tutelle, et l'article D. 711-1 du code de l'éducation n'en mentionne pas. Le PLF 2027 donne un rattachement budgétaire au ministère chargé de l'enseignement supérieur, qui n'est pas repris ici comme une tutelle.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene donne le 16 mai 1969 comme date de début d'activité ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « UNIVERSITE DE MULHOUSE », statut « EPSCP », catégorie « Universités et assimilés », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
- **site_officiel** : adresse donnée par l'annuaire de l'administration ; le site n'a pas pu être ouvert lors de la rédaction (erreur de certificat).
