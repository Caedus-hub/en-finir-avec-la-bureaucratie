---
entite: USPN
bloc: identite
nom_officiel: Université Sorbonne Paris Nord
sigle: USPN
siren: 199312380
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), université
tutelle: introuvable
texte_fondateur: Décret n° 70-1174 du 17 décembre 1970, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051247210
annee_creation: 1971
siege: Villetaneuse
site_officiel: https://www.univ-spn.fr
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des universités du code de l'éducation (art. D. 711-1, 58°, « Paris-XIII ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, siege: https://lannuaire.service-public.gouv.fr/gouvernement/61d49a8d-790f-4ed1-a534-b44e9f10b875
  - nom_officiel, siege: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%2261d49a8d-790f-4ed1-a534-b44e9f10b875%22&limit=1
  - nom_officiel, statut_juridique, siege: https://www.univ-spn.fr/wp-content/uploads/Statuts-de-luniversite_juil24.pdf
  - sigle, site_officiel: https://www.univ-spn.fr/mentions-legales/
  - nom_officiel: https://www.univ-spn.fr/wp-content/uploads/CP_UP13-se-donne-un-nouveau-nom_2020.pdf
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051247210
  - annee_creation: https://www.univ-spn.fr/projet-detablissement/
  - statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/199312380
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=199312380
  - siren, categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/19931238000017
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D199312380
---

## Notes

- **nom_officiel** : nom de l'annuaire et des statuts. L'établissement est l'ancienne université Paris 13 : le nouveau nom a été voté par son conseil d'administration le 25 octobre 2019 (communiqué de l'université du 9 janvier 2020). Le code de l'éducation emploie « Paris-XIII », Sirene « UNIV PARIS XIII PARIS-NORD VILLETANEUSE ».
- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 70-1174 du 17 décembre 1970, art. 1er (LEGIARTI000051247210, version en vigueur depuis le 1er mars 2025) : « Sont érigés, à compter du 1er janvier 1971, en établissements publics à caractère scientifique et culturel, les universités et centres universitaires suivants : Universités d'Amiens, […] Paris-XII, XIII, […] ». Les statuts de l'université visent ce décret (p. 3 du PDF).
- **annee_creation** : 1971, date d'effet du décret du 17 décembre 1970 et année donnée par l'université (« Depuis sa création en 1971 », page « Projet d'établissement »). Le communiqué de janvier 2020 indique que l'université « célèbre ses 50 ans cette année ».
- **statut_juridique** : statuts, art. 1er (version du 14 juin 2024, p. 3 du PDF), et code de l'éducation, art. D. 711-1 (LEGIARTI000051247194, en vigueur depuis le 1er mars 2025), qui classe Paris-XIII parmi les EPSCP ayant le statut d'université.
- **siege** : 99 avenue Jean-Baptiste Clément, Villetaneuse (statuts, p. 4 du PDF, et Sirene). L'annuaire donne l'avenue et la commune, sans numéro.
- **site_officiel** : adresse lue dans les mentions légales du site. L'annuaire donne l'ancienne adresse, https://www.univ-paris13.fr/, qui renvoie vers celle-ci.
- **sigle** : l'annuaire n'en donne pas ; « USPN » figure au bas des pages du site de l'université.
- **tutelle : introuvable.** Le décret de 1970 et les statuts de l'université ne désignent pas d'autorité de tutelle de l'établissement, et sa page de l'annuaire de l'administration n'en indique pas. L'article D. 711-1 du code de l'éducation le range parmi les universités sans mentionner de tutelle. Le PLF 2027 donne un rattachement budgétaire au ministère chargé de l'enseignement supérieur, qui n'est pas repris ici comme une tutelle.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene donne le 9 juin 1970 comme date de début d'activité ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « UNIVERSITE PARIS XIII PARIS-NORD VILLETANEUSE », statut « EPSCP », catégorie « Universités et assimilés », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
