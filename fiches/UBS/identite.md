---
entite: UBS
bloc: identite
nom_officiel: Université de Bretagne-Sud
sigle: UBS
siren: 195617188
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), sous statut d'université
tutelle: introuvable
texte_fondateur: Décret n° 95-130 du 7 février 1995 portant création et organisation provisoire de l'université de Bretagne-Sud, art. 1
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006441876
annee_creation: 1995
siege: Lorient
site_officiel: https://www.univ-ubs.fr
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit parmi les universités à l'article D. 711-1 du code de l'éducation (I, 13°, « Bretagne-Sud ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/803f76b5-c428-4f32-bb0c-dded171fdee2
  - nom_officiel, sigle, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22803f76b5-c428-4f32-bb0c-dded171fdee2%22&limit=1
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/195617188
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=195617188
  - siren, categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/19561718800600
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006441876
  - nom_officiel, statut_juridique, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000715266
  - sigle, annee_creation: https://www.univ-ubs.fr
  - nom_officiel, sigle, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19561718800600
  - statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D195617188
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (archives LEGI, Freemium_legi_global_20261108-140000, et JORF), état au 8 novembre 2026.
- **texte_fondateur** : décret n° 95-130 du 7 février 1995 (JORFTEXT000000715266), article 1 (LEGIARTI000006441876, en vigueur depuis le 9 février 1995) : « Il est créé un établissement public à caractère scientifique, culturel et professionnel qui prend le nom d'université de Bretagne-Sud. »
- **annee_creation** : 1995, année du décret ; le site de l'université dit « Depuis sa création en 1995 ». Sirene indique une entreprise active depuis le 1er septembre 1995.
- **statut_juridique** : l'article D. 711-1 du code de l'éducation (LEGIARTI000051247194, en vigueur depuis le 1er mars 2025) applique « le statut d'université » aux établissements publics à caractère scientifique, culturel et professionnel qu'il énumère, dont « Bretagne-Sud » (I, 13°).
- **nom_officiel** : l'annuaire ajoute la ville au nom (« Université de Bretagne-Sud - Lorient ») ; le nom retenu est celui du décret et de Sirene. Le site de l'établissement écrit « Université Bretagne Sud ».
- **siege** : l'annuaire et Sirene donnent le 27 rue Armand-Guillemot, 56100 Lorient. Le décret de 1995 (art. 2) mentionne les sites de Vannes et de Lorient, sans fixer le siège à cet article.
- **tutelle : introuvable.** Aucun des textes lus (décret n° 95-130 ; code de l'éducation, art. D. 711-1, L. 711-1 et L. 711-8) ne désigne de ministre de tutelle de l'université. L'annuaire de l'administration n'indique pas de tutelle. Le projet annuel de performances 2027 de la mission « Recherche et enseignement supérieur » dit des universités qu'elles « sont soumis[es] à la tutelle de l'État » (p. 117), sans nommer de ministre ; il parle ailleurs, à propos des effectifs d'étudiants, d'« établissements publics sous tutelle du MESRE, principalement à l'université » (p. 84), sans désigner cet établissement. Le code de l'éducation, article L. 711-8 (LEGIARTI000038902708), fait état du contrôle de légalité exercé par le recteur de région académique, chancelier des universités. Le PLF 2027 donne un rattachement budgétaire au ministère « Enseignement supérieur, recherche et espace », qui n'est pas repris ici comme une tutelle.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383 ; l'annuaire de l'administration donne le même SIREN. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN 195617188, sous le libellé « UNIVERSITE DE BRETAGNE SUD », statut « EPSCP », catégorie « Universités et assimilés », programme 150. La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
