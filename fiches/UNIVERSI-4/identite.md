---
entite: UNIVERSI-4
bloc: identite
nom_officiel: Université de la Guyane
sigle:
siren: 130020597
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), université
tutelle: introuvable
texte_fondateur: Décret n° 2014-851 du 30 juillet 2014 relatif à l'université de la Guyane, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000052218509
annee_creation: 2015
siege: Cayenne
site_officiel: https://www.univ-guyane.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des universités du code de l'éducation (art. D. 711-1, 24-1°, « La Guyane ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/4baffe90-e690-440b-b950-8aaeac28c85c
  - siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%224baffe90-e690-440b-b950-8aaeac28c85c%22&limit=1
  - nom_officiel, statut_juridique, texte_fondateur, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000052218504
  - nom_officiel, texte_fondateur: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000052218509
  - nom_officiel, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000029310823
  - statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130020597
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=130020597
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13002059700014
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130020597
---

## Notes

- **nom_officiel** : nom du décret. L'annuaire et Sirene écrivent « Université de Guyane », le PLF 2027 « UNIVERSITE DE LA GUYANE ».
- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 2014-851 du 30 juillet 2014, publié au Journal officiel du 31 juillet 2014 sous l'intitulé « portant création et organisation provisoire de l'université de la Guyane » (JORFTEXT000029310823) ; version en vigueur depuis le 10 septembre 2025, avec l'intitulé repris dans la fiche (LEGITEXT000052218509), après le décret n° 2025-924 du 8 septembre 2025 (JORFTEXT000052210899). Article 1er en vigueur : LEGIARTI000052218504.
- **annee_creation** : 2015, date d'effet donnée par la notice du décret : « constitution du pôle universitaire de la Guyane de l'université des Antilles et de la Guyane en université de plein exercice […] à compter du 1er janvier 2015 ». Le décret lui-même est de 2014.
- **statut_juridique** : code de l'éducation, art. D. 711-1 (LEGIARTI000051247194, en vigueur depuis le 1er mars 2025), qui cite « La Guyane » (24-1°) parmi les EPSCP auxquels s'applique le statut d'université. L'article 1er du décret la dit « établissement public à caractère scientifique, culturel et professionnel ».
- **tutelle : introuvable.** Le décret du 30 juillet 2014 ne désigne pas d'autorité de tutelle. Sa page de l'annuaire de l'administration n'indique pas de tutelle, et l'article D. 711-1 du code de l'éducation n'en mentionne pas. Le PLF 2027 donne un rattachement budgétaire au ministère chargé de l'enseignement supérieur, qui n'est pas repris ici comme une tutelle.
- **sigle** : laissé vide ; l'annuaire de l'administration et Sirene n'en donnent pas.
- **siege** : fixé à Cayenne par l'article 1er du décret ; même commune dans l'annuaire et Sirene (campus de Troubiran, 2091 route de Baduel).
- **site_officiel** : adresse donnée par l'annuaire ; le site répondait par une erreur 503 lors de la rédaction.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene donne le 1er janvier 2015 comme date de début d'activité. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « UNIVERSITE DE LA GUYANE », statut « EPSCP », catégorie « Universités et assimilés », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
