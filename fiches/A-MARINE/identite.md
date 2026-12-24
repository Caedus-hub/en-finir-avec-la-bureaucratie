---
entite: A-MARINE
bloc: identite
nom_officiel: Académie de marine
sigle:
siren: 180090037
categorie_juridique: 7389
statut_juridique: Établissement public national à caractère administratif, placé sous la protection du Président de la République
tutelle:
  - Ministre de la défense
texte_fondateur: Code de la défense, art. R. 3413-88
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000042193078
annee_creation:
siege: Paris
site_officiel: https://www.academiedemarine.fr
perimetre: inclus
perimetre_motif: Établissement public national à caractère administratif selon le code de la défense, art. R. 3413-88.
rattachement:
sources:
  - nom_officiel, statut_juridique, tutelle, texte_fondateur, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000042193078
  - siege: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000019839960
  - site_officiel: https://www.academiedemarine.fr/a-propos/
  - nom_officiel, siege: https://lannuaire.service-public.gouv.fr/gouvernement/91c39029-94e0-4f70-a66a-35fc6b20dce4
  - nom_officiel, siege: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%2291c39029-94e0-4f70-a66a-35fc6b20dce4%22&limit=1
  - siren, categorie_juridique, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/180090037
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=180090037
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18009003700037
  - perimetre: https://www.insee.fr/fr/statistiques/fichier/8574832/Liste_ODAC_SD2023.pdf
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (Légifrance refuse l'accès automatique), archive LEGI, état au 8 novembre 2026. Code de la défense, article R. 3413-88 (LEGIARTI000042193078, en vigueur depuis le 1er août 2020), qui fixe le statut actuel ; siège à Paris selon l'article R. 3413-90 (LEGIARTI000019839960).
- **tutelle** : selon l'article R. 3413-88, le chef d'état-major de la marine l'exerce « au nom du ministre de la défense ».
- **annee_creation** : laissée vide, les sources donnent plusieurs dates. Le site de l'académie (page « Histoire ») indique une première académie fondée à Brest en 1752 et supprimée en 1793, une renaissance en 1921 au sein de la Ligue maritime, puis le caractère d'établissement public reconnu par le décret du 9 mars 1927. Ce décret (JORFTEXT000000845566, archive JORF) est « relatif à l'organisation et au fonctionnement de l'Académie de marine » ; son texte n'est pas dans les données ouvertes.
- **site_officiel** : l'annuaire donne une autre adresse (http://www.academiedemarine.com), qui ne répondait pas lors de la rédaction ; l'adresse retenue est celle du site ouvert, qui se présente comme celui de l'académie.
- **siren** et **categorie_juridique** : API Recherche d'entreprises et avis de situation Sirene (p. 1), unité active, dénomination « ACADEMIE DE MARINE », nature juridique 7389, siège à Paris. Sa date de création (1926-12-19) est une date d'enregistrement au répertoire : elle n'est pas reprise dans `annee_creation`.
- **perimetre** : la liste des organismes divers d'administration centrale 2023 de l'Insee (p. 7) cite l'entité.
