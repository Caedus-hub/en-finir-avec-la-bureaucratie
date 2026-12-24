---
entite: PNP-CROS
bloc: identite
nom_officiel: Parc national de Port-Cros
sigle:
siren: 188300057
categorie_juridique: 7385
statut_juridique: Établissement public national à caractère administratif
tutelle:
  - Ministre chargé de la protection de la nature
texte_fondateur: Décret n° 63-1235 du 14 décembre 1963
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000509396
annee_creation: 1963
siege: Hyères
site_officiel: https://www.portcros-parcnational.fr/fr
perimetre: inclus
perimetre_motif: Établissement public national selon le décret qui régit le parc (art. 23), inscrit parmi les opérateurs de l'État du PLF 2027 (catégorie « Parcs nationaux », programme 113).
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur, annee_creation, siege, perimetre: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000020544273
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000509396
  - tutelle: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000034101517
  - nom_officiel, site_officiel, siege: https://lannuaire.service-public.gouv.fr/gouvernement/4fd7ad74-6839-493c-9bbf-f1712309262d
  - nom_officiel, site_officiel, siege: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%224fd7ad74-6839-493c-9bbf-f1712309262d%22&limit=1
  - nom_officiel: https://www.portcros-parcnational.fr/fr
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/188300057
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=188300057
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18830005700109
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D188300057
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases JORF et LEGI, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 63-1235 du 14 décembre 1963 (JORFTEXT000000509396). Ce décret est abrogé ; le texte en vigueur le cite comme acte de création : Décret n° 2009-449 du 22 avril 2009 pris pour l'adaptation de la délimitation et de la réglementation du parc national de Port-Cros aux dispositions du code de l'environnement issues de la loi n° 2006-436 du 14 avril 2006, art. 23 (LEGIARTI000020544273, en vigueur depuis le 24 avril 2009) : « L'établissement public national à caractère administratif du parc national de Port-Cros créé par le décret n° 63-1235 du 14 décembre 1963 assure la gestion et l'aménagement du parc. Il a son siège à Hyères, département du Var. »
- **annee_creation** : 1963, année du décret n° 63-1235. Sirene indique une entreprise active depuis le 16 juillet 1984 (avis de situation, p. 1) ; cette date n'est pas reprise.
- **statut_juridique** : mots de l'article 23 cité ci-dessus.
- **tutelle** : code de l'environnement, art. R. 331-22, I (LEGIARTI000034101517, en vigueur depuis le 1er mars 2017), lu dans les données ouvertes de la DILA (base LEGI) : « L'établissement public du parc national est placé sous la tutelle du ministre chargé de la protection de la nature. »
- **siege** : allée du Castel Sainte-Claire, Hyères, dans l'annuaire et Sirene ; même commune dans le décret de 2009.
- **annee_creation** : l'annuaire indique aussi « Créé le 14 décembre 1963 ».
- **sigle** : laissé vide, l'annuaire et Sirene n'en donnent pas.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie « 7385 - Autre établissement public national administratif à compétence territoriale limitée » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN de l'établissement, sous le libellé « PARC NATIONAL DE PORT CROS ». Statut « EPA », catégorie « Parcs nationaux », programme 113. La catégorie a sa propre fiche (PARCSNAT), qui regroupe onze établissements ; celui-ci ne figure pas sous un autre identifiant de la liste.
