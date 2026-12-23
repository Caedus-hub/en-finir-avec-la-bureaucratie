---
entite: ENSM-2
bloc: identite
nom_officiel: École nationale des sports de montagne
sigle: ENSM
siren: 197400682
categorie_juridique: 7384
statut_juridique: Établissement public national de formation
tutelle:
  - Ministre chargé des sports
texte_fondateur: Code du sport, art. D. 211-53 et suivants, dans leur rédaction issue du décret n° 2010-1378 du 12 novembre 2010 relatif à l'Ecole nationale des sports de montagne
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000023093278
annee_creation: 2010
siege: Chamonix-Mont-Blanc
site_officiel: https://ensm.sports.gouv.fr/
perimetre: inclus
perimetre_motif: Établissement public national de formation cité par le code du sport (art. D. 112-3) et opérateur de l'État du PLF 2027 (programme 219).
rattachement:
sources:
  - sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/8c2af22c-19ee-44ab-9543-e1b848299f90
  - sigle, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%228c2af22c-19ee-44ab-9543-e1b848299f90%22&limit=1
  - nom_officiel, texte_fondateur, siege: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000023093278
  - nom_officiel, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052530892
  - nom_officiel, sigle, tutelle: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052530841
  - tutelle: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000029215540
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000023038124
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/197400682
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=197400682
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19740068200013
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D197400682
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Code du sport, article D. 211-53 (LEGIARTI000023093278, en vigueur depuis le 15 novembre 2010), dans la rédaction issue du décret n° 2010-1378 du 12 novembre 2010 relatif à l'Ecole nationale des sports de montagne (JORFTEXT000023038124, Journal officiel du 14 novembre 2010).
- **annee_creation** : 2010, année de ce décret, qui donne à l'école son nom et son organisation actuels et lui transfère les biens, droits et obligations de l'Ecole nationale de ski et d'alpinisme (Chamonix) et du Centre national de ski nordique (Prémanon) (article 5). Le décret n'emploie pas la formule « il est créé ». L'école de Chamonix est plus ancienne : le site de l'établissement la dit créée en 1946.
- **statut_juridique** : article D. 112-3 du code du sport (LEGIARTI000052530892, en vigueur depuis le 1er janvier 2026), qui range l'école parmi « les établissements publics nationaux de formation ». La liste des opérateurs du PLF 2027 lui donne le statut « EPA ».
- **tutelle** : l'article D. 754-7 du code de l'éducation (LEGIARTI000052530841, en vigueur depuis le 1er janvier 2026) cite l'école parmi celles « relevant du ministère chargé des sports ». L'article D. 211-61 du code du sport (LEGIARTI000029215540) fait nommer son directeur général par le ministre chargé des sports. L'article D. 211-62 (LEGIARTI000023093232) mentionne « l'autorité de tutelle » sans la nommer.
- **sigle** : le sigle ENSM est aussi celui de l'École nationale supérieure maritime, qui est un autre établissement (identifiants ENSM et ENSM-3 de la liste).
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement ». Sirene la donne active depuis le 18 janvier 1996 ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation. L'unité porte l'enseigne « École nationale de ski et d'alpinisme ».
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'école, statut « EPA », catégorie « Ecoles nationales des sports », programme 219, ministère « Sports, jeunesse et vie associative ». La catégorie a sa propre ligne dans la liste du projet (ENS) ; l'école ne figure pas sous un autre identifiant.
