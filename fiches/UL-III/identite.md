---
entite: UL-III
bloc: identite
nom_officiel: Université Jean Moulin Lyon 3
sigle:
siren: 196924377
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), sous statut d'université
tutelle: introuvable
texte_fondateur: Décret n° 73-738 du 26 juillet 1973 portant création des universités Lyon-II et Lyon-III
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000500622
annee_creation: 1973
siege: Lyon
site_officiel: https://www.univ-lyon3.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit parmi les universités à l'article D. 711-1 du code de l'éducation (« Lyon-III ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - texte_fondateur, annee_creation: https://data.enseignementsup-recherche.gouv.fr/explore/dataset/fr-esr-principaux-etablissements-enseignement-superieur/download/?format=csv&q=196924377
  - nom_officiel, annee_creation: https://www.univ-lyon3.fr/histoire
  - statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - nom_officiel, statut_juridique: https://www.hceres.fr/sites/default/files/media/publications/rapports_evaluations/pdf/A2021-EV-0692437Z-DEE-ETAB210022871-036367-RD.pdf
  - nom_officiel, site_officiel: https://www.univ-lyon3.fr/mentions-legales
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/196924377
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=196924377
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19692437700282
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D196924377
---

## Notes

- **texte_fondateur** : intitulé, numéro et lien Légifrance lus dans le jeu de données du ministère sur les principaux établissements d'enseignement supérieur (champs « texte_de_ref_creation_lib » et « texte_de_ref_creation »). Le décret lui-même n'a pas été lu : Légifrance refuse l'accès automatique et le texte n'a pas été trouvé dans la base LEGI (archive du 8 novembre 2026). La page d'histoire de l'université confirme un décret du 26 juillet 1973.
- **annee_creation** : 1973. Le jeu du ministère donne le 28 juillet 1973, la page d'histoire de l'université le 26 juillet 1973 (date du décret).
- **statut_juridique** : code de l'éducation, article D. 711-1 (base LEGI), qui applique le statut d'université à « Lyon-III ».
- **tutelle : introuvable.** Ni l'article D. 711-1 ni le rapport d'évaluation du Hcéres sur l'université (parcouru par recherche du mot « tutelle ») ne désignent de ministère de tutelle. Le PLF 2027 donne un rattachement budgétaire au ministère « Enseignement supérieur, recherche et espace », qui n'est pas repris comme une tutelle.
- **siege** : Lyon, selon l'avis de situation Sirene (p. 1).
- **sigle** : aucun sigle officiel relevé ; le jeu du ministère abrège en « Lyon III ». Champ laissé vide.
- **siren, categorie_juridique** : unité active, catégorie 7383, lue dans l'avis de situation Sirene (p. 1). La page de l'Annuaire des entreprises n'a pas été ouverte.
- **perimetre** : le jeu « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN, catégorie « Universités et assimilés », programme 150. La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
