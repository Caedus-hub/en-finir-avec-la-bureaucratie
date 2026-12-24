---
entite: ENSP-2
bloc: identite
nom_officiel: École nationale supérieure de la photographie
sigle: ENSP
siren: 191333426
categorie_juridique: 7384
statut_juridique: Établissement public national à caractère administratif, établissement d'enseignement supérieur
tutelle:
  - Ministre chargé de la culture
texte_fondateur: Décret n° 2003-852 du 3 septembre 2003 érigeant l'Ecole nationale supérieure de la photographie en établissement public national et portant statut de cet établissement, art. 1
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006550809
annee_creation: 2003
siege: Arles
site_officiel: https://www.ensp-arles.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur sous tutelle du ministre chargé de la culture (décret n° 2003-852, art. 1), inscrit parmi les opérateurs de l'État du PLF 2027 (programme 361).
rattachement:
sources:
  - sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/0b4d36ac-50c4-4ff7-bdef-5d87c2e723e8
  - sigle, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%220b4d36ac-50c4-4ff7-bdef-5d87c2e723e8%22&limit=1
  - nom_officiel, statut_juridique, tutelle, texte_fondateur, siege, perimetre: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006550809
  - statut_juridique: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006550810
  - nom_officiel, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000005651312
  - nom_officiel, sigle, siege: https://ensp-arles.com/mentions-legales/
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/191333426
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=191333426
  - siren, categorie_juridique, nom_officiel, sigle, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/19133342600028
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D191333426
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF), état au 8 novembre 2026.
- **texte_fondateur** : décret n° 2003-852 du 3 septembre 2003 (JORFTEXT000000241970, Journal officiel du 6 septembre 2003, texte consolidé LEGITEXT000005651312), articles 1 (LEGIARTI000006550809) et 2 (LEGIARTI000006550810), en vigueur depuis le 1er janvier 2004.
- **annee_creation** : 2003, année du décret qui érige l'école en établissement public national, avec effet au 1er janvier 2004 (art. 30, LEGIARTI000006550841). L'école est plus ancienne : son site (https://ensp-arles.com/lecole/a-propos/) la dit « fondée à Arles en 1982 ». Le décret n° 86-679 du 18 mars 1986 (JORFTEXT000000704341) portait création de l'Ecole nationale de la photographie d'Arles ; le décret de 2003 l'abroge (art. 29, LEGIARTI000006550840) et autorise l'établissement à accepter les biens, droits et obligations de l'association du même nom (art. 28, LEGIARTI000006550839).
- **nom_officiel** : l'annuaire ajoute la ville au nom (« École nationale supérieure de la photographie - Arles ») ; le nom retenu est celui du décret.
- **sigle** : ENSP est aussi le sigle de l'école nationale supérieure de paysage, qui est un autre établissement (identifiant ENSP de la liste).
- **siege** : Arles dans toutes les sources. L'annuaire donne le 16 rue des Arènes ; Sirene et le site de l'école donnent le 30 avenue Victor Hugo.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement ». Sirene donne le 3 septembre 2003, date du décret, comme début d'activité. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation (p. 1).
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'école, statut « EPA », catégorie « Ecoles d'art en Région », programme 361, ministère « Culture ». La catégorie a sa propre ligne dans la liste du projet (ECOLESRE). L'école ne figure pas sous un autre identifiant de la liste.
