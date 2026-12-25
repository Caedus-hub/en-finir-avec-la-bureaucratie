---
entite: UL-II
bloc: identite
nom_officiel: Université Lumière Lyon 2
sigle:
siren: 196917751
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), sous statut d'université
tutelle: introuvable
texte_fondateur: Décret n° 70-1174 du 17 décembre 1970, art. 1 (érection en établissement public) ; Code de l'éducation, art. D. 711-1 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051247210
annee_creation: 1970
siege: Lyon
site_officiel: https://www.univ-lyon2.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit parmi les universités à l'article D. 711-1 du code de l'éducation (« Lyon-II ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051247210
  - texte_fondateur, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - nom_officiel, siege, site_officiel: https://www.univ-lyon2.fr/mentions-legales
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=196917751
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19691775100014
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D196917751
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (base LEGI, archive du 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 70-1174 du 17 décembre 1970 (JORFTEXT000000511402), article 1er (LEGIARTI000051247210, version en vigueur depuis le 1er mars 2025) : « Sont érigés, à compter du 1er janvier 1971, en établissements publics à caractère scientifique et culturel » des universités, dont « Lyon-II ».
- **statut_juridique** : code de l'éducation, article D. 711-1 (LEGIARTI000051247194), qui applique le statut d'université à « Lyon-II » parmi les EPSCP.
- **tutelle : introuvable.** Ni le décret n° 70-1174 ni l'article D. 711-1 ne désignent de tutelle. Le rapport d'évaluation du Hcéres sur l'université (campagne 2019-2020, https://www.hceres.fr/sites/default/files/media/publications/rapports_evaluations/pdf/A2021-EV-0691775E-DEE-ETAB210022818-035921-RD.pdf) a été parcouru par recherche du mot : aucune désignation d'un ministère de tutelle n'y a été relevée. Le PLF 2027 donne un rattachement budgétaire au ministère « Enseignement supérieur, recherche et espace », qui n'est pas repris comme une tutelle.
- **annee_creation** : 1970, année du décret qui érige l'université en établissement public, avec effet au 1er janvier 1971.
- **siege** : Lyon, selon l'avis de situation Sirene (p. 1) ; les mentions légales donnent aussi une adresse à Lyon et une autre à Bron (hébergeur).
- **sigle** : aucun sigle relevé dans l'avis de situation ni les mentions légales ; champ laissé vide.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, lue dans l'avis de situation (p. 1) et dans l'API Recherche d'entreprises.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN, sous le libellé « UNIVERSITE LYON II LUMIERE », catégorie « Universités et assimilés », programme 150. La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
