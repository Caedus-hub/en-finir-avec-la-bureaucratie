---
entite: PN-REUNION
bloc: identite
nom_officiel: Parc national de la Réunion
sigle:
siren: 200008357
categorie_juridique: 7385
statut_juridique: Établissement public national à caractère administratif
tutelle:
  - Ministre chargé de la protection de la nature
texte_fondateur: Décret n° 2007-296 du 5 mars 2007, art. 25
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006868588
annee_creation: 2007
siege: La Plaine-des-Palmistes
site_officiel: https://www.reunion-parcnational.fr/fr
perimetre: inclus
perimetre_motif: Établissement public national selon le décret qui régit le parc (art. 25), inscrit parmi les opérateurs de l'État du PLF 2027 (catégorie « Parcs nationaux », programme 113).
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur, annee_creation, perimetre: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006868588
  - tutelle: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000034101517
  - nom_officiel, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/cf7d2eae-81a7-4d4b-8ea3-e504f1996167
  - nom_officiel, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22cf7d2eae-81a7-4d4b-8ea3-e504f1996167%22&limit=1
  - nom_officiel: https://www.reunion-parcnational.fr/fr
  - siege: https://www.reunion-parcnational.fr/fr/mentions-legales
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/200008357
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=200008357
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/20000835700036
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D200008357
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (base LEGI, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 2007-296 du 5 mars 2007 créant le Parc national de la Réunion, art. 25 (LEGIARTI000006868588, en vigueur depuis le 6 mars 2007) : « Un établissement public national à caractère administratif est créé pour assurer la gestion et l'aménagement du parc national de la Réunion. Il a son siège à Saint-Denis, dans le département de la Réunion. »
- **annee_creation** : 2007, année du décret n° 2007-296. Sirene donne la même année (entreprise active depuis le 5 mars 2007, avis de situation, p. 1).
- **statut_juridique** : mots de l'article 25 cité ci-dessus.
- **tutelle** : code de l'environnement, art. R. 331-22, I (LEGIARTI000034101517, en vigueur depuis le 1er mars 2017), lu dans les données ouvertes de la DILA (base LEGI) : « L'établissement public du parc national est placé sous la tutelle du ministre chargé de la protection de la nature. »
- **siege** : sources divergentes. Sirene, l'annuaire (« Plaine des Palmistes ») et les mentions légales du site du parc donnent 258 rue de la République, La Plaine-des-Palmistes, valeur retenue comme adresse actuelle (établissement siège actif depuis le 6 septembre 2011, avis de situation, p. 1). L'article 25 du décret de 2007, en vigueur, fixe le siège à Saint-Denis.
- **nom_officiel** : écrit « la Réunion » par le décret et l'annuaire, « La Réunion » par le site du parc.
- **sigle** : laissé vide, l'annuaire et Sirene n'en donnent pas.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie « 7385 - Autre établissement public national administratif à compétence territoriale limitée » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN de l'établissement, sous le libellé « PARC NATIONAL DE LA REUNION ». Statut « EPA », catégorie « Parcs nationaux », programme 113. La catégorie a sa propre fiche (PARCSNAT), qui regroupe onze établissements ; celui-ci ne figure pas sous un autre identifiant de la liste.
