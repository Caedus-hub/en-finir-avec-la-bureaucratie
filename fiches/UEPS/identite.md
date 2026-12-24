---
entite: UEPS
bloc: identite
nom_officiel: Université d'Evry-Val d'Essonne
sigle: UEVE
siren: 199119751
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), université
tutelle: introuvable
texte_fondateur: Décret n° 91-707 du 22 juillet 1991 portant création et organisation provisoire de l'université d'Evry-Val d'Essonne, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000539149
annee_creation: 1991
siege: Évry-Courcouronnes
site_officiel: https://www.univ-evry.fr
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des universités du code de l'éducation (art. D. 711-1, I, 21°, « Evry-Val d'Essonne ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/38a9df8e-7a76-4eb4-8c42-8047e99a60e2
  - siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%2238a9df8e-7a76-4eb4-8c42-8047e99a60e2%22&limit=1
  - nom_officiel, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000539149
  - nom_officiel, sigle, statut_juridique, annee_creation: https://www.ccomptes.fr/sites/default/files/2025-06/20250604-S2025-0709-Universite-Evry-Paris-Saclay.pdf
  - sigle, statut_juridique, annee_creation: https://www.hceres.fr/sites/default/files/media/downloads/e2020-ev-0911975c-dee-etab200018493-026919-rd.pdf
  - annee_creation: https://www.univ-evry.fr/universite/luniversite-evry-paris-saclay/notre-histoire.html
  - nom_officiel, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/199119751
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=199119751
  - siren, categorie_juridique, nom_officiel, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19911975100014
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D199119751
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **texte_fondateur** : décret n° 91-707 du 22 juillet 1991 (JORFTEXT000000539149), article 1er : « Il est créé un établissement public à caractère scientifique, culturel et professionnel, qui prend le nom d'université d'Evry-Val d'Essonne, dont le siège est à Evry. »
- **nom_officiel** : nom du décret, du code de l'éducation et de Sirene. L'annuaire de l'administration et le site de l'université emploient « Université Évry Paris-Saclay ». La Cour des comptes (rapport S2025-0709, p. 4 du PDF) indique que ce nom officiel n'a pas été modifié par un texte réglementaire et que l'autre nom sert à la communication extérieure.
- **sigle** : « UEVE » dans le rapport de la Cour des comptes (p. 4 du PDF) et dans celui du Hcéres (p. 6 du PDF) ; l'annuaire n'en donne pas.
- **Lien avec l'Université Paris-Saclay** : l'université garde son propre SIREN. Le décret n° 2019-1131 du 5 novembre 2019 (JORFTEXT000039323233) la désigne comme université membre-associée par convention de l'Université Paris-Saclay (SIREN 130026024).
- **annee_creation** : 1991, année du décret, reprise par le site de l'université.
- **statut_juridique** : décret de 1991 et code de l'éducation, art. D. 711-1 (LEGIARTI000051247194, en vigueur depuis le 1er mars 2025), qui classe Evry-Val d'Essonne parmi les EPSCP ayant le statut d'université.
- **siege** : 23 boulevard François-Mitterrand, Évry-Courcouronnes (annuaire et Sirene). Le décret de 1991 dit « Evry ».
- **tutelle : introuvable.** Le décret de 1991, l'article D. 711-1 du code de l'éducation et la page de l'annuaire ne désignent pas d'autorité de tutelle. Les rapports de la Cour des comptes (2025) et du Hcéres (campagne 2018-2019) parlent de « la tutelle » ou d'une mise « sous tutelle rectorale » passée, sans nommer d'autorité de tutelle actuelle. Les statuts publiés par l'université sont un PDF en images, dont le texte n'a pas pu être lu. Le PLF 2027 donne un rattachement budgétaire au ministère chargé de l'enseignement supérieur, qui n'est pas repris ici comme une tutelle.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene donne le 29 août 1991 comme date de début d'activité ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « UNIVERSITE D'EVRY VAL D'ESSONNE », statut « EPSCP », catégorie « Universités et assimilés », programme 150, ministère « Enseignement supérieur, recherche et espace ». L'établissement ne figure pas sous un autre identifiant de la liste des entités.
