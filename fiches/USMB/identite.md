---
entite: USMB
bloc: identite
nom_officiel: Université Savoie Mont Blanc
sigle: USMB
siren: 197308588
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), université
tutelle: introuvable
texte_fondateur: Décret n° 79-562 du 27 juin 1979 portant transformation en université du centre universitaire de Chambéry à compter du 1er octobre 1979
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000338381
annee_creation: 1979
siege: Chambéry
site_officiel: https://www.univ-smb.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des universités du code de l'éducation (art. D. 711-1, 16°, « Chambéry ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/0e380628-5876-44a9-868b-7de1052502b6
  - nom_officiel, sigle, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%220e380628-5876-44a9-868b-7de1052502b6%22&limit=1
  - nom_officiel, sigle, statut_juridique: https://www.univ-smb.fr/juridique/download/471/universite/13718/statuts-de-luniversite-savoie-mont-blanc-revises-par-le-ca-2025-11-18.pdf
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000338381
  - annee_creation: https://www.univ-smb.fr/universite/decouvrir-lusmb/son-histoire/
  - statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/197308588
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=197308588
  - siren, categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/19730858800015
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D197308588
---

## Notes

- **nom_officiel** : l'article 1er des statuts de l'établissement (version révisée par le conseil d'administration le 18 novembre 2025, p. 2 du PDF) distingue le nom « université de Chambéry » et le nom d'usage « université Savoie Mont Blanc » (USMB). Le code de l'éducation et le PLF 2027 emploient « Chambéry » ; Sirene et l'annuaire emploient « Université Savoie Mont Blanc », retenu ici. L'annuaire ajoute la ville au nom.
- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 79-562 du 27 juin 1979, Journal officiel du 6 juillet 1979 (JORFTEXT000000338381) : seuls l'intitulé et les références sont dans ces données, le corps du texte n'a pas pu être lu.
- **annee_creation** : 1979, année de la transformation en université selon l'intitulé du décret et la page « Histoire » du site de l'université. L'établissement prolonge le centre universitaire de Savoie, né en 1969 selon cette page, et érigé en établissement public à caractère scientifique et culturel à compter du 1er janvier 1971 par le décret n° 70-1174 du 17 décembre 1970, art. 1er (LEGIARTI000051247210, en vigueur, « Centres universitaires d'Angers, Chambéry […] »).
- **statut_juridique** : statuts de l'établissement, art. 1er, et code de l'éducation, art. D. 711-1 (LEGIARTI000051247194, en vigueur depuis le 1er mars 2025), qui classe Chambéry parmi les EPSCP ayant le statut d'université.
- **tutelle : introuvable.** L'intitulé du décret de 1979 et l'article 1er des statuts ne désignent pas d'autorité de tutelle de l'établissement, et sa page de l'annuaire de l'administration n'en indique pas. L'article D. 711-1 du code de l'éducation le range parmi les universités sans mentionner de tutelle. Le PLF 2027 donne un rattachement budgétaire au ministère chargé de l'enseignement supérieur, qui n'est pas repris ici comme une tutelle.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene donne le 26 juin 1969 comme date de début d'activité ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « UNIVERSITE DE CHAMBERY », statut « EPSCP », catégorie « Universités et assimilés », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
