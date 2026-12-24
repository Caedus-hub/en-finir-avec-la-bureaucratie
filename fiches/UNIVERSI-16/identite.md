---
entite: UNIVERSI-16
bloc: identite
nom_officiel: Université de Tours
sigle:
siren: 193708005
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), sous statut d'université
tutelle: introuvable
texte_fondateur: Décret n° 70-1174 du 17 décembre 1970, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051247210
annee_creation: 1970
siege: Tours
site_officiel: https://www.univ-tours.fr
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit parmi les universités à l'article D. 711-1 du code de l'éducation (I, 73°, « Tours ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/3dc93961-769d-485e-ac6a-717bf35a21c0
  - nom_officiel, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%223dc93961-769d-485e-ac6a-717bf35a21c0%22&limit=1
  - nom_officiel, statut_juridique, siege: https://www.univ-tours.fr/medias/fichier/statuts-ut-09-2025_1761134927701-pdf?ID_FICHE=3213&INLINE=FALSE
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051247210
  - annee_creation: https://www.univ-tours.fr/l-universite/notre-histoire
  - statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/193708005
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=193708005
  - siren, categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/19370800500478
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D193708005
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026).
- **texte_fondateur** : décret n° 70-1174 du 17 décembre 1970, art. 1er (LEGIARTI000051247210, version en vigueur depuis le 1er mars 2025) : « Sont érigés, à compter du 1er janvier 1971, en établissements publics à caractère scientifique et culturel, les universités et centres universitaires suivants : Universités d'Amiens, […] Rouen et Tours. »
- **annee_creation** : 1970, année du décret et année donnée par l'université (« Créée en 1970 par agrégation des facultés et collèges universitaires qui préexistaient », page « Notre histoire »). Le décret prend effet au 1er janvier 1971, et le rapport d'évaluation du Hcéres (https://www.univ-tours.fr/medias/fichier/rapport-de-finitif-universite-de-tours_1707988203415-pdf?ID_FICHE=532160&INLINE=FALSE, p. 6) indique 1971 comme date de création.
- **statut_juridique** : statuts de l'université, art. 1 (version du 7 juillet 2025, p. 3 du PDF), et code de l'éducation, art. D. 711-1 (LEGIARTI000051247194, en vigueur depuis le 1er mars 2025), qui applique « le statut d'université » aux EPSCP qu'il énumère, dont Tours (I, 73°).
- **nom_officiel** : nom des statuts, de l'annuaire et de Sirene. Le PLF 2027 écrit « UNIVERSITE DE TOURS FRANCOIS RABELAIS ».
- **siege** : statuts, art. 1 (p. 3 du PDF) ; l'annuaire et Sirene donnent la même commune.
- **sigle** : laissé vide, ni les statuts (art. 1), ni l'annuaire, ni Sirene n'en donnent. Le rapport du Hcéres emploie « UT ».
- **tutelle : introuvable.** Les textes lus (décret n° 70-1174, art. 1er ; statuts de l'université ; code de l'éducation, art. D. 711-1) ne désignent pas d'autorité de tutelle de l'université, et sa page de l'annuaire de l'administration n'en indique pas. Le PLF 2027 donne un rattachement budgétaire au ministère « Enseignement supérieur, recherche et espace », qui n'est pas repris ici comme une tutelle.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene indique une entreprise active depuis le 1er janvier 1983. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation. Cette date n'est pas reprise pour l'année de création.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN 193708005, sous le libellé « UNIVERSITE DE TOURS FRANCOIS RABELAIS », statut « EPSCP », catégorie « Universités et assimilés », programme 150. La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
