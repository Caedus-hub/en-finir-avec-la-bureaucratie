---
entite: UCA-2
bloc: identite
nom_officiel: Université Côte d'Azur
sigle:
siren: 130025661
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel constitué sous la forme d'un grand établissement
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 2019-785 du 25 juillet 2019 portant création d'Université Côte d'Azur et approbation de ses statuts
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000038821787
annee_creation: 2019
siege: Nice
site_officiel: https://univ-cotedazur.fr
perimetre: inclus
perimetre_motif: Établissement public national créé par décret, sous la tutelle du ministre chargé de l'enseignement supérieur et inscrit parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, statut_juridique, tutelle, texte_fondateur, annee_creation, perimetre: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000038821787
  - statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000050011461
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13002566100013
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=130025661
  - nom_officiel, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/fac84219-26f5-40e6-813b-ad381d90a04f
  - nom_officiel, site_officiel: https://univ-cotedazur.fr
  - siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130025661
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (base LEGI, archive du 8 novembre 2026), Légifrance refusant l'accès automatique : décret n° 2019-785 du 25 juillet 2019 (JORFTEXT000038821787, texte consolidé LEGITEXT000038823884), et décret n° 2024-845 du 16 juillet 2024 pérennisant les statuts (JORFTEXT000050011461).
- **statut_juridique** : article 1er du décret n° 2019-785 dans sa version en vigueur depuis le 19 juillet 2024 (LEGIARTI000050021070) : « grand établissement au sens de l'article L. 717-1 du code de l'éducation ». Sa version précédente qualifiait l'université d'établissement « expérimental ».
- **tutelle** : article 2 (LEGIARTI000048725483) : « placée sous la tutelle du ministre chargé de l'enseignement supérieur ».
- **annee_creation** : 2019, année du décret de création. L'annuaire de l'administration indique que l'université fonctionne depuis le 1er janvier 2020 et qu'elle se substitue à l'université Nice Sophia Antipolis, créée en 1965, et à la communauté d'universités et établissements créée en 2015.
- **sigle** : laissé vide, aucun sigle relevé dans les sources ouvertes.
- **siren, categorie_juridique, siege** : avis de situation Sirene du siège, p. 1 (catégorie 7383, commune de Nice).
- **perimetre** : le jeu de données du PLF 2027 désigne ce SIREN sous le libellé « UNIVERSITE COTE AZUR - établissement expérimental », qui reprend l'ancienne qualification.
