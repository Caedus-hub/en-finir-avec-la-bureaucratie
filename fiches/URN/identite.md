---
entite: URN
bloc: identite
nom_officiel: Université de Rouen Normandie
sigle: URN
siren: 197619042
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), sous statut d'université
tutelle: introuvable
texte_fondateur: Décret n° 66-236 du 14 avril 1966 constituant une université à Rouen ; Décret n° 70-1174 du 17 décembre 1970, art. 1er (érection en établissement public)
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000695425
annee_creation: 1966
siege: Mont-Saint-Aignan
site_officiel: https://www.univ-rouen.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit parmi les universités à l'article D. 711-1 du code de l'éducation (I, 66°, « Rouen ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/279f0415-d2a8-4877-9f9c-24f35df212cd
  - nom_officiel, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22279f0415-d2a8-4877-9f9c-24f35df212cd%22&limit=1
  - nom_officiel, statut_juridique, texte_fondateur, annee_creation, siege: https://donneesreglementaires.univ-rouen.fr/documents/statuts-de-luniversite-de-rouen-normandie/
  - sigle, annee_creation: https://www.hceres.fr/sites/default/files/media/publications/rapports_evaluations/pdf/B2022-EV-0761904G-DECT-ETAB220021915-035138-RD.pdf
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000695425
  - texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051247210
  - annee_creation: https://www.univ-rouen.fr/etablissement/histoire-universite/
  - statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/197619042
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=197619042
  - siren, categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/19761904200017
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D197619042
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026).
- **texte_fondateur** : décret n° 66-236 du 14 avril 1966 « constituant une université à Rouen » (JORFTEXT000000695425, JO du 19 avril 1966) ; les données ouvertes n'en donnent que l'intitulé et les références. Les statuts de l'université (préambule, p. 5 du PDF) disent qu'elle « a été créée par décret n° 66-236 du 14 avril 1966 ». Le décret n° 70-1174 du 17 décembre 1970, art. 1er (LEGIARTI000051247210, en vigueur depuis le 1er mars 2025), cite Rouen parmi les universités érigées en établissements publics à caractère scientifique et culturel à compter du 1er janvier 1971.
- **annee_creation** : 1966, d'après le décret, les statuts, la page « Histoire » du site de l'université et le rapport d'évaluation du Hcéres (p. 6). L'érection en établissement public prend effet au 1er janvier 1971.
- **statut_juridique** : statuts de l'université, préambule (p. 5 du PDF), et code de l'éducation, art. D. 711-1 (LEGIARTI000051247194, en vigueur depuis le 1er mars 2025), qui applique « le statut d'université » aux EPSCP qu'il énumère, dont Rouen (I, 66°).
- **siege** : « L'université de Rouen Normandie siège à Mont-Saint-Aignan » (statuts, p. 5 du PDF) ; l'annuaire et Sirene donnent la même commune.
- **sigle** : « URN » est employé par le rapport du Hcéres (p. 6) et par le site de l'université ; l'annuaire n'en donne pas.
- **tutelle : introuvable.** Les textes lus (décret n° 70-1174, art. 1er ; statuts de l'université ; code de l'éducation, art. D. 711-1) ne désignent pas d'autorité de tutelle de l'université, et sa page de l'annuaire de l'administration n'en indique pas. Le PLF 2027 donne un rattachement budgétaire au ministère « Enseignement supérieur, recherche et espace », qui n'est pas repris ici comme une tutelle.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene indique une entreprise active depuis le 1er mars 1983. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation. Cette date n'est pas reprise pour l'année de création.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN 197619042, sous le libellé « UNIVERSITE DE ROUEN-NORMANDIE », statut « EPSCP », catégorie « Universités et assimilés », programme 150. La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
