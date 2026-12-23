---
entite: UNIVERSI-2
bloc: identite
nom_officiel: Université de Bordeaux
sigle:
siren: 130018351
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP) constitué sous la forme d'une université
tutelle: introuvable
texte_fondateur: Décret n° 2013-805 du 3 septembre 2013 portant création de l'Université de Bordeaux, art. 1
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000027927423
annee_creation: 2013
siege: Bordeaux
site_officiel: https://www.u-bordeaux.fr
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit parmi les universités à l'article D. 711-1 du code de l'éducation (I, 8°, « Bordeaux ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/ba1a0e00-3a3a-4fd3-860a-5b44a6d4ed4f
  - nom_officiel, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22ba1a0e00-3a3a-4fd3-860a-5b44a6d4ed4f%22&limit=1
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130018351
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=130018351
  - siren, categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/13001835100010
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000027927423
  - nom_officiel, statut_juridique, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000027927410
  - nom_officiel, annee_creation: https://www.u-bordeaux.fr/universite/nous-decouvrir/notre-histoire
  - nom_officiel, statut_juridique, texte_fondateur, annee_creation, siege: https://nuxeo.u-bordeaux.fr/nuxeo/nxfile/default/0b5c0ed7-3d16-4477-93b3-ad1fde4436a6/blobholder:0/Statuts%20UB_CA%2007-07-26.pdf
  - siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13001835100010
  - perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130018351
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (archives LEGI, Freemium_legi_global_20261108-140000, et JORF), état au 8 novembre 2026.
- **texte_fondateur** : décret n° 2013-805 du 3 septembre 2013 portant création de l'Université de Bordeaux (LEGITEXT000027927410, JO du 5 septembre 2013), article 1 (LEGIARTI000027927423, en vigueur depuis le 6 septembre 2013) : « L'Université de Bordeaux est un établissement public à caractère scientifique, culturel et professionnel constitué sous la forme d'une université au sens de l'article L. 711-2 du code de l'éducation. » Elle regroupe les universités Bordeaux-I, Bordeaux-II et Bordeaux-IV (art. 2).
- **annee_creation** : 2013, année du décret de création ; le site de l'université dit « Créée par décret le 3 septembre 2013 ». Le transfert des biens, droits et obligations des trois universités regroupées prend effet au 1er janvier 2014 (art. 2 et 11), date à laquelle Sirene fait commencer l'activité. Un établissement public de coopération scientifique du même nom avait été créé par le décret n° 2007-383 du 21 mars 2007 : c'est une entité distincte.
- **siege** : les statuts de l'université (version adoptée le 7 juillet 2026, p. 6 du PDF) disent « L'université a son siège à Bordeaux » ; Sirene donne le 35 place Pey Berland, 33000 Bordeaux. L'annuaire de l'administration et le site donnent une autre adresse, 351 cours de la Libération, à Talence.
- **tutelle : introuvable.** Aucun des textes lus (décret n° 2013-805 ; code de l'éducation, art. D. 711-1, L. 711-1 et L. 711-8) ne désigne de ministre de tutelle de l'université ; ses statuts mentionnent « sa tutelle » sans la nommer. L'annuaire de l'administration n'indique pas de tutelle. Le projet annuel de performances 2027 de la mission « Recherche et enseignement supérieur » dit des universités qu'elles « sont soumis[es] à la tutelle de l'État » (p. 117), sans nommer de ministre ; il parle ailleurs, à propos des effectifs d'étudiants, d'« établissements publics sous tutelle du MESRE, principalement à l'université » (p. 84), sans désigner cet établissement. Le code de l'éducation, article L. 711-8 (LEGIARTI000038902708), fait état du contrôle de légalité exercé par le recteur de région académique, chancelier des universités. Le PLF 2027 donne un rattachement budgétaire au ministère « Enseignement supérieur, recherche et espace », qui n'est pas repris ici comme une tutelle.
- **sigle** : laissé vide, ni l'annuaire, ni Sirene, ni le décret n'en donnent.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN 130018351, sous le libellé « UNIVERSITE DE BORDEAUX », statut « EPSCP », catégorie « Universités et assimilés », programme 150. La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste. L'Université Bordeaux-Montaigne (UBM) est un autre établissement.
