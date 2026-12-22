---
entite: INRAE
bloc: identite
nom_officiel: Institut national de recherche pour l'agriculture, l'alimentation et l'environnement
sigle: INRAE
siren: 180070039
categorie_juridique: 7389
statut_juridique: Établissement public national à caractère scientifique et technologique
tutelle:
  - Ministre chargé de la recherche
  - Ministre chargé de l'agriculture
texte_fondateur: Décret n° 2019-1046 du 10 octobre 2019 relatif à l'organisation et au fonctionnement de l'Institut national de recherche pour l'agriculture, l'alimentation et l'environnement (code rural et de la pêche maritime, art. R. 831-1 et suivants)
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000039207211
annee_creation: 2020
siege: Paris
site_officiel: https://www.inrae.fr
perimetre: inclus
perimetre_motif: Opérateur de l'État rattaché au programme 172 « Recherches scientifiques et technologiques pluridisciplinaires », listé dans les données « Opérateurs de l'État » du PLF 2027.
rattachement:
sources:
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/180070039
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=INRAE
  - nom_officiel, sigle, siren, categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/18007003901803
  - nom_officiel, statut_juridique, tutelle, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000039207211
  - sigle, siege, site_officiel, annee_creation: https://lannuaire.service-public.gouv.fr/gouvernement/599da94e-8306-4e97-ab75-15d7a59af088
  - sigle, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=search(nom,%22agriculture%20alimentation%20environnement%22)&limit=20
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/
---

## Notes

- Texte fondateur lu dans les données ouvertes de la DILA (archive Freemium_jorf_global_20261108-140000.tar.gz), identifiant JORFTEXT000039207211 : « Décret n° 2019-1046 du 10 octobre 2019 relatif à l'organisation et au fonctionnement de l'Institut national de recherche pour l'agriculture, l'alimentation et l'environnement », NOR ESRR1918384D, publié au Journal officiel du 12 octobre 2019. Articles utilisés : article 2 (nouvel article R. 831-1 du code rural et de la pêche maritime : nom, sigle, statut d'établissement public national à caractère scientifique et technologique, tutelle conjointe du ministre chargé de la recherche et du ministre chargé de l'agriculture), article 24 (l'établissement est substitué à l'Institut national de recherche en sciences et technologies pour l'environnement et l'agriculture dans ses droits et obligations), article 27 (les mots « Institut national de la recherche agronomique » et « INRA » sont remplacés par « Institut national de recherche pour l'agriculture, l'alimentation et l'environnement » et « INRAE ») et article 28 (entrée en vigueur le 1er janvier 2020).
- annee_creation : 2020, date d'entrée en vigueur du décret (article 28). L'annuaire de l'administration indique que « L'INRAE est né le 1er janvier 2020 de la fusion entre l'Inra, Institut national de la recherche agronomique et l'Irstea ». Sirene donne le 1er janvier 1982 comme date de début d'activité de l'unité légale 180070039 : c'est la date de l'unité légale que l'INRAE a reprise de l'INRA, pas celle de la création de l'INRAE.
- tutelle : reprise de l'article R. 831-1 tel que rédigé par le décret. La page de l'annuaire de l'administration décrit, elle, une tutelle « du ministère chargé de l'Agriculture, et des ministères chargés de l'Éducation nationale, de l'Enseignement supérieur et de la Recherche » ; la fiche retient le texte réglementaire.
- Le texte fondateur est le décret de 2019 qui a réécrit les articles R. 831-1 et suivants du code rural et de la pêche maritime ; la version consolidée actuelle de ces articles n'a pas été lue (archive LEGI non consultée).
- nom_officiel : Sirene écrit la dénomination sans virgules (« INSTITUT NATIONAL DE RECHERCHE POUR L'AGRICULTURE L'ALIMENTATION ET L'ENVIRONNEMENT ») ; la fiche reprend la graphie du décret. Le nom de la liste des entités (« Institut national pour la recherche en agriculture, alimentation et environnement ») est celui du jaune budgétaire, pas le nom officiel.
- siren, categorie_juridique : catégorie 7389 « Établissement public national à caractère administratif » selon l'avis de situation Sirene (p. 1), alors que le décret qualifie l'INRAE d'établissement public à caractère scientifique et technologique ; la fiche donne le code Sirene tel quel et le statut du décret.
- La page https://annuaire-entreprises.data.gouv.fr/entreprise/180070039 refuse l'accès automatique (protection anti-robots) ; le SIREN, la dénomination, le sigle et la catégorie juridique ont été lus dans l'API Sirene et dans l'avis de situation Sirene (p. 1), qui sont dans les sources.
- siege : 147 rue de l'Université, 75007 Paris (annuaire de l'administration, API Sirene).
- perimetre : la ligne « INRAE - Institut national pour la recherche en agriculture, alimentation et environnement » figure dans le jeu de données PLF 2027 des emplois des opérateurs, programme 172, avec 9 237 emplois sous plafond prévus en 2027.
