---
entite: ENVA
bloc: identite
nom_officiel: École nationale vétérinaire d'Alfort
sigle: ENVA
siren: 199406083
categorie_juridique: 7384
statut_juridique: Établissement public à caractère administratif, établissement d'enseignement supérieur agricole public
tutelle:
  - Ministère chargé de l'Agriculture, de l'Agroalimentaire et de la Forêt
texte_fondateur: Code rural et de la pêche maritime, art. D. 812-1, 7° et R. 812-2 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054060176
annee_creation:
siege: Maisons-Alfort
site_officiel: https://www.vet-alfort.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur agricole, inscrit à l'article D. 812-1, 7° du code rural et de la pêche maritime et parmi les opérateurs de l'État du PLF 2027 (programme 142).
rattachement:
sources:
  - nom_officiel, texte_fondateur, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054060176
  - statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000039740435
  - nom_officiel, sigle, tutelle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/f22ec979-d5f9-4802-af76-df7d04278c84
  - nom_officiel, sigle, tutelle, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22f22ec979-d5f9-4802-af76-df7d04278c84%22&limit=1
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19940608300014
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=199406083
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/199406083
  - statut_juridique, siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D199406083
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Code rural et de la pêche maritime, article D. 812-1, 7° (LEGIARTI000054060176, en vigueur depuis le 11 mai 2026) et article R. 812-2 (LEGIARTI000039740435, en vigueur depuis le 28 décembre 2019). Ces articles fixent le statut actuel ; ils ne créent pas l'école. Aucun texte de création n'a été trouvé dans ces bases ; le plus ancien texte d'organisation repéré est le décret du 22 juillet 1943 sur les écoles nationales vétérinaires d'Alfort, Lyon et Toulouse (JORFTEXT000000319712), dont la base ne donne qu'un résumé.
- **statut_juridique** : l'article R. 812-2 dispose que les établissements d'enseignement supérieur agricole publics, à l'exception de ceux des 1° à 6° de l'article D. 812-1, « sont des établissements publics à caractère administratif » ; l'école est au 7°. Le PLF 2027 indique aussi le statut « EPA ».
- **tutelle** : libellé de l'annuaire de l'administration (« placé sous la tutelle du ministère chargé de l'Agriculture, de l'Agroalimentaire et de la Forêt »). Le site de l'école (https://www.vet-alfort.fr/l-enva-interne/les-missions) écrit « sous la tutelle du Ministère de l'agriculture et de la souveraineté alimentaire ». L'article D. 812-1 range l'école dans l'enseignement supérieur agricole public « relevant du ministre chargé de l'agriculture ».
- **annee_creation** : laissée vide, les sources divergent. L'annuaire donne 1765 (« Créée en 1765 ») ; le site de l'école donne 1766, comme année de création (https://www.vet-alfort.fr/domaine-d-alfort/musee-fragonard/les-histoires-alfort) et comme année d'ouverture (https://www.vet-alfort.fr/domaine-d-alfort/livres-anciens/histoire). Aucun texte de création n'a été trouvé pour trancher. Sirene donne le 9 janvier 1965 comme début d'activité ; cette date n'est pas reprise.
- **sigle** : « ENVA » dans le titre de la page de l'annuaire et dans Sirene ; le site de l'école écrit « EnvA ».
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN 199406083, statut « EPA », catégorie « Ecoles d'enseignement supérieur agricole et vétérinaire », programme 142. La catégorie a sa propre fiche (EESAV) ; l'établissement ne figure pas sous un autre identifiant de la liste.
