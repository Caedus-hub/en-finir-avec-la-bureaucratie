---
entite: ASM-POLITIQUES
bloc: identite
nom_officiel: Académie des sciences morales et politiques
sigle:
siren: 130023179
categorie_juridique: 7389
statut_juridique: Personne morale de droit public à statut particulier, placée sous la protection du Président de la République
tutelle: aucun
texte_fondateur: Loi de programme n° 2006-450 du 18 avril 2006 pour la recherche, art. 35
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000029345561
annee_creation: 1832
siege: Paris
site_officiel: https://academiesciencesmoralesetpolitiques.fr
perimetre: inclus
perimetre_motif: Personne morale de droit public selon la loi de programme n° 2006-450 du 18 avril 2006 pour la recherche, art. 35.
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur, perimetre: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000029345561
  - site_officiel, siege, annee_creation: https://lannuaire.service-public.gouv.fr/institutions-juridictions/9dd4e37e-c788-49c3-8b76-fcef39a2b9bd
  - site_officiel, siege, annee_creation: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%229dd4e37e-c788-49c3-8b76-fcef39a2b9bd%22&limit=1
  - siren, categorie_juridique, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/130023179
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=130023179
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13002317900018
  - annee_creation: https://academiesciencesmoralesetpolitiques.fr
  - annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000037477304
  - perimetre: https://www.insee.fr/fr/statistiques/fichier/8574832/Liste_ODAC_SD2023.pdf
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (Légifrance refuse l'accès automatique), archive LEGI, état au 8 novembre 2026. Loi de programme n° 2006-450 du 18 avril 2006 pour la recherche, article 35 (LEGIARTI000029345561, en vigueur depuis le 6 août 2014) : l'article donne à l'Institut de France et à cinq académies, dont celle-ci, leur statut actuel. Statuts : décret n° 2018-867 du 8 octobre 2018 portant approbation des statuts de l'Académie des sciences morales et politiques (JORFTEXT000037477304, archive JORF).
- **annee_creation** : 1832, donnée par l'annuaire et par le site de l'académie. Les visas du décret n° 2018-867 citent l'ordonnance royale du 26 octobre 1832 « restaurant la classe des sciences morales et politiques sous le nom d'Académie des sciences morales et politiques » ; cette classe avait été établie dans l'Institut national par la loi du 3 brumaire an IV.
- **tutelle : aucun**. Article 36 de la même loi (LEGIARTI000042604690, en vigueur depuis le 1er octobre 2021) : « L'Institut et les académies s'administrent librement. » Leurs décisions entrent en vigueur sans autorisation préalable et leur autonomie financière s'exerce « sous le seul contrôle de la Cour des comptes ». L'article 35 les place sous la protection du Président de la République.
- **statut_juridique** : termes de l'article 35. Sirene classe l'entité sous le code 7389 (établissement public national à caractère administratif).
- **siren** et **categorie_juridique** : API Recherche d'entreprises et avis de situation Sirene (p. 1), unité active, dénomination « ACADEMIE DES SCIENCES MORALES ET POLITIQUES », nature juridique 7389, siège à Paris. Sa date de création (2006-04-18) est une date d'enregistrement au répertoire : elle n'est pas reprise dans `annee_creation`.
- **perimetre** : l'Institut de France, que l'académie compose avec quatre autres académies (article 35), a sa propre ligne dans la liste (INSTITUT-2). La loi en fait des personnes morales distinctes et chacune a son SIREN : ce n'est pas un doublon. En outre, la liste des organismes divers d'administration centrale 2023 de l'Insee (p. 7) cite l'entité.
