---
entite: INRIA
bloc: identite
nom_officiel: Institut national de recherche en informatique et en automatique
sigle: INRIA
siren: 180089047
categorie_juridique: 7389
statut_juridique: Établissement public national à caractère scientifique et technologique
tutelle:
  - Ministre chargé de la recherche
  - Ministre chargé de l'industrie
texte_fondateur: Code de la recherche, art. R. 326-1 et suivants
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048770538
annee_creation: 1979
siege: Le Chesnay-Rocquencourt
site_officiel: https://www.inria.fr
perimetre: inclus
perimetre_motif: Opérateur de l'État rattaché au programme 172 « Recherches scientifiques et technologiques pluridisciplinaires », listé dans les emplois des opérateurs du PLF 2027 ; l'article R. 326-1 du code de la recherche en fait un établissement public national.
rattachement:
sources:
  - nom_officiel, sigle, statut_juridique, tutelle, texte_fondateur, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048770538
  - nom_officiel, site_officiel, siege: https://lannuaire.service-public.gouv.fr/gouvernement/1774a61b-42e1-4272-b6bb-7ba4cc44b8ac
  - nom_officiel, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%221774a61b-42e1-4272-b6bb-7ba4cc44b8ac%22
  - siren, sigle, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18008904700013
  - siren, sigle, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=180089047
  - annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000519325
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/table/?q=INRIA
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-operateurs-emplois-des-operateurs/records?where=search(%22INRIA%22)&limit=5
---

## Notes

- **texte_fondateur, statut_juridique, tutelle** : lu dans les données ouvertes de la DILA (archive `Freemium_legi_global_20261108-140000.tar.gz`, code de la recherche LEGITEXT000006071190), article R. 326-1 (LEGIARTI000048770538, en vigueur depuis le 1er janvier 2024) : « L'Institut national de recherche en informatique et en automatique (INRIA) est un établissement public national à caractère scientifique et technologique. Il est placé sous la tutelle du ministre chargé de la recherche et du ministre chargé de l'industrie. » Les articles R. 326-1 à R. 326-18 forment la section unique « Institut national de recherche en informatique et en automatique (INRIA) » du chapitre VI, titre II, livre III de la partie réglementaire. Aucune modification de cet article dans les archives incrémentales LEGI publiées depuis le 8 novembre 2026.
- Ces articles reprennent le décret n° 85-831 du 2 août 1985 portant organisation et fonctionnement de l'institut national de recherche en informatique et en automatique (JORFTEXT000000689250, LEGITEXT000006065104), abrogé au 1er janvier 2024 par l'article 9 du décret n° 2023-1321 du 27 décembre 2023 (lu dans la même archive LEGI).
- **annee_creation** : lu dans les données ouvertes de la DILA (archive `Freemium_jorf_global_20261108-140000.tar.gz`), JORFTEXT000000519325 : « Décret n° 79-1158 du 27 décembre 1979 création d'un Institut national de recherches en informatique et en automatique (INRIA), établissement public à caractère administratif, placé sous la tutelle du ministre de l'industrie ». Pour ce texte ancien, l'archive ne contient que l'intitulé, pas le corps des articles. Dans la même archive, le décret n° 79-1216 du 31 décembre 1979 (JORFTEXT000000519599) organise la dévolution des biens, droits et obligations de l'Institut de recherche d'informatique et d'automatique (IRIA) à l'Agence de l'informatique et à l'INRIA, à compter du 1er janvier 1980. L'IRIA avait été créé par la loi n° 67-7 du 3 janvier 1967 portant création d'organismes de recherche (CNEXO, ANVAR, IRIA) (JORFTEXT000000692719) ; c'est ce texte que l'annuaire de l'administration présente comme « Création de l'INRIA ». Le texte que l'annuaire présente comme « Organisation de l'INRIA » (JORFTEXT000000877034) est, dans la même archive, le décret n° 67-722 du 25 août 1967 relatif à l'Institut de recherche d'informatique et d'automatique. La fiche retient 1979, année du décret qui crée l'INRIA lui-même.
- **categorie_juridique** : l'avis de situation Sirene (page 1) donne « 7389 - Établissement public national à caractère administratif », alors que le code de la recherche qualifie l'INRIA d'établissement public à caractère scientifique et technologique. La fiche reprend les deux sources telles quelles : le code Sirene pour categorie_juridique, le code de la recherche pour statut_juridique.
- **siege** : Sirene (avis de situation et API) situe le siège (SIRET 18008904700013, enseigne « INRIA SIEGE ») au domaine de Voluceau, 78150 Le Chesnay-Rocquencourt. L'annuaire de l'administration écrit « 78150 Rocquencourt ». Le code de la recherche ne fixe pas le siège.
- **siren** : la fiche https://annuaire-entreprises.data.gouv.fr/entreprise/180089047 a renvoyé une page de protection anti-robot ; elle n'a pas été contournée (règle 6). Le SIREN se lit sur l'avis de situation Sirene, document lisible. L'unité légale est active (`etat_administratif` = A) depuis le 1er mars 1983, date d'immatriculation au répertoire, qui n'est pas celle de la création de l'institut.
- **sigle** : le code de la recherche et Sirene écrivent « INRIA » ; l'annuaire de l'administration écrit « Inria ».
- **tutelle** : l'annuaire de l'administration décrit l'INRIA comme placé « sous la tutelle conjointe du ministère de l'Économie, des Finances et de l'Industrie et du ministère de l'Enseignement supérieur et de la Recherche ». La fiche reprend les fonctions ministérielles désignées par l'article R. 326-1.
- Le site https://www.inria.fr a renvoyé une page de vérification anti-robot ; il n'a pas été consulté autrement. site_officiel est lu dans l'annuaire de l'administration.
- data/entites.json contient aussi la ligne INRIA-2 (même institut, ligne issue de l'annuaire de l'administration).
