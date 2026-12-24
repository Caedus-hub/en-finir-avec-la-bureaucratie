---
entite: UNIVERSI-7
bloc: identite
nom_officiel: Université de Montpellier
sigle: UM
siren: 130029796
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP) expérimental
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 2021-1207 du 20 septembre 2021 portant création de l'Université de Montpellier et approbation de ses statuts, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000044070069
annee_creation: 2021
siege: Montpellier
site_officiel: https://www.umontpellier.fr
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des établissements expérimentaux du code de l'éducation (art. D. 711-6-1, 12°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/16b86640-e14a-4997-bea0-1951b56ef676
  - nom_officiel, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%2216b86640-e14a-4997-bea0-1951b56ef676%22&limit=1
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000044070069
  - tutelle: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000044070027
  - statut_juridique: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000044070053
  - siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000048070627
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000044069463
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052219589
  - sigle: https://www.umontpellier.fr/
  - site_officiel: https://www.umontpellier.fr/mentions-legales
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130029796
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=130029796
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13002979600013
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130029796
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 2021-1207 du 20 septembre 2021 (JORFTEXT000044069463, version consolidée LEGITEXT000044070003), article 1er (LEGIARTI000044070069, en vigueur depuis le 22 septembre 2021) : « Est créée l'Université de Montpellier, établissement public à caractère scientifique, culturel et professionnel expérimental au sens de l'article 1er de l'ordonnance du 12 décembre 2018 susvisée. »
- **annee_creation** : 2021, année du décret qui crée l'établissement actuel. Selon la notice du décret, il se substitue à compter du 1er janvier 2022 à l'université de Montpellier créée par le décret n° 2014-1038 du 11 septembre 2014. Sirene indique le 22 septembre 2021 comme date de début d'activité.
- **statut_juridique** : article 1er du décret et article 1er des statuts annexés (LEGIARTI000044070053). L'établissement figure au 12° de l'article D. 711-6-1 du code de l'éducation (LEGIARTI000052219589, en vigueur depuis le 10 septembre 2025), qui liste les établissements expérimentaux. L'École nationale supérieure de chimie de Montpellier en est un établissement-composante et garde sa personnalité morale ; elle a sa propre ligne dans la liste (ENSC-MONTPELLIER).
- **tutelle** : article 2 du décret (LEGIARTI000044070027, en vigueur) : l'établissement est placé « sous la tutelle du ministre chargé de l'enseignement supérieur ». Le même article confie au recteur de la région académique d'Occitanie le contrôle administratif et budgétaire.
- **siege** : 163 rue Auguste-Broussonnet, Montpellier (article 2 des statuts, LEGIARTI000048070627, annuaire et Sirene).
- **sigle** : « UM » est l'abréviation employée par l'université sur son site ; ni l'annuaire, ni les articles du décret cités ici, ni Sirene n'en donnent.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». L'université précédente, SIREN 130020548, y est fermée. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « UNIVERSITE DE MONTPELLIER », statut « EPSCP », catégorie « Universités et assimilés », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
