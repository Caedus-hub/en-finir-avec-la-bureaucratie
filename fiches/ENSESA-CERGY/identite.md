---
entite: ENSESA-CERGY
bloc: identite
nom_officiel: École nationale supérieure de l'électronique et de ses applications
sigle: ENSEA
siren: 199513763
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), école extérieure aux universités
tutelle:
  - Ministère de l'enseignement supérieur, de la recherche et de l'espace
texte_fondateur: Décret n° 2026-762 du 8 août 2026 relatif à l'Ecole nationale supérieure de l'électronique et de ses applications, art. 1 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054646643
annee_creation:
siege: Cergy
site_officiel: https://www.ensea.fr
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des instituts et écoles extérieurs aux universités du code de l'éducation (art. D. 711-2, 19°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur, siege: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000054646643
  - nom_officiel, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054870622
  - tutelle: https://www.enseignementsup-recherche.gouv.fr/sites/default/files/2026-08/25-26%20065A%20Audit%20pre%CC%81%20RCE%20ENSEA%20Vsection%20DEF.pdf
  - nom_officiel, sigle, site_officiel: https://www.ensea.fr/mentions-legales
  - sigle, siege, site_officiel, statut_juridique: https://data.enseignementsup-recherche.gouv.fr/api/explore/v2.1/catalog/datasets/fr-esr-principaux-etablissements-enseignement-superieur/records?where=siren%3D%22199513763%22&limit=1
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/199513763
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=199513763
  - siren, categorie_juridique, nom_officiel, sigle, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19951376300011
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D199513763
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **nom_officiel, sigle** : nom du décret et du code de l'éducation ; la liste des ODAC ajoute la ville. Le sigle est ENSEA (site de l'école, Sirene) ; l'identifiant de la ligne écrit « ENSESA ».
- **texte_fondateur** : décret n° 2026-762 du 8 août 2026 (JORFTEXT000054646643, Journal officiel du 9 août 2026), article 1 : l'école « est transformée en un établissement public à caractère scientifique, culturel et professionnel ». Il fixe le statut actuel d'une école déjà existante et abroge (art. 8) le décret n° 52-794 du 8 juillet 1952 portant organisation de l'Ecole nationale de radiotechnique et d'électricité appliquée et le décret n° 75-29 du 15 janvier 1975 relatif à l'école.
- **annee_creation** : laissée vide, les sources divergent et aucun texte lu ne crée expressément l'école. Le jeu de données du ministère de l'enseignement supérieur sur les principaux établissements donne 1975, année du décret n° 75-29 ; le site de l'école compte ses atouts « depuis 1952 », année du décret n° 52-794, et fait débuter son histoire en 1940. La transformation en EPSCP date de 2026.
- **statut_juridique** : article 1 du décret et article D. 711-2, 19° du code de l'éducation (LEGIARTI000054870622, en vigueur depuis le 20 septembre 2026), qui lui applique « le statut d'institut et d'école extérieurs aux universités ».
- **tutelle** : audit de l'inspection générale publié en août 2026 par le ministère (p. 12 du PDF) : « Elle est sous la tutelle du ministère de l'enseignement supérieur, de la recherche et de l'espace (MESRE). » Ce rapport décrit l'école avant sa transformation, comme établissement public à caractère administratif. Le décret de 2026 n'emploie pas le mot « tutelle ».
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel » (avis de situation, p. 1). Sirene donne le 1er mars 1983 comme début d'activité ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « ECOLE NATIONALE SUPERIEURE DE L'ELECTRONIQUE ET DE SES APPLICATIONS », statut « EPSCP », catégorie « Ecoles et formations d'ingénieurs », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre ligne dans la liste du projet (EFI). L'école ne figure pas sous un autre identifiant de la liste.
