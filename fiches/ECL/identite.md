---
entite: ECL
bloc: identite
nom_officiel: École centrale de Lyon
sigle: ECL
siren: 196901870
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), école extérieure aux universités
tutelle:
  - Ministère de l'Enseignement Supérieur, de la Recherche et de l'Espace
texte_fondateur: Décret n° 92-378 du 1er avril 1992 relatif à l'Ecole centrale de Lyon, art. 1 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000026514026
annee_creation: 1857
siege: Écully
site_officiel: https://www.ec-lyon.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des instituts et écoles extérieurs aux universités du code de l'éducation (art. D. 711-2, 2°, « Ecole centrale de Lyon ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/adfa74bb-efe5-4211-a104-e191426228ce
  - nom_officiel, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22adfa74bb-efe5-4211-a104-e191426228ce%22&limit=1
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000026514026
  - nom_officiel, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054870622
  - tutelle: https://www.ec-lyon.fr/sites/default/files/content/actualites/documents/2026-04/fiche-poste-directeur.pdf
  - annee_creation: https://www.ec-lyon.fr/centrale-lyon/letablissement/histoire-de-centrale-lyon
  - annee_creation, sigle: https://www.hceres.fr/sites/default/files/media/downloads/a2021-ev-0690187d-dee-etab210020365-032479-rd.pdf
  - nom_officiel, siege: https://www.ec-lyon.fr/mentions-legales
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/196901870
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=196901870
  - siren, categorie_juridique, nom_officiel, sigle, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19690187000010
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D196901870
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **texte_fondateur** : décret n° 92-378 du 1er avril 1992 relatif à l'Ecole centrale de Lyon (JORFTEXT000000356876, texte consolidé LEGITEXT000026513116), article 1 (LEGIARTI000026514026, en vigueur depuis le 22 octobre 2012). Il fixe le statut actuel de l'école et ne la crée pas.
- **annee_creation** : 1857, année donnée par le site de l'école (« Créée en 1857 ») et par le rapport du Hcéres (p. 8 du PDF : « L'ECL a été fondée en 1857 »), sous le nom d'École centrale lyonnaise pour l'industrie et le commerce. Étapes juridiques suivantes : loi n° 47-1562 du 21 août 1947 autorisant sa cession à l'État (JORFTEXT000000315809), décret d'organisation n° 48-278 du 12 février 1948 (JORFTEXT000000687159), statut d'EPSCP par le décret de 1992. Aucun texte lu ne dit « il est créé ».
- **statut_juridique** : décret de 1992, art. 1 : « établissement public à caractère scientifique, culturel et professionnel auquel s'applique le statut d'école extérieure aux universités » ; code de l'éducation, art. D. 711-2 (LEGIARTI000054870622, en vigueur depuis le 20 septembre 2026).
- **tutelle** : fiche de poste publiée par l'école en avril 2026 (p. 1 du PDF) : « sous tutelle du Ministère de l'Enseignement Supérieur, de la Recherche et de l'Espace ». Le décret de 1992 n'emploie pas le mot « tutelle » ; le décret n° 88-175 du 23 février 1988 (JORFTEXT000000315014), qu'il a abrogé, plaçait l'école sous la tutelle du ministre chargé de l'enseignement supérieur.
- **nom_officiel** : nom du décret, du code et de l'annuaire. L'école emploie aussi « Centrale Lyon » sur son site.
- **siege** : 36 avenue Guy de Collongue, Écully (annuaire, Sirene et site de l'école).
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene donne le 28 juillet 1966 comme date de début d'activité ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « ECOLE CENTRALE DE LYON », statut « EPSCP », catégorie « Ecoles et formations d'ingénieurs », programme 150, ministère « Enseignement supérieur, recherche et espace ». L'établissement ne figure pas sous un autre identifiant de la liste des entités.
