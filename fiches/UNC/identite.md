---
entite: UNC
bloc: identite
nom_officiel: Université de la Nouvelle-Calédonie
sigle: UNC
siren: 130003221
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), sous statut d'université
tutelle:
  - Ministère de l'Enseignement supérieur, de la Recherche et de l'Innovation
texte_fondateur: Décret n° 99-445 du 31 mai 1999 portant création de l'université de la Polynésie française et de l'université de la Nouvelle-Calédonie, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006443241
annee_creation: 1999
siege: Nouméa
site_officiel: http://unc.nc/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des universités du code de l'éducation (art. D. 711-1, 45°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/0dbb4e84-454b-4487-8e2b-447758d89151
  - nom_officiel, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%220dbb4e84-454b-4487-8e2b-447758d89151%22&limit=1
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006443241
  - nom_officiel, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000394929
  - nom_officiel, sigle, tutelle: https://www.unc.nc/universite/missions/
  - sigle, annee_creation: https://www.unc.nc/universite/histoire/
  - statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130003221
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=130003221
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13000322100012
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130003221
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 99-445 du 31 mai 1999 (JORFTEXT000000394929, Journal officiel du 2 juin 1999), article 1er (LEGIARTI000006443241, en vigueur depuis le 2 juin 1999) : « Il est créé, en Nouvelle-Calédonie, un établissement public à caractère scientifique, culturel et professionnel qui prend le nom d'université de la Nouvelle-Calédonie. »
- **annee_creation** : 1999, année du décret et date donnée par le site de l'université (« 1999 Création de l'Université de la Nouvelle-Calédonie »). Le même site fait remonter la présence universitaire à 1987, avec l'université française du Pacifique, dont le décret de 1999 transfère le centre universitaire de Nouvelle-Calédonie au nouvel établissement.
- **statut_juridique** : décret de 1999, art. 1er, et code de l'éducation, article D. 711-1 (LEGIARTI000051247194, en vigueur depuis le 1er mars 2025), qui applique « le statut d'université » aux EPSCP qu'il énumère, dont « Nouvelle-Calédonie » (I, 45°).
- **tutelle** : désignée par le site de l'université (page « Missions » : établissement « placé sous la tutelle du ministère de l'Enseignement supérieur, de la Recherche et de l'Innovation »). L'intitulé est celui de cette page ; le PLF 2027 nomme le ministère « Enseignement supérieur, recherche et espace ». Le décret de 1999 n'emploie pas le mot « tutelle » et l'annuaire de l'administration n'en indique pas.
- **nom_officiel** : nom du décret et de l'annuaire. Sirene écrit « UNIVERSITE DE NOUVELLE CALEDONIE ».
- **sigle** : l'annuaire n'en donne pas ; « UNC » est employé par le site de l'université.
- **site_officiel** : adresse de l'annuaire ; elle renvoie vers https://www.unc.nc/.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene donne le 31 mai 1999 comme date de début d'activité, date du décret. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « UNIVERSITE DE NOUVELLE CALEDONIE », statut « EPSCP », catégorie « Universités et assimilés », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
