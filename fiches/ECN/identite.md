---
entite: ECN
bloc: identite
nom_officiel: École centrale de Nantes
sigle:
siren: 194401006
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), école extérieure aux universités
tutelle: introuvable
texte_fondateur: Décret n° 93-1143 du 29 septembre 1993 relatif à l'Ecole centrale de Nantes, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000044164193
annee_creation:
siege: Nantes
site_officiel: https://www.ec-nantes.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des instituts et écoles extérieurs aux universités du code de l'éducation (art. D. 711-2, 4°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/436a4685-24cb-4757-aa69-12a8e16d2479
  - nom_officiel, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22436a4685-24cb-4757-aa69-12a8e16d2479%22&limit=1
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000044164193
  - nom_officiel, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054870622
  - nom_officiel, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000039278314
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/194401006
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=194401006
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19440100600011
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D194401006
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 93-1143 du 29 septembre 1993 relatif à l'Ecole centrale de Nantes (LEGITEXT000006067789), article 1er en vigueur depuis le 1er janvier 2022 (LEGIARTI000044164193). Le code de l'éducation, article D. 715-1, 4° (LEGIARTI000039278314, en vigueur depuis le 24 octobre 2019), renvoie à ce décret pour les dispositions relatives à l'école.
- **statut_juridique** : article 1er du décret, « établissement public à caractère scientifique, culturel et professionnel auquel s'applique le statut d'école extérieure aux universités ». L'école figure à ce titre à l'article D. 711-2, 4° du code de l'éducation (LEGIARTI000054870622, en vigueur depuis le 20 septembre 2026). Le même article 1er en fait un établissement-composante de Nantes Université.
- **tutelle : introuvable**. Aucun des textes lus ne désigne de ministre de tutelle : article 1er du décret n° 93-1143, articles D. 711-2, D. 715-1 et L. 715-1 du code de l'éducation. L'annuaire de l'administration et les pages de présentation du site de l'école n'en indiquent pas non plus. Le PLF 2027 rattache l'opérateur au ministère « Enseignement supérieur, recherche et espace », sans parler de tutelle.
- **annee_creation** : laissée vide, aucun texte lu ne crée expressément l'école et les dates divergent. Le site de l'école la dit « fondée en 1919 ». Le décret n° 91-759 du 31 juillet 1991 (JORFTEXT000000160670, art. 1er) dispose que « L'Ecole nationale supérieure de mécanique de Nantes prend le nom d'Ecole centrale de Nantes » ; elle était alors rattachée à l'université de Nantes (art. 2). Le décret du 29 septembre 1993 lui applique son statut actuel. Sirene donne le 9 mai 1949 comme début d'activité.
- **sigle** : laissé vide, ni l'annuaire, ni le décret, ni l'avis de situation Sirene n'en donnent. Le site de l'école emploie le nom d'usage « Centrale Nantes ».
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, statut « EPSCP », catégorie « Ecoles et formations d'ingénieurs », programme 150. La catégorie a sa propre fiche (EFI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
