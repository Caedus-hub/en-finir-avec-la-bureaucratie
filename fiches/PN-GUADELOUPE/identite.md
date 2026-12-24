---
entite: PN-GUADELOUPE
bloc: identite
nom_officiel: Parc national de la Guadeloupe
sigle:
siren: 189710080
categorie_juridique: 7385
statut_juridique: Établissement public national à caractère administratif
tutelle:
  - Ministre chargé de la protection de la nature
texte_fondateur: Décret n° 89-144 du 20 février 1989
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000881841
annee_creation: 1989
siege: Saint-Claude
site_officiel: https://www.guadeloupe-parcnational.fr/fr
perimetre: inclus
perimetre_motif: Établissement public national selon le décret qui régit le parc (art. 20), inscrit parmi les opérateurs de l'État du PLF 2027 (catégorie « Parcs nationaux », programme 113).
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur, annee_creation, siege, perimetre: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000020692810
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000881841
  - tutelle: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000034101517
  - nom_officiel, site_officiel, siege: https://lannuaire.service-public.gouv.fr/gouvernement/4e070e92-cabd-4943-b980-99e8b47f7f17
  - nom_officiel, site_officiel, siege: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%224e070e92-cabd-4943-b980-99e8b47f7f17%22&limit=1
  - nom_officiel: https://www.guadeloupe-parcnational.fr/fr
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/189710080
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=189710080
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18971008000020
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D189710080
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases JORF et LEGI, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 89-144 du 20 février 1989 (JORFTEXT000000881841). Ce décret est abrogé ; le texte en vigueur le cite comme acte de création : Décret n° 2009-614 du 3 juin 2009 pris pour l'adaptation de la délimitation et de la réglementation du parc national de la Guadeloupe aux dispositions du code de l'environnement issues de la loi n° 2006-436 du 14 avril 2006, art. 20 (LEGIARTI000020692810, en vigueur depuis le 6 juin 2009) : « L'établissement public national à caractère administratif du parc national de la Guadeloupe créé par le décret n° 89-144 du 20 février 1989 assure la gestion et l'aménagement du parc. Il a son siège à Saint-Claude, département de la Guadeloupe. »
- **annee_creation** : 1989, année du décret n° 89-144. Sirene donne la même année (entreprise active depuis le 20 février 1989, avis de situation, p. 1).
- **statut_juridique** : mots de l'article 20 cité ci-dessus.
- **tutelle** : code de l'environnement, art. R. 331-22, I (LEGIARTI000034101517, en vigueur depuis le 1er mars 2017), lu dans les données ouvertes de la DILA (base LEGI) : « L'établissement public du parc national est placé sous la tutelle du ministre chargé de la protection de la nature. »
- **siege** : Montéran, Saint-Claude, dans l'annuaire et Sirene ; même commune dans le décret de 2009.
- **texte_fondateur** : l'annuaire renvoie, lui, au décret n° 2009-614 du 3 juin 2009, sous le libellé « Périmètre du Parc national de la Guadeloupe (décret) ».
- **sigle** : laissé vide, l'annuaire et Sirene n'en donnent pas.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie « 7385 - Autre établissement public national administratif à compétence territoriale limitée » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN de l'établissement, sous le libellé « PARC NATIONAL DE LA GUADELOUPE ». Statut « EPA », catégorie « Parcs nationaux », programme 113. La catégorie a sa propre fiche (PARCSNAT), qui regroupe onze établissements ; celui-ci ne figure pas sous un autre identifiant de la liste.
