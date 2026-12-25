---
entite: SIM
bloc: identite
nom_officiel: Syndicats intercommunaux et mixtes
sigle:
siren: aucun
categorie_juridique: aucun
statut_juridique: Établissements publics de coopération intercommunale (syndicats de communes) et de coopération locale (syndicats mixtes)
tutelle: introuvable
texte_fondateur: Code général des collectivités territoriales, art. L. 5212-1, L. 5711-1 et L. 5721-1
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070633
annee_creation:
siege:
site_officiel: aucun
perimetre: categorie
perimetre_motif: La ligne regroupe les syndicats de communes et les syndicats mixtes, qui sont des établissements publics distincts, chacun avec son propre SIREN.
rattachement:
sources:
  - nom_officiel, statut_juridique, perimetre: https://www.collectivites-locales.gouv.fr/files/files/Etudes-et-statistiques/Les%20collectivit%C3%A9s%20locales%20en%20chiffres/Les%20collectivit%C3%A9s%20en%20chiffres/2025/Chapitre%202_Pr%C3%A9sentation_2025.pdf
  - nom_officiel, statut_juridique, texte_fondateur, perimetre: https://www.senat.fr/rap/r24-900/r24-9001.pdf
  - statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070633
---

## Notes

- nom_officiel : intitulé de la liste du projet. Les sources parlent de syndicats intercommunaux, de syndicats de communes et de syndicats mixtes.
- siren, categorie_juridique : la catégorie n'a pas de personne morale propre. Chaque syndicat a son SIREN.
- statut_juridique : la publication de la direction générale des collectivités locales (page 3 du PDF) range les syndicats de communes parmi les établissements publics de coopération intercommunale. Le rapport du Sénat (page 23 du PDF) définit les syndicats mixtes comme des établissements publics de coopération locale.
- tutelle : introuvable. Aucune tutelle ministérielle n'est désignée dans la publication de la direction générale des collectivités locales (chapitre 2) ni dans les passages du rapport du Sénat qui définissent ces syndicats (pages 22 et 23).
- texte_fondateur : code général des collectivités territoriales (LEGITEXT000006070633), lu dans les données ouvertes de la DILA (LEGI, archive Freemium_legi_global_20261108-140000.tar.gz) : art. L. 5212-1 (LEGIARTI000006392967 : « Le syndicat de communes est un établissement public de coopération intercommunale [...] »), art. L. 5711-1 (LEGIARTI000044190730, syndicats mixtes fermés) et art. L. 5721-1 (LEGIARTI000006393407 : « Le syndicat mixte est un établissement public. »). texte_fondateur_url pointe vers le code, la catégorie reposant sur plusieurs articles.
- annee_creation : laissé vide. Le rapport du Sénat (page 22 du PDF) indique que la loi du 22 mars 1890 a créé les syndicats de communes ; la catégorie comprend aussi les syndicats mixtes, pour lesquels aucune année de création unique n'a été retenue.
- siege : laissé vide, chaque syndicat ayant le sien.
- site_officiel : aucun. Pas de site propre à l'ensemble des syndicats.

### Contenu de la catégorie

La direction générale des collectivités locales compte 8 322 syndicats au 1er janvier 2025 (page 1 du PDF). La liste nominative, avec les SIREN, est trop longue pour être recopiée ici : elle se consulte dans le répertoire Sirene, par catégorie juridique. Nombres d'unités actives relevés le 24/12/2026 (libellé lu sur l'avis de situation d'une unité de chaque catégorie) :

| Code | Catégorie juridique Sirene | Unités actives | Liste |
|---|---|---|---|
| 7345 | [Syndicat intercommunal à vocation multiple (SIVOM)](https://api-avis-situation-sirene.insee.fr/identification/pdf/24620063800145) | 1515 | [Sirene](https://recherche-entreprises.api.gouv.fr/search?etat_administratif=A&per_page=3&nature_juridique=7345) |
| 7353 | [Syndicat intercommunal à vocation unique (SIVU)](https://api-avis-situation-sirene.insee.fr/identification/pdf/25010021100011) | 4109 | [Sirene](https://recherche-entreprises.api.gouv.fr/search?etat_administratif=A&per_page=3&nature_juridique=7353) |
| 7354 | [Syndicat mixte fermé](https://api-avis-situation-sirene.insee.fr/identification/pdf/25280334100236) | 1960 | [Sirene](https://recherche-entreprises.api.gouv.fr/search?etat_administratif=A&per_page=3&nature_juridique=7354) |
| 7355 | [Syndicat mixte ouvert](https://api-avis-situation-sirene.insee.fr/identification/pdf/25810216900244) | 827 | [Sirene](https://recherche-entreprises.api.gouv.fr/search?etat_administratif=A&per_page=3&nature_juridique=7355) |

Les deux décomptes (direction générale des collectivités locales et Sirene) n'ont ni la même date ni la même méthode. Les établissements publics territoriaux de la métropole du Grand Paris, que la même publication présente comme une forme particulière de syndicat intercommunal, ne sont pas isolés dans ces nombres.
