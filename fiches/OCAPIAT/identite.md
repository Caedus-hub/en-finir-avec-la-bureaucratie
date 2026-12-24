---
entite: OCAPIAT
bloc: identite
nom_officiel: OCAPIAT
sigle: 
siren: 844752006
categorie_juridique: 9220
statut_juridique: Association déclarée
tutelle: introuvable
texte_fondateur: Arrêté du 29 mars 2019 portant agrément d'un opérateur de compétences (OCAPIAT)
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000038318876
annee_creation: 2019
siege: Paris
site_officiel: https://www.ocapiat.fr/
perimetre: inclus
perimetre_motif: Opérateur de compétences classé par l'Insee parmi les organismes divers d'administration centrale (liste publiée en mai 2026) et soumis au contrôle économique et financier de l'État (code du travail, art. R. 6332-38).
rattachement:
sources:
  - nom_officiel, siren, categorie_juridique, statut_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/84475200600024
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=844752006
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/844752006
  - nom_officiel, siren, categorie_juridique, siege, statut_juridique, site_officiel: https://www.ocapiat.fr/mentions-legales/
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000038318876
  - annee_creation: https://www.ocapiat.fr/a-propos/
  - texte_fondateur, annee_creation: https://www.ccomptes.fr/sites/default/files/2025-02/20250218-S2024-1459-Operateur-de-competences-des-entreprises-de-proximite-Opco-EP.pdf#page=13
  - perimetre: https://www.insee.fr/fr/statistiques/fichier/8988934/Liste_ODAC_SD2024.pdf#page=4
  - perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000037934289
---

## Notes

- texte_fondateur : premier agrément, à compter du 1er avril 2019 (article 1er). L'arrêté du 23 décembre 2019 portant agrément d'un opérateur de compétences (OCAPIAT) (JORFTEXT000039780466) l'abroge (article 4) et agrée de nouveau l'opérateur. L'arrêté du 25 février 2025 (JORFTEXT000051305667) dit pourtant modifier l'arrêté du 29 mars 2019.
- nom_officiel : dénomination Sirene et nom des arrêtés. Titre développé déclaré au Journal officiel des associations du 11 mai 2019 : opérateur de compétences pour la coopération agricole, l'agriculture, la pêche, l'industrie agroalimentaire et les territoires.
- annee_creation : le site de l'opérateur le dit créé en 2019. Une association de préfiguration, même n° RNA W751249839, avait été déclarée le 22 novembre 2018 ; Sirene la donne active depuis le 21 novembre 2018.
- tutelle introuvable : les textes lus prévoient un agrément par arrêté du ministre chargé de la formation professionnelle (code du travail, art. R. 6332-1, https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000037934237), une convention d'objectifs et de moyens avec l'État (art. L. 6332-2, LEGIARTI000037387382) et le contrôle économique et financier de l'État (art. R. 6332-38). Aucun n'emploie le mot tutelle. L'annuaire de l'administration n'a pas de fiche trouvée au nom de l'opérateur ni sous « opérateur de compétences ».
- Arrêtés et code du travail lus dans les données ouvertes de la DILA (bases JORF et LEGI). Texte fondateur : JORFTEXT000038318876. Art. R. 6332-38 : LEGIARTI000037934289.
- PDF : avis de situation Sirene (p. 1) ; liste des organismes divers d'administration centrale de l'Insee (p. 4) ; Cour des comptes, observations définitives sur l'Opco EP (p. 13, qui date du 29 mars 2019 l'agrément des onze opérateurs de compétences, associations régies par la loi du 1er juillet 1901).
- L'Annuaire des entreprises n'a pas été ouvert : sa page refuse les lectures automatiques. Le SIREN est lu dans l'API et sur l'avis Sirene.
