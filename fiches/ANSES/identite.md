---
entite: ANSES
bloc: identite
nom_officiel: Agence nationale de sécurité sanitaire de l'alimentation, de l'environnement et du travail
sigle: Anses
siren: 130012024
categorie_juridique: 7389
statut_juridique: Établissement public de l'État à caractère administratif
tutelle:
  - Ministre chargé de l'agriculture
  - Ministre chargé de l'environnement
  - Ministre chargé de la santé
  - Ministre chargé du travail
texte_fondateur: Code de la santé publique, art. L. 1313-1 et R. 1313-1
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000046871906
annee_creation: 2010
siege: Maisons-Alfort
site_officiel: https://www.anses.fr/fr
perimetre: inclus
perimetre_motif: Opérateur de l'État rattaché au programme 206 « Sécurité et qualité sanitaires de l'alimentation », listé dans les données « Opérateurs de l'État » du PLF 2027.
rattachement:
sources:
  - nom_officiel, statut_juridique, tutelle, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000050926113
  - statut_juridique, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000046871906
  - nom_officiel, sigle, siege, site_officiel, annee_creation: https://lannuaire.service-public.gouv.fr/gouvernement/2c2e2b5d-6094-49b7-8f18-a27cf86cfbd4
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13001202400183
  - siren, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/130012024
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=130012024
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-operateurs-emplois-des-operateurs/records?where=search(%22ANS%C3%A9S%22)&limit=5
---

## Notes

- nom_officiel, statut_juridique et tutelle : article R. 1313-1 du code de la santé publique (LEGIARTI000050926113), qui désigne l'agence comme « établissement public à caractère administratif placé sous la tutelle des ministres chargés de l'agriculture, de l'environnement, de la santé et du travail ». L'article L. 1313-1 (LEGIARTI000046871906, en vigueur depuis le 1er janvier 2024) la qualifie d'« établissement public de l'Etat à caractère administratif » et la nomme « Agence nationale chargée de la sécurité sanitaire de l'alimentation, de l'environnement et du travail ». La fiche retient la forme de l'article R. 1313-1, qui est aussi la dénomination Sirene.
- Les deux articles ont été lus dans les données ouvertes de la DILA, archive `Freemium_legi_global_20261108-140000.tar.gz` (LEGI), code de la santé publique (LEGITEXT000006072665), partie législative, livre III, titre Ier, chapitre III « Agence nationale chargée de la sécurité sanitaire de l'alimentation, de l'environnement et du travail » : article L. 1313-1 (LEGIARTI000046871906, version en vigueur) et article R. 1313-1 (LEGIARTI000050926113, version en vigueur). Les liens Légifrance sont formés avec ces identifiants (Légifrance refuse les accès automatiques).
- tutelle : la page de l'annuaire de l'administration cite en plus le ministre chargé de la consommation. La fiche s'en tient à l'article R. 1313-1, qui en nomme quatre.
- annee_creation : l'annuaire de l'administration indique que l'Anses « résulte de la fusion, au 1er juillet 2010 » de l'Agence française de sécurité sanitaire des aliments (AFSSA) et de l'Agence française de sécurité sanitaire de l'environnement et du travail (AFSSET). Dans les données de la DILA, la première version de l'article L. 1313-1 relatif à l'agence (LEGIARTI000021665988) est en vigueur à compter du 1er juillet 2010. L'avis de situation Sirene donne la même date (« Entreprise active depuis le 01/07/2010 »).
- siren, categorie_juridique et siege : l'avis de situation Sirene du siège (SIRET 13001202400183), page 1, donne le code 7389 (« Établissement public national à caractère administratif »), une unité active et un siège au 14 rue Pierre et Marie Curie, à Maisons-Alfort. Depuis la machine de rédaction, la page annuaire-entreprises.data.gouv.fr renvoyait une redirection de protection anti-robots ; son adresse est formée avec le SIREN lu dans l'API, comme le prévoit la règle 4 du guide.
- perimetre : dans les données PLF 2027 « Opérateurs de l'État – emplois des opérateurs » (data.economie.gouv.fr), la ligne « ANSéS - Agence nationale de sécurité sanitaire, de l'alimentation, de l'environnement et du travail » relève de la mission « Agriculture et alimentation », programme 206. Elle compte 1 311 emplois sous plafond au PLF 2027.
- La liste des entités contient aussi l'identifiant ANSES-2, qui désigne la même agence d'après l'annuaire de l'administration. Cette fiche-ci est l'entrée principale (vague 1).
