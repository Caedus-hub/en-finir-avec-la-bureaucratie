---
entite: UPPSU
bloc: identite
nom_officiel: Sorbonne Université
sigle:
siren: 130023385
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel constitué sous la forme d'une université
tutelle: introuvable
texte_fondateur: Décret n° 2017-596 du 21 avril 2017 portant création de l'université Sorbonne Université
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000034455357
annee_creation: 2017
siege: Paris
site_officiel: https://www.sorbonne-universite.fr/
perimetre: inclus
perimetre_motif: Université créée par décret, inscrite parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur, annee_creation, perimetre: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000034455357
  - statut_juridique: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13002338500011
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=130023385
  - site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/6497d887-ffa7-4233-8b8d-8c7ac2803005
  - site_officiel: https://www.sorbonne-universite.fr/
  - siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130023385
---

## Notes

- **texte_fondateur, statut_juridique** : lus dans les données ouvertes de la DILA (base LEGI, archive du 8 novembre 2026), Légifrance refusant l'accès automatique : décret n° 2017-596 du 21 avril 2017 (JORFTEXT000034455357, texte consolidé LEGITEXT000034457757), article 1er (LEGIARTI000034457765), et code de l'éducation, article D. 711-1 (LEGIARTI000051247194), qui cite « Université Sorbonne Université » parmi les universités.
- **nom_officiel** : la liste du projet garde la mention des universités Paris 4 et Paris 6. L'article 2 du décret (LEGIARTI000034457767) indique que Sorbonne Université « assure l'ensemble des activités exercées par les universités Paris-IV et Paris-VI ».
- **tutelle** : introuvable. Cherché dans le décret n° 2017-596 (aucun article ne désigne de tutelle), à l'article D. 711-1 du code de l'éducation, et dans le rapport d'évaluation de l'établissement par le Hcéres (campagne 2023-2024), où le mot « tutelle » vise les unités de recherche. La valeur « Enseignement supérieur » de la liste vient de l'annuaire ou du PLF, qui ne désignent pas à eux seuls une tutelle.
- **annee_creation** : 2017, année du décret de création. Sirene indique une activité depuis le 1er janvier 2018.
- **siren, categorie_juridique, siege** : avis de situation Sirene du siège, p. 1 (catégorie 7383, commune de Paris).
- **sigle** : laissé vide, aucun sigle relevé dans les textes ouverts.
