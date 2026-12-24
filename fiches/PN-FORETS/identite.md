---
entite: PN-FORETS
bloc: identite
nom_officiel: Parc national de forêts
sigle:
siren: 130025935
categorie_juridique: 7385
statut_juridique: Établissement public national à caractère administratif
tutelle:
  - Ministre chargé de la protection de la nature
texte_fondateur: Décret n° 2019-1132 du 6 novembre 2019, art. 22
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000039337130
annee_creation: 2019
siege: Arc-en-Barrois
site_officiel: https://www.forets-parcnational.fr/fr
perimetre: inclus
perimetre_motif: Établissement public national selon le décret qui régit le parc (art. 22), inscrit parmi les opérateurs de l'État du PLF 2027 (catégorie « Parcs nationaux », programme 113).
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur, annee_creation, siege, perimetre: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000039337130
  - tutelle: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000034101517
  - nom_officiel, site_officiel, siege: https://lannuaire.service-public.gouv.fr/gouvernement/c1538b4f-cae3-4601-ba5b-17d6cc67a37f
  - nom_officiel, site_officiel, siege: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22c1538b4f-cae3-4601-ba5b-17d6cc67a37f%22&limit=1
  - nom_officiel: https://www.forets-parcnational.fr/fr
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130025935
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=130025935
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13002593500011
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130012735
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (base LEGI, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 2019-1132 du 6 novembre 2019 créant le Parc national de forêts, art. 22 (LEGIARTI000039337130, en vigueur depuis le 8 novembre 2019) : « Un établissement public national à caractère administratif est créé pour assurer la gestion et l'aménagement du Parc national de forêts. Le siège de l'établissement public est à Arc-en-Barrois (Haute-Marne). »
- **annee_creation** : 2019, année du décret n° 2019-1132. Sirene donne la même année (entreprise active depuis le 8 novembre 2019, avis de situation, p. 1).
- **statut_juridique** : mots de l'article 22 cité ci-dessus.
- **tutelle** : code de l'environnement, art. R. 331-22, I (LEGIARTI000034101517, en vigueur depuis le 1er mars 2017), lu dans les données ouvertes de la DILA (base LEGI) : « L'établissement public du parc national est placé sous la tutelle du ministre chargé de la protection de la nature. »
- **siege** : 20 rue Anatole-Gabeur, Arc-en-Barrois, dans l'annuaire et Sirene ; même commune dans le décret de 2019.
- **sigle** : laissé vide, l'annuaire et Sirene n'en donnent pas.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie « 7385 - Autre établissement public national administratif à compétence territoriale limitée » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient l'opérateur « PARC NATIONAL DE FORETS » sous le SIREN 130012735. Dans Sirene, ce numéro est celui du GIP de préfiguration du parc national des forêts de Champagne et Bourgogne, cessé le 31 décembre 2019 ; le SIREN retenu ici est celui de l'établissement actif, 130025935. Statut « EPA », catégorie « Parcs nationaux », programme 113. La catégorie a sa propre fiche (PARCSNAT), qui regroupe onze établissements ; celui-ci ne figure pas sous un autre identifiant de la liste.
