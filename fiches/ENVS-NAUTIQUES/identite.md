---
entite: ENVS-NAUTIQUES
bloc: identite
nom_officiel: Institut national du nautisme
sigle: I2N
siren: 195600853
categorie_juridique: 7384
statut_juridique: Établissement public national à caractère administratif
tutelle:
  - Ministre chargé des sports
  - Ministre chargé de la mer
texte_fondateur: Code du sport, art. D. 211-36
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052530711
annee_creation: 1970
siege: Saint-Pierre-Quiberon
site_officiel: https://www.envsn.fr/
perimetre: doublon
perimetre_motif: La ligne porte l'ancien nom de l'Institut national du nautisme, déjà présent sous l'identifiant INN et identifié par le SIREN 195600853.
rattachement: INN
sources:
  - nom_officiel, statut_juridique, tutelle, texte_fondateur, siege, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052530711
  - nom_officiel, sigle: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052530817
  - nom_officiel, texte_fondateur, perimetre, rattachement: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052520889
  - annee_creation: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006522298
  - annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000676707
  - nom_officiel, sigle, site_officiel: https://www.envsn.fr/
  - siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D195600853
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/195600853
  - nom_officiel, siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=195600853
  - nom_officiel, siren, categorie_juridique, siege, perimetre, rattachement: https://api-avis-situation-sirene.insee.fr/identification/pdf/19560085300012
---

## Notes

- **nom_officiel** : la liste donne l'ancien nom, « Ecole nationale de voile et des sports nautiques ». Le décret n° 2025-1054 du 3 novembre 2025 relatif à l'Institut national du nautisme (JORFTEXT000052520889), en vigueur depuis le 1er janvier 2026 (art. 4), a remplacé les articles du code du sport consacrés à l'école par ceux qui régissent l'institut ; son article 3 maintient en fonction le directeur et le conseil d'administration de l'école. Sirene donne le nouveau nom sous le même SIREN ; le PLF 2027 garde l'ancien.
- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Article D. 211-36 du code du sport (LEGIARTI000052530711) : « établissement public national à caractère administratif placé sous la tutelle conjointe des ministres chargés des sports et de la mer. Son siège est situé à Saint-Pierre-Quiberon. »
- **annee_creation** : 1970, année du décret n° 70-20 du 5 janvier 1970 (JORFTEXT000000676707, notice sans texte intégral), décrit par l'article 7 du décret n° 2007-1133 du 24 juillet 2007 (LEGIARTI000006522298) comme le décret « créant une école nationale de voile ». Le site de l'établissement le dit « créé en 1965 » et « opérationnel en 1970 » ; la fiche INN retient 1965. Sirene donne le 15 janvier 1970.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre, rattachement** : la ligne INN de la liste, issue de l'annuaire de l'administration, désigne le même établissement ; sa fiche porte le même SIREN, 195600853. Le décret n° 2025-1054 a remplacé l'ancien nom, celui de la présente ligne, par « Institut national du nautisme ». Le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » garde l'ancien libellé pour ce SIREN (programme 219).
