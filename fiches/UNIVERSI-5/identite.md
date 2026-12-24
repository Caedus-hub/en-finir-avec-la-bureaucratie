---
entite: UNIVERSI-5
bloc: identite
nom_officiel: Université de Lille
sigle:
siren: 130029754
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel expérimental
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 2021-1206 du 20 septembre 2021 portant création de l'Université de Lille et approbation de ses statuts, art. 1
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000044069884
annee_creation: 2021
siege: Lille
site_officiel: https://www.univ-lille.fr/
perimetre: inclus
perimetre_motif: Établissement public expérimental d'enseignement supérieur, cité à l'article D. 711-6-1 du code de l'éducation (11°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/2350726b-1199-48ef-8172-cd85fe151732
  - nom_officiel, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%222350726b-1199-48ef-8172-cd85fe151732%22&limit=1
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000044069884
  - nom_officiel, statut_juridique, tutelle, texte_fondateur, annee_creation, siege: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000044069299
  - tutelle: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000044069886
  - nom_officiel, statut_juridique, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000044069920
  - nom_officiel, siren: https://www.univ-lille.fr/mentions-legales
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052219589
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130029754
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130029754
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=130029754
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13002975400012
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **texte_fondateur** : décret n° 2021-1206 du 20 septembre 2021 (JORFTEXT000044069299, JO du 21 septembre 2021), article 1 (LEGIARTI000044069884, en vigueur depuis le 22 septembre 2021) : « Est créée l'Université de Lille, établissement public à caractère scientifique, culturel et professionnel expérimental. »
- **annee_creation** : 2021, année du décret qui crée l'établissement actuel. Il se substitue à l'université de Lille qui le précédait et en reçoit les biens, droits et obligations (art. 3 et 9) à compter du 1er janvier 2022 (art. 16). Cette première université de Lille avait été créée par le décret n° 2017-1329 du 11 septembre 2017 (LEGITEXT000035543363), abrogé au 1er janvier 2022. Sirene indique une entreprise active depuis le 22 septembre 2021.
- **statut_juridique** : article 1 du décret et article 1 des statuts annexés (LEGIARTI000044069920), qui se réfèrent à l'ordonnance n° 2018-1131 du 12 décembre 2018. L'établissement est cité à l'article D. 711-6-1 du code de l'éducation (LEGIARTI000052219589).
- **tutelle** : article 2 du décret (LEGIARTI000044069886, en vigueur depuis le 22 septembre 2021) : « L'Université de Lille est placée sous la tutelle du ministre chargé de l'enseignement supérieur. » Le recteur de la région académique Hauts-de-France en assure le contrôle administratif et budgétaire.
- **siege** : 42, rue Paul-Duez à Lille (article 1 des statuts, annuaire et Sirene).
- **sigle** : laissé vide, ni le décret, ni l'annuaire, ni Sirene n'en donnent.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383. Les mentions légales du site donnent le même SIREN. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN 130029754, sous le libellé « UNIVERSITE DE LILLE », statut « EPSCP », catégorie « Universités et assimilés », programme 150. La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste. Les établissements-composantes (École nationale supérieure des arts et industries textiles, Institut d'études politiques de Lille, École nationale supérieure d'architecture et de paysage de Lille, École supérieure de journalisme de Lille) sont distincts de l'université.
