---
entite: UTI-MIRAIL
bloc: identite
nom_officiel: Université Toulouse - Jean Jaurès
sigle: UT2J
siren: 193113834
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), sous statut d'université
tutelle: introuvable
texte_fondateur: Décret du 23 décembre 1970, art. 1 (érection en établissement public) ; Code de l'éducation, art. D. 711-1 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050744811
annee_creation: 1971
siege: Toulouse
site_officiel: https://www.univ-tlse2.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit parmi les universités à l'article D. 711-1 du code de l'éducation (« Toulouse-II ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050744811
  - texte_fondateur, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - nom_officiel, sigle, statut_juridique: https://www.hceres.fr/sites/default/files/media/publications/rapports_evaluations/pdf/A2021-EV-0311383K-DEE-ETAB210019945-032196-RD.pdf
  - nom_officiel, site_officiel: https://www.univ-tlse2.fr/accueil/mentions-legales
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=193113834
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19311383400017
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D193113834
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (base LEGI, archive du 8 novembre 2026), Légifrance refusant l'accès automatique. Décret du 23 décembre 1970 (JORFTEXT000000850542), article 1er (LEGIARTI000050744811, version en vigueur depuis le 1er janvier 2025) : « Sont érigés, à compter du 1er janvier 1971, en établissements publics à caractère scientifique et culturel » des universités, dont « Toulouse-II ».
- **statut_juridique** : code de l'éducation, article D. 711-1 (LEGIARTI000051247194), qui applique le statut d'université à « Toulouse-II » parmi les EPSCP.
- **nom_officiel** : nom actuel employé par les mentions légales du site et le rapport du Hcéres. La liste des entités retient l'ancien nom « Université de Toulouse II le Mirail » ; Sirene et le code de l'éducation écrivent « Toulouse II ».
- **tutelle : introuvable.** Ni le décret du 23 décembre 1970 ni l'article D. 711-1 ne désignent de tutelle. Le rapport d'évaluation du Hcéres cité (campagne 2019-2020), parcouru par recherche du mot, n'a pas fait apparaître de tutelle ministérielle. Le rattachement budgétaire du PLF 2027 n'est pas repris comme une tutelle.
- **annee_creation** : 1971, année où prend effet la disposition qui érige l'université en établissement public (décret du 23 décembre 1970, art. 1er : « à compter du 1er janvier 1971 »). Autre date rencontrée : le rapport du Hcéres (PDF, p. 6) indique que l'établissement « a été constitué en 1969, dans le cadre de la loi Faure », à partir de l'ancienne Université de Toulouse.
- **siege** : Toulouse, selon l'avis de situation Sirene (p. 1).
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, lue dans l'avis de situation (p. 1) et dans l'API Recherche d'entreprises.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN, sous le libellé « UNIVERSITE TOULOUSE II », catégorie « Universités et assimilés », programme 150. La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
