---
entite: AA-FRANCE
bloc: identite
nom_officiel: Académie d'agriculture de France
sigle:
siren: 304396039
categorie_juridique: 9900
statut_juridique: Établissement à but non lucratif, reconnu d'utilité publique
tutelle:
  - Ministère de l'Agriculture, de l'Agroalimentaire et de la Souveraineté alimentaire
texte_fondateur: Décret n° 2014-579 du 4 juin 2014 relatif à l'Académie d'agriculture de France, art. 1er (approbation des statuts)
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000029045751
annee_creation: 1761
siege: Paris
site_officiel: https://www.academie-agriculture.fr
perimetre: inclus
perimetre_motif: Académie sous tutelle du ministère de l'agriculture, aux statuts approuvés par décret et inscrite sur la liste des organismes divers d'administration centrale de l'Insee.
rattachement:
sources:
  - nom_officiel, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000029045751
  - statut_juridique: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000029045749
  - nom_officiel, statut_juridique, siege, site_officiel: https://www.academie-agriculture.fr/mentions-legales
  - tutelle, annee_creation: https://www.academie-agriculture.fr/system/files_force/pages-statiques/bloc-colonne-droite-plaquette/presentationacademieagriculturedefrancenov2026.pdf
  - siren, categorie_juridique, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/304396039
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=304396039
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/30439603900014
  - perimetre: https://www.insee.fr/fr/statistiques/fichier/8574832/Liste_ODAC_SD2023.pdf
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (Légifrance refuse l'accès automatique), archive LEGI, état au 8 novembre 2026. Décret n° 2014-579 du 4 juin 2014, article 1er (LEGIARTI000029045751, en vigueur depuis le 6 juin 2014), qui approuve les statuts actuels. Les visas du décret (JORFTEXT000029045360) citent la loi du 1er juillet 1901, le décret du 23 août 1878 relatif à l'organisation de la Société nationale d'agriculture de France et le décret du 23 février 1915 qui lui donne le titre d'Académie d'agriculture de France. Les statuts sont en annexe du décret (LEGIARTI000029045749, en vigueur depuis le 6 juin 2014) : leur article 1er dit l'académie « établissement reconnu d'utilité publique par l'article 16 du décret présidentiel du 23 août 1878 ».
- **annee_creation** : 1761, « année de création » selon la plaquette de l'académie de novembre 2026 (p. 4). Le nom actuel date du décret du 23 février 1915.
- **tutelle** : même plaquette (p. 3), « Sous la tutelle du ministère de l'Agriculture, de l'Agroalimentaire et de la Souveraineté alimentaire ». Elle indique aussi que l'académie est placée sous la protection du Président de la République.
- **statut_juridique** : termes des mentions légales du site de l'académie. Sirene la classe sous le code 9900, « Autre personne morale de droit privé ».
- **siren** et **categorie_juridique** : API Recherche d'entreprises et avis de situation Sirene (p. 1), unité active, dénomination « ACADEMIE AGRICULTURE FRANCE », nature juridique 9900, siège à Paris. Sa date de création (1900-01-01) est une date d'enregistrement au répertoire : elle n'est pas reprise dans `annee_creation`.
- **perimetre** : la liste des organismes divers d'administration centrale 2023 de l'Insee (p. 7) cite l'entité.
