---
entite: ATLAS
bloc: identite
nom_officiel: Atlas, soutenir les compétences
sigle: 
siren: 851296632
categorie_juridique: 9220
statut_juridique: Association déclarée
tutelle: introuvable
texte_fondateur: Arrêté du 29 mars 2019 portant agrément d'un opérateur de compétences (ATLAS)
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000038318802
annee_creation: 2019
siege: Paris
site_officiel: https://www.opco-atlas.fr/
perimetre: inclus
perimetre_motif: Opérateur de compétences classé par l'Insee parmi les organismes divers d'administration centrale (liste publiée en mai 2026) et soumis au contrôle économique et financier de l'État (code du travail, art. R. 6332-38).
rattachement:
sources:
  - siren, categorie_juridique, statut_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/85129663200074
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=851296632
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/851296632
  - siren, siege, site_officiel: https://www.opco-atlas.fr/mentions-legales.html
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000038318802
  - nom_officiel: https://www.journal-officiel.gouv.fr/pages/associations-detail-annonce/?q.id=id:201900201546
  - nom_officiel: https://www.journal-officiel.gouv.fr/api/explore/v2.1/catalog/datasets/jo_associations/records?where=id%3D%22201900201546%22
  - annee_creation: https://www.journal-officiel.gouv.fr/pages/associations-detail-annonce/?q.id=id:201900131562
  - annee_creation: https://www.journal-officiel.gouv.fr/api/explore/v2.1/catalog/datasets/jo_associations/records?where=id%3D%22201900131562%22
  - texte_fondateur, annee_creation: https://www.ccomptes.fr/sites/default/files/2025-02/20250218-S2024-1459-Operateur-de-competences-des-entreprises-de-proximite-Opco-EP.pdf#page=13
  - perimetre: https://www.insee.fr/fr/statistiques/fichier/8988934/Liste_ODAC_SD2024.pdf#page=4
  - perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000037934289
---

## Notes

- texte_fondateur : l'article 1er agrée l'opérateur de compétences ATLAS à compter du 1er avril 2019. L'arrêté du 9 mai 2019 (JORFTEXT000038534102) modifie cet arrêté.
- nom_officiel : titre déclaré au Journal officiel des associations du 18 mai 2019 ; Sirene écrit « ATLAS SOUTENIR LES COMPETENCES ». Nom d'usage : Opco Atlas.
- L'association existait avant de devenir opérateur de compétences : elle a été déclarée sous un autre titre et un autre objet, puis renommée. Annonces n° RNA W691095553 : le titre OPCO ATLAS remplace un autre titre, déclaration du 19 mars 2019, parution du 30 mars 2019. Sirene donne l'association active depuis le 28 février 2019. annee_creation retient 2019, année où elle devient l'opérateur de compétences et où celui-ci est agréé.
- tutelle introuvable : les textes lus prévoient un agrément par arrêté du ministre chargé de la formation professionnelle (code du travail, art. R. 6332-1, https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000037934237), une convention d'objectifs et de moyens avec l'État (art. L. 6332-2, LEGIARTI000037387382) et le contrôle économique et financier de l'État (art. R. 6332-38). Aucun n'emploie le mot tutelle. L'annuaire de l'administration n'a pas de fiche trouvée au nom de l'opérateur ni sous « opérateur de compétences ».
- Arrêtés et code du travail lus dans les données ouvertes de la DILA (bases JORF et LEGI). Texte fondateur : JORFTEXT000038318802. Art. R. 6332-38 : LEGIARTI000037934289.
- PDF : avis de situation Sirene (p. 1) ; liste des organismes divers d'administration centrale de l'Insee (p. 4) ; Cour des comptes, observations définitives sur l'Opco EP (p. 13, qui date du 29 mars 2019 l'agrément des onze opérateurs de compétences, associations régies par la loi du 1er juillet 1901).
- L'Annuaire des entreprises n'a pas été ouvert : sa page refuse les lectures automatiques. Le SIREN est lu dans l'API et sur l'avis Sirene.
