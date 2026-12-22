---
entite: ENIM
bloc: identite
nom_officiel: Etablissement national des invalides de la marine
sigle: ENIM
siren: 180065021
categorie_juridique: 7389
statut_juridique: Établissement public de l'État à caractère administratif
tutelle:
  - Ministre chargé de la mer
  - Ministre chargé de la sécurité sociale
  - Ministre chargé du budget
texte_fondateur: Décret n° 2010-1009 du 30 août 2010 portant organisation administrative et financière de l'Etablissement national des invalides de la marine, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000022760688
annee_creation: 1930
siege: Périgny
site_officiel: https://www.enim.eu/
perimetre: inclus
perimetre_motif: Établissement public de l'État à caractère administratif (décret n° 2010-1009, art. 1er), opérateur du programme 197 « Régimes de retraite et de sécurité sociale des marins » dans le jaune « Opérateurs de l'État » du PLF 2027.
rattachement:
sources:
  - nom_officiel, statut_juridique, tutelle, texte_fondateur: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000022760688
  - nom_officiel, sigle, annee_creation, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/22e8b485-582b-4044-a868-8934e2d87455
  - siren, sigle, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=etablissement%20national%20des%20invalides%20de%20la%20marine
  - siren, sigle, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/180065021
  - siren, sigle, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18006502100560
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/
---

## Notes

- nom_officiel, statut_juridique, tutelle et texte_fondateur : lu dans les données ouvertes de la DILA, archive LEGI `Freemium_legi_global_20261108-140000.tar.gz`, texte JORFTEXT000022758474 (version consolidée LEGITEXT000022760688), « Décret n° 2010-1009 du 30 août 2010 portant organisation administrative et financière de l'Etablissement national des invalides de la marine » (JORF n° 0202 du 1er septembre 2010, en vigueur depuis le 1er novembre 2010). Article 1er (LEGIARTI000022760705, en vigueur) : l'ENIM « est un établissement public de l'Etat à caractère administratif doté de la personnalité civile et de l'autonomie financière placé sous la tutelle des ministres chargés de la mer, de la sécurité sociale et du budget ». Aucune modification de ce texte dans les mises à jour quotidiennes LEGI publiées jusqu'au 21 décembre 2026.
- annee_creation : l'annuaire de l'administration indique « Créé en 1930, devenu établissement public administratif en 2010 ». Je n'ai pas lu de texte de 1930 ; l'année est reprise de l'annuaire. Sirene donne le 1er mars 1983 comme date de début de l'unité légale : c'est une date d'immatriculation, pas une date de création.
- siege : Sirene (siège, SIRET 18006502100560 : 4 avenue Éric-Tabarly, 17180 Périgny) et l'annuaire de l'administration (lieu : ZAE des Quatre chevaliers, 17180 Périgny) placent le siège à Périgny (Charente-Maritime). L'arrêté du 14 octobre 2010 fixant la localisation du siège de l'ENIM (lu dans les données ouvertes de la DILA, même archive LEGI, texte JORFTEXT000023022765, version LEGITEXT000023096102, article 1er LEGIARTI000023096104, en vigueur) le fixe « à La Rochelle (Charente-Maritime) ». La fiche retient la commune de l'adresse enregistrée ; lien Légifrance de l'arrêté : https://www.legifrance.gouv.fr/loda/id/LEGITEXT000023096102. L'adresse postale publiée dans l'annuaire est à Saint-Malo.
- siren et categorie_juridique : l'avis de situation Sirene du siège (page 1) donne « 7389 - Établissement public national à caractère administratif » ; l'unité est active depuis le 01/03/1983. L'Annuaire des entreprises a refusé l'accès automatique (protection anti-robots) : la page est citée comme page lisible du SIREN, sans contournement ; l'API Sirene et l'avis de situation donnent les mêmes informations.
- perimetre : la ligne ENIM du jeu « PLF 2027 – emplois des opérateurs » (data.economie.gouv.fr) rattache l'opérateur au programme 197, mission « Régimes sociaux et de retraite », avec 283 emplois sous plafond en PLF 2027.
- La liste des entités contient aussi `ENIM-2` (« Établissement national des invalides de la marine », issu de l'annuaire de l'administration) : son identifiant d'annuaire, 22e8b485-582b-4044-a868-8934e2d87455, est celui de la page citée ici. Il s'agit de la même entité.
