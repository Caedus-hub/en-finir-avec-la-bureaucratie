---
entite: AMUEES-RE
bloc: identite
nom_officiel: Agence de mutualisation des universités et des établissements d'enseignement supérieur ou de recherche et de support à l'enseignement supérieur ou à la recherche
sigle: AMUE
siren: 180043127
categorie_juridique: 7410
statut_juridique: Groupement d'intérêt public
tutelle: introuvable
texte_fondateur: Convention constitutive du groupement, dans sa version approuvée par l'arrêté du 9 août 2021
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000043985640
annee_creation: 1992
siege: Paris
site_officiel: https://www.amue.fr/
perimetre: inclus
perimetre_motif: Groupement d'intérêt public qui organise la coopération entre universités et établissements d'enseignement supérieur, recensé parmi les opérateurs de l'État du PLF 2027.
rattachement:
sources:
  - nom_officiel, sigle, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000043985640
  - statut_juridique, annee_creation, perimetre: https://www.amue.fr/decouvrir-lagence/presentation-de-lamue
  - annee_creation, texte_fondateur: https://www.amue.fr/fileadmin/amue/presentation/institution/convention_constitutive_Amue.pdf
  - siege, site_officiel: https://www.amue.fr/decouvrir-lagence/infos-pratiques
  - sigle, siren, statut_juridique, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D180043127
  - sigle, siren, categorie_juridique, statut_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18004312700109
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=180043127
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/180043127
---

## Notes

- **texte_fondateur** : arrêté du 9 août 2021 portant approbation des modifications de la convention constitutive du groupement (JORFTEXT000043985640), lu dans les données ouvertes de la DILA (état au 8 novembre 2026), Légifrance refusant l'accès automatique. La convention elle-même a été lue sur le site de l'agence, dans une version dont l'annexe des adhérents est arrêtée au 3 décembre 2015. L'arrêté qui a approuvé la première convention n'a pas été trouvé.
- **annee_creation** : 1992. La convention (article IV, p. 2) dit : « Le groupement créé le 3 avril 1992 est prorogé pour une durée indéterminée. » Le site de l'agence précise que le groupement s'appelait alors GIGUE et que l'Amue en a pris la suite en 1997. Sirene donne le 22 janvier 1992.
- **siege** : 2 place Maurice Quentin, 75001 Paris, selon Sirene et le site ; la version de la convention lue donnait le 103 boulevard Saint-Michel, à Paris également. L'agence a un second site à Montpellier.
- **tutelle : introuvable**. Ni l'arrêté du 9 août 2021, ni la page de présentation de l'agence ne désignent de tutelle ; dans la convention, le mot n'a été relevé qu'à propos d'établissements adhérents.
- **perimetre** : le PLF 2027 (jeu de données « Liste d'opérateurs par programme et ministère ») recense ce groupement comme opérateur du programme 150. La ligne OSESR de la liste est une catégorie budgétaire qui l'énumère parmi douze organismes ; ce n'est pas la même entité, il n'y a donc pas de doublon.
- **siren, categorie_juridique** : unité active, catégorie 7410, sous un libellé abrégé. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation (p. 1).
