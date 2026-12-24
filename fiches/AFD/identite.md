---
entite: AFD
bloc: identite
nom_officiel: Agence française de développement
sigle: AFD
siren: 775665599
categorie_juridique: 4120
statut_juridique: Établissement public de l'État à caractère industriel et commercial
tutelle:
  - Ministère de l'Europe et des Affaires étrangères
  - Ministère de l'Économie, des Finances et de la Relance
  - Ministère des Outre-mer
texte_fondateur: Code monétaire et financier, art. L. 515-13
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000044981208
annee_creation: 1941
siege: Paris
site_officiel: https://www.afd.fr/fr
perimetre: inclus
perimetre_motif: Établissement public à caractère industriel et commercial placé sous la tutelle de l'État, chargé d'une mission permanente d'intérêt public (article L. 515-13 du code monétaire et financier).
rattachement:
sources:
  - nom_officiel, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/3a755272-b303-4e75-aa22-b6950262da46
  - nom_officiel, sigle, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/77566559900129
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=775665599
  - statut_juridique, texte_fondateur, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000044981208
  - statut_juridique: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000034461512
  - tutelle: https://www.senat.fr/rap/l20-138-34/l20-138-348.html
  - annee_creation: https://www.afd.fr/fr/notre-histoire
---

## Notes

- statut_juridique, texte_fondateur, perimetre : lus dans les données ouvertes de la DILA (archive Freemium_legi_global_20261108-140000.tar.gz). Article L. 515-13 du code monétaire et financier (LEGIARTI000044981208, en vigueur depuis le 01/01/2022) : « établissement public à caractère industriel et commercial placé sous la tutelle de l'Etat ». Article R. 515-6 (LEGIARTI000034461512, en vigueur depuis le 23/04/2017) : « établissement public de l'Etat à caractère industriel et commercial ». Ces articles fixent le statut actuel, ils ne sont pas l'acte de création.
- tutelle : les articles ci-dessus disent « l'Etat » sans désigner de ministère. Les trois ministères sont repris du rapport du Sénat sur le projet de loi de finances pour 2021 (mission Aide publique au développement), avec leurs intitulés de l'époque. Un compte rendu de la commission des finances du Sénat d'avril 2024 (https://www.senat.fr/compte-rendu-commissions/20240401/finan.html) cite les ministères chargés des affaires étrangères, de l'économie, et de l'intérieur et des outre-mer.
- annee_creation : la page « Notre histoire » du site date de 1941 la création de la Caisse centrale de la France libre, devenue en 1998 l'Agence française de développement ; l'annuaire de l'administration donne la même année. La date du 25/01/1984 donnée par Sirene n'est pas reprise.
- siren, categorie_juridique, sigle : avis de situation Sirene du 24/12/2026, p. 1 (4120).
