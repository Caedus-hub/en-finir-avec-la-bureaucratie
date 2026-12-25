---
entite: U-MAINE
bloc: identite
nom_officiel: Le Mans Université
sigle: LMU
siren: 197209166
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), sous statut d'université
tutelle: introuvable
texte_fondateur: Décret n° 77-458 du 20 avril 1977 relatif à la transformation du centre universitaire du Mans en université de plein exercice ; Code de l'éducation, art. D. 711-1 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000883893
annee_creation: 1977
siege: Le Mans
site_officiel: https://www.univ-lemans.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit parmi les universités à l'article D. 711-1 du code de l'éducation (« Le Mans ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - sigle, texte_fondateur, annee_creation: https://data.enseignementsup-recherche.gouv.fr/api/explore/v2.1/catalog/datasets/fr-esr-principaux-etablissements-enseignement-superieur/records?where=siren%3D%22197209166%22
  - sigle, statut_juridique, annee_creation: https://www.hceres.fr/sites/default/files/media/publications/rapports_evaluations/pdf/B2022-EV-0720916E-DECT-ETAB220022413-035228-RD.pdf
  - texte_fondateur, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - nom_officiel, annee_creation, site_officiel: https://www.univ-lemans.fr/fr/universite.html
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=197209166
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19720916600010
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D197209166
---

## Notes

- **nom_officiel** : la page « Université » du site indique qu'en 2017 l'université du Maine « change de nom et devient Le Mans Université ». La liste des entités retient « Université du Maine » ; Sirene écrit « UNIVERSITE DU MANS » et le code de l'éducation « Le Mans ».
- **texte_fondateur** : lu dans les données ouvertes de la DILA (base LEGI, archive du 8 novembre 2026), Légifrance refusant l'accès automatique. Code de l'éducation, article D. 711-1 (LEGIARTI000051247194), qui applique le statut d'université à « Le Mans ». Décret n° 70-1174 du 17 décembre 1970, article 1er (LEGIARTI000051247210) : les centres universitaires, dont Le Mans, sont érigés en établissements publics à compter du 1er janvier 1971. Ce centre universitaire est devenu une université par le décret n° 77-458 du 20 avril 1977, cité avec son lien Légifrance (JORFTEXT000000883893) par le jeu de données du ministère sur les principaux établissements d'enseignement supérieur ; son contenu n'a pas été lu, l'archive LEGI consultée ne le contenant pas.
- **annee_creation** : 1977. Le jeu de données du ministère donne le 1er octobre 1977 comme date de création, et le rapport du Hcéres écrit que l'université « a été créée par décret le 1er octobre 1977 ». La page « Université » du site indique que « le 1er octobre 1977 [...] l'université du Mans est officiellement créée par décret, sous la dénomination Université du Maine » ; le Centre universitaire du Mans, antenne de l'université de Caen, datait de 1969. Comme pour les autres universités issues d'un centre universitaire, l'année retenue est celle de la création de l'université.
- **tutelle : introuvable.** Ni le décret n° 70-1174 ni l'article D. 711-1 ne désignent de tutelle. Le rapport d'évaluation du Hcéres sur l'établissement (https://www.hceres.fr/sites/default/files/media/publications/rapports_evaluations/pdf/B2022-EV-0720916E-DECT-ETAB220022413-035228-RD.pdf), parcouru par recherche du mot, n'a pas fait apparaître de tutelle ministérielle. Le rattachement budgétaire du PLF 2027 n'est pas repris comme une tutelle.
- **siege** : Le Mans, selon l'avis de situation Sirene (p. 1).
- **sigle** : « LMU », donné par le jeu de données du ministère et employé par le rapport du Hcéres (« Le Mans Université (LMU) »).
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, lue dans l'avis de situation (p. 1) et dans l'API Recherche d'entreprises. Sirene donne le 16 mai 1965 comme début d'activité ; cette date n'est pas reprise.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN, sous le libellé « UNIVERSITE LE MANS », catégorie « Universités et assimilés », programme 150. La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
