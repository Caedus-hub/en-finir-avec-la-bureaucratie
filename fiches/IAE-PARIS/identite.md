---
entite: IAE-PARIS
bloc: identite
nom_officiel: Institut d'administration des entreprises de Paris
sigle: IAE
siren: 197500028
categorie_juridique: 7384
statut_juridique: Établissement public à caractère administratif doté de l'autonomie administrative et financière, associé à l'université Paris-I
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 89-928 du 21 décembre 1989 relatif à l'institut d'administration des entreprises de Paris, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000029929956
annee_creation:
siege: Paris
site_officiel: https://www.iae-paris.com/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, cité par le code de l'éducation (art. D. 741-12, 7°) et inscrit parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, statut_juridique, tutelle, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000029929956
  - nom_officiel, texte_fondateur, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054657405
  - texte_fondateur: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000006067425
  - siren, siege, site_officiel: https://www.iae-paris.com/fr/mentions-legales
  - nom_officiel, siren, siege, site_officiel: https://data.enseignementsup-recherche.gouv.fr/explore/dataset/fr-esr-principaux-etablissements-enseignement-superieur/download/?format=csv&q=197500028
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/197500028
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=197500028
  - nom_officiel, sigle, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19750002800042
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D197500028
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 89-928 du 21 décembre 1989 relatif à l'institut d'administration des entreprises de Paris (LEGITEXT000006067425), article 1er en vigueur depuis le 22 décembre 2014 (LEGIARTI000029929956). Le code de l'éducation, article D. 741-12, 7° (LEGIARTI000054657405, en vigueur depuis le 10 août 2026), renvoie à ce décret pour les dispositions relatives à l'institut.
- **statut_juridique, tutelle** : article 1er du décret, qui dit l'institut « associé, en application de l'article L. 718-16 du code de l'éducation, à l'université Paris-I » et « placé sous la tutelle du ministre chargé de l'enseignement supérieur ». L'association a été décidée par le décret n° 2014-1549 du 19 décembre 2014 (LEGITEXT000029929090, art. 1er).
- **annee_creation** : laissée vide, les sources divergent et le décret de 1989 ne dit pas que l'institut est créé. Le site de l'institut donne 1956 (« Depuis sa création en 1956 », page https://www.iae-paris.com/fr/liae-paris-sorbonne), comme le jeu de données du ministère sur les principaux établissements d'enseignement supérieur. Un décret du 28 septembre 1959 (JORFTEXT000000854038) approuve une délibération du conseil de l'université de Paris portant création d'un institut d'administration des entreprises. Le statut d'établissement public actuel vient du décret du 21 décembre 1989.
- **siege** : Paris (11-15 rue Ponscarme, 13e arrondissement) selon l'avis de situation Sirene (p. 1), qui donne cet établissement comme actif depuis le 1er mai 2026, et les mentions légales du site. Le jeu de données du ministère indique encore le 5e arrondissement.
- **sigle** : « IAE », donné par l'avis de situation Sirene (p. 1) ; le décret écrit « I. A. E. de Paris ». Le site emploie le nom d'usage « IAE Paris-Sorbonne ».
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement », lue dans l'avis de situation (p. 1). Sirene donne le 28 décembre 1989 comme début d'activité ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « INSTITUT D'ADMINISTRATION DES ENTREPRISES DE PARIS », statut « EPA », catégorie « Autres opérateurs d'enseignement supérieur et de recherche », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre fiche (AOESR) ; l'établissement ne figure pas sous un autre identifiant de la liste.
