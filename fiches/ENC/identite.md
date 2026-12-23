---
entite: ENC
bloc: identite
nom_officiel: École nationale des chartes
sigle: ENC
siren: 197534787
categorie_juridique: 7383
statut_juridique: Établissement public de l'État à caractère scientifique, culturel et professionnel (EPSCP), constituant un grand établissement
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 87-832 du 8 octobre 1987 relatif à l'Ecole nationale des Chartes, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006437587
annee_creation: 1821
siege: Paris
site_officiel: https://www.chartes.psl.eu/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des grands établissements du code de l'éducation (art. D. 711-3, 7°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/ad282a7e-87e2-43d9-9149-d04c68edd579
  - nom_officiel, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22ad282a7e-87e2-43d9-9149-d04c68edd579%22&limit=1
  - nom_officiel, statut_juridique, tutelle, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006437587
  - annee_creation: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000006066208
  - annee_creation: https://www.chartes.psl.eu/ecole/textes-reglementaires
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052219585
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/197534787
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=197534787
  - siren, categorie_juridique, sigle, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19753478700043
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D197534787
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 87-832 du 8 octobre 1987 relatif à l'Ecole nationale des Chartes (LEGITEXT000006066208), article 1er en vigueur depuis le 11 octobre 1987 (LEGIARTI000006437587). Ce décret fixe le statut actuel ; la création de l'école est plus ancienne (voir annee_creation).
- **statut_juridique, tutelle** : article 1er du décret, « établissement public de l'Etat à caractère scientifique, culturel et professionnel placé sous la tutelle du ministre chargé de l'enseignement supérieur. Elle constitue un grand établissement ». L'école figure sur la liste de l'article D. 711-3 du code de l'éducation (LEGIARTI000052219585, en vigueur depuis le 10 septembre 2025). Selon l'article 2 du décret (LEGIARTI000041436183), elle est établissement-composante de l'Université Paris sciences et lettres (PSL).
- **annee_creation** : 1821, année de l'ordonnance du 22 février 1821 « portant création de l'Ecole nationale des chartes », citée dans les visas du décret de 1987 et sur la page « Textes réglementaires » du site de l'école. Le texte de l'ordonnance lui-même n'a pas été lu. La personnalité civile et l'autonomie financière ont été attribuées à l'école par le décret n° 67-304 du 31 mars 1967 (JORFTEXT000000306010). Sirene donne le 1er août 1965 comme début d'activité ; cette date n'est pas reprise.
- **sigle** : ENC selon l'avis de situation Sirene ; l'annuaire et le décret n'en donnent pas.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, statut « EPSCP », catégorie « Autres opérateurs d'enseignement supérieur et de recherche », programme 150. La catégorie a sa propre fiche (AOESR) ; l'établissement ne figure pas sous un autre identifiant de la liste.
