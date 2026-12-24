---
entite: UNIVERSI-6
bloc: identite
nom_officiel: Université de Limoges
sigle:
siren: 198706699
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), sous statut d'université
tutelle: introuvable
texte_fondateur: Décret n° 70-1174 du 17 décembre 1970, art. 1 (érection en établissement public) ; Code de l'éducation, art. D. 711-1 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051247210
annee_creation: 1968
siege: Limoges
site_officiel: https://www.unilim.fr
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit parmi les universités à l'article D. 711-1 du code de l'éducation (I, 32°, « Limoges ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/a49e5b76-238e-4445-a5b7-9c50bab9c867
  - nom_officiel, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22a49e5b76-238e-4445-a5b7-9c50bab9c867%22&limit=1
  - annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000505383
  - texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051247210
  - texte_fondateur, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D198706699
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/198706699
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=198706699
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19870669900321
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **texte_fondateur** : décret n° 68-923 du 24 octobre 1968 « constituant une université à Limoges à compter du 01-10-1968 » (JORFTEXT000000505383, JO du 26 octobre 1968), dont les données ouvertes ne donnent que l'intitulé. Le décret n° 70-1174 du 17 décembre 1970, article 1 (LEGIARTI000051247210, version en vigueur depuis le 1er mars 2025), érige l'université de Limoges en établissement public à caractère scientifique et culturel à compter du 1er janvier 1971. Le code de l'éducation, article D. 711-1 (LEGIARTI000051247194, en vigueur depuis le 1er mars 2025), cite « Limoges » parmi les universités.
- **annee_creation** : 1968, année du décret qui constitue l'université. Son érection en établissement public à caractère scientifique et culturel prend effet au 1er janvier 1971. Sirene indique une entreprise active depuis le 10 juin 1970 : cette date n'est pas reprise.
- **statut_juridique** : l'article D. 711-1 applique « le statut d'université » aux « établissements publics à caractère scientifique, culturel et professionnel » qu'il énumère.
- **tutelle : introuvable.** Ni l'article 1 du décret n° 70-1174, ni le code de l'éducation, article D. 711-1, ne désignent d'autorité de tutelle de l'université. L'annuaire de l'administration n'en indique pas. Le code de l'éducation, article L. 711-8 (LEGIARTI000038902708), charge le recteur de région académique, chancelier des universités, du contrôle de légalité, sans désigner de ministre de tutelle. Le PLF 2027 donne un rattachement budgétaire au ministère « Enseignement supérieur, recherche et espace », qui n'est pas repris ici comme une tutelle.
- **sigle** : laissé vide, ni l'annuaire ni Sirene n'en donnent.
- **siege** : 33 rue François-Mitterrand, Limoges, d'après l'annuaire et Sirene.
- **site_officiel** : adresse reprise de l'annuaire. Le site n'a pas pu être lu automatiquement (certificat de sécurité non vérifié).
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN 198706699, sous le libellé « UNIVERSITE DE LIMOGES », statut « EPSCP », catégorie « Universités et assimilés », programme 150. La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
