---
entite: ENVT
bloc: identite
nom_officiel: École nationale vétérinaire de Toulouse
sigle: ENVT
siren: 193101532
categorie_juridique: 7384
statut_juridique: Établissement public à caractère administratif, établissement d'enseignement supérieur agricole public
tutelle:
  - Ministère chargé de l'Agriculture, de l'Agroalimentaire et de la Forêt
texte_fondateur: Code rural et de la pêche maritime, art. D. 812-1, 8° et R. 812-2 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054060176
annee_creation: 1825
siege: Toulouse
site_officiel: https://envt.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur agricole, inscrit à l'article D. 812-1, 8° du code rural et de la pêche maritime et parmi les opérateurs de l'État du PLF 2027 (programme 142).
rattachement:
sources:
  - nom_officiel, texte_fondateur, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054060176
  - statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000039740435
  - nom_officiel, sigle, annee_creation: https://envt.fr/lenvt/patrimoine/
  - nom_officiel, sigle, tutelle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/451e5f20-d8e6-47b2-af54-17dd9e2991b9
  - nom_officiel, sigle, tutelle, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22451e5f20-d8e6-47b2-af54-17dd9e2991b9%22&limit=1
  - nom_officiel, sigle, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19310153200011
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=193101532
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/193101532
  - statut_juridique, siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D193101532
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Code rural et de la pêche maritime, article D. 812-1, 8° (LEGIARTI000054060176, en vigueur depuis le 11 mai 2026) et article R. 812-2 (LEGIARTI000039740435, en vigueur depuis le 28 décembre 2019). Ces articles fixent le statut actuel ; ils ne créent pas l'école. Aucun texte de création n'a été trouvé dans ces bases ; le plus ancien texte d'organisation repéré est le décret du 22 juillet 1943 sur les écoles nationales vétérinaires d'Alfort, Lyon et Toulouse (JORFTEXT000000319712), dont la base ne donne qu'un résumé.
- **statut_juridique** : l'article R. 812-2 dispose que les établissements d'enseignement supérieur agricole publics, à l'exception de ceux des 1° à 6° de l'article D. 812-1, « sont des établissements publics à caractère administratif » ; l'école est au 8°. Le PLF 2027 indique aussi le statut « EPA ».
- **tutelle** : libellé de l'annuaire de l'administration (« placé sous la tutelle du ministère chargé de l'Agriculture, de l'Agroalimentaire et de la Forêt »). L'article D. 812-1 range l'école dans l'enseignement supérieur agricole public « relevant du ministre chargé de l'agriculture ».
- **annee_creation** : 1825, année donnée par le site de l'école (« Créée en 1825 »). L'annuaire de l'administration donne une autre étape, l'inauguration en 1828. Aucun texte de création n'a été trouvé. Sirene donne le 1er janvier 1983 comme date de création de l'unité ; cette date n'est pas reprise.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN 193101532, statut « EPA », catégorie « Ecoles d'enseignement supérieur agricole et vétérinaire », programme 142. La catégorie a sa propre fiche (EESAV) ; l'établissement ne figure pas sous un autre identifiant de la liste.
