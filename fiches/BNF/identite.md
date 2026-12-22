---
entite: BNF
bloc: identite
nom_officiel: Bibliothèque nationale de France
sigle: BnF
siren: 180046252
categorie_juridique: 7389
statut_juridique: Établissement public national à caractère administratif
tutelle:
  - Ministre chargé de la culture
texte_fondateur: Code du patrimoine, art. R. 341-1 (partie réglementaire, livre III, titre IV, chapitre Ier, section 1)
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000041688393
annee_creation: 1994
siege: Paris
site_officiel: https://www.bnf.fr/fr
perimetre: inclus
perimetre_motif: Opérateur de l'État rattaché au programme 334 « Livre et industries culturelles », listé dans les données « Opérateurs » du PLF 2027.
rattachement:
sources:
  - nom_officiel, statut_juridique, tutelle, siege, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000041688393
  - annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000545891
  - nom_officiel, siren, siege, site_officiel, texte_fondateur: https://lannuaire.service-public.gouv.fr/gouvernement/75fb0b28-d078-468f-9eea-1c8bf6ae4d92
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18004625200177
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/180046252
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=180046252
  - sigle, site_officiel: https://www.bnf.fr/fr
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/
---

## Notes

- nom_officiel, statut_juridique, tutelle, siege, texte_fondateur : lu dans les données ouvertes de la DILA, archive LEGI (Freemium_legi_global_20261108-140000), code du patrimoine (LEGITEXT000006074236), article R. 341-1 (LEGIARTI000041688393, en vigueur depuis le 6 mars 2020) : « La Bibliothèque nationale de France est un établissement public national à caractère administratif, placé sous la tutelle du ministre chargé de la culture. Son siège est à Paris. » L'annuaire de l'administration renvoie au même texte (« Code du patrimoine, Livre III, Titre IV, Chapitre Ier, Section 1 »).
- annee_creation : lu dans les données ouvertes de la DILA, archive LEGI (Freemium_legi_global_20261108-140000), texte LEGITEXT000006082797 / JORFTEXT000000545891 : « Décret n° 94-3 du 3 janvier 1994 portant création de la Bibliothèque nationale de France », publié au JO du 4 janvier 1994, aujourd'hui abrogé (état ABROGE dans LEGI). L'annuaire de l'administration indique aussi « La BNF, ainsi dénommée depuis 1994 ». L'avis de situation Sirene donne « Entreprise active depuis le 01/01/1994 » : c'est la date retenue par Sirene pour l'unité légale.
- siren, categorie_juridique : avis de situation Sirene du siège (SIRET 18004625200177), page 1 : code 7389 « Établissement public national à caractère administratif », unité active, siège 11 quai François Mauriac, 75013 Paris. L'Annuaire des entreprises a refusé l'accès automatique (protection anti-robot) : la page est donnée comme le demande le guide, avec le SIREN lu dans l'API ; le SIREN se lit aussi sur l'avis de situation et sur la page de l'annuaire de l'administration.
- sigle : la BnF écrit « BnF » sur son site ; Sirene et l'annuaire de l'administration écrivent « BNF ».
