---
entite: UNIVERSI-10
bloc: identite
nom_officiel: Université de La Réunion
sigle:
siren: 199744780
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), sous statut d'université
tutelle: introuvable
texte_fondateur: Décret n° 82-907 du 15 octobre 1982 portant transformation en université du centre universitaire de la Réunion ; Code de l'éducation, art. D. 711-1 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000515804
annee_creation: 1982
siege: Saint-Denis
site_officiel: https://www.univ-reunion.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit parmi les universités à l'article D. 711-1 du code de l'éducation (I, 25°, « La Réunion ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/7925a1cf-8849-416f-84b2-d093e331b5a4
  - nom_officiel, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%227925a1cf-8849-416f-84b2-d093e331b5a4%22&limit=1
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000515804
  - texte_fondateur, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D199744780
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/199744780
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=199744780
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19974478000016
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **texte_fondateur** : décret n° 82-907 du 15 octobre 1982 (JORFTEXT000000515804, JO du 23 octobre 1982). Les données ouvertes n'en donnent que l'intitulé et un résumé : « Transformation en université de l'établissement public a caractère scientifique et culturel créé à Saint-Denis-de-la-réunion par le décret n° 70-923 du 6 octobre 1970 […] à compter du 1er octobre 1982 ». Le code de l'éducation, article D. 711-1 (LEGIARTI000051247194, en vigueur depuis le 1er mars 2025), cite « La Réunion » parmi les universités.
- **annee_creation** : 1982, année du décret qui fait de l'établissement une université, avec effet au 1er octobre 1982. L'université succède au centre universitaire de Saint-Denis-de-la-Réunion, érigé en établissement public par le décret n° 70-1294 du 23 décembre 1970 (JORFTEXT000000850469, intitulé seul disponible). Sirene indique une entreprise active depuis le 1er janvier 1983 : cette date n'est pas reprise.
- **statut_juridique** : l'article D. 711-1 applique « le statut d'université » aux « établissements publics à caractère scientifique, culturel et professionnel » qu'il énumère.
- **tutelle : introuvable.** Ni le résumé du décret n° 82-907, ni le code de l'éducation, article D. 711-1, ne désignent d'autorité de tutelle de l'université. L'annuaire de l'administration n'en indique pas. Le code de l'éducation, article L. 711-8 (LEGIARTI000038902708), charge le recteur de région académique, chancelier des universités, du contrôle de légalité, sans désigner de ministre de tutelle. Le PLF 2027 donne un rattachement budgétaire au ministère « Enseignement supérieur, recherche et espace », qui n'est pas repris ici comme une tutelle.
- **sigle** : laissé vide, ni l'annuaire ni Sirene n'en donnent.
- **siege** : 15 avenue René-Cassin, Saint-Denis, d'après l'annuaire et Sirene.
- **site_officiel** : adresse reprise de l'annuaire. Le site n'a pas pu être lu automatiquement (certificat de sécurité non vérifié).
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN 199744780, sous le libellé « UNIVERSITE DE LA REUNION », statut « EPSCP », catégorie « Universités et assimilés », programme 150. La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
