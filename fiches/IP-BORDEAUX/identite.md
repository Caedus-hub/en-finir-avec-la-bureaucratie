---
entite: IP-BORDEAUX
bloc: identite
nom_officiel: Institut polytechnique de Bordeaux
sigle: IPB
siren: 130006356
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel constitué sous la forme d'un grand établissement
tutelle:
  - Ministère de l'Enseignement supérieur, de la Recherche et de l'Innovation
texte_fondateur: Décret n° 2009-329 du 25 mars 2009 créant l'Institut polytechnique de Bordeaux, art. 1
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000020439985
annee_creation: 2009
siege: Talence
site_officiel: https://www.bordeaux-inp.fr/fr
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des grands établissements du code de l'éducation (art. D. 711-3, 24°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000020439985
  - nom_officiel, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052219585
  - nom_officiel, statut_juridique, tutelle, annee_creation: https://www.hceres.fr/sites/default/files/media/publications/rapports_evaluations/pdf/B2022-EV-0333232J-DEE-ETAB220022190-035078-RD.pdf
  - nom_officiel, statut_juridique, texte_fondateur, siege, site_officiel: https://www.bordeaux-inp.fr/fr/mentions-legales
  - sigle, nom_officiel, texte_fondateur, annee_creation: https://data.enseignementsup-recherche.gouv.fr/api/explore/v2.1/catalog/datasets/fr-esr-principaux-etablissements-enseignement-superieur/records?where=siren%3D%22130006356%22&limit=1
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130006356
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=130006356
  - siren, categorie_juridique, nom_officiel, sigle, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13000635600013
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130006356
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **texte_fondateur, annee_creation** : décret n° 2009-329 du 25 mars 2009 créant l'Institut polytechnique de Bordeaux (JORFTEXT000020439985, Journal officiel du 27 mars 2009 ; texte consolidé LEGITEXT000020446762), entré en vigueur le 1er avril 2009 (art. 21). Le rapport du Hcéres (p. 5 du PDF) donne aussi 2009.
- **statut_juridique** : article 1 du décret (« constitué sous la forme d'un grand établissement au sens de l'article L. 717-1 du code de l'éducation ») et article D. 711-3, 24° du même code (LEGIARTI000052219585, en vigueur depuis le 10 septembre 2025).
- **tutelle** : rapport du Hcéres publié en 2022 (p. 5 du PDF) : « Placé sous la tutelle du ministère de l'Enseignement supérieur, de la Recherche et de l'Innovation (Mesri) ».
- **sigle** : IPB selon Sirene et le ministère de l'enseignement supérieur ; l'établissement se désigne aujourd'hui par le nom court « Bordeaux INP ».
- **siege** : Talence selon les mentions légales du site et Sirene. Le décret de 2009 fixe le siège « dans l'académie de Bordeaux ».
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel » (avis de situation, p. 1). Sirene donne le 25 mars 2009, date du décret, comme début d'activité. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « INSTITUT POLYTECHNIQUE DE BORDEAUX », statut « EPSCP », catégorie « Ecoles et formations d'ingénieurs », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre ligne dans la liste du projet (EFI). L'institut ne figure pas sous un autre identifiant de la liste.
