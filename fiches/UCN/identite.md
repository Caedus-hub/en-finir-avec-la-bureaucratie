---
entite: UCN
bloc: identite
nom_officiel: Université de Caen Normandie
sigle:
siren: 191414085
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), université
tutelle: introuvable
texte_fondateur: Décret n° 70-1174 du 17 décembre 1970, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051247210
annee_creation: 1971
siege: Caen
site_officiel: https://www.unicaen.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des universités du code de l'éducation (art. D. 711-1, 14°, « Caen ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/e65225d6-4b36-43fb-b5b6-1f03c85591b4
  - nom_officiel, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22e65225d6-4b36-43fb-b5b6-1f03c85591b4%22&limit=1
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051247210
  - statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/191414085
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=191414085
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19141408500016
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D191414085
---

## Notes

- **nom_officiel** : nom de l'annuaire et de Sirene. Le décret de 1970 et le code de l'éducation emploient « Caen », le PLF 2027 « UNIVERSITE DE CAEN ».
- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 70-1174 du 17 décembre 1970, art. 1er (LEGIARTI000051247210, version en vigueur depuis le 1er mars 2025) : « Sont érigés, à compter du 1er janvier 1971, en établissements publics à caractère scientifique et culturel, les universités et centres universitaires suivants : Universités d'Amiens, Caen, […] ».
- **annee_creation** : 1971, date d'effet fixée par l'article 1er du décret du 17 décembre 1970. L'année est celle de l'établissement public actuel ; une université de Caen existait avant ce décret (décret n° 70-67 du 20 janvier 1970 relatif aux élections à l'assemblée constitutive provisoire de l'université de Caen, JORFTEXT000000309434).
- **statut_juridique** : code de l'éducation, art. D. 711-1 (LEGIARTI000051247194, en vigueur depuis le 1er mars 2025), qui cite « Caen » (14°) parmi les EPSCP auxquels s'applique le statut d'université.
- **tutelle : introuvable.** L'article 1er du décret de 1970 ne désigne pas d'autorité de tutelle. Sa page de l'annuaire de l'administration n'indique pas de tutelle, et l'article D. 711-1 du code de l'éducation n'en mentionne pas. Le PLF 2027 donne un rattachement budgétaire au ministère chargé de l'enseignement supérieur, qui n'est pas repris ici comme une tutelle.
- **sigle** : laissé vide ; l'annuaire de l'administration et Sirene n'en donnent pas.
- **site_officiel** : adresse donnée par l'annuaire ; le site n'a pas répondu lors de la rédaction.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene donne le 10 juin 1971 comme date de début d'activité ; cette date n'est pas utilisée pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « UNIVERSITE DE CAEN », statut « EPSCP », catégorie « Universités et assimilés », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
