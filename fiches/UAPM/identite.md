---
entite: UAPM
bloc: identite
nom_officiel: Université des Antilles - Pôle Martinique
sigle:
siren: aucun
categorie_juridique: aucun
statut_juridique: Pôle universitaire régional de l'université des Antilles
tutelle: introuvable
texte_fondateur: Code de l'éducation, art. L. 771-14 (statut actuel) ; ordonnance n° 2014-806 du 17 juillet 2014, art. 2 (création des pôles universitaires régionaux)
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000044563442
annee_creation: 2014
siege: Schoelcher
site_officiel: https://www.univ-antilles.fr/pole-martinique
perimetre: inclus
perimetre_motif: Pôle universitaire régional prévu par le code de l'éducation (art. L. 771-14), partie de l'université des Antilles, établissement public national et opérateur de l'État ; recensé par l'annuaire de l'administration.
rattachement:
sources:
  - nom_officiel, siege, perimetre: https://lannuaire.service-public.gouv.fr/gouvernement/0cb49683-dc2b-448b-b5fb-1e9f6857cb9c
  - nom_officiel, siege, perimetre: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%220cb49683-dc2b-448b-b5fb-1e9f6857cb9c%22&limit=1
  - statut_juridique, texte_fondateur, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000044563442
  - statut_juridique: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000043483239
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000029256904
  - statut_juridique, perimetre: https://www.univ-antilles.fr/universite
  - site_officiel: https://www.univ-antilles.fr/pole-martinique
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D199715855
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Code de l'éducation, article L. 771-14 (LEGIARTI000044563442, en vigueur depuis le 1er janvier 2022) : « Dans chacune des deux régions dans lesquelles est implantée l'université, il est constitué un pôle universitaire régional regroupant l'ensemble des composantes et des services universitaires propres au pôle implanté dans la région. » L'article L. 771-9 (LEGIARTI000043483239) nomme les « deux pôles universitaires, Guadeloupe et Martinique ».
- **annee_creation** : 2014, année de l'ordonnance n° 2014-806 du 17 juillet 2014 (JORFTEXT000029256904), dont l'article 2 introduit les pôles universitaires régionaux à l'article L. 781-3 du code de l'éducation, alors pour l'université des Antilles et de la Guyane. La version précédente de cet article (LEGIARTI000018075484, en vigueur du 11 février 2008 au 19 juillet 2014) ne prévoyait qu'un vice-président et un conseil consultatif par région. Le site de l'université emploie toutefois le terme de pôle universitaire pour l'année 2013. La loi n° 2015-737 du 25 juin 2015 (JORFTEXT000030784348) a transformé l'établissement en université des Antilles ; l'article L. 781-3 est abrogé depuis le 1er janvier 2022, date d'entrée en vigueur de l'article L. 771-14.
- **statut_juridique** : le pôle détermine ses statuts et dispose d'un budget propre, intégré au budget de l'université (art. L. 771-14, I). Aucun texte lu ne lui donne la personnalité morale.
- **siren : aucun** et **categorie_juridique : aucun**. Le pôle est une partie de l'université des Antilles, établissement public à caractère scientifique, culturel et professionnel (SIREN 199715855, catégorie 7383 dans Sirene). L'annuaire de l'administration ne donne pas de SIREN au pôle, et les recherches « université des Antilles » et « université des Antilles pôle Martinique » dans l'API Recherche d'entreprises ne renvoient aucune unité légale au nom du pôle.
- **tutelle : introuvable.** Les articles L. 771-9 à L. 771-17 du code de l'éducation, la page de l'annuaire et le site de l'université ne désignent pas d'autorité de tutelle du pôle. Il relève de l'université des Antilles.
- **siege** : adresse donnée par l'annuaire (campus de Schoelcher, 97275 Schoelcher). Les textes lus ne fixent pas de siège du pôle.
- **site_officiel** : page du pôle sur le site de l'université des Antilles. L'adresse donnée par l'annuaire, http://www.univ-ag.fr/organisation-fonctionnement/pole-martinique, ne répond plus (nom de domaine introuvable le 23 décembre 2026).
- **perimetre, rattachement** : l'université des Antilles n'a pas d'identifiant propre dans la liste, qui contient ses deux pôles (UAPG et UAPM) ; le champ rattachement est donc laissé vide. Le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient l'université (« UNIVERSITE DES ANTILLES », programme 150), pas le pôle.
