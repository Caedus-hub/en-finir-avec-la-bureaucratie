---
entite: ENSFEA
bloc: identite
nom_officiel: École nationale supérieure de formation de l'enseignement agricole
sigle: ENSFEA
siren: 193101433
categorie_juridique: 7384
statut_juridique: Établissement public à caractère administratif, établissement d'enseignement supérieur agricole public
tutelle:
  - Ministère chargé de l'Agriculture, de l'Agroalimentaire et de la Forêt
  - Ministère chargé de l'Enseignement Supérieur et de la Recherche
texte_fondateur: Décret n° 2016-854 du 27 juin 2016 fixant les missions de l'Ecole nationale supérieure de formation de l'enseignement agricole, art. 1 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000032792251
annee_creation: 1963
siege: Auzeville-Tolosane
site_officiel: https://www.ensfea.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur agricole, inscrit à l'article D. 812-1, 10° du code rural et de la pêche maritime et parmi les opérateurs de l'État du PLF 2027 (programme 142).
rattachement:
sources:
  - nom_officiel, sigle, tutelle, annee_creation, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/9d7ae206-e231-4823-99b3-f79627e8f615
  - nom_officiel, sigle, tutelle, annee_creation, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%229d7ae206-e231-4823-99b3-f79627e8f615%22&limit=1
  - nom_officiel, statut_juridique, texte_fondateur, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000032792251
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054060176
  - statut_juridique: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000039740435
  - nom_officiel, sigle, annee_creation: https://www.ensfea.fr/ecole/missions/
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/193101433
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=193101433
  - siren, categorie_juridique, nom_officiel, sigle, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19310143300012
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D193101433
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **texte_fondateur** : décret n° 2016-854 du 27 juin 2016 (JORFTEXT000032791264, texte consolidé LEGITEXT000032792247), article 1 (LEGIARTI000032792251, en vigueur depuis le 30 juin 2016). Il fixe le statut et les missions actuels de l'école et ne la crée pas. À la même date, l'article D. 812-1, 10° du code rural et de la pêche maritime (LEGIARTI000032792962) remplace le nom « Ecole nationale de formation agronomique de Toulouse » (LEGIARTI000032258088) par le nom actuel.
- **annee_creation** : 1963 selon l'annuaire de l'administration et le site de l'école (« Créée en 1963 »). Le texte de création n'a pas été trouvé dans les données de la DILA. Le nom actuel date de 2016.
- **statut_juridique** : l'article 1 du décret dit « établissement d'enseignement supérieur agricole public » régi par les articles R. 812-2 à R. 812-24 du code rural et de la pêche maritime ; l'article R. 812-2 (LEGIARTI000039740435, en vigueur depuis le 28 décembre 2019) dispose que ces établissements, à l'exception de ceux des 1° à 6° de l'article D. 812-1, « sont des établissements publics à caractère administratif ». L'école est au 10° (LEGIARTI000054060176, en vigueur depuis le 11 mai 2026).
- **tutelle** : l'annuaire indique une « double tutelle du ministère chargé de l'Agriculture, de l'Agroalimentaire et de la Forêt et du ministère chargé de l'Enseignement Supérieur et de la Recherche ». L'article D. 812-1 range l'école dans l'enseignement supérieur agricole public « relevant du ministre chargé de l'agriculture ».
- **siege** : Auzeville-Tolosane selon l'article 1 du décret et Sirene. L'annuaire donne la même voie (2 route de Narbonne) avec la commune de Castanet-Tolosan.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement ». Sirene donne le 9 décembre 1966 comme début d'activité ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation (p. 1).
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'école, statut « EPA », catégorie « Ecoles d'enseignement supérieur agricole et vétérinaire », programme 142. La catégorie a sa propre fiche (EESAV). L'école ne figure pas sous un autre identifiant de la liste.
