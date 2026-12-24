---
entite: CU-PARIS
bloc: identite
nom_officiel: Chancellerie des universités de Paris
sigle:
siren: 187500079
categorie_juridique: 7385
statut_juridique: Établissement public national à caractère administratif
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Code de l'éducation, art. D. 762-1
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000041449253
annee_creation: 1971
siege: Paris
site_officiel: https://www.sorbonne.fr/
perimetre: inclus
perimetre_motif: Établissement public national à caractère administratif, inscrit parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - statut_juridique, tutelle, texte_fondateur, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000041449253
  - statut_juridique: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000038902716
  - annee_creation: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006503269
  - nom_officiel, site_officiel: https://www.sorbonne.fr/
  - nom_officiel: https://www.sorbonne.fr/la-chancellerie-des-universites-de-paris/
  - nom_officiel, siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D187500079
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/187500079
  - nom_officiel, siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=187500079
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18750007900012
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Article D. 762-1 du code de l'éducation (LEGIARTI000041449253, en vigueur depuis le 1er janvier 2020) : « La chancellerie, établissement public national à caractère administratif doté de la personnalité civile et de l'autonomie financière, est placée sous la tutelle du ministre chargé de l'enseignement supérieur. » Cet article vaut pour toutes les chancelleries ; l'article D. 762-2 (LEGIARTI000027867391) contient une règle propre à celle de l'académie de Paris. L'article L. 222-2 (LEGIARTI000038902716) en confie la direction au recteur de région académique, chancelier des universités.
- **annee_creation** : 1971, année du décret n° 71-1105 du 30 décembre 1971 relatif aux chancelleries (LEGITEXT000006061789), dont l'article 1er (LEGIARTI000006503269) dispose « Il est créé dans chaque académie sous le nom de chancellerie un établissement public national à caractère administratif ». Ce décret a été abrogé le 21 août 2013 et ses dispositions figurent aujourd'hui aux articles D. 762-1 et suivants du code. Sirene donne le 1er janvier 1982 comme date de début d'activité ; cette date n'est pas reprise.
- **nom_officiel** : nom donné par Sirene, le PLF 2027 et le site de l'établissement ; le code parle de « la chancellerie de l'académie de Paris ». Aucune page à ce nom n'a été trouvée dans l'annuaire de l'administration.
- **site_officiel** : site commun au rectorat et à la chancellerie, qui se présente comme « Site officiel du Rectorat et de la Chancellerie des Universités de Paris ».
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7385, « Autre établissement public national administratif à compétence territoriale limitée » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN de l'établissement, statut « EPA », catégorie « Opérateurs de soutien à l'enseignement supérieur et à la recherche », programme 150. Cette catégorie a sa propre ligne dans la liste (OSESR) ; l'établissement n'y figure pas sous un autre identifiant.
