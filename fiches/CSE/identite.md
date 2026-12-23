---
entite: CSE
bloc: identite
nom_officiel: Conseil supérieur de l'éducation
sigle: CSE
siren: aucun
categorie_juridique: aucun
statut_juridique: Instance consultative
tutelle:
  - Ministre chargé de l'éducation
texte_fondateur: Loi n° 89-486 du 10 juillet 1989 d'orientation sur l'éducation, art. 22 (création, article abrogé) ; Code de l'éducation, art. L. 231-1 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000029166863
annee_creation: 1989
siege: Paris
site_officiel: https://www.education.gouv.fr/les-organismes-consultatifs-9314#Le_Conseil%20sup%C3%A9rieur%20de%20l%E2%80%99%C3%A9ducation%20(CSE)
perimetre: inclus
perimetre_motif: Organisme consultatif national prévu par le code de l'éducation (art. L. 231-1) et recensé par l'annuaire de l'administration.
rattachement:
sources:
  - nom_officiel, sigle, statut_juridique, annee_creation, siege, site_officiel, perimetre: https://lannuaire.service-public.gouv.fr/gouvernement/eae89f52-c8c1-453f-ba85-87a896ac0374
  - nom_officiel, statut_juridique, annee_creation, siege, site_officiel, perimetre: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22eae89f52-c8c1-453f-ba85-87a896ac0374%22&limit=1
  - nom_officiel, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000006434891
  - nom_officiel, texte_fondateur, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000029166863
  - tutelle: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000029142920
---

## Notes

- **texte_fondateur** : textes lus dans les données ouvertes de la DILA (Légifrance refuse l'accès automatique), archive Freemium_legi_global_20261108-140000, état au 8 novembre 2026.
  - Création : loi n° 89-486 du 10 juillet 1989 d'orientation sur l'éducation, article 22 (LEGIARTI000006434891, version du 24 décembre 1991, abrogée le 22 juin 2000) : « Il est créé un Conseil supérieur de l'éducation. » Le même article lui donne les attributions exercées auparavant par le Conseil supérieur de l'éducation nationale et par le conseil de l'enseignement général et technique, sauf celles transférées au Conseil national de l'enseignement supérieur et de la recherche.
  - Statut actuel : code de l'éducation, article L. 231-1 (LEGIARTI000029166863, en vigueur depuis le 1er septembre 2015), qui reprend cet article 22. Les articles L. 231-2 à L. 231-5 et R. 231-1 et suivants fixent la composition et le fonctionnement.
- **annee_creation** : 1989 est l'année donnée par l'annuaire de l'administration (« créé en 1989 ») et celle de la loi de création. Des conseils aux attributions voisines existaient avant cette date.
- **tutelle** : le conseil n'a pas de personnalité morale ; aucun des textes lus n'emploie le mot « tutelle ». Le ministre indiqué est celui qui préside le conseil, lui-même ou par son représentant (code de l'éducation, article L. 231-2, LEGIARTI000029142920, en vigueur depuis le 1er septembre 2015, même archive).
- **statut_juridique** : l'annuaire présente le conseil comme « une instance consultative » ; ses données ouvertes le classent dans « Conseil, comité, commission (organisme consultatif) ».
- **siren : aucun** et **categorie_juridique : aucun**. Le conseil est une instance consultative sans personnalité morale propre ; il relève de l'État, par le ministère chargé de l'éducation. L'annuaire ne lui donne pas de SIREN, et la recherche « conseil supérieur de l'éducation » dans l'API Recherche d'entreprises ne renvoie aucune unité de ce nom.
- **siege** : l'annuaire donne l'adresse 1 rue Descartes, 75005 Paris.
- **site_officiel** : le conseil n'a pas de site propre connu de l'annuaire, qui renvoie à une rubrique du site du ministère. Cette page refuse l'accès automatique (erreur 403) : son adresse est reprise de l'annuaire et son contenu n'a pas été lu.
