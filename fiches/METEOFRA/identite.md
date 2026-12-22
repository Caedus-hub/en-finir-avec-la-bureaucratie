---
entite: METEOFRA
bloc: identite
nom_officiel: Météo-France
sigle:
siren: 180060030
categorie_juridique: 7389
statut_juridique: Établissement public de l'État à caractère administratif
tutelle:
  - Ministre chargé des transports
texte_fondateur: Décret n° 93-861 du 18 juin 1993 portant création de l'établissement public Météo-France, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000006082275
annee_creation: 1993
siege: Saint-Mandé
site_officiel: https://meteofrance.fr/
perimetre: inclus
perimetre_motif: Opérateur de l'État rattaché au programme 159 « Expertise, information géographique et météorologie », listé dans le jeu de données « Emplois des opérateurs » du PLF 2027.
rattachement:
sources:
  - nom_officiel, statut_juridique, tutelle, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000006082275
  - nom_officiel, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000544509
  - siren, siege, site_officiel, texte_fondateur: https://lannuaire.service-public.gouv.fr/gouvernement/8a787d4b-2fad-4870-9baf-f9387defaf28
  - siren, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%228a787d4b-2fad-4870-9baf-f9387defaf28%22
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=180060030
  - siren, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/180060030
  - siren, categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/18006003002117
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/
---

## Notes

- nom_officiel, statut_juridique, tutelle, texte_fondateur, annee_creation : lu dans les données ouvertes de la DILA. Archive LEGI (Freemium_legi_global_20261108-140000, sans modification de ce texte dans les archives quotidiennes LEGI jusqu'au 21 décembre 2026), texte LEGITEXT000006082275, « Décret n° 93-861 du 18 juin 1993 portant création de l'établissement public Météo-France », article 1er (LEGIARTI000006932192, en vigueur depuis le 23 juin 1993) : « Il est créé, sous le nom de Météo-France, un établissement public de l'Etat à caractère administratif. […] est placé sous la tutelle du ministre chargé des transports. » Version d'origine lue dans l'archive JORF : JORFTEXT000000544509, JORF n° 143 du 23 juin 1993, p. 8844.
- tutelle : la fiche reprend la désignation du décret (« ministre chargé des transports »). L'annuaire de l'administration indique de son côté que Météo-France est « placé sous la tutelle du ministère chargé de la Transition écologique », et le jaune budgétaire rattache l'établissement au programme 159 de la mission « Écologie, développement et mobilité durables ».
- annee_creation : 1993, année du décret de création. Sirene donne le 1er novembre 1993 comme date de création de l'unité légale (date d'immatriculation).
- siren, categorie_juridique : l'avis de situation Sirene du siège (SIRET 18006003002117), page 1, donne la dénomination « METEO-FRANCE », le code 7389 « Établissement public national à caractère administratif » et l'état actif. L'annuaire de l'administration donne le même SIREN.
- siege : 73 avenue de Paris, 94160 Saint-Mandé, d'après l'annuaire de l'administration et Sirene. Le décret ne fixe pas le siège.
- sigle : aucun sigle n'apparaît dans le décret, l'annuaire de l'administration ni Sirene ; champ laissé vide.
- La liste des entités contient aussi `MFSSM` (« Météo-France - Siège de Saint-Mandé »), qui correspond à la même page de l'annuaire de l'administration (8a787d4b-2fad-4870-9baf-f9387defaf28) et au même SIREN ; ce point relève du lot `MFSSM`.
