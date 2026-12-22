---
entite: OFII
bloc: identite
nom_officiel: Office français de l'immigration et de l'intégration
sigle: OFII
siren: 180034027
categorie_juridique: 7389
statut_juridique: Établissement public administratif de l'État
tutelle:
  - Ministre chargé de l'immigration
  - Ministre chargé de l'intégration
texte_fondateur: Code de l'entrée et du séjour des étrangers et du droit d'asile, art. L. 121-1 et R. 121-1
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000042777599
annee_creation: 2009
siege: Paris
site_officiel: https://www.ofii.fr
perimetre: inclus
perimetre_motif: Opérateur de l'État rattaché au programme 104 « Intégration et accès à la nationalité française », listé dans le jeu de données « Opérateurs — emplois des opérateurs » du PLF 2027.
rattachement:
sources:
  - nom_officiel, sigle, siren, annee_creation, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/45a1764c-9f62-434d-960d-a9b176db0707
  - siren, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/180034027
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=180034027
  - categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/18003402700011
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000042777599
  - tutelle, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000042808556
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/table/?q=OFII
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-operateurs-emplois-des-operateurs/records?where=search(%22OFII%22)&limit=5
---

## Notes

- `statut_juridique`, `texte_fondateur` : lu dans les données ouvertes de la DILA (archive LEGI, `legi.tar.gz`, code en vigueur LEGITEXT000006070158, Code de l'entrée et du séjour des étrangers et du droit d'asile), article L. 121-1, identifiant LEGIARTI000042777599, en vigueur depuis le 1er mai 2021 : « L'Office français de l'immigration et de l'intégration est un établissement public administratif de l'Etat chargé, sur l'ensemble du territoire, du service public de l'accueil des étrangers titulaires, pour la première fois, d'un titre les autorisant à séjourner durablement en France. »
- `tutelle` : lu dans la même archive, article R. 121-1 du même code, identifiant LEGIARTI000042808556, en vigueur depuis le 1er mai 2021 : « L'Office français de l'immigration et de l'intégration est placé sous la tutelle des ministres chargés de l'immigration et de l'intégration. »
- L'annuaire de l'administration renvoie encore aux articles L. 5223-1 (LEGIARTI000037410829) et R. 5223-1 (LEGIARTI000031202677) du code du travail. D'après la même archive LEGI, ces deux articles sont abrogés depuis le 1er mai 2021 ; la fiche retient donc les articles du CESEDA en vigueur.
- `annee_creation` : l'annuaire de l'administration indique « Créé en 2009 ». Sirene donne le 2 novembre 1945 comme date de création de l'unité légale 180034027 ; cette date n'est pas retenue comme date de création de l'office.
- `categorie_juridique` : l'avis de situation Sirene (SIRET du siège 18003402700011) affiche « 7389 - Établissement public national à caractère administratif ». L'API Recherche d'entreprises donne `nature_juridique` 7389 et `etat_administratif` A.
- `siege` : 44 rue Bargue, 75015 Paris, d'après l'annuaire de l'administration et Sirene.
- La liste des entités contient aussi `OFII-2`, la même entité issue de l'annuaire de l'administration (identifiant 45a1764c-9f62-434d-960d-a9b176db0707).
