---
entite: UNIVERSI-11
bloc: identite
nom_officiel: Université de Rennes
sigle:
siren: 130030513
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel expérimental
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 2022-1474 du 24 novembre 2022 portant création de l'Université de Rennes et approbation de ses statuts, art. 1
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000046634191
annee_creation: 2022
siege: Rennes
site_officiel: https://www.univ-rennes.fr/
perimetre: inclus
perimetre_motif: Établissement public expérimental d'enseignement supérieur, cité à l'article D. 711-6-1 du code de l'éducation (15°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/95d0cc7d-2ee2-45a1-bdb7-7374a274cb55
  - nom_officiel, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%2295d0cc7d-2ee2-45a1-bdb7-7374a274cb55%22&limit=1
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130030513
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=130030513
  - siren, categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/13003051300019
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000046634191
  - nom_officiel, statut_juridique, texte_fondateur, tutelle, annee_creation, siege: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000046619040
  - tutelle: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000046634193
  - nom_officiel, statut_juridique, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000046634235
  - perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052219589
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130030513
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (archives LEGI et JORF, état au 8 novembre 2026).
- **texte_fondateur** : décret n° 2022-1474 du 24 novembre 2022 (JORFTEXT000046619040, JO du 27 novembre 2022), article 1 (LEGIARTI000046634191, en vigueur depuis le 28 novembre 2022) : « Est créée l'Université de Rennes, établissement public à caractère scientifique, culturel et professionnel expérimental au sens de l'article 1er de l'ordonnance du 12 décembre 2018 susvisée. » L'annuaire de l'administration renvoie à ce décret.
- **Établissements-composantes** (même article) : École des hautes études en santé publique, École nationale supérieure de chimie de Rennes, École normale supérieure de Rennes, Institut d'études politiques de Rennes et Institut national des sciences appliquées de Rennes. Ils conservent leur personnalité morale (statuts, art. 1).
- **annee_creation** : 2022, année du décret ; l'établissement est créé le lendemain de sa publication et se substitue à l'université Rennes-I à compter du 1er janvier 2023 (notice du décret, art. 3 et 18). Le site de l'université la présente comme l'héritière d'une université fondée à Nantes en 1461.
- **tutelle** : article 2 du décret (LEGIARTI000046634193) : l'établissement « est placé sous la tutelle du ministre chargé de l'enseignement supérieur ». Le recteur de la région académique de Bretagne en assure le contrôle administratif et budgétaire.
- **siege** : « Son siège est fixé à Rennes » (statuts annexés au décret, art. 1, LEGIARTI000046634235).
- **sigle** : laissé vide, ni le décret, ni l'annuaire, ni Sirene n'en donnent.
- **siren, categorie_juridique** : unité active dans Sirene sous la dénomination « UNIVERSITE DE RENNES », catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene donne une entreprise active depuis le 28 novembre 2022. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation. L'ancienne unité 193509361, « UNIVERSITE DE RENNES I », est cessée dans Sirene.
- **perimetre** : code de l'éducation, article D. 711-6-1, 15° (LEGIARTI000052219589, en vigueur depuis le 10 septembre 2025) : « Université de Rennes : décret n° 2022-1474 du 24 novembre 2022 ». Le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « Université de Rennes », statut « EPSCP », catégorie « Universités et assimilés », programme 150. La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste ; l'université Rennes 2 (UNIVERSI-12) est un établissement distinct.
