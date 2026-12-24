---
entite: ENSSIB
bloc: identite
nom_officiel: École nationale supérieure des sciences de l'information et des bibliothèques
sigle: ENSSIB
siren: 196924591
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), grand établissement
tutelle:
  - Ministère de l'Enseignement supérieur et de la Recherche et de l'Innovation
texte_fondateur: Décret n° 92-25 du 9 janvier 1992 relatif à l'organisation de l'Ecole nationale supérieure des sciences de l'information et des bibliothèques, art. 1
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006439599
annee_creation: 1992
siege: Villeurbanne
site_officiel: https://www.enssib.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des grands établissements du code de l'éducation (art. D. 711-3, 10°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/ee712099-b4cc-4d4d-9e64-ba88618decd0
  - nom_officiel, sigle, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22ee712099-b4cc-4d4d-9e64-ba88618decd0%22&limit=1
  - nom_officiel, statut_juridique, texte_fondateur, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006439599
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052219585
  - nom_officiel, sigle, tutelle, texte_fondateur, annee_creation: https://www.enssib.fr/ecole/organisation-gouvernance
  - statut_juridique, texte_fondateur: https://www.enssib.fr/ecole/Enssib-aujourdhui
  - annee_creation: https://www.enssib.fr/histoire-enssib
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/196924591
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=196924591
  - siren, categorie_juridique, nom_officiel, sigle, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19692459100015
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D196924591
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **texte_fondateur** : décret n° 92-25 du 9 janvier 1992 (JORFTEXT000000356825, texte consolidé LEGITEXT000006078551), article 1 (LEGIARTI000006439599, en vigueur depuis le 12 janvier 1992).
- **annee_creation** : 1992, année du décret ; le site de l'école la dit créée par ce décret. Elle succède à l'Ecole nationale supérieure de bibliothécaires, créée par le décret n° 63-712 du 12 juillet 1963 (JORFTEXT000000679875). Le décret de 1992 abroge ce texte (art. 37, LEGIARTI000006439659) et remplace l'ancien nom par le nouveau dans les textes réglementaires (art. 36, LEGIARTI000006439658).
- **statut_juridique** : article 1 du décret : « établissement public à caractère scientifique, culturel et professionnel » qui « constitue un grand établissement ». L'école est au 10° de l'article D. 711-3 du code de l'éducation (LEGIARTI000052219585, en vigueur depuis le 10 septembre 2025).
- **tutelle** : intitulé du ministère repris de la page « Organisation et gouvernance » du site de l'école. L'article 2 du décret (LEGIARTI000041436157, en vigueur depuis le 1er janvier 2020) confie au « ministre chargé de l'enseignement supérieur » les compétences attribuées aux recteurs de région académique à l'égard de l'école, sans employer le mot « tutelle ».
- **sigle** : l'annuaire et Sirene écrivent ENSSIB, l'école écrit « Enssib ».
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene donne le 1er septembre 1970 comme début d'activité ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation (p. 1).
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'école, statut « EPSCP », catégorie « Autres opérateurs d'enseignement supérieur et de recherche », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre ligne dans la liste du projet (AOESR). L'école ne figure pas sous un autre identifiant de la liste.
