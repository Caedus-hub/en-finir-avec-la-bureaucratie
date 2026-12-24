---
entite: UNIVERSI-12
bloc: identite
nom_officiel: Université Rennes 2
sigle:
siren: 193509379
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), sous statut d'université
tutelle: introuvable
texte_fondateur: Décret n° 70-1174 du 17 décembre 1970, art. 1 (érection en établissement public) ; Code de l'éducation, art. D. 711-1 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051247210
annee_creation: 1969
siege: Rennes
site_officiel: https://www.univ-rennes2.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit parmi les universités à l'article D. 711-1 du code de l'éducation (I, 65°, « Rennes-II ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/a94fe690-dd65-4e9c-9429-b13bb5236166
  - siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22a94fe690-dd65-4e9c-9429-b13bb5236166%22&limit=1
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/193509379
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=193509379
  - siren, categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/19350937900015
  - nom_officiel, statut_juridique, siege: https://www.univ-rennes2.fr/system/files/UHB/Statuts/apr%C3%A8s%20CA-%20status%20UR2.pdf
  - nom_officiel, annee_creation: https://www.univ-rennes2.fr/universite
  - statut_juridique, annee_creation: https://www.hceres.fr/sites/default/files/media/publications/rapports_evaluations/pdf/B2022-EV-0350937D-DECT-ETAB220021874-035015-RD.pdf
  - texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051247210
  - texte_fondateur, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D193509379
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (archives LEGI et JORF, état au 8 novembre 2026).
- **texte_fondateur** : Le décret n° 70-1174 du 17 décembre 1970 « portant érection en établissements publics à caractère scientifique et culturel d'universités et centres universitaires », article 1 (LEGIARTI000051247210, version en vigueur depuis le 1er mars 2025), érige à compter du 1er janvier 1971 l'université « Rennes-II » en établissement public. Le code de l'éducation, article D. 711-1, I, 65° (LEGIARTI000051247194, en vigueur depuis le 1er mars 2025), cite « Rennes-II » parmi les établissements auxquels s'applique le statut d'université. Aucun texte dont l'intitulé porte création de l'université n'a été trouvé dans ces archives.
- **annee_creation** : 1969, année donnée par le site de l'université (« créée en 1969, sur les bases de l'ancienne faculté de lettres de l'université de Rennes ») et par le rapport d'évaluation du Hcéres (p. 7 du PDF). Le décret n° 69-735 du 18 juillet 1969 (JORFTEXT000000698264) porte sur les élections à l'assemblée constitutive provisoire de l'université de Rennes II. Le décret n° 70-1174 l'érige en établissement public au 1er janvier 1971.
- **nom_officiel** : nom des statuts de l'université. L'annuaire écrit « Université de Rennes 2 », le code de l'éducation « Rennes-II », Sirene « UNIVERSITE RENNES II HAUTE BRETAGNE ».
- **statut_juridique** : l'article D. 711-1 du code de l'éducation applique « le statut d'université » aux « établissements publics à caractère scientifique, culturel et professionnel » qu'il énumère ; les statuts de l'université (version modifiée le 28 novembre 2025, p. 1 du PDF) et le rapport du Hcéres (p. 7 du PDF) la qualifient aussi d'établissement public à caractère scientifique, culturel et professionnel.
- **tutelle : introuvable.** Aucun des textes lus (décret n° 70-1174 ; code de l'éducation, art. D. 711-1) ne nomme d'autorité de tutelle de l'université, et ses statuts n'en désignent pas. L'annuaire de l'administration n'en indique pas. Le PLF 2027 donne un rattachement budgétaire au ministère « Enseignement supérieur, recherche et espace », qui n'est pas repris ici comme une tutelle.
- **siege** : « Elle a son siège à Rennes, place du Recteur Henri Le Moal » (statuts, p. 1 du PDF) ; l'annuaire et Sirene donnent la même adresse.
- **sigle** : laissé vide, ni l'annuaire, ni Sirene, ni les statuts n'en donnent.
- **siren, categorie_juridique** : unité active dans Sirene sous la dénomination « UNIVERSITE RENNES II HAUTE BRETAGNE », catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene donne une entreprise active depuis le 26 juin 1960 ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « UNIVERSITE RENNES II HAUTE BRETAGNE », statut « EPSCP », catégorie « Universités et assimilés », programme 150. La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste. L'Université de Rennes (UNIVERSI-11) est un établissement distinct.
