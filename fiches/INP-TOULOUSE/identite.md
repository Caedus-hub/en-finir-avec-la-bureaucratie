---
entite: INP-TOULOUSE
bloc: identite
nom_officiel: Institut national polytechnique de Toulouse
sigle: Toulouse INP
siren: 193113818
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), institut national polytechnique assimilé aux universités
tutelle:
  - Ministère chargé de l'enseignement supérieur et de la recherche
texte_fondateur: Décret du 23 décembre 1970 portant érection d'universités et instituts nationaux polytechniques en établissements publics à caractère scientifique et culturel, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000034460742
annee_creation: 1970
siege: Toulouse
site_officiel: https://www.inp-toulouse.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050744811
  - texte_fondateur: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000034460742
  - statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000027747933
  - tutelle, nom_officiel, sigle, statut_juridique, annee_creation: https://www.hceres.fr/sites/default/files/media/downloads/a2021-ev-0311381h-dee-etab210020162-032246-rd.pdf
  - nom_officiel, sigle, siren, siege, site_officiel, perimetre: https://www.inp-toulouse.fr/fr/mentions-legales.html
  - nom_officiel, sigle, siren, siege, site_officiel: https://data.enseignementsup-recherche.gouv.fr/explore/dataset/fr-esr-principaux-etablissements-enseignement-superieur/download/?format=csv&q=193113818
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/193113818
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=193113818
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19311381800127
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D193113818
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (base LEGI, archive du 8 novembre 2026), Légifrance refusant l'accès automatique. Décret du 23 décembre 1970 (LEGITEXT000034460742, JORFTEXT000000850542), article 1er (LEGIARTI000050744811, version en vigueur depuis le 1er janvier 2025) : sont érigés en établissements publics, à compter du 1er janvier 1971, notamment les « Instituts nationaux polytechniques de Grenoble et Toulouse ».
- **annee_creation** : 1970. Les sources donnent trois dates proches. Le décret n° 69-930 du 14 octobre 1969, article 15 (LEGIARTI000019122143), érige « à compter du 1er janvier 1970 » chacun des instituts nationaux polytechniques listés à son annexe III, annexe qui n'a pas été lue ; le rapport du Hcéres dit l'établissement « créé le 1er janvier 1970 » ; le décret du 23 décembre 1970, qui nomme Toulouse, prend effet au 1er janvier 1971. Le jeu de données du ministère donne 1969.
- **tutelle** : rapport d'évaluation du Hcéres sur l'établissement (campagne 2019-2020), partie « Caractérisation de l'établissement » : « est un EPSCP sous tutelle du ministère de l'enseignement supérieur et de la recherche ». Le PLF 2027 rattache l'établissement au ministère « Enseignement supérieur, recherche et espace ».
- **statut_juridique** : l'article L. 711-2 du code de l'éducation classe les instituts nationaux polytechniques avec les universités.
- **sigle** : « Toulouse INP », employé par le site ; l'avis de situation Sirene donne « INPT ».
- **siren, categorie_juridique** : unité active, catégorie 7383, lue dans l'avis de situation Sirene (p. 1). La page de l'Annuaire des entreprises n'a pas été ouverte : valeurs lues dans l'API Recherche d'entreprises et dans l'avis de situation. La date de début d'activité de Sirene (1983) n'est pas reprise.
- **perimetre** : le jeu « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN, statut « EPSCP », programme 150. L'établissement ne figure pas sous un autre identifiant de la liste.
