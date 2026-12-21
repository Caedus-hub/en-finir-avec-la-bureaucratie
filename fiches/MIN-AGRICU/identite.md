---
entite: MIN-AGRICU
bloc: identite
nom_officiel: Ministère de l’Agriculture, de l'Agro-alimentaire et de la Souveraineté alimentaire
sigle:
siren: 110070018
categorie_juridique: 7113
statut_juridique: Administration centrale de l'État (ministère)
tutelle: aucun
texte_fondateur: Décret n° 2025-1011 du 29 octobre 2025 relatif aux attributions du ministre de l'agriculture, de l'agro-alimentaire et de la souveraineté alimentaire
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052456980
annee_creation: 1881
siege: Paris
site_officiel: https://agriculture.gouv.fr
perimetre: inclus
perimetre_motif: Ministère du Gouvernement, classé « Administration centrale (ou Ministère) » par l'annuaire de l'administration (fiche modifiée le 3 décembre 2026) et unité légale active dans Sirene (nature juridique 7113, Ministère).
rattachement:
sources:
  - nom_officiel, siege, site_officiel, texte_fondateur, perimetre, statut_juridique: https://lannuaire.service-public.gouv.fr/gouvernement/45e488a2-c977-487f-b62f-19b4d6504d9c
  - statut_juridique, perimetre: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%2245e488a2-c977-487f-b62f-19b4d6504d9c%22&limit=1
  - siren, categorie_juridique, statut_juridique: https://annuaire-entreprises.data.gouv.fr/entreprise/110070018
  - siren, categorie_juridique, statut_juridique: https://recherche-entreprises.api.gouv.fr/search?q=110070018
  - annee_creation: https://agriculture.gouv.fr/journees-europeennes-du-patrimoine-2014-pres-de-13-400-visiteurs-au-ministere
---

## Notes

- **nom_officiel** : repris tel qu'il figure dans l'annuaire de l'administration (avec l'apostrophe typographique de « L’Agriculture »). Le décret d'attributions écrit « ministère de l'agriculture, de l'agro-alimentaire et de la souveraineté alimentaire ».
- **siren, categorie_juridique** : l'API Recherche d'entreprises donne, pour le SIREN 110070018, « MINISTERE DE L'AGRICULTURE, DE L'AGRO-ALIMENTAIRE ET DE LA SOUVERAINETE ALIMENTAIRE », nature juridique 7113 (Ministère), unité active (`etat_administratif` = A), siège Hôtel de Villeroy, 78 rue de Varenne, 75007 Paris. Sirene date l'unité du 23 juin 1981 : c'est une date d'immatriculation, pas la date de création du ministère ; elle n'est pas reprise. Un ministère n'a pas de personnalité morale propre : la personne morale est l'État. Une autre unité, 110070026 « MINISTERE DELEGUE AUPRES DU MINISTERE DE L'AGRICULTURE ET DE LA SOUVERAINETE ALIMENTAIRE », est cessée (`etat_administratif` = C) et n'est pas reprise.
- **statut_juridique** : l'annuaire de l'administration classe l'entité en `type_organisme` « Administration centrale (ou Ministère) » (enregistrement de données ouvertes cité dans les sources, même identifiant que la page de l'annuaire) ; Sirene lui donne la nature juridique 7113 (Ministère).
- **tutelle : aucun**. Un ministère est une administration centrale de l'État placée sous l'autorité de son ministre, membre du Gouvernement ; il n'est sous la tutelle d'aucune autre entité. L'annuaire ne lui donne pas d'entité de rattachement et le présente comme la tête de ses propres services (DGAL, DGER, DGPE, etc.).
- **texte_fondateur** : un ministère n'a pas d'acte de création au sens d'un établissement ; le texte retenu est celui que cite l'annuaire de l'administration, sous « Textes de loi et références » : « Attributions de la ministre de l'agriculture, de l'agro-alimentaire et de la souveraineté alimentaire », avec le lien https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000052456980, repris tel quel dans `texte_fondateur_url`. Légifrance refuse l'accès automatique (403) : texte lu dans les données ouvertes de la DILA, archive `Freemium_jorf_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/JORF/), fichier `texte/version/JORF/TEXT/00/00/52/45/69/JORFTEXT000052456980.xml`. Identifiant JORFTEXT000052456980, intitulé « Décret n° 2025-1011 du 29 octobre 2025 relatif aux attributions du ministre de l'agriculture, de l'agro-alimentaire et de la souveraineté alimentaire », nature DECRET, numéro 2025-1011, NOR AGRX2529206D, daté du 29 octobre 2025, publié au JORF n° 0256 du 30 octobre 2025 (texte n° 37). Article 1 (JORFARTI000052456985) : le ministre « prépare et met en œuvre la politique du Gouvernement dans les domaines de l'agriculture, des industries agroalimentaires et de l'alimentation » et « est responsable de la politique de renforcement de la souveraineté agricole et alimentaire ». Le décret vise le décret n° 2008-636 du 30 juin 2008 modifié, qui fixe l'organisation de l'administration centrale du ministère.
- **annee_creation** : la page du site du ministère sur les Journées européennes du patrimoine 2014 indique : « L’histoire du ministère de l’agriculture, créé en 1881 […] » (citation coupée pour ne pas reprendre de nom de personne). Je n'ai pas lu le texte de 1881 lui-même. Le nom actuel du ministère est plus récent (décret d'attributions de 2025).
- **siege** : Hôtel de Villeroy, 78 rue de Varenne, 75007 Paris (annuaire de l'administration), même adresse dans Sirene.
- **site_officiel** : https://agriculture.gouv.fr, seul site donné par l'annuaire.
- **sigle** : laissé vide, faute d'avoir trouvé un sigle officiel dans le décret, l'annuaire ou Sirene.
