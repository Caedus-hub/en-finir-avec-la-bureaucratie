---
entite: IRD
bloc: identite
nom_officiel: Institut de recherche pour le développement
sigle: IRD
siren: 180006025
categorie_juridique: 7389
statut_juridique: Établissement public national à caractère scientifique et technologique
tutelle:
  - Ministre chargé de la recherche
  - Ministre chargé du développement international
texte_fondateur: Code de la recherche, art. R. 325-1 (partie réglementaire, livre III, titre II, chapitre V)
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048770466
annee_creation: 1943
siege: Marseille
site_officiel: https://www.ird.fr/
perimetre: inclus
perimetre_motif: L'article R. 325-1 du code de la recherche qualifie l'IRD d'établissement public national à caractère scientifique et technologique, placé sous la tutelle des ministres chargés de la recherche et du développement international.
rattachement:
sources:
  - nom_officiel, statut_juridique, tutelle, texte_fondateur, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048770466
  - nom_officiel, sigle, siren, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/6091df85-7eb7-48e6-b88e-f2b51659ffe4
  - annee_creation, siege, statut_juridique: https://www.ird.fr/lird-presentation-et-historique
  - siren, sigle, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=institut%20de%20recherche%20pour%20le%20developpement
  - siren, sigle, categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/18000602500159
---

## Notes

- texte_fondateur, statut_juridique, tutelle : lu dans les données ouvertes de la DILA (archive Freemium_legi_global_20261108-140000, code de la recherche LEGITEXT000006071190), article R. 325-1 du code de la recherche, identifiant LEGIARTI000048770466, en vigueur depuis le 1er janvier 2024 : « L'Institut de recherche pour le développement est un établissement public national à caractère scientifique et technologique. Il est placé sous la tutelle conjointe des ministres chargés de la recherche et du développement international. » Les 47 archives quotidiennes LEGI publiées du 8 novembre au 21 décembre 2026 ne contiennent aucune modification des articles R. 325-1 à R. 325-5. Les articles du chapitre V (R. 325-1 et suivants) fixent les missions, l'organisation et le fonctionnement de l'institut.
- Cet article a été créé par le décret n° 2023-1321 du 27 décembre 2023 portant partie réglementaire du code de la recherche (JORFTEXT000048709359), d'après les liens de l'article dans la même archive. L'annuaire de l'administration cite encore, sous « Textes de loi et références », un texte « Organisation et fonctionnement de l'IRD » (LEGITEXT000005626881), absent de l'archive LEGI consultée.
- tutelle : le code de la recherche nomme les ministres chargés de la recherche et du développement international. L'annuaire de l'administration et le site de l'institut parlent du ministère chargé de l'enseignement supérieur et de la recherche et du ministère chargé des affaires étrangères ; la fiche reprend les termes du code.
- annee_creation : la page « L'IRD : présentation et historique » du site de l'institut indique « Créé en 1943 ». L'annuaire de l'administration écrit que l'origine de l'IRD « remonte à 1937 ». Le texte de création de 1943 n'a pas été cherché dans le Journal officiel de l'époque. La date du 1er janvier 1983 donnée par Sirene (« Entreprise active depuis le 01/01/1983 ») concerne l'unité légale, pas la création de l'institut.
- categorie_juridique : l'avis de situation Sirene du siège (SIRET 18000602500159), page 1, donne « 7389 - Établissement public national à caractère administratif ». Le code de la recherche qualifie l'institut d'établissement public à caractère scientifique et technologique : le code Sirene est repris tel quel, et statut_juridique suit le code de la recherche. L'unité est active (etat_administratif « A » dans l'API Sirene).
- siren : la page de l'Annuaire des entreprises (annuaire-entreprises.data.gouv.fr) a refusé l'accès automatique ; le SIREN se lit sur l'avis de situation Sirene et sur la page de l'annuaire de l'administration.
- siege : 44 boulevard de Dunkerque, Marseille (annuaire de l'administration ; API Sirene : 13002 Marseille). Le site de l'institut indique que le siège est à Marseille depuis 2008.
- La liste des entités contient aussi IRD-2, ligne de l'annuaire de l'administration qui désigne le même institut (même page de l'annuaire, 6091df85-7eb7-48e6-b88e-f2b51659ffe4).
