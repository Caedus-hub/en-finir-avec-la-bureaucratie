---
entite: UPPA-2
bloc: identite
nom_officiel: Université de Pau et des Pays de l'Adour
sigle: UPPA
siren: 196402515
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), université
tutelle: introuvable
texte_fondateur: Décret n° 70-1174 du 17 décembre 1970, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051247210
annee_creation: 1970
siege: Pau
site_officiel: https://www.univ-pau.fr
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des universités du code de l'éducation (art. D. 711-1, 59°, « Pau ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/f8e499e2-cc86-475a-bfd2-e23ae411d2b0
  - sigle, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22f8e499e2-cc86-475a-bfd2-e23ae411d2b0%22&limit=1
  - nom_officiel, sigle, siege: https://www.univ-pau.fr
  - nom_officiel, sigle, annee_creation: https://organisation.univ-pau.fr/fr/decouvrir-l-uppa/histoire.html
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051247210
  - statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/196402515
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=196402515
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19640251500270
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D196402515
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 70-1174 du 17 décembre 1970, art. 1er (LEGIARTI000051247210, version en vigueur depuis le 1er mars 2025) : « Sont érigés, à compter du 1er janvier 1971, en établissements publics à caractère scientifique et culturel, les universités et centres universitaires suivants : Universités d'Amiens, […] Pau, […] ».
- **annee_creation** : 1970, année du décret, que la page « Historique » du site de l'université présente comme celui qui « officialise la création » de l'université le 17 décembre 1970. L'érection en établissement public prend effet le 1er janvier 1971. Sirene indique le 10 octobre 1983 comme date de début d'activité ; cette date n'est pas reprise.
- **nom_officiel** : nom employé par l'université sur son site et par Sirene. L'annuaire écrit « Université de Pau et Pays de l'Adour (UPPA) » ; le code de l'éducation et le décret de 1970 emploient « Pau ».
- **statut_juridique** : code de l'éducation, art. D. 711-1 (LEGIARTI000051247194, en vigueur depuis le 1er mars 2025), qui classe Pau parmi les établissements publics à caractère scientifique, culturel et professionnel ayant le statut d'université. Le décret de 1970 employait « établissements publics à caractère scientifique et culturel ».
- **siege** : avenue de l'Université, Pau (annuaire, site et Sirene).
- **tutelle : introuvable.** Le décret de 1970 et les pages lues du site de l'université ne désignent pas d'autorité de tutelle de l'établissement, et sa page de l'annuaire de l'administration n'en indique pas. L'article D. 711-1 du code de l'éducation le range parmi les universités sans mentionner de tutelle. Le PLF 2027 donne un rattachement budgétaire au ministère chargé de l'enseignement supérieur, qui n'est pas repris ici comme une tutelle.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « UNIVERSITE DE PAU ET DU PAYS DE L'ADOUR », statut « EPSCP », catégorie « Universités et assimilés », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
