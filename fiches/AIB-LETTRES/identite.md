---
entite: AIB-LETTRES
bloc: identite
nom_officiel: Académie des inscriptions et belles-lettres
sigle:
siren: 130023146
categorie_juridique: 7389
statut_juridique: Personne morale de droit public à statut particulier, placée sous la protection du Président de la République
tutelle: aucun
texte_fondateur: Loi de programme n° 2006-450 du 18 avril 2006 pour la recherche, art. 35
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000029345561
annee_creation: 1663
siege: Paris
site_officiel: https://aibl.fr/
perimetre: inclus
perimetre_motif: Personne morale de droit public selon la loi de programme n° 2006-450 du 18 avril 2006 pour la recherche, art. 35.
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur, perimetre: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000029345561
  - site_officiel, siege, annee_creation: https://lannuaire.service-public.gouv.fr/institutions-juridictions/100b1ad5-4259-4da0-8f2e-2d4c3264fd5a
  - site_officiel, siege, annee_creation: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22100b1ad5-4259-4da0-8f2e-2d4c3264fd5a%22&limit=1
  - siren, categorie_juridique, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/130023146
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=130023146
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13002314600017
  - annee_creation: https://aibl.fr/lacademie-presentation/histoire-de-lacademie/1663-1793/
  - perimetre: https://www.insee.fr/fr/statistiques/fichier/8574832/Liste_ODAC_SD2023.pdf
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (Légifrance refuse l'accès automatique), archive LEGI, état au 8 novembre 2026. Loi de programme n° 2006-450 du 18 avril 2006 pour la recherche, article 35 (LEGIARTI000029345561, en vigueur depuis le 6 août 2014) : l'article donne à l'Institut de France et à cinq académies, dont celle-ci, leur statut actuel. Statuts en vigueur : annexe du décret n° 2017-1208 du 1er août 2017 (LEGITEXT000035343946).
- **annee_creation** : 1663, donnée par l'annuaire (« Fondée en 1663 ») et par le site de l'académie, qui date la fondation du 3 février 1663. Le même site indique une ordonnance du 16 juillet 1701 et le nom actuel depuis 1716. Les académies ont été supprimées en août 1793 et les classes de l'Institut ont repris le nom d'académies par l'ordonnance royale du 21 mars 1816 (dates données par le site de l'Académie des beaux-arts, https://www.academiedesbeauxarts.fr/histoire).
- **tutelle : aucun**. Article 36 de la même loi (LEGIARTI000042604690, en vigueur depuis le 1er octobre 2021) : « L'Institut et les académies s'administrent librement. » Leurs décisions entrent en vigueur sans autorisation préalable et leur autonomie financière s'exerce « sous le seul contrôle de la Cour des comptes ». L'article 35 les place sous la protection du Président de la République.
- **statut_juridique** : termes de l'article 35. Sirene classe l'entité sous le code 7389 (établissement public national à caractère administratif).
- **siren** et **categorie_juridique** : API Recherche d'entreprises et avis de situation Sirene (p. 1), unité active, dénomination « ACADEMIE DES INSCRIPTIONS ET BELLES-LETTRES », nature juridique 7389, siège à Paris. Sa date de création (2006-04-18) est une date d'enregistrement au répertoire : elle n'est pas reprise dans `annee_creation`.
- **perimetre** : l'Institut de France, que l'académie compose avec quatre autres académies (article 35), a sa propre ligne dans la liste (INSTITUT-2). La loi en fait des personnes morales distinctes et chacune a son SIREN : ce n'est pas un doublon. En outre, la liste des organismes divers d'administration centrale 2023 de l'Insee (p. 7) cite l'entité.
