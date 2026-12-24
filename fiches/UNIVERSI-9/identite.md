---
entite: UNIVERSI-9
bloc: identite
nom_officiel: Université de Poitiers
sigle:
siren: 198608564
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), sous statut d'université
tutelle: introuvable
texte_fondateur: Décret n° 70-1174 du 17 décembre 1970, art. 1 (érection en établissement public) ; Code de l'éducation, art. D. 711-1 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051247210
annee_creation:
siege: Poitiers
site_officiel: https://www.univ-poitiers.fr
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit parmi les universités à l'article D. 711-1 du code de l'éducation (I, 61°, « Poitiers ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/d886e04e-b4ad-4f72-8a74-41969fc5fe31
  - nom_officiel, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22d886e04e-b4ad-4f72-8a74-41969fc5fe31%22&limit=1
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/198608564
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=198608564
  - siren, categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/19860856400375
  - nom_officiel, statut_juridique, siege: https://www.univ-poitiers.fr/wp-content/uploads/sites/10/2025/11/Statuts-de-luniversite-de-Poitiers-du-3-mai-2024-signes.pdf
  - texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000051247210
  - texte_fondateur, statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D198608564
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (archives LEGI et JORF, état au 8 novembre 2026).
- **texte_fondateur** : Le décret n° 70-1174 du 17 décembre 1970 « portant érection en établissements publics à caractère scientifique et culturel d'universités et centres universitaires », article 1 (LEGIARTI000051247210, version en vigueur depuis le 1er mars 2025), érige à compter du 1er janvier 1971 l'université « Poitiers » en établissement public. Le code de l'éducation, article D. 711-1, I, 61° (LEGIARTI000051247194, en vigueur depuis le 1er mars 2025), cite « Poitiers » parmi les établissements auxquels s'applique le statut d'université.
- **annee_creation** : laissée vide, car les sources divergent. Les statuts de l'université (art. 2, p. 5 du PDF) la disent « héritière de l'Université fondée à Poitiers en 1431 » et la qualifient d'établissement « créé par décret n° 84-723 du 17 juillet 1984 ». Ce décret (JORFTEXT000000503527) a pour intitulé « fixant la classification d'établissements publics à caractère scientifique, culturel et professionnel ». Le décret n° 70-1174 érige l'université en établissement public au 1er janvier 1971. Le site de l'université (https://www.univ-poitiers.fr/choisir-luniversite/decouvrir-luniversite-de-poitiers/histoire-depuis-1431/) donne la fondation de 1431 et la suppression des facultés en 1793.
- **statut_juridique** : l'article D. 711-1 du code de l'éducation applique « le statut d'université » aux « établissements publics à caractère scientifique, culturel et professionnel » qu'il énumère ; les statuts de l'université, art. 2 (version du 3 mai 2024, p. 5 du PDF), la qualifient aussi d'établissement public à caractère scientifique, culturel et professionnel.
- **tutelle : introuvable.** Aucun des textes lus (décret n° 70-1174 ; code de l'éducation, art. D. 711-1) ne nomme d'autorité de tutelle de l'université, et ses statuts n'en désignent pas. L'annuaire de l'administration n'en indique pas. Le PLF 2027 donne un rattachement budgétaire au ministère « Enseignement supérieur, recherche et espace », qui n'est pas repris ici comme une tutelle.
- **siege** : 15 rue de l'Hôtel-Dieu à Poitiers (statuts, art. 3, p. 5 du PDF) ; Sirene donne la même adresse. L'annuaire donne aussi cette adresse, avec la commune écrite « Poitier ».
- **sigle** : laissé vide, ni l'annuaire, ni Sirene n'en donnent.
- **siren, categorie_juridique** : unité active dans Sirene sous la dénomination « UNIVERSITE DE POITIERS », catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene donne une entreprise active depuis le 10 juin 1970 ; cette date n'est pas reprise pour l'année de création. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN de l'établissement, sous le libellé « UNIVERSITE DE POITIERS », statut « EPSCP », catégorie « Universités et assimilés », programme 150. La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
