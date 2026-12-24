---
entite: UMPV
bloc: identite
nom_officiel: Université de Montpellier Paul-Valéry
sigle: UMPV
siren: 932490899
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP) expérimental
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 2024-840 du 16 juillet 2024 portant création de l'Université de Montpellier Paul-Valéry et approbation de ses statuts, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050005871
annee_creation: 2024
siege: Montpellier
site_officiel: https://www.umpv.fr
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des établissements expérimentaux du code de l'éducation (art. D. 711-6-1, 18°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - siege: https://lannuaire.service-public.gouv.fr/gouvernement/ab2fbf80-cbe2-4c5d-a7d9-9d17528ebe93
  - siege: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22ab2fbf80-cbe2-4c5d-a7d9-9d17528ebe93%22&limit=1
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050005871
  - tutelle: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050005873
  - nom_officiel, sigle: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050005899
  - sigle, statut_juridique, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050005909
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000050002110
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052219589
  - nom_officiel, sigle, site_officiel: https://www.umpv.fr/fr/mentions-legales-vie-privee
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/932490899
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=932490899
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/93249089900014
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D193410891
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 2024-840 du 16 juillet 2024 (JORFTEXT000050002110, version consolidée LEGITEXT000050005826), article 1er (LEGIARTI000050005871, en vigueur depuis le 18 juillet 2024) : « Est créée l'Université de Montpellier Paul-Valéry, établissement public à caractère scientifique, culturel et professionnel expérimental au sens de l'article 1er de l'ordonnance du 12 décembre 2018 susvisée. »
- **annee_creation** : 2024, année du décret qui crée l'établissement actuel. Selon la notice du décret, il se substitue à compter du 1er janvier 2025 à l'université Montpellier-III. Le site de l'université fait remonter celle-ci à 1970. Sirene indique le 18 juillet 2024 comme date de début d'activité.
- **nom_officiel** : nom du décret. L'annuaire écrit « Université de Montpellier Paul Valéry », sans trait d'union.
- **sigle** : donné par le préambule des statuts annexés au décret (LEGIARTI000050005899).
- **statut_juridique** : article 1er du décret et statuts annexés (LEGIARTI000050005909). L'établissement figure au 18° de l'article D. 711-6-1 du code de l'éducation (LEGIARTI000052219589, en vigueur depuis le 10 septembre 2025), qui liste les établissements expérimentaux. L'École nationale supérieure d'architecture de Montpellier, établissement-composante, garde sa personnalité morale et a sa propre ligne dans la liste (ENSA-12).
- **tutelle** : article 2 du décret (LEGIARTI000050005873, en vigueur) : l'établissement est placé « sous la tutelle du ministre chargé de l'enseignement supérieur ». Le même article confie au recteur de la région académique d'Occitanie le contrôle administratif et budgétaire.
- **siege** : « Le siège de l'UMPV est situé à Montpellier » (article 2 des statuts, LEGIARTI000050005909) ; route de Mende selon l'annuaire et Sirene.
- **site_officiel** : l'annuaire donne l'ancienne adresse, https://www.univ-montp3.fr, qui renvoie vers https://www.umpv.fr.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». L'université précédente, SIREN 193410891, y est fermée. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient l'établissement sous son nom actuel mais avec le SIREN de l'université précédente (193410891), au libellé « Université de Montpellier Paul-Valéry », statut « EPSCP », catégorie « Universités et assimilés », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
