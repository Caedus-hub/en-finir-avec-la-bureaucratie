---
entite: U-MAINE
bloc: identite
nom_officiel: Le Mans Université
sigle:
siren: 197209166
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), sous statut d'université
tutelle: introuvable
texte_fondateur: Code de l'éducation, art. D. 711-1 (statut actuel) ; Décret n° 70-1174 du 17 décembre 1970, art. 1 (érection du centre universitaire du Mans en établissement public)
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
annee_creation: 1977
siege: Le Mans
site_officiel: https://www.univ-lemans.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit parmi les universités à l'article D. 711-1 du code de l'éducation (« Le Mans ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051247210
  - texte_fondateur, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - nom_officiel, annee_creation, site_officiel: https://www.univ-lemans.fr/fr/universite.html
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=197209166
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19720916600010
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D197209166
---

## Notes

- **nom_officiel** : la page « Université » du site indique qu'en 2017 l'université du Maine « change de nom et devient Le Mans Université ». La liste des entités retient « Université du Maine » ; Sirene écrit « UNIVERSITE DU MANS » et le code de l'éducation « Le Mans ».
- **texte_fondateur** : lu dans les données ouvertes de la DILA (base LEGI, archive du 8 novembre 2026), Légifrance refusant l'accès automatique. Code de l'éducation, article D. 711-1 (LEGIARTI000051247194), qui applique le statut d'université à « Le Mans ». Décret n° 70-1174 du 17 décembre 1970, article 1er (LEGIARTI000051247210) : les centres universitaires, dont Le Mans, sont érigés en établissements publics à compter du 1er janvier 1971. Le décret de 1977 qui en a fait une université n'a pas été trouvé dans l'archive consultée ; il n'est pas cité comme texte fondateur.
- **annee_creation** : 1977. La page « Université » du site indique que « le 1er octobre 1977 [...] l'université du Mans est officiellement créée par décret, sous la dénomination Université du Maine » ; le Centre universitaire du Mans, antenne de l'université de Caen, datait de 1969. Comme pour les autres universités issues d'un centre universitaire, l'année retenue est celle de la création de l'université.
- **tutelle : introuvable.** Ni le décret n° 70-1174 ni l'article D. 711-1 ne désignent de tutelle. Le rapport d'évaluation du Hcéres sur l'établissement (https://www.hceres.fr/sites/default/files/media/publications/rapports_evaluations/pdf/B2022-EV-0720916E-DECT-ETAB220022413-035228-RD.pdf), parcouru par recherche du mot, n'a pas fait apparaître de tutelle ministérielle. Le rattachement budgétaire du PLF 2027 n'est pas repris comme une tutelle.
- **siege** : Le Mans, selon l'avis de situation Sirene (p. 1).
- **sigle** : aucun sigle relevé ; champ laissé vide.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, lue dans l'avis de situation (p. 1) et dans l'API Recherche d'entreprises. Sirene donne le 16 mai 1965 comme début d'activité ; cette date n'est pas reprise.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN, sous le libellé « UNIVERSITE LE MANS », catégorie « Universités et assimilés », programme 150. La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
