---
entite: ANIL
bloc: identite
nom_officiel: Agence nationale pour l'information sur le logement
sigle: ANIL
siren: 304163983
categorie_juridique: 9220
statut_juridique: Association régie par la loi du 1er juillet 1901
tutelle: introuvable
texte_fondateur: Code de la construction et de l'habitation, art. L. 366-1
texte_fondateur_url:
annee_creation: 1975
siege: Paris
site_officiel: https://www.anil.org
perimetre: inclus
perimetre_motif: Association nationale d'information sur le logement, dont le réseau a l'État parmi ses financeurs selon la Cour des comptes.
rattachement:
sources:
  - nom_officiel, sigle, siege, site_officiel, annee_creation: https://lannuaire.service-public.gouv.fr/gouvernement/f90410b5-ce8a-4b06-b3d3-f3942fce27af
  - nom_officiel, sigle, statut_juridique, siege, siren: https://www.anil.org/mentions-legales/
  - annee_creation, statut_juridique: https://www.anil.org/qui-sommes-nous/
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/30416398300030
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=304163983
  - texte_fondateur: https://www.anil.org/adil-17/roles-et-missions/
  - perimetre: https://www.ccomptes.fr/fr/publications/lagence-nationale-dinformation-sur-le-logement-anil
---

## Notes

- `siren`, `categorie_juridique`, `siege` : avis de situation au répertoire Sirene, p. 1, daté du 24/12/2026. Son texte a été lu par le relais local ; la consultation directe n'a restitué qu'un PDF non lisible en texte. Il indique le SIREN 304 163 983, le SIRET du siège 304 163 983 00030, la catégorie 9220 (Association déclarée), une entreprise active et une adresse à Paris (75010). La dénomination Sirene est « ASSO NATIONALE INFOR LOGEMENT ». L'API Sirene donne les mêmes SIREN, catégorie, SIRET et adresse.
- `nom_officiel` : l'annuaire de l'administration et le site de l'entité emploient « Agence nationale pour l'information sur le logement ». Des intitulés Légifrance vus dans des résultats de recherche emploient « Association nationale pour l'information sur le logement ». Les pages Légifrance correspondantes n'ont pas été lues ; cette divergence reste à vérifier.
- `texte_fondateur` : l'article L. 366-1, lu tel que reproduit sur une page du réseau, prévoit une association nationale consultée avant l'agrément des associations locales, ainsi qu'un décret fixant des statuts types et des conditions d'agrément et de contrôle. L'extrait relevé ne la désigne pas par le sigle ANIL. Il s'agit du texte qui encadre son statut, et non d'un acte de création de 1975.
- `texte_fondateur_url` : champ laissé vide, aucun lien Légifrance vers l'article n'ayant pu être vérifié. Légifrance a refusé l'accès automatique (erreur 403) à la page de l'annexe à l'article R. 366-1. Les archives des données ouvertes de la DILA n'ont pas été lues.
- `tutelle` : introuvable. Recherché dans la page de l'annuaire de l'administration, les pages « Qui sommes-nous », « Réseau des ADIL » et « Mentions légales » du site de l'entité, la page de la publication de la Cour des comptes et par une recherche sur les sites officiels. Aucune de ces consultations n'a fait apparaître de tutelle formelle. La présence du ministère chargé du Logement parmi les composantes de l'association et un financement par l'État ne suffisent pas à l'établir. La mention « Transition écologique » de la liste du lot n'a pas été retrouvée sur une page ouverte.
- `annee_creation` : 1975, selon l'annuaire et le site de l'entité. La date du 01/01/1900 renvoyée par l'API Sirene n'est pas retenue.
- `siren` : la page de l'Annuaire des entreprises n'a restitué aucune valeur lors d'une consultation précédente. Elle n'est donc pas citée. L'avis de situation et les mentions légales servent de sources lisibles.
- Le contrôle `scripts/valider.py --en-ligne` n'a pas été relancé sur cette version corrigée.
