---
entite: OPCOMMERCE
bloc: identite
nom_officiel: L'Opcommerce
sigle: 
siren: 398522243
categorie_juridique: 9220
statut_juridique: Association déclarée
tutelle: introuvable
texte_fondateur: Arrêté du 29 mars 2019 portant agrément d'un opérateur de compétences (OPCO Commerce)
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000038318790
annee_creation: 1993
siege: Paris
site_officiel: https://www.lopcommerce.com/
perimetre: inclus
perimetre_motif: Opérateur de compétences classé par l'Insee parmi les organismes divers d'administration centrale (liste publiée en mai 2026) et soumis au contrôle économique et financier de l'État (code du travail, art. R. 6332-38).
rattachement:
sources:
  - nom_officiel, siren, categorie_juridique, statut_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/39852224300144
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=398522243
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/398522243
  - nom_officiel, siren, siege, texte_fondateur, site_officiel: https://www.lopcommerce.com/mentions-legales/
  - texte_fondateur: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000038318790
  - annee_creation: https://www.journal-officiel.gouv.fr/pages/associations-detail-annonce/?q.id=id:199400221103
  - annee_creation: https://www.journal-officiel.gouv.fr/api/explore/v2.1/catalog/datasets/jo_associations/records?where=id%3D%22199400221103%22
  - texte_fondateur: https://www.ccomptes.fr/sites/default/files/2025-02/20250218-S2024-1459-Operateur-de-competences-des-entreprises-de-proximite-Opco-EP.pdf#page=13
  - perimetre: https://www.insee.fr/fr/statistiques/fichier/8988934/Liste_ODAC_SD2024.pdf#page=4
  - perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000037934289
---

## Notes

- texte_fondateur : l'article 1er agrée l'opérateur de compétences du commerce à compter du 1er avril 2019. L'arrêté du 9 mai 2019 (JORFTEXT000038534121) modifie cet arrêté. L'arrêté du 11 octobre 2022 (JORFTEXT000046473229) nomme l'opérateur « L'Opcommerce ».
- annee_creation : l'annonce de création de l'association (Forco), parue le 1er juin 1994 après déclaration du 6 mai 1994, cite « l'accord du 17 novembre 1993 qui a créé ce fonds ». Sirene donne l'association active depuis le 17 novembre 1993. Les comptes publiés au Journal officiel des associations portent le même SIREN sous le nom Forco, puis L'Opcommerce. L'association est opérateur de compétences depuis 2019.
- tutelle introuvable : les textes lus prévoient un agrément par arrêté du ministre chargé de la formation professionnelle (code du travail, art. R. 6332-1, https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000037934237), une convention d'objectifs et de moyens avec l'État (art. L. 6332-2, LEGIARTI000037387382) et le contrôle économique et financier de l'État (art. R. 6332-38). Aucun n'emploie le mot tutelle. L'annuaire de l'administration n'a pas de fiche trouvée au nom de l'opérateur ni sous « opérateur de compétences ».
- Arrêtés et code du travail lus dans les données ouvertes de la DILA (bases JORF et LEGI). Texte fondateur : JORFTEXT000038318790. Art. R. 6332-38 : LEGIARTI000037934289.
- PDF : avis de situation Sirene (p. 1) ; liste des organismes divers d'administration centrale de l'Insee (p. 4) ; Cour des comptes, observations définitives sur l'Opco EP (p. 13, qui date du 29 mars 2019 l'agrément des onze opérateurs de compétences, associations régies par la loi du 1er juillet 1901).
- L'Annuaire des entreprises n'a pas été ouvert : sa page refuse les lectures automatiques. Le SIREN est lu dans l'API et sur l'avis Sirene.
