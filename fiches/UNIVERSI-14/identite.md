---
entite: UNIVERSI-14
bloc: identite
nom_officiel: Université de Toulon
sigle: UTLN
siren: 198307662
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), sous statut d'université
tutelle: introuvable
texte_fondateur: Décret n° 79-150 du 22 février 1979 portant transformation en université du centre universitaire de Toulon
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000336838
annee_creation: 1979
siege: La Garde
site_officiel: https://www.univ-tln.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit parmi les universités à l'article D. 711-1 du code de l'éducation (I, 69°, « Toulon ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/818e6b23-e410-4f8f-8bb9-04578d6b275c
  - nom_officiel, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22818e6b23-e410-4f8f-8bb9-04578d6b275c%22&limit=1
  - nom_officiel, sigle, statut_juridique, texte_fondateur, annee_creation, siege: https://www.univ-tln.fr/wp-content/uploads/Statuts-UTLN-CA-9-avril-2026.pdf
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000336838
  - statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/198307662
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=198307662
  - siren, categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/19830766200017
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D198307662
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026).
- **texte_fondateur** : décret n° 79-150 du 22 février 1979 (JORFTEXT000000336838, JO du 24 février 1979). Les données ouvertes n'en donnent que l'intitulé, « Centre universitaire de Toulon », et l'objet, « portant transformation en université du centre universitaire de Toulon » ; le corps du texte n'a pas pu être lu. L'intitulé de la fiche est celui que citent les statuts de l'université (préambule, p. 4 du PDF, version du 9 avril 2026).
- **annee_creation** : 1979 ; selon les statuts, l'université « a été créée par le décret n° 79-150 du 22 février 1979 ». Elle prolonge le centre universitaire de Toulon, créé comme établissement public à caractère scientifique et culturel par un décret du 25 juin 1970, numéroté 70-582 au Journal officiel du 8 juillet 1970 (JORFTEXT000000857216) et cité sous le numéro 70-852 dans les statuts. Le décret n° 70-1174 du 17 décembre 1970, art. 1er (LEGIARTI000051247210), cite ce centre parmi les établissements érigés à compter du 1er janvier 1971. Le rapport d'évaluation du Hcéres publié en 2017 (https://www.hceres.fr/sites/default/files/media/publications/depot-evaluations/C2018-EV-0830766G-DEE-ETAB180015284-018705-RD.pdf, p. 5) dit l'université créée en 1968.
- **statut_juridique** : statuts de l'université, préambule (p. 4 du PDF), et code de l'éducation, art. D. 711-1 (LEGIARTI000051247194, en vigueur depuis le 1er mars 2025), qui applique « le statut d'université » aux EPSCP qu'il énumère, dont Toulon (I, 69°).
- **siege** : avenue de l'Université, La Garde (statuts, p. 4 du PDF) ; l'annuaire et Sirene donnent la même commune. L'adresse postale est à Toulon.
- **sigle** : « UTLN », acronyme fixé par les statuts (p. 4 du PDF) ; l'annuaire n'en donne pas.
- **tutelle : introuvable.** Les textes lus (intitulé du décret n° 79-150 ; statuts de l'université ; code de l'éducation, art. D. 711-1) ne désignent pas d'autorité de tutelle de l'université, et sa page de l'annuaire de l'administration n'en indique pas. Le PLF 2027 donne un rattachement budgétaire au ministère « Enseignement supérieur, recherche et espace », qui n'est pas repris ici comme une tutelle.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene indique une entreprise active depuis le 9 juin 1970. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation. Cette date n'est pas reprise pour l'année de création.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN 198307662, sous le libellé « UNIVERSITE DE TOULON », statut « EPSCP », catégorie « Universités et assimilés », programme 150. La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
