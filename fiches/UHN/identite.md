---
entite: UHN
bloc: identite
nom_officiel: Université Le Havre Normandie
sigle: ULHN
siren: 197627623
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), université
tutelle: introuvable
texte_fondateur: Décret n° 84-798 du 27 août 1984 portant création de l'université du Havre
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000503768
annee_creation: 1984
siege: Le Havre
site_officiel: https://www.univ-lehavre.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des universités du code de l'éducation (art. D. 711-1, I, 27°, « Le Havre ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/6779dfc8-183d-4ba8-b23f-8bbfb946bfa2
  - siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%226779dfc8-183d-4ba8-b23f-8bbfb946bfa2%22&limit=1
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000503768
  - nom_officiel, statut_juridique, annee_creation, siege: https://www.univ-lehavre.fr/wp-content/uploads/2024/09/Statuts-ULHN_CA_19-12-19.pdf
  - nom_officiel, sigle, annee_creation: https://www.univ-lehavre.fr/fr/universite/decouvrir-notre-universite/historique/
  - statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/197627623
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=197627623
  - siren, categorie_juridique, nom_officiel, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19762762300097
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D197627623
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **texte_fondateur** : décret n° 84-798 du 27 août 1984 (JORFTEXT000000503768, Journal officiel du 28 août 1984). Les données ouvertes en donnent l'intitulé et un résumé, pas les articles. Les statuts de l'université le citent sous le numéro 84-789 ; le numéro retenu est celui du Journal officiel.
- **nom_officiel** : nom fixé par les statuts (art. 1, version du 19 décembre 2019, p. 1 du PDF), qui renvoient à une délibération du 6 octobre 2016 « entérinée par le ministère le 30 octobre 2017 ». Sirene emploie le même nom. L'annuaire de l'administration écrit « Université du Havre Normandie », le décret « université du Havre », le code de l'éducation « Le Havre ».
- **sigle** : l'annuaire n'en donne pas ; « ULHN » figure dans le titre des pages du site de l'université.
- **annee_creation** : 1984, année du décret de création, reprise par les statuts et par le site de l'université.
- **statut_juridique** : statuts, art. 1, et code de l'éducation, art. D. 711-1 (LEGIARTI000051247194, en vigueur depuis le 1er mars 2025), qui classe Le Havre parmi les EPSCP ayant le statut d'université.
- **siege** : 25 rue Philippe Lebon, Le Havre (statuts, annuaire et Sirene).
- **tutelle : introuvable.** Le résumé du décret de 1984, les statuts de l'université, l'article D. 711-1 du code de l'éducation et la page de l'annuaire ne désignent pas d'autorité de tutelle. Le rapport du Hcéres de 2022 et le rapport de la Cour des comptes sur la gestion de l'université n'en nomment pas non plus. Le PLF 2027 donne un rattachement budgétaire au ministère chargé de l'enseignement supérieur, qui n'est pas repris ici comme une tutelle.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene donne le 6 septembre 1984 comme date de début d'activité ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « UNIVERSITE DU HAVRE », statut « EPSCP », catégorie « Universités et assimilés », programme 150, ministère « Enseignement supérieur, recherche et espace ». L'établissement ne figure pas sous un autre identifiant de la liste des entités.
