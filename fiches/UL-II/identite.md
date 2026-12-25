---
entite: UL-II
bloc: identite
nom_officiel: Université Lumière Lyon 2
sigle:
siren: 196917751
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), sous statut d'université
tutelle: introuvable
texte_fondateur: Décret n° 73-738 du 26 juillet 1973 portant création des universités Lyon-II et Lyon-III
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000500622
annee_creation: 1973
siege: Lyon
site_officiel: https://www.univ-lyon2.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit parmi les universités à l'article D. 711-1 du code de l'éducation (« Lyon-II ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - texte_fondateur, annee_creation: https://data.enseignementsup-recherche.gouv.fr/explore/dataset/fr-esr-principaux-etablissements-enseignement-superieur/download/?format=csv&q=196917751
  - annee_creation: https://welcome.univ-lyon2.fr/about-us/discover-universite-lumiere-lyon-2
  - annee_creation: https://www.univ-lyon2.fr/medias/fichier/hceres-rapportdefinitif2019-2020-observations-presidente202205-1_1654083358100-pdf
  - statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - nom_officiel, siege, site_officiel: https://www.univ-lyon2.fr/mentions-legales
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=196917751
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19691775100014
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D196917751
---

## Notes

- **texte_fondateur** : intitulé, numéro et lien Légifrance lus dans le jeu de données du ministère sur les principaux établissements d'enseignement supérieur (champs « texte_de_ref_creation_lib » et « texte_de_ref_creation »). Le décret n° 73-738 lui-même n'a pas été lu : Légifrance refuse l'accès automatique et le texte n'a pas été trouvé dans la base LEGI (archive du 8 novembre 2026). Un second texte nomme aussi « Lyon-II » : le décret n° 70-1174 du 17 décembre 1970 (JORFTEXT000000511402), article 1er (LEGIARTI000051247210, lu dans les données ouvertes de la DILA, base LEGI, archive du 8 novembre 2026), qui érige à compter du 1er janvier 1971 des universités en établissements publics, dont « Lyon-II ». Aucune des sources ouvertes n'explique le lien entre les deux textes ; la fiche retient celui que le ministère donne pour la création.
- **statut_juridique** : code de l'éducation, article D. 711-1 (LEGIARTI000051247194), qui applique le statut d'université à « Lyon-II » parmi les EPSCP.
- **tutelle : introuvable.** Ni l'article D. 711-1 ni le rapport d'évaluation du Hcéres sur l'université (campagne 2019-2020, https://www.univ-lyon2.fr/medias/fichier/hceres-rapportdefinitif2019-2020-observations-presidente202205-1_1654083358100-pdf) ne désignent de ministère de tutelle (le mot « tutelles » y vise les unités de recherche et les partenaires). Le PLF 2027 donne un rattachement budgétaire au ministère « Enseignement supérieur, recherche et espace », qui n'est pas repris comme une tutelle.
- **annee_creation** : 1973. Le jeu du ministère donne le 28 juillet 1973 et cite le décret du 26 juillet 1973 ; la page de présentation de l'université (en anglais) indique « Since its creation in 1973 », et le rapport du Hcéres (campagne 2019-2020) cite la page d'accueil de l'université : « Depuis sa création en 1973 ».
- **siege** : Lyon, selon l'avis de situation Sirene (p. 1) ; les mentions légales donnent aussi une adresse à Lyon et une autre à Bron (hébergeur).
- **sigle** : aucun sigle relevé dans l'avis de situation ni les mentions légales ; champ laissé vide.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, lue dans l'avis de situation (p. 1) et dans l'API Recherche d'entreprises.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN, sous le libellé « UNIVERSITE LYON II LUMIERE », catégorie « Universités et assimilés », programme 150. La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
