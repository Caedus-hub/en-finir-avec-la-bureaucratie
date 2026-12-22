---
entite: ONACVG
bloc: identite
nom_officiel: Office national des combattants et des victimes de guerre
sigle: ONaCVG
siren: 180007015
categorie_juridique: 7389
statut_juridique: Établissement public national à caractère administratif
tutelle:
  - Ministre de la défense
texte_fondateur: Code des pensions militaires d'invalidité et des victimes de la guerre, art. L. 611-1 à L. 611-7
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000045293328
annee_creation: 1916
siege: Paris
site_officiel: https://www.onac-vg.fr/
perimetre: inclus
perimetre_motif: Opérateur de l'État rattaché au programme 169, listé dans le jaune « Opérateurs de l'État » du PLF 2027.
rattachement:
sources:
  - nom_officiel, statut_juridique, tutelle, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000045293328
  - sigle, siren, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/9b3c0efc-def8-4dd2-b1cd-ae90f077ba7e
  - sigle, siren, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=search(nom,%22combattants%22)%20and%20type_organisme!=%22Service%20d%C3%A9concentr%C3%A9%22&limit=50
  - siren, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/180007015
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=office%20national%20des%20combattants%20et%20des%20victimes%20de%20guerre
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18000701500019
  - annee_creation, statut_juridique: https://www.ccomptes.fr/sites/default/files/2026-02/20260227-S2025-1876-ONACVG.pdf
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-operateurs-emplois-des-operateurs/records?where=search(%22combattants%22)&limit=5
---

## Notes

- `nom_officiel`, `statut_juridique`, `tutelle` : article L. 611-1 du code des pensions militaires d'invalidité et des victimes de la guerre (« L'Office national des combattants et des victimes de guerre est un établissement public national à caractère administratif placé sous la tutelle du ministre de la défense »), en vigueur depuis le 1er janvier 2023, dans sa rédaction issue de la loi n° 2022-297 du 2 mars 2022. Texte lu dans les données ouvertes de la DILA, archive LEGI `Freemium_legi_global_20261108-140000.tar.gz`, texte LEGITEXT000006074068 (Code des pensions militaires d'invalidité et des victimes de la guerre), article L611-1, identifiant LEGIARTI000045293328. Les missions sont fixées par les articles L. 611-3 à L. 611-7 du même code ; la partie réglementaire (livre VI, titre Ier, art. R. 611-1 et suivants) précise les compétences.
- `tutelle` : le code nomme le « ministre de la défense » ; l'annuaire de l'administration classe l'Office parmi les établissements publics du ministère des Armées et des Anciens combattants, et la Cour des comptes écrit qu'il est « placé sous la tutelle du ministère des armées et des anciens combattants ».
- `sigle` : l'annuaire de l'administration écrit « ONaCVG » ; Sirene et la Cour des comptes écrivent « ONACVG ».
- `annee_creation` : 1916 d'après la Cour des comptes (observations définitives S2025-1876 sur l'ONACVG, février 2026, introduction, p. 12 du PDF) : « l'histoire de l'Office a débuté […] le 2 mars 1916, [par la création] d'un Office national des mutilés et réformés de guerre ». La même page précise que la première mention de « l'Office national des anciens combattants et des victimes de guerre », sous cette forme, date d'un décret de 1946, et que l'Office a reçu son nom actuel le 1er janvier 2023 en application de la loi n° 2022-297 du 2 mars 2022. L'annuaire de l'administration indique aussi que l'Office « accompagne depuis 1916 » combattants et victimes. Sirene donne le 1er janvier 1942 comme date de création de l'unité légale : c'est une date d'immatriculation, pas reprise ici.
- `siege` : Hôtel national des Invalides, 129 rue de Grenelle, 75007 Paris (annuaire de l'administration ; avis de situation Sirene du siège, SIRET 180 007 015 00019).
- `siren` : l'Annuaire des entreprises (annuaire-entreprises.data.gouv.fr) a refusé l'accès automatique lors de la rédaction ; le SIREN se lit aussi sur la page de l'annuaire de l'administration (« SIREN : 180007015 ») et sur l'avis de situation Sirene. Unité légale active (`etat_administratif` = A).
- `perimetre` : ligne « ONaCVG - Office nationale des combattants et victimes de guerre », programme 169, 750 emplois sous plafond au PLF 2027 dans le jeu de données du jaune « Opérateurs de l'État ».
- `site_officiel` : le site www.onac-vg.fr renvoie un contrôle anti-robot à l'accès automatique ; l'adresse est celle que donne l'annuaire de l'administration.
