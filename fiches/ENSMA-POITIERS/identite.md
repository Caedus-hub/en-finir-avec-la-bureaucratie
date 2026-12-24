---
entite: ENSMA-POITIERS
bloc: identite
nom_officiel: École nationale supérieure de mécanique et d'aérotechnique de Poitiers
sigle: ENSMA
siren: 198600736
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), école extérieure aux universités
tutelle:
  - Ministère de l'Enseignement supérieur de la recherche et de l'innovation
texte_fondateur: Décret n° 2016-1782 du 19 décembre 2016 relatif à l'Ecole nationale supérieure de mécanique et d'aérotechnique de Poitiers, art. 1 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000033660535
annee_creation:
siege: Chasseneuil-du-Poitou
site_officiel: https://www.ensma.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des instituts et écoles extérieurs aux universités du code de l'éducation (art. D. 711-2, 6-2°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000033660535
  - nom_officiel, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054870622
  - tutelle, sigle, statut_juridique: https://www.hceres.fr/sites/default/files/media/publications/depot-evaluations/C2018-EV-0860073M-DEE-ETAB180014884-020444-RD.pdf
  - site_officiel: https://www.ensma.fr/
  - nom_officiel, siege, site_officiel, statut_juridique: https://data.enseignementsup-recherche.gouv.fr/api/explore/v2.1/catalog/datasets/fr-esr-principaux-etablissements-enseignement-superieur/records?where=siren%3D%22198600736%22&limit=1
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/198600736
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=198600736
  - siren, categorie_juridique, nom_officiel, sigle, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19860073600021
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D198600736
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **texte_fondateur** : décret n° 2016-1782 du 19 décembre 2016 (JORFTEXT000033658895, texte consolidé LEGITEXT000033660531), article 1 (LEGIARTI000033660535, en vigueur depuis le 1er janvier 2017) : l'école « est transformée en un établissement public à caractère scientifique, culturel et professionnel ». Il fixe le statut actuel d'une école déjà existante.
- **annee_creation** : laissée vide, les sources divergent. Le rapport du Hcéres (p. 5 du PDF) la dit créée en 1946 comme institut, devenue école nationale supérieure d'ingénieurs sous le nom d'Ensma en 1948. Le décret du 27 mars 1948 relatif à l'école (JORFTEXT000000300166) n'est connu que par son résumé : l'institut de mécanique de la faculté des sciences de Poitiers « est transformé » en école nationale supérieure d'ingénieurs. Le jeu de données du ministère de l'enseignement supérieur donne le 3 avril 1948.
- **statut_juridique** : article 1 du décret et article D. 711-2, 6-2° du code de l'éducation (LEGIARTI000054870622, en vigueur depuis le 20 septembre 2026), qui lui applique « le statut d'institut et d'école extérieurs aux universités ».
- **tutelle** : rapport du Hcéres publié en 2017 (p. 5 du PDF) : « sous la tutelle du ministère de l'Enseignement supérieur de la recherche et de l'innovation (MESRI) ». Le décret de 2016 n'emploie pas le mot « tutelle ».
- **sigle** : ENSMA selon Sirene et le Hcéres ; ISAE-ENSMA est le nom d'usage depuis 2011, selon le même rapport.
- **siege** : commune donnée par Sirene et par le ministère ; le nom de l'école garde celui de Poitiers. L'article 1 du décret ne fixe pas de siège.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel » (avis de situation, p. 1). L'avis donne le 21 octobre 1993 et l'API le 24 août 1984 comme date d'activité ou de création de l'unité ; ces dates ne sont pas reprises pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « ECOLE NATIONALE SUPERIEURE MECANIQUE ET AEROTECHNIQUE », statut « EPSCP », catégorie « Ecoles et formations d'ingénieurs », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre ligne dans la liste du projet (EFI). L'école ne figure pas sous un autre identifiant de la liste.
