---
entite: IFREMER
bloc: identite
nom_officiel: Institut français de recherche pour l'exploitation de la mer
sigle: Ifremer
siren: 330715368
categorie_juridique: 4140
statut_juridique: Établissement public à caractère industriel et commercial
tutelle:
  - Ministre chargé de la recherche
  - Ministre chargé de la mer
  - Ministre chargé de l'environnement
texte_fondateur: Code de la recherche, art. R. 333-1 (issu du décret n° 2023-1321 du 27 décembre 2023 portant partie réglementaire du code de la recherche) ; création par le décret n° 84-428 du 5 juin 1984, art. 2
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048770894
annee_creation: 1984
siege: Plouzané
site_officiel: https://www.ifremer.fr/fr
perimetre: inclus
perimetre_motif: Opérateur de l'État rattaché au programme 172, listé dans le jaune « Opérateurs de l'État » du PLF 2027.
rattachement:
sources:
  - nom_officiel, sigle, statut_juridique, tutelle, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000048770894
  - nom_officiel, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000884642
  - nom_officiel, sigle, siege, site_officiel, annee_creation: https://lannuaire.service-public.gouv.fr/gouvernement/2a7c45c1-a0fb-4130-82dd-9ced0b08424e
  - annee_creation, site_officiel: https://www.ifremer.fr/fr/l-ifremer-en-bref
  - siren, sigle, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=330715368
  - siren, sigle, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/330715368
  - siren, sigle, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/33071536800032
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/
---

## Notes

- texte_fondateur, statut_juridique, tutelle : lu dans les données ouvertes de la DILA, archive LEGI `Freemium_legi_global_20261108-140000.tar.gz`, code de la recherche (LEGITEXT000006071190), article R. 333-1 (LEGIARTI000048770894), en vigueur depuis le 1er janvier 2024 : « L'Institut français de recherche pour l'exploitation de la mer (Ifremer) est un établissement public à caractère industriel et commercial. Il est placé sous la tutelle du ministre chargé de la recherche, du ministre chargé de la mer et du ministre chargé de l'environnement. » Cet article est issu du décret n° 2023-1321 du 27 décembre 2023 portant partie réglementaire du code de la recherche (JORFTEXT000048709359, NOR ESRJ2227040D, publié le 29 décembre 2023). Aucune modification de cet article dans les archives incrémentales LEGI publiées du 8 novembre au 21 décembre 2026.
- annee_creation : lu dans les données ouvertes de la DILA, même archive, décret n° 84-428 du 5 juin 1984 relatif à la création, à l'organisation et au fonctionnement de l'Institut français de recherche pour l'exploitation de la mer (JORFTEXT000000884642, publié le 8 juin 1984), art. 2 dans sa rédaction initiale : « Il est créé, sous le nom d'Institut français de recherche pour l'exploitation de la mer (Ifremer), un établissement public à caractère industriel et commercial ». Ce décret a été abrogé au 1er janvier 2024 par l'article 9 du décret n° 2023-1321 du 27 décembre 2023. Le site de l'Ifremer (« L'Ifremer en bref », rubrique Histoire) date la naissance de l'institut du 5 juin 1984 ; l'annuaire de l'administration écrit « Créé en 1984 ». Sirene indique une unité active depuis le 8 juin 1984.
- tutelle : l'annuaire de l'administration indique une tutelle conjointe du ministre chargé de la recherche et du ministre chargé des pêches maritimes, et cite encore comme texte de référence le décret n° 84-428, abrogé. La fiche retient les trois tutelles de l'article R. 333-1 du code de la recherche, en vigueur.
- categorie_juridique : l'avis de situation Sirene du siège (SIRET 33071536800032), page 1, donne « 4140 - Établissement public local à caractère industriel ou commercial ». La fiche reprend ce code tel quel ; le libellé « local » diffère du statut d'établissement public national sous tutelle ministérielle fixé par le code de la recherche.
- siren, siege : la page https://annuaire-entreprises.data.gouv.fr/entreprise/330715368 est formée avec le SIREN lu dans l'API (AGENT.md, règle 4) ; elle a renvoyé à l'agent une page de protection anti-robot, non contournée. Le SIREN, le sigle et le siège (Plouzané, 1625 route de Sainte-Anne) se lisent sur l'avis de situation Sirene et dans l'API.
- site_officiel : l'annuaire de l'administration donne « http://www.ifremer.fr », qui redirige vers https://www.ifremer.fr/fr, adresse retenue ici (page d'accueil du site, d'où part la page « L'Ifremer en bref » citée en source).
- perimetre : dans le jeu de données « PLF 2027 - Opérateurs - Emplois des opérateurs », la ligne « IFREMER - Institut français de recherche pour l'exploitation de la mer » relève du programme 172 « Recherches scientifiques et technologiques pluridisciplinaires » (rechercher « IFREMER » dans l'onglet Tableau).
