---
entite: UCBL-I
bloc: identite
nom_officiel: Université Claude Bernard Lyon 1
sigle: UCBL
siren: 196917744
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), sous statut d'université
tutelle: introuvable
texte_fondateur: Décret du 23 décembre 1970, art. 1 (érection en établissement public) ; Code de l'éducation, art. D. 711-1 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050744811
annee_creation: 1971
siege: Villeurbanne
site_officiel: https://www.univ-lyon1.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit parmi les universités à l'article D. 711-1 du code de l'éducation (« Lyon-I ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050744811
  - texte_fondateur, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - nom_officiel, sigle: https://www.hceres.fr/sites/default/files/media/publications/rapports_evaluations/pdf/A2021-EV-0691774D-DEE-ETAB210022880-036532-RD.pdf
  - nom_officiel, siren, siege, site_officiel: https://www.univ-lyon1.fr/mentions-legales
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=196917744
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19691774400019
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D196917744
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (base LEGI, archive du 8 novembre 2026), Légifrance refusant l'accès automatique. Décret du 23 décembre 1970 (JORFTEXT000000850542), article 1er (LEGIARTI000050744811, version en vigueur depuis le 1er janvier 2025) : « Sont érigés, à compter du 1er janvier 1971, en établissements publics à caractère scientifique et culturel » des universités, dont « Lyon-I ».
- **statut_juridique** : code de l'éducation, article D. 711-1 (LEGIARTI000051247194), qui applique le statut d'université à « Lyon-I » parmi les EPSCP.
- **tutelle : introuvable.** Ni le décret du 23 décembre 1970 ni l'article D. 711-1 ne désignent de tutelle. Les rapports du Hcéres de la campagne 2019-2020 (PDF cité) et de 2010 sur l'université ont été parcourus par recherche du mot : aucune désignation d'un ministère de tutelle n'y a été relevée. Le PLF 2027 donne un rattachement budgétaire au ministère « Enseignement supérieur, recherche et espace », qui n'est pas repris comme une tutelle.
- **annee_creation** : 1971, année où prend effet la disposition qui érige l'université en établissement public (décret du 23 décembre 1970, art. 1er : « à compter du 1er janvier 1971 »). Autre date rencontrée : le rapport du Hcéres (PDF, p. 6) indique qu'elle « a été créée par décret le 8 décembre 1970 », regroupement de la faculté des sciences de Lyon (fondée en 1808) et de la faculté de médecine (fondée en 1874) ; ce décret, cherché dans la base LEGI, n'y a pas été trouvé et n'est pas retenu.
- **siege** : Villeurbanne, selon les mentions légales du site et l'avis de situation Sirene (p. 1).
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, lue dans l'avis de situation (p. 1) et dans l'API Recherche d'entreprises.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN, sous le libellé « UNIVERSITE CLAUDE BERNARD LYON 1 », catégorie « Universités et assimilés », programme 150. La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
