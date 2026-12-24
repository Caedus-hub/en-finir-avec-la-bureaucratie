---
entite: ENSC-RENNES
bloc: identite
nom_officiel: École nationale supérieure de chimie de Rennes
sigle: ENSCR
siren: 193500774
categorie_juridique: 7384
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), école extérieure aux universités
tutelle: introuvable
texte_fondateur: Décret n° 2026-878 du 17 septembre 2026 relatif à l'Ecole nationale supérieure de chimie de Rennes, art. 1 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054860567
annee_creation:
siege: Rennes
site_officiel: https://www.ensc-rennes.fr
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des instituts et écoles extérieurs aux universités du code de l'éducation (art. D. 711-2, 20°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur, siege: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054860567
  - nom_officiel, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054870622
  - nom_officiel, sigle: https://www.hceres.fr/sites/default/files/media/publications/rapports_evaluations/pdf/B2022-EV-0350077U-DEE-ETAB220021095-033754-RD.pdf
  - statut_juridique, siege, site_officiel: https://www.ensc-rennes.fr/credits-mentions-legales
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/193500774
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=193500774
  - siren, categorie_juridique, sigle, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19350077400016
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D193500774
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **texte_fondateur** : décret n° 2026-878 du 17 septembre 2026 (JORFTEXT000054860567, Journal officiel du 19 septembre 2026), article 1 : l'école « est transformée en un établissement public à caractère scientifique, culturel et professionnel ». Il fixe le statut actuel d'une école déjà existante.
- **annee_creation** : laissée vide, les sources divergent et aucun texte lu ne crée expressément l'école. Le rapport du Hcéres (p. 5 du PDF) dit que l'école « porte son nom depuis 1959 après avoir été l'Institut polytechnique de Bretagne créé en 1919 », puis qu'elle a obtenu en 1986 le statut d'établissement public à caractère administratif. Le site de l'école la dit « créée en 1919 ». La transformation en EPSCP date de 2026.
- **statut_juridique** : article 1 du décret et article D. 711-2, 20° du code de l'éducation (LEGIARTI000054870622, en vigueur depuis le 20 septembre 2026), qui lui applique « le statut d'institut et d'école extérieurs aux universités ». L'école est un établissement-composante de l'Université de Rennes (art. 2 du décret).
- **tutelle : introuvable.** Le décret de 2026, l'article D. 711-2 du code de l'éducation, le rapport du Hcéres et les mentions légales du site n'en désignent pas. Le PLF 2027 donne un rattachement budgétaire au ministère « Enseignement supérieur, recherche et espace », qui n'est pas repris ici comme une tutelle.
- **sigle** : ENSCR selon le Hcéres et Sirene ; l'école emploie aussi « ENSC Rennes » sur son site.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement » (avis de situation, p. 1). Sirene donne le 14 mars 1986 comme début d'activité ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation. Cette catégorie est celle que Sirene affiche encore le 24 décembre 2026 ; le décret du 17 septembre 2026 donne à l'école le statut d'EPSCP. Sirene écrit la dénomination « ECOLE NATIONALE SUPERIEURE DE CHIMIE », sans la ville.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « ECOLE NATIONALE SUPERIEURE DE CHIMIE DE RENNES », statut « EPSCP », catégorie « Ecoles et formations d'ingénieurs », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre ligne dans la liste du projet (EFI). L'école ne figure pas sous un autre identifiant de la liste.
