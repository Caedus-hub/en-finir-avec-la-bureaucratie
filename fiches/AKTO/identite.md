---
entite: AKTO
bloc: identite
nom_officiel: AKTO
sigle: 
siren: 853000982
categorie_juridique: 9220
statut_juridique: Association déclarée
tutelle: introuvable
texte_fondateur: Arrêté du 29 mars 2019 portant agrément d'un opérateur de compétences (entreprises et salariés des services à forte intensité de main-d'œuvre)
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000038318865
annee_creation: 2019
siege: Paris
site_officiel: https://www.akto.fr/
perimetre: inclus
perimetre_motif: Opérateur de compétences classé par l'Insee parmi les organismes divers d'administration centrale (liste publiée en mai 2026) et soumis au contrôle économique et financier de l'État (code du travail, art. R. 6332-38).
rattachement:
sources:
  - nom_officiel, siren, categorie_juridique, statut_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/85300098200019
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=853000982
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/853000982
  - nom_officiel, siren, site_officiel: https://www.akto.fr/mentions-legales/
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000038318865
  - texte_fondateur, annee_creation: https://www.ccomptes.fr/sites/default/files/2025-02/20250218-S2024-1433-Operateur-de-competences-des-entreprises-a-forte-intensite-OPCO-AKTO.pdf
  - perimetre: https://www.insee.fr/fr/statistiques/fichier/8988934/Liste_ODAC_SD2024.pdf#page=4
  - perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000037934289
---

## Notes

- texte_fondateur : premier agrément, à compter du 1er avril 2019 (article 1er). Il a été remplacé par l'arrêté du 23 décembre 2019 (JORFTEXT000039780479, article 3), puis par l'arrêté du 1er octobre 2020 « portant agrément d'un opérateur de compétences (AKTO, anciennement « entreprises et salariés des services à forte intensité de main-d'œuvre ») » (JORFTEXT000042424127), qui agrée AKTO en application de l'article L. 6332-1-1 du code du travail. La Cour des comptes (observations définitives sur l'Opco Akto, p. 16) confirme ce premier arrêté et son abrogation ultérieure.
- L'association existait avant de devenir opérateur de compétences : elle a été déclarée sous un autre titre et un autre objet, puis renommée. Annonces du Journal officiel des associations, n° RNA W751243770 : création le 9 mars 2018 sous un autre titre ; nouveau titre d'opérateur de compétences déclaré le 29 mars 2019 ; titre AKTO déclaré le 30 janvier 2020. La Cour des comptes (p. 53) désigne 2019 comme « l'année de constitution de l'Opco » et Sirene donne l'association active depuis le 1er avril 2019. annee_creation retient 2019, année où elle devient l'opérateur de compétences et où celui-ci est agréé.
- tutelle introuvable : les textes lus prévoient un agrément par arrêté du ministre chargé de la formation professionnelle (code du travail, art. R. 6332-1, https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000037934237), une convention d'objectifs et de moyens avec l'État (art. L. 6332-2, LEGIARTI000037387382) et le contrôle économique et financier de l'État (art. R. 6332-38). Aucun n'emploie le mot tutelle. L'annuaire de l'administration n'a pas de fiche trouvée au nom de l'opérateur ni sous « opérateur de compétences ».
- Arrêtés et code du travail lus dans les données ouvertes de la DILA (bases JORF et LEGI). Texte fondateur : JORFTEXT000038318865. Art. R. 6332-38 : LEGIARTI000037934289.
- PDF : avis de situation Sirene (p. 1) ; liste des organismes divers d'administration centrale de l'Insee (p. 4) ; Cour des comptes, observations définitives sur l'Opco Akto (p. 13, 16 et 53).
- L'Annuaire des entreprises n'a pas été ouvert : sa page refuse les lectures automatiques. Le SIREN est lu dans l'API et sur l'avis Sirene.
