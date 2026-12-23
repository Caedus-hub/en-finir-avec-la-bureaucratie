---
entite: UNIVERSI-3
bloc: identite
nom_officiel: Université de Brest
sigle:
siren: 941298317
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel expérimental
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 2025-177 du 24 février 2025 portant création de l'Université de Brest et approbation de ses statuts, art. 1
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051245817
annee_creation: 2025
siege: Brest
site_officiel: https://www.univ-brest.fr/
perimetre: inclus
perimetre_motif: Établissement public expérimental d'enseignement supérieur, cité à l'article D. 711-6-1 du code de l'éducation (23°) et parmi les établissements de la catégorie d'opérateurs « Universités et assimilés » du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/b3c96997-3a94-44fc-8f06-a44325e0e6ce
  - nom_officiel, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22b3c96997-3a94-44fc-8f06-a44325e0e6ce%22&limit=1
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/941298317
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=941298317
  - siren, categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/94129831700012
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051245817
  - nom_officiel, statut_juridique, texte_fondateur, tutelle, annee_creation, siege: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000051244713
  - tutelle: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051245819
  - nom_officiel, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051245853
  - perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052219589
  - perimetre: https://www.assemblee-nationale.fr/dyn/contenu/visualisation/1128257/file/PAP%202027%20-%20Recherche%20et%20enseignement%20sup%C3%A9rieur.pdf
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (archives LEGI, Freemium_legi_global_20261108-140000, et JORF), état au 8 novembre 2026.
- **texte_fondateur** : décret n° 2025-177 du 24 février 2025 (JORFTEXT000051244713, JO du 25 février 2025), article 1 (LEGIARTI000051245817, en vigueur depuis le 26 février 2025) : « Est créée l'Université de Brest, établissement public à caractère scientifique, culturel et professionnel expérimental au sens de l'article 1er de l'ordonnance du 12 décembre 2018 susvisée. » L'Institut national polytechnique de Bretagne (« Bretagne INP ») en est un établissement-composante.
- **annee_creation** : 2025, année du décret qui crée l'établissement actuel ; il entre en vigueur le 1er mars 2025 (art. 16), date que donne aussi Sirene. L'établissement « reprend les biens, droits et obligations de l'Université de Brest » (art. 3) qui le précédait, érigée en établissement public à compter du 1er janvier 1971 par le décret n° 70-1174 du 17 décembre 1970, dans sa version d'origine (LEGIARTI000031149574).
- **tutelle** : article 2 du décret (LEGIARTI000051245819) : « L'établissement public expérimental est placé sous la tutelle du ministre chargé de l'enseignement supérieur. » Le recteur de la région académique de Bretagne en assure le contrôle administratif et budgétaire.
- **siege** : article 1er des statuts annexés au décret (LEGIARTI000051245853) : 3, rue Matthieu-Gallou à Brest.
- **nom_officiel** et **sigle** : le décret, l'annuaire et Sirene écrivent « Université de Brest », sans sigle. Le site de l'établissement emploie « Université de Bretagne Occidentale » et « UBO » ; le sigle est laissé vide.
- **siren, categorie_juridique** : unité active, catégorie 7383. L'ancienne unité 192903466, « UNIVERSITE BREST BRETAGNE OCCIDENTALE (UBO) », est cessée dans Sirene ; les mentions légales du site donnent le SIRET 94129831700012. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le projet annuel de performances 2027 (p. 118) cite l'Université de Brest parmi les établissements expérimentaux de la catégorie « Universités et assimilés ». Le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient « Université Brest » avec l'ancien SIREN 192903466. La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
