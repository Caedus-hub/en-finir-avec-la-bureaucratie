---
entite: UNIM
bloc: identite
nom_officiel: Nîmes Université
sigle: UNIM
siren: 932491574
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP) expérimental
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 2024-842 du 16 juillet 2024 portant création de Nîmes Université et approbation de ses statuts, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050006334
annee_creation: 2024
siege: Nîmes
site_officiel: https://www.unimes.fr
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit sur la liste des établissements expérimentaux du code de l'éducation (art. D. 711-6-1, 17°) et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/f4cfb306-1987-41d8-aa77-5cef0be19ecd
  - sigle, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22f4cfb306-1987-41d8-aa77-5cef0be19ecd%22&limit=1
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050006334
  - tutelle: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050006336
  - nom_officiel, statut_juridique, siege: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000050006366
  - texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000050002289
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052219589
  - nom_officiel: https://www.unimes.fr
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/932491574
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=932491574
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/93249157400012
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130003759
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 2024-842 du 16 juillet 2024 (JORFTEXT000050002289, version consolidée LEGITEXT000050006308), article 1er (LEGIARTI000050006334, en vigueur depuis le 18 juillet 2024) : « Nîmes Université est un établissement public à caractère scientifique, culturel et professionnel expérimental au sens de l'article 1er de l'ordonnance du 12 décembre 2018 susvisée. »
- **annee_creation** : 2024, année du décret « portant création de Nîmes Université ». L'établissement se substitue à l'université de Nîmes (article 3), créée par le décret n° 2007-733 du 7 mai 2007 ; l'article 14 fixe cette substitution au 1er janvier 2025. Sirene indique le 18 juillet 2024 comme date de début d'activité.
- **nom_officiel** : nom du décret, du code de l'éducation et du site de l'établissement. L'annuaire et la liste du projet gardent le nom de l'établissement précédent, « Université de Nîmes ».
- **sigle** : « UNIM » est donné par l'annuaire ; le site emploie aussi « Unîmes ». Les statuts et l'avis Sirene n'en donnent pas.
- **statut_juridique** : article 1er du décret et article 1er des statuts annexés (LEGIARTI000050006366). L'établissement figure au 17° de l'article D. 711-6-1 du code de l'éducation (LEGIARTI000052219589, en vigueur depuis le 10 septembre 2025), qui liste les établissements expérimentaux.
- **tutelle** : article 2 du décret (LEGIARTI000050006336, en vigueur) : l'établissement est placé « sous la tutelle du ministre chargé de l'enseignement supérieur ». Le même article confie au recteur de la région académique d'Occitanie le contrôle administratif et budgétaire.
- **siege** : « Le siège est fixé à Nîmes » (article 1er des statuts) ; rue du Docteur-Georges-Salan selon l'annuaire et Sirene.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». L'université précédente, SIREN 130003759, y est fermée. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient l'établissement sous son nom actuel mais avec le SIREN de l'université précédente (130003759), au libellé « Nîmes Université », statut « EPSCP », catégorie « Universités et assimilés », programme 150, ministère « Enseignement supérieur, recherche et espace ». La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
