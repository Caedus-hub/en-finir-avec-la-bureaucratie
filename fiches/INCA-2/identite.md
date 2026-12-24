---
entite: INCA-2
bloc: identite
nom_officiel: Institut national du cancer
sigle: INCa
siren: 187512777
categorie_juridique: 7410
statut_juridique: Groupement d'intérêt public
tutelle:
  - Ministère chargé de la santé
  - Ministère chargé de la recherche
texte_fondateur: Loi de santé publique du 9 août 2004
texte_fondateur_url:
annee_creation: 2004
siege: Boulogne-Billancourt
site_officiel: https://www.cancer.fr/
perimetre: doublon
perimetre_motif: La liste des entités contient déjà ce même institut sous l'identifiant INCA (opérateur de l'État issu du PLF), avec le même nom et le même sigle ; la présente ligne vient de l'annuaire de l'administration.
rattachement: INCA
sources:
  - nom_officiel, sigle, siege, site_officiel, texte_fondateur, annee_creation: https://lannuaire.service-public.gouv.fr/gouvernement/6ea4f4e1-2258-4df7-981c-588d02326211
  - sigle, siren, categorie_juridique, statut_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18751277700041
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=187512777
  - tutelle, annee_creation: https://www.ccomptes.fr/sites/default/files/2025-10/20251002-S2025-1212-Institut-national-du-cancer.pdf
  - tutelle, texte_fondateur, annee_creation: https://www.senat.fr/rap/r25-857/r25-857_mono.html
  - perimetre, rattachement: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/
  - perimetre, rattachement: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-operateurs-emplois-des-operateurs/records?where=search(*,%22cancer%22)&limit=5
---

## Notes

- perimetre, rattachement : data/entites.json porte deux lignes pour l'Institut national du cancer (sigle INCa), INCA (source « PLF 2027, jaune Opérateurs ») et INCA-2 (source annuaire). Le jeu de données des opérateurs du PLF 2027 porte la ligne « INCa - Institut National du Cancer » (programme 204), qui est la source de l'identifiant INCA.
- tutelle : le rapport du Sénat n° 857 (session 2025-2026) et les observations définitives de la Cour des comptes (2025) désignent une double tutelle santé et recherche. Les deux documents précisent qu'aucun texte ne la formule expressément (le code de la santé publique et la convention constitutive ne la mentionnent pas).
- texte_fondateur : « Créée par la loi de santé publique du 9 août 2004 » (annuaire) ; le rapport du Sénat indique que cette loi crée l'institut et que ses missions sont définies à l'article L. 1415-2 du code de la santé publique. Le texte de la loi n'a pas été lu et son lien Légifrance n'est pas renseigné.
- La convention constitutive a été approuvée par l'arrêté du 22 juin 2005 ; une modification a été approuvée par l'arrêté du 10 décembre 2026 (lu dans les données ouvertes de la DILA, archive JORF_20261217-012844, identifiant JORFTEXT000055273168). L'année retenue est celle de la loi qui crée l'institut.
- siege : commune de Boulogne-Billancourt. L'annuaire donne une adresse avenue André-Morizet ; l'avis Sirene du 24/12/2026 annonce un établissement siège actif à partir du 01/01/2027 à une autre adresse de la même commune.
