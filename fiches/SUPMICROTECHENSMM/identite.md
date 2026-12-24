---
entite: SUPMICROTECHENSMM
bloc: identite
nom_officiel: École nationale supérieure de mécanique et des microtechniques
sigle: SUPMICROTECH-ENSMM
siren: 192500825
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), école extérieure aux universités
tutelle:
  - Ministère en charge de l'enseignement supérieur et de la recherche
texte_fondateur: Décret n° 2018-285 du 18 avril 2018 relatif à l'Ecole nationale supérieure de mécanique et des microtechniques, art. 1 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050696380
annee_creation:
siege: Besançon
site_officiel: https://www.supmicrotech.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des instituts et écoles extérieurs aux universités du code de l'éducation (art. D. 711-2, 6-4°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/6a72eda0-e4ff-41e9-ad11-8b48a94ba784
  - nom_officiel, sigle, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%226a72eda0-e4ff-41e9-ad11-8b48a94ba784%22&limit=1
  - nom_officiel, statut_juridique, texte_fondateur, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050696380
  - nom_officiel, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054870622
  - nom_officiel, sigle, statut_juridique, tutelle: https://www.hceres.fr/sites/default/files/media/publications/rapports_evaluations/pdf/C2023-EV-0250082D-DEE-ETAB230023627-RD.pdf
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/192500825
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=192500825
  - siren, categorie_juridique, nom_officiel, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19250082500026
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D192500825
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **texte_fondateur** : décret n° 2018-285 du 18 avril 2018 (JORFTEXT000036819883, texte consolidé LEGITEXT000036823226), article 1 (LEGIARTI000050696380, en vigueur depuis le 1er décembre 2024) : l'école « est transformée en un établissement public à caractère scientifique, culturel et professionnel ». Il fixe le statut actuel d'une école déjà existante et abroge (art. 11) le décret n° 2015-1387 du 30 octobre 2015 relatif à la même école (LEGITEXT000031403624).
- **annee_creation** : laissée vide, les sources divergent et aucun texte lu ne crée expressément l'école. Le rapport du Hcéres de 2023 (p. 5 du PDF) donne « 1902, Laboratoire de Chronométrie, devenu École nationale supérieure de mécanique et des microtechniques en 1980 ». Un rapport précédent (https://www.hceres.fr/sites/default/files/media/publications/depot-evaluations/B2017-EV-0250082D-S1S1170013167-016645-RD.pdf) cite un institut de chronométrie en 1928, une école supérieure de chronométrie et de micromécanique en 1961, le nom actuel en 1979 et le statut d'établissement public administratif en 1986. La transformation en EPSCP date de 2018.
- **statut_juridique** : article 1 du décret de 2018 et article D. 711-2, 6-4° du code de l'éducation (LEGIARTI000054870622, en vigueur depuis le 20 septembre 2026), qui lui applique « le statut d'institut et d'école extérieurs aux universités ». L'école est un établissement-composante de l'Université Marie et Louis Pasteur (même article 1 du décret).
- **tutelle** : rapport du Hcéres de 2023, p. 5 du PDF : « sous tutelle du ministère en charge de l'enseignement supérieur et de la recherche ». L'article 1 du décret de 2018 ne nomme pas de tutelle.
- **sigle** : SUPMICROTECH-ENSMM selon l'annuaire et le Hcéres ; Sirene donne ENSMM.
- **site_officiel** : adresse donnée par l'annuaire. Le site n'a pas répondu lors de la consultation : son contenu n'a pas été lu.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene donne le 2 mai 1970 comme début d'activité ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation (p. 1).
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'école, statut « EPSCP », catégorie « Ecoles et formations d'ingénieurs », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre ligne dans la liste du projet (EFI). La liste des entités contient une seconde ligne pour la même école, issue de la liste des ODAC de l'Insee : ENSMM-BESANCON, « école nationale supérieure de mécanique et de microtechnique de Besançon ».
