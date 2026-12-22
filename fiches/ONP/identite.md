---
entite: ONP
bloc: identite
nom_officiel: Opéra national de Paris
sigle:
siren: 784396079
categorie_juridique: 4110
statut_juridique: Établissement public à caractère industriel et commercial
tutelle:
  - Ministre chargé de la culture
texte_fondateur: Décret n° 94-111 du 5 février 1994 fixant le statut de l'Opéra national de Paris, art. 1 et 3
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000728843
annee_creation:
siege: Paris
site_officiel: https://www.operadeparis.fr/
perimetre: inclus
perimetre_motif: Opérateur de l'État rattaché au programme 131 « Création », listé dans le jeu de données « PLF 2027 - Opérateurs - Emplois des opérateurs ».
rattachement:
sources:
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/784396079
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/78439607900054
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=opera%20national%20de%20paris
  - nom_officiel, statut_juridique, tutelle, texte_fondateur: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000728843
  - nom_officiel, texte_fondateur, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/2f62d1a2-c90f-4f12-a3c7-8d32997ace88
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-operateurs-emplois-des-operateurs/records?where=categorie_d_operateur%20like%20%22%25Op%C3%A9ra%20national%25%22&limit=5
---

## Notes

- **texte_fondateur**, **nom_officiel**, **statut_juridique**, **tutelle** : lu dans les données ouvertes de la DILA, archive LEGI `Freemium_legi_global_20261108-140000.tar.gz`, texte LEGITEXT000005615269 (JORFTEXT000000728843) : « Décret n°94-111 du 5 février 1994 fixant le statut de l'Opéra national de Paris ». Article 1 (LEGIARTI000006540814) : « L'établissement public précédemment nommé Opéra de Paris prend le nom d'Opéra national de Paris. » Article 3 (LEGIARTI000006540817) : « L'Opéra national de Paris est un établissement public à caractère industriel et commercial placé sous la tutelle du ministre chargé de la culture. » Le lien Légifrance est celui que donne la page de l'Opéra dans l'annuaire de l'administration (texte de référence « Statuts et missions de l'Opéra national de Paris (décret) »).
- **annee_creation** : laissé vide, car les sources ne donnent pas une date unique. Le décret de 1994 ne crée pas l'établissement : il renomme l'établissement public « Opéra de Paris » (art. 1). L'archive LEGI contient aussi le « Décret n°90-295 du 2 avril 1990 fixant le statut de l'Opéra de Paris » (JORFTEXT000000707801, texte qui n'est plus en vigueur), dont je n'ai lu que l'intitulé. Elle contient également la « Loi du 14 janvier 1939 portant réorganisation des théâtres lyriques nationaux » (JORFTEXT000000877836), visée par le décret de 1994. Sirene donne le 1er janvier 1900 comme date de création de l'unité légale (une date conventionnelle) et une activité du siège depuis le 17/03/1990 : ce ne sont pas des dates de création de l'établissement.
- **categorie_juridique** : l'avis de situation Sirene affiche « 4110 - Établissement public national à caractère industriel ou commercial doté d'un comptable public ». Sirene : unité légale active (`etat_administratif` = A), siège au 120 rue de Lyon à Paris (SIRET 78439607900054).
- **siege** : Paris, d'après l'avis de situation Sirene et l'annuaire de l'administration (120 rue de Lyon, 75012 Paris).
- **sigle** : laissé vide ; ni le décret ni l'annuaire de l'administration ni Sirene ne donnent de sigle.
- **perimetre** : le jeu de données « PLF 2027 - Opérateurs - Emplois des opérateurs » (data.economie.gouv.fr) contient la ligne « Opéra national de Paris », ministère « Culture », programme 131 « Création », 1 468 emplois sous plafond au PLF 2027. Sur la page du jeu de données, rechercher « Opéra national de Paris ».
