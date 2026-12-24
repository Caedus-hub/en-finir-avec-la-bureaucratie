---
entite: PA-GUYANE
bloc: identite
nom_officiel: Parc amazonien de Guyane
sigle:
siren: 200008431
categorie_juridique: 7385
statut_juridique: Établissement public national à caractère administratif
tutelle:
  - Ministre chargé de la protection de la nature
texte_fondateur: Décret n° 2007-266 du 27 février 2007, art. 26
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006868550
annee_creation: 2007
siege: Rémire-Montjoly
site_officiel: https://www.parc-amazonien-guyane.fr/fr
perimetre: inclus
perimetre_motif: Établissement public national selon le décret qui régit le parc (art. 26), inscrit parmi les opérateurs de l'État du PLF 2027 (catégorie « Parcs nationaux », programme 113).
rattachement:
sources:
  - statut_juridique, texte_fondateur, annee_creation, perimetre: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006868550
  - tutelle: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000034101517
  - nom_officiel, site_officiel, siege: https://lannuaire.service-public.gouv.fr/gouvernement/ffc9c178-5688-441a-968f-ff59ebe91a61
  - nom_officiel, site_officiel, siege: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22ffc9c178-5688-441a-968f-ff59ebe91a61%22&limit=1
  - nom_officiel: https://www.parc-amazonien-guyane.fr/fr
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/200008431
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=200008431
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/20000843100021
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D200008431
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (base LEGI, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 2007-266 du 27 février 2007 créant le parc national dénommé « Parc amazonien de Guyane », art. 26 (LEGIARTI000006868550, en vigueur depuis le 28 février 2007) : « Un établissement public national à caractère administratif est créé pour assurer la gestion et l'aménagement du parc amazonien de la Guyane. Il a son siège à Cayenne, dans le département de la Guyane. »
- **annee_creation** : 2007, année du décret n° 2007-266. Sirene donne la même année (entreprise active depuis le 27 février 2007, avis de situation, p. 1).
- **statut_juridique** : mots de l'article 26 cité ci-dessus.
- **tutelle** : code de l'environnement, art. R. 331-22, I (LEGIARTI000034101517, en vigueur depuis le 1er mars 2017), lu dans les données ouvertes de la DILA (base LEGI) : « L'établissement public du parc national est placé sous la tutelle du ministre chargé de la protection de la nature. »
- **siege** : sources divergentes. L'annuaire et Sirene donnent 1 rue de la Canne à sucre, Rémire-Montjoly, valeur retenue comme adresse actuelle (établissement siège actif depuis le 10 août 2009, avis de situation, p. 1). L'article 26 du décret de 2007, en vigueur, fixe le siège à Cayenne.
- **nom_officiel** : dénomination donnée par le titre du décret et par l'annuaire ; l'article 26 écrit « parc amazonien de la Guyane ».
- **sigle** : laissé vide, l'annuaire et Sirene n'en donnent pas.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie « 7385 - Autre établissement public national administratif à compétence territoriale limitée » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN de l'établissement, sous le libellé « PARC AMAZONIEN DE GUYANE ». Statut « EPA », catégorie « Parcs nationaux », programme 113. La catégorie a sa propre fiche (PARCSNAT), qui regroupe onze établissements ; celui-ci ne figure pas sous un autre identifiant de la liste.
