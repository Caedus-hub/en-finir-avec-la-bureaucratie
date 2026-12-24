---
entite: ULN
bloc: identite
nom_officiel: Université de Lorraine
sigle:
siren: 130015506
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), constitué sous la forme d'un grand établissement
tutelle: introuvable
texte_fondateur: Décret n° 2011-1169 du 22 septembre 2011 portant création de l'université de Lorraine, art. 1
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000024586213
annee_creation: 2011
siege: Nancy
site_officiel: https://www.univ-lorraine.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des grands établissements du code de l'éducation (art. D. 711-3, 30°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/162fb084-32f0-41d4-b931-16359a5c1716
  - nom_officiel, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22162fb084-32f0-41d4-b931-16359a5c1716%22&limit=1
  - nom_officiel, statut_juridique, texte_fondateur, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000024586213
  - nom_officiel, statut_juridique, texte_fondateur, annee_creation, siege: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000024583895
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052219585
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130015506
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130015506
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=130015506
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13001550600012
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **texte_fondateur** : décret n° 2011-1169 du 22 septembre 2011 (JORFTEXT000024583895, JO du 24 septembre 2011), article 1 (LEGIARTI000024586213, en vigueur depuis le 25 septembre 2011) : « L'université de Lorraine est un établissement public à caractère scientifique, culturel et professionnel constitué sous la forme d'un grand établissement au sens de l'article L. 717-1 du code de l'éducation. »
- **annee_creation** : 2011, année du décret de création. L'université se substitue à l'Institut national polytechnique de Lorraine et aux universités de Metz, Nancy-I et Nancy-II (art. 22) à compter du 1er janvier 2012 (art. 30), date à laquelle Sirene fait commencer l'activité. Un établissement public de coopération scientifique nommé « PRES de l'université de Lorraine », dissous par le décret n° 2014-390 du 29 mars 2014, était une entité distincte.
- **tutelle : introuvable.** Aucun article du décret n° 2011-1169 n'emploie le mot « tutelle », et l'article D. 711-3 du code de l'éducation n'en désigne pas. L'annuaire de l'administration n'en indique pas. Le code de l'éducation, article L. 711-8 (LEGIARTI000038902708), charge le recteur de région académique, chancelier des universités, du contrôle de légalité, sans désigner de ministre de tutelle. Le PLF 2027 donne un rattachement budgétaire au ministère « Enseignement supérieur, recherche et espace », qui n'est pas repris ici comme une tutelle.
- **nom_officiel** : l'annuaire ajoute la ville au nom (« Université de Lorraine - Nancy ») ; le nom retenu est celui du décret.
- **sigle** : laissé vide, ni le décret, ni l'annuaire, ni Sirene n'en donnent.
- **siege** : « Son siège est fixé à Nancy » (article 1 du décret) ; l'annuaire et Sirene donnent le 34 cours Léopold. Le même article indique des implantations principalement à Nancy et à Metz.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN 130015506, sous le libellé « UNIVERSITE DE LORRAINE », statut « EPSCP », catégorie « Universités et assimilés », programme 150. La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
