---
entite: PN-PYRENEES
bloc: identite
nom_officiel: Parc national des Pyrénées
sigle:
siren: 186500047
categorie_juridique: 7385
statut_juridique: Établissement public national à caractère administratif
tutelle:
  - Ministre chargé de la protection de la nature
texte_fondateur: Décret n° 67-265 du 23 mars 1967
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000852670
annee_creation: 1967
siege: Tarbes
site_officiel: https://www.pyrenees-parcnational.fr/fr
perimetre: inclus
perimetre_motif: Établissement public national selon le décret qui régit le parc (art. 21), inscrit parmi les opérateurs de l'État du PLF 2027 (catégorie « Parcs nationaux », programme 113).
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur, annee_creation, siege, perimetre: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000020522968
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000852670
  - tutelle: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000034101517
  - nom_officiel, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/e066d4ac-f4ce-42c9-bf48-cbb952698ce0
  - nom_officiel, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22e066d4ac-f4ce-42c9-bf48-cbb952698ce0%22&limit=1
  - nom_officiel: https://www.pyrenees-parcnational.fr/fr
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/186500047
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=186500047
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18650004700110
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D186500047
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases JORF et LEGI, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 67-265 du 23 mars 1967 (JORFTEXT000000852670). Ce décret est abrogé ; le texte en vigueur le cite comme acte de création : Décret n° 2009-406 du 15 avril 2009 pris pour l'adaptation de la délimitation et de la réglementation du parc national des Pyrénées occidentales aux dispositions du code de l'environnement issues de la loi n° 2006-436 du 14 avril 2006, art. 21 (LEGIARTI000020522968, en vigueur depuis le 17 avril 2009) : « L'établissement public national à caractère administratif du parc national des Pyrénées créé par le décret n° 67-265 du 23 mars 1967 assure la gestion et l'aménagement du parc. Il a son siège à Tarbes, département des Hautes-Pyrénées. »
- **annee_creation** : 1967, année du décret n° 67-265. Sirene donne la même année (entreprise active depuis le 23 mars 1967, avis de situation, p. 1).
- **statut_juridique** : mots de l'article 21 cité ci-dessus.
- **tutelle** : code de l'environnement, art. R. 331-22, I (LEGIARTI000034101517, en vigueur depuis le 1er mars 2017), lu dans les données ouvertes de la DILA (base LEGI) : « L'établissement public du parc national est placé sous la tutelle du ministre chargé de la protection de la nature. »
- **siege** : 2 rue du Quatre-Septembre, Tarbes, dans Sirene ; même commune dans le décret de 2009. L'annuaire donne comme lieu une adresse à Pérols (Hérault) et comme adresse postale celle de Tarbes ; Pérols n'est pas repris.
- **nom_officiel** : nom de l'article 21 du décret de 2009 et de l'annuaire. Le décret de 1967 et le titre du décret de 2009 emploient « Pyrénées occidentales ».
- **sigle** : laissé vide, l'annuaire et Sirene n'en donnent pas.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie « 7385 - Autre établissement public national administratif à compétence territoriale limitée » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN de l'établissement, sous le libellé « PARC NATIONAL DES PYRENEES ». Statut « EPA », catégorie « Parcs nationaux », programme 113. La catégorie a sa propre fiche (PARCSNAT), qui regroupe onze établissements ; celui-ci ne figure pas sous un autre identifiant de la liste.
