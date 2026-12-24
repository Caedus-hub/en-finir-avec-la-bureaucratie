---
entite: UCPPC
bloc: identite
nom_officiel: Université de Corse Pasquale Paoli
sigle:
siren: 192026649
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), université
tutelle: introuvable
texte_fondateur: Décret n° 82-289 du 29 mars 1982 relatif à la création de l'université de Corse
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000516896
annee_creation: 1975
siege: Corte
site_officiel: https://www.universita.corsica/fr
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des universités du code de l'éducation (art. D. 711-1, 19°, « Corse ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/c124c0ce-231f-4ea8-a5eb-12730f5eee43
  - nom_officiel, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22c124c0ce-231f-4ea8-a5eb-12730f5eee43%22&limit=1
  - nom_officiel, siren, siege, statut_juridique: https://www.universita.corsica/fr/mentions-legales/
  - texte_fondateur: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000516896
  - annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000500642
  - annee_creation: https://www.universita.corsica/timeline/decret-portant-creation-de-luniversite-de-corse/
  - statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/192026649
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=192026649
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19202664900264
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D192026649
---

## Notes

- **nom_officiel** : nom des mentions légales de l'université. L'annuaire ajoute la ville (« Université de Corse Pasquale Paoli - Corte »), le code de l'éducation emploie « Corse », Sirene « UNIVERSITE DE CORSE P PAOLI ». Le site utilise aussi la forme corse « Università di Corsica Pasquale Paoli ».
- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 82-289 du 29 mars 1982 (JORFTEXT000000516896), dont la base donne le résumé et non les articles : l'établissement public à caractère scientifique et culturel créé à Corte sous le nom d'université de la Corse « est transformé en université soumise aux dispositions de la loi d'orientation de l'enseignement supérieur du 12-11-1968 ».
- **annee_creation** : 1975, année du décret n° 75-1027 du 6 novembre 1975 « portant création de l'université de Corse à compter du 01-12-1975 à Corte » (JORFTEXT000000500642), que la base signale comme abrogé. Le décret de 1982 transforme l'établissement ainsi créé. Selon son site, l'université a accueilli ses premiers étudiants en 1981 et se rattache à une université ouverte à Corte en 1765 et fermée après quatre années.
- **statut_juridique** : code de l'éducation, art. D. 711-1 (LEGIARTI000051247194, en vigueur depuis le 1er mars 2025), qui cite « Corse » (19°) parmi les EPSCP auxquels s'applique le statut d'université. Les mentions légales de l'université la disent « établissement public national à caractère scientifique, culturel et professionnel ».
- **tutelle : introuvable.** Les notices des décrets de 1975 et de 1982 et les mentions légales de l'université ne désignent pas d'autorité de tutelle. Sa page de l'annuaire de l'administration n'indique pas de tutelle, et l'article D. 711-1 du code de l'éducation n'en mentionne pas. Le PLF 2027 donne un rattachement budgétaire au ministère chargé de l'enseignement supérieur, qui n'est pas repris ici comme une tutelle.
- **sigle** : laissé vide ; l'annuaire de l'administration et Sirene n'en donnent pas.
- **siege** : Corte selon l'annuaire (7 avenue Jean-Nicoli), Sirene (bâtiment Jean-Toussaint Desanti, avenue du 9 septembre) et les mentions légales du site (même bâtiment, rue du Faubourg Saint-Antoine).
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene donne le 1er janvier 1984 comme date de début d'activité ; cette date n'est pas reprise pour l'année de création. Une unité « UNIVERSITE DE CORSE PASCAL PAOLI », SIREN 192016640, est fermée dans Sirene. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « UNIVERSITE DE CORSE P PAOLI », statut « EPSCP », catégorie « Universités et assimilés », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
