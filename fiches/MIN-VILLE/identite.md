---
entite: MIN-VILLE
bloc: identite
nom_officiel: Ministère de la Ville et du Logement
sigle:
siren: 130026651
categorie_juridique: 7113
statut_juridique: Ministère
tutelle: aucun
texte_fondateur: Décret n° 2025-1025 du 29 octobre 2025 relatif aux attributions du ministre de la ville et du logement
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052457568
annee_creation: introuvable
siege: Paris
site_officiel: https://www.cohesion-territoires.gouv.fr/le-ministere
perimetre: inclus
perimetre_motif: L’annuaire de l’administration classe ce ministère parmi les administrations centrales. Son unité légale est active dans Sirene.
rattachement:
sources:
  - nom_officiel, siege, site_officiel, statut_juridique, perimetre, texte_fondateur: https://lannuaire.service-public.gouv.fr/gouvernement/051be6c4-2693-45e0-9644-b84049e57f02
  - nom_officiel, statut_juridique, perimetre, texte_fondateur: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22051be6c4-2693-45e0-9644-b84049e57f02%22&limit=1
  - texte_fondateur: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000052457568/
  - siren, categorie_juridique, statut_juridique, siege, perimetre: https://api-avis-situation-sirene.insee.fr/identification/pdf/13002665100013
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=ministere%20de%20la%20ville%20et%20du%20logement
  - siren, categorie_juridique, siege, perimetre: https://recherche-entreprises.api.gouv.fr/search?q=130026651
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130026651
---

## Notes

- L’avis de situation Sirene du 22 décembre 2026 (p. 1) donne le SIREN, la catégorie « 7113 - Ministère » et le siège à Paris. L’Annuaire des entreprises a renvoyé une page de contrôle. Les données ont été vérifiées sur l’avis de l’Insee.
- **tutelle** — aucun. Le ministère est à la tête des services que présente l’annuaire de l’administration. La rubrique hiérarchie des données de la DILA indique trois liens « Service Fils » et aucun service parent. L’autorité conjointe mentionnée dans l’organigramme concerne des services du ministère.
- **texte_fondateur** — Le lien du Journal officiel provient de la rubrique « Textes de loi et références » de l’annuaire. L’accès direct à cette adresse a renvoyé une erreur 403. Le titre, le numéro et la date ont été vérifiés sur la page du décret dans le fonds LODA de Légifrance.
- **annee_creation** — introuvable dans l’annuaire et le décret d’attributions. Le 6 juillet 2020 correspond au début d’activité de l’unité légale dans Sirene. Ces sources ne datent pas la création du ministère sous cet intitulé.
