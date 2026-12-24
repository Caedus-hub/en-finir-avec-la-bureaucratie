---
entite: ENSP
bloc: identite
nom_officiel: École nationale supérieure de paysage de Versailles
sigle: ENSP
siren: 197820194
categorie_juridique: 7384
statut_juridique: Établissement public national à caractère administratif
tutelle:
  - Ministre de l'agriculture
texte_fondateur: Décret n° 94-1225 du 30 décembre 1994 portant organisation de l'Ecole nationale supérieure du paysage de Versailles, art. 1 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000024273809
annee_creation: 1976
siege: Versailles
site_officiel: http://www.ecole-paysage.fr
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur agricole, inscrit à l'article D. 812-1, 9° du code rural et de la pêche maritime et parmi les opérateurs de l'État du PLF 2027 (programme 142).
rattachement:
sources:
  - sigle, annee_creation, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/61adea49-ed63-477d-a16f-20ad63c71325
  - sigle, annee_creation, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%2261adea49-ed63-477d-a16f-20ad63c71325%22&limit=1
  - nom_officiel, statut_juridique, tutelle, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000024273809
  - sigle: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000024273805
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054060176
  - statut_juridique, annee_creation: https://www.ecole-paysage.fr/fr/gouvernance-et-organisation
  - siege, texte_fondateur: https://www.ecole-paysage.fr/fr/mentions-legales
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/197820194
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=197820194
  - siren, categorie_juridique, nom_officiel, sigle, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19782019400029
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D197820194
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **texte_fondateur** : décret n° 94-1225 du 30 décembre 1994 (JORFTEXT000000165777, texte consolidé LEGITEXT000005617377), article 1 (LEGIARTI000024273809, en vigueur depuis le 30 juin 2011). Il fixe le statut actuel de l'école et ne la crée pas.
- **annee_creation** : 1976 selon l'annuaire (« depuis 1976, un établissement public ») et le site de l'école (« Créée par décret du 24 octobre 1976 »). Le 24 octobre 1976 est la date du Journal officiel qui publie le décret n° 76-959 du 15 octobre 1976 (JORFTEXT000000307095) ; la base JORF n'en donne qu'un résumé, qui cite l'école comme établissement public d'enseignement et de recherche. L'annuaire fait remonter l'enseignement à une chaire de 1874 et à une section du paysage de 1945.
- **nom_officiel** : nom de l'article 1 du décret et de l'article D. 812-1, 9° du code rural et de la pêche maritime (LEGIARTI000054060176, en vigueur depuis le 11 mai 2026). L'intitulé du décret et l'annuaire écrivent « du paysage » ; l'annuaire ajoute « Versailles Marseille », l'école ayant un site à Marseille.
- **sigle** : ENSP selon l'article 2 du décret (LEGIARTI000024273805) et Sirene ; l'annuaire écrit « Ensp ». C'est aussi le sigle de l'École nationale supérieure de la photographie, qui est un autre établissement (identifiant ENSP-2 de la liste).
- **tutelle** : article 1 du décret : « placé sous la tutelle du ministre de l'agriculture ».
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement ». Sirene donne le 30 décembre 1994, date du décret, comme début d'activité ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation (p. 1).
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'école, sous le libellé « ECOLE NATIONALE SUPERIEURE DU PAYSAGE », statut « EPA », catégorie « Ecoles d'enseignement supérieur agricole et vétérinaire », programme 142. La catégorie a sa propre fiche (EESAV). L'école ne figure pas sous un autre identifiant de la liste.
