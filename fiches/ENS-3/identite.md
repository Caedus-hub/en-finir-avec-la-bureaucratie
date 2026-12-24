---
entite: ENS-3
bloc: identite
nom_officiel: École normale supérieure de Lyon
sigle: ENS
siren: 130008121
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP)
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 2012-715 du 7 mai 2012 fixant les règles d'organisation et de fonctionnement de l'Ecole normale supérieure de Lyon, art. 1er (statut actuel) ; Décret n° 2009-1533 du 10 décembre 2009 portant création de l'Ecole normale supérieure de Lyon (création, abrogé)
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000025848024
annee_creation: 2009
siege: Lyon
site_officiel: https://www.ens-lyon.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des écoles normales supérieures du code de l'éducation (art. D. 711-5, 3°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000025848024
  - tutelle: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000041435899
  - nom_officiel, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000021448202
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000025825344
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000038106667
  - nom_officiel, sigle, siren, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/726df651-8f12-4927-8100-b73cf88af670
  - nom_officiel, sigle, siren, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22726df651-8f12-4927-8100-b73cf88af670%22&limit=1
  - nom_officiel, sigle, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13000812100019
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=130008121
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130008121
  - statut_juridique, siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130008121
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Statut actuel : décret n° 2012-715 du 7 mai 2012 (LEGITEXT000025848009, JORFTEXT000025825344), article 1er (LEGIARTI000025848024, en vigueur depuis le 1er juin 2012). Création : décret n° 2009-1533 du 10 décembre 2009 (LEGITEXT000021448202, JORFTEXT000021447377). La notice du décret de 2012 indique que le Conseil d'État, par la décision n° 335033 du 23 décembre 2011, a annulé le décret de 2009 à compter du 30 juin 2012 ; le décret de 2012 l'a abrogé au 1er juin 2012 (art. 28, LEGIARTI000025848078) et a défini à nouveau les règles de l'école.
- **statut_juridique** : article 1er du décret de 2012, « établissement public à caractère scientifique, culturel et professionnel au sens de l'article L. 711-1 du code de l'éducation ». L'école figure sur la liste des écoles normales supérieures de l'article D. 711-5 de ce code (LEGIARTI000038106667, en vigueur depuis le 8 février 2019).
- **tutelle** : article 2 du décret (LEGIARTI000041435899, en vigueur depuis le 1er janvier 2020) : « L'école est placée sous la tutelle du ministre chargé de l'enseignement supérieur ».
- **annee_creation** : 2009, année du décret portant création de l'école actuelle, issue de la fusion de l'École normale supérieure de Fontenay - Saint-Cloud et de l'École normale supérieure de Lyon créée en 1985. Ce décret est entré en vigueur le 1er janvier 2010, date reprise par Sirene ; le site de l'école (https://www.ens-lyon.fr/lecole/nous-connaitre/histoire) situe la création en « 2010 - 2011 ».
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN 130008121, statut « EPSCP », catégorie « Autres opérateurs d'enseignement supérieur et de recherche », programme 150. La catégorie a sa propre fiche (AOESR) ; l'établissement ne figure pas sous un autre identifiant de la liste.
