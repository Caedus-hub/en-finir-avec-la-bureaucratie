---
entite: CEREMA
bloc: identite
nom_officiel: Centre d'études et d'expertise sur les risques, l'environnement, la mobilité et l'aménagement
sigle: Cérema
siren: 130018310
categorie_juridique: 7389
statut_juridique: Établissement public de l'État à caractère administratif
tutelle:
  - Ministre chargé du développement durable
  - Ministre chargé de l'urbanisme
  - Ministre chargé des transports
texte_fondateur: Loi n° 2013-431 du 28 mai 2013 portant diverses dispositions en matière d'infrastructures et de services de transports, art. 44 ; décret n° 2013-1273 du 27 décembre 2013 relatif au Centre d'études et d'expertise sur les risques, l'environnement, la mobilité et l'aménagement (CEREMA)
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000027469717
annee_creation: 2014
siege: Lyon
site_officiel: https://www.cerema.fr/fr
perimetre: inclus
perimetre_motif: Opérateur de l'État rattaché au programme 159 « Expertise, information géographique et météorologie », listé dans les données « Opérateurs de l'État – emplois » du PLF 2027.
rattachement:
sources:
  - nom_officiel, sigle, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000027469717
  - tutelle, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000028398714
  - nom_officiel, site_officiel, siege: https://lannuaire.service-public.gouv.fr/gouvernement/9d58ff50-1216-4a94-b629-800691efea25
  - nom_officiel, site_officiel, siege: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=search(nom%2C%22expertise%20sur%20les%20risques%22)&limit=20
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130018310
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=130018310
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13001831000537
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-operateurs-emplois-des-operateurs/records?where=search(*%2C%22CEREMA%22)
---

## Notes

- **Textes lus dans les données ouvertes de la DILA** (Légifrance refuse l'accès automatique), archive LEGI `Freemium_legi_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/LEGI/) :
  - « LOI n° 2013-431 du 28 mai 2013 portant diverses dispositions en matière d'infrastructures et de services de transports », identifiant JORFTEXT000027469717 (version consolidée LEGITEXT000027470883). Article 44, rédaction initiale (LEGIARTI000027470985, en vigueur du 1er janvier 2014 au 21 août 2022) : « Il est créé un établissement public de l'Etat à caractère administratif dénommé « Centre d'études et d'expertise sur les risques, l'environnement, la mobilité et l'aménagement » (Cérema). » Rédaction en vigueur (LEGIARTI000045213256, depuis le 21 août 2022) : « Le Centre d'études et d'expertise sur les risques, l'environnement, la mobilité et l'aménagement (Cérema) est un établissement public de l'Etat à caractère administratif. »
  - « Décret n° 2013-1273 du 27 décembre 2013 relatif au Centre d'études et d'expertise sur les risques, l'environnement, la mobilité et l'aménagement (CEREMA) », identifiant JORFTEXT000028398714 (version consolidée LEGITEXT000028444593). Article 1er, en vigueur depuis le 18 juin 2022 (LEGIARTI000045927652, rédaction issue du décret n° 2022-897 du 16 juin 2022) : l'établissement « est placé sous la tutelle conjointe des ministres chargés du développement durable, de l'urbanisme et des transports ». Article 27 (LEGIARTI000028444664) : « Le présent décret entre en vigueur le 1er janvier 2014, à l'exception de l'article 21. »
- **texte_fondateur_url** : lien Légifrance formé avec l'identifiant JORFTEXT000027469717 lu dans l'archive. Le lien du décret (https://www.legifrance.gouv.fr/loda/id/JORFTEXT000028398714) est copié tel quel de l'annuaire de l'administration (« Textes de référence » : « Statut, missions et fonctionnement du CEREMA (décret) »).
- **annee_creation** : la loi qui crée l'établissement date de 2013, mais la rédaction initiale de son article 44 est en vigueur à partir du 1er janvier 2014 (date de début de version dans l'archive LEGI), et le décret statutaire entre en vigueur le 1er janvier 2014 (art. 27). Sirene donne aussi le 1er janvier 2014 comme date de création de l'unité légale (« Entreprise active depuis le 01/01/2014 » sur l'avis de situation) ; c'est une date d'immatriculation, citée ici seulement parce qu'elle concorde.
- **sigle** : la loi écrit « Cérema », le décret « CEREMA », l'annuaire de l'administration « Cerema ».
- **siege** : Lyon (2 rue Antoine-Charial, 69003), d'après l'annuaire de l'administration et l'établissement siège dans Sirene (SIRET 130 018 310 00537, enseigne « DIRECTION GENERALE »). Aucun des deux textes lus ne fixe la commune du siège.
- **site_officiel** : adresse donnée par l'annuaire de l'administration.
- La page https://annuaire-entreprises.data.gouv.fr/entreprise/130018310 a refusé l'accès automatique (protection anti-robot) : le SIREN et la catégorie juridique ont été lus dans l'API recherche-entreprises (unité active, `etat_administratif` = A) et dans l'avis de situation Sirene (« 7389 - Établissement public national à caractère administratif », page 1).
- Données PLF 2027 (jeu « plf-2027-operateurs-emplois-des-operateurs ») : ligne « CEREMA - Centre d'études et d'expertise sur les risques, l'environnement, la mobilité et l'aménagement », mission « Écologie, développement et mobilité durables », programme 159, 2 410 emplois sous plafond en PLF 2027.
