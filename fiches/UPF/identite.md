---
entite: UPF
bloc: identite
nom_officiel: Université de la Polynésie française
sigle: UPF
siren: 199870015
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), sous statut d'université
tutelle:
  - Ministère de l'Enseignement supérieur, de la Recherche
texte_fondateur: Décret n° 99-445 du 31 mai 1999 portant création de l'université de la Polynésie française et de l'université de la Nouvelle-Calédonie, art. 2
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006443242
annee_creation: 1999
siege: Punaauia
site_officiel: http://www.upf.pf/fr
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des universités du code de l'éducation (art. D. 711-1, 62°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/ac6193bd-e85c-4c9b-99e3-b1c105c0b140
  - nom_officiel, sigle, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22ac6193bd-e85c-4c9b-99e3-b1c105c0b140%22&limit=1
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006443242
  - nom_officiel, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000394929
  - nom_officiel, sigle, tutelle, annee_creation: https://www.upf.pf/carte-didentite
  - statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/199870015
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=199870015
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19987001500013
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D199870015
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 99-445 du 31 mai 1999 (JORFTEXT000000394929, Journal officiel du 2 juin 1999), article 2 (LEGIARTI000006443242, en vigueur depuis le 2 juin 1999) : « Il est créé, dans le territoire de la Polynésie française, un établissement public à caractère scientifique, culturel et professionnel qui prend le nom d'université de la Polynésie française. »
- **annee_creation** : 1999, année du décret ; la page « Carte d'identité » du site de l'université donne le 31 mai 1999. L'établissement reprend les activités du centre universitaire de Polynésie française de l'université française du Pacifique, créée en 1987 selon le site.
- **statut_juridique** : décret de 1999, art. 2, et code de l'éducation, article D. 711-1 (LEGIARTI000051247194, en vigueur depuis le 1er mars 2025), qui applique « le statut d'université » aux EPSCP qu'il énumère, dont « Polynésie française » (I, 62°).
- **tutelle** : désignée par le site de l'université (page « Carte d'identité » : « Tutelle : Ministère de l'Enseignement supérieur, de la Recherche (MESR) »). Le PLF 2027 nomme le ministère « Enseignement supérieur, recherche et espace ». Le décret de 1999 n'emploie pas le mot « tutelle » et l'annuaire de l'administration n'en indique pas.
- **siege** : campus d'Outumaoro, à Punaauia, selon l'annuaire, Sirene et le site de l'université. L'annuaire et le site mentionnent aussi Faa'a, dans l'adresse postale (98702 Faa'a).
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene donne le 15 novembre 2002 comme date de début d'activité ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « UNIVERSITE DE LA POLYNESIE FRANCAISE », statut « EPSCP », catégorie « Universités et assimilés », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
