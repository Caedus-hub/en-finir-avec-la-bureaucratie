---
entite: MIN-TRAVAI
bloc: identite
nom_officiel: Ministère du Travail et des Solidarités
sigle:
siren: 110000072
categorie_juridique: 7113
statut_juridique: Administration centrale de l'État (ministère)
tutelle: aucun
texte_fondateur: Décret n° 2025-1001 du 29 octobre 2025 relatif aux attributions du ministre du travail et des solidarités
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052456634
annee_creation: 1906
siege: Paris
site_officiel: https://travail-emploi.gouv.fr
perimetre: inclus
perimetre_motif: Ministère du Gouvernement, classé « Administration centrale (ou Ministère) » par l'annuaire de l'administration et unité légale active dans Sirene (nature juridique 7113, Ministère).
rattachement:
sources:
  - nom_officiel, siege, site_officiel, texte_fondateur, statut_juridique, perimetre: https://lannuaire.service-public.gouv.fr/gouvernement/f130ad96-4a81-4eb4-a40c-0539edad5fff
  - statut_juridique, perimetre: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22f130ad96-4a81-4eb4-a40c-0539edad5fff%22
  - siren, categorie_juridique, statut_juridique, perimetre: https://annuaire-entreprises.data.gouv.fr/entreprise/110000072
  - siren, categorie_juridique, statut_juridique, perimetre: https://recherche-entreprises.api.gouv.fr/search?q=110000072
  - annee_creation: https://www.assemblee-nationale.fr/histoire/7em.asp
---

## Notes

- **siren, categorie_juridique** : l'API Recherche d'entreprises donne, pour le SIREN 110000072, « MINISTERE DU TRAVAIL ET DES SOLIDARITES », nature juridique 7113 (Ministère), unité active (`etat_administratif` = A), siège au 14 avenue Duquesne, 75007 Paris. Un ministère n'a pas de personnalité morale propre : la personne morale est l'État. D'autres unités Sirene aux noms proches sont cessées (`etat_administratif` = C) et ne sont pas reprises : 110037017 « Ministère du travail », 110037066 « Ministère travail et affaires sociales », 130016546 « Ministère du travail, de la santé, des solidarités et des familles ». La page annuaire-entreprises.data.gouv.fr/entreprise/110000072 renvoie une redirection anti-robot à un accès automatique : je ne l'ai pas contournée, l'information a été lue dans l'API citée à côté.
- **statut_juridique** : l'annuaire de l'administration classe l'entité en `type_organisme` « Administration centrale (ou Ministère) » (enregistrement de données ouvertes cité dans les sources, même identifiant que la page de l'annuaire) ; Sirene lui donne la nature juridique 7113 « Ministère ».
- **tutelle : aucun**. Un ministère n'est pas placé sous la tutelle d'un autre ministère : c'est une administration centrale de l'État dirigée par un membre du Gouvernement. L'annuaire ne lui donne aucune entité de rattachement. Le décret d'attributions (art. 3) lui donne autorité sur la direction générale du travail, la délégation générale à l'emploi et à la formation professionnelle et la direction de l'animation de la recherche, des études et des statistiques, et, conjointement avec d'autres ministres, sur la direction générale de la cohésion sociale, la direction de la sécurité sociale, la direction de la recherche, des études, de l'évaluation et des statistiques et le secrétariat général des ministères chargés des affaires sociales.
- **texte_fondateur** : un ministère n'a pas d'acte de création au sens d'un établissement. Le texte retenu est celui que cite l'annuaire de l'administration sous « Textes de loi et références » : « Attributions du ministre du travail et des solidarités (décret) », avec le lien https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052456634, repris tel quel dans `texte_fondateur_url`. Légifrance refuse l'accès automatique (403). Texte lu dans les données ouvertes de la DILA : archive `Freemium_jorf_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/JORF/), fichier `texte/version/JORF/TEXT/00/00/52/45/66/JORFTEXT000052456634.xml`. Identifiant JORFTEXT000052456634, intitulé « Décret n° 2025-1001 du 29 octobre 2025 relatif aux attributions du ministre du travail et des solidarités », nature DECRET, numéro 2025-1001, NOR TRSX2529144D, daté du 29 octobre 2025, publié au JORF n° 0256 du 30 octobre 2025 (texte n° 14). Son article 1er (JORFARTI000052456645) fixe le champ du ministre : travail, emploi, insertion professionnelle et économique, apprentissage, formation professionnelle, dialogue social, prévention des accidents du travail et des maladies professionnelles, assurance vieillesse et solidarité. L'annuaire, modifié le 20 mars 2026, le cite toujours.
- **annee_creation** : la page « Grands moments d'éloquence parlementaire – Viviani (1906) » du site de l'Assemblée nationale indique : « Dans le Gouvernement qu'il constitue le 25 octobre 1906, Clemenceau crée le ministère du travail et de la prévoyance sociale qu'il confie à Viviani. » L'année 1906 est celle de la création d'un ministère chargé du travail. Le nom et le périmètre ont changé plusieurs fois depuis ; je n'ai pas vérifié chaque étape de cette filiation. Le décret de création du 25 octobre 1906 lui-même n'a pas été lu : les pages du site du ministère et de FranceArchives qui en parlent renvoient une vérification anti-robot à un accès automatique (non contournée). Dates écartées : 11 juin 1997 dans Sirene (date de création de l'unité légale, c'est-à-dire d'immatriculation) et 30 juin 2008 dans les données de l'annuaire (création de la fiche de l'annuaire).
- **siege** : Hôtel du Châtelet, 127 rue de Grenelle, 75007 Paris (annuaire). Sirene donne pour l'unité légale un siège au 14 avenue Duquesne, 75007 Paris. Les deux adresses sont à Paris.
- **site_officiel** : seul site donné par l'annuaire. Le site lui-même renvoie une vérification de sécurité à un accès automatique (non contournée) : il n'a pas été consulté.
- **sigle** : laissé vide, faute de sigle officiel dans l'annuaire, dans Sirene ou dans le décret.
