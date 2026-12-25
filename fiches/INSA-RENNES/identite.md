---
entite: INSA-RENNES
bloc: identite
nom_officiel: Institut national des sciences appliquées de Rennes
sigle: INSA
siren: 193500972
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), institut extérieur aux universités, établissement-composante de l'Université de Rennes
tutelle:
  - Ministère de l'Enseignement supérieur et de la Recherche
texte_fondateur: Décret n° 61-1302 du 29 novembre 1961 portant création d'instituts nationaux des sciences appliquées à Rennes et à Toulouse
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000028855999
annee_creation: 1961
siege: Rennes
site_officiel: https://www.insa-rennes.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des instituts et écoles extérieurs aux universités du code de l'éducation (art. D. 711-2, 9°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000046644445
  - nom_officiel, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054870622
  - texte_fondateur, annee_creation, siege: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000028855999
  - tutelle: https://www.insa-rennes.fr/groupe-insa.html
  - nom_officiel, site_officiel: https://www.insa-rennes.fr/informations-complementaires/mentions-legales.html
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=193500972
  - nom_officiel, sigle, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19350097200016
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D193500972
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (base LEGI, archive du 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 61-1302 du 29 novembre 1961 (LEGITEXT000028855999, JORFTEXT000000314486), article 1er (LEGIARTI000028856002) : création de deux instituts nationaux des sciences appliquées, avec siège à Rennes pour l'un et à Toulouse pour l'autre. Le code de l'éducation, article D. 715-3, 2° (LEGIARTI000046644445), cite ce décret comme texte de création de l'institut de Rennes.
- **statut_juridique** : article D. 711-2, 9° du code de l'éducation (LEGIARTI000054870622, en vigueur depuis le 20 septembre 2026) ; la qualité d'établissement-composante de l'Université de Rennes est dite par l'article D. 715-3, 2°.
- **tutelle** : la page « Le Groupe INSA » du site de l'établissement indique « Établissements publics sous tutelle du Ministère de l'Enseignement supérieur et de la Recherche, les INSA sont habilités par la Commission des Titres d'Ingénieur ». La formule vise les INSA, dont l'établissement qui publie la page. Les articles du code de l'éducation et le décret de 1961 cités ici ne désignent pas de ministre de tutelle.
- **annee_creation** : 1961, année du décret de création. Le décret renvoie la date d'ouverture à un arrêté (article 3), non lu ; le site de l'institut célèbre « 1966-2026 », qui n'est pas repris pour l'année de création.
- **siege** : Rennes, selon l'article 1er du décret et l'avis de situation Sirene (p. 1).
- **sigle** : « INSA », donné par l'avis de situation Sirene (p. 1) ; le site écrit « INSA Rennes ».
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, lue dans l'avis de situation (p. 1) et dans l'API Recherche d'entreprises. La page de l'Annuaire des entreprises rend un contenu vide à l'accès automatique et n'est pas citée.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN, sous le libellé « INSTITUT NATIONAL DES SCIENCES APPLIQUEES RENNES », statut « EPSCP », programme 150. L'établissement ne figure pas sous un autre identifiant de la liste.
