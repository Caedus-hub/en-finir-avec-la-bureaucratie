---
entite: CN-UNIVERSITE
bloc: identite
nom_officiel: Normandie Université
sigle:
siren: 130021330
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel constitué sous la forme d'une communauté d'universités et établissements
tutelle: introuvable
texte_fondateur: Décret n° 2014-1673 du 29 décembre 2014 portant approbation des statuts de la communauté d'universités et établissements Normandie Université, art. 1er
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000030047859
annee_creation: 2014
siege: Caen
site_officiel: https://www.normandie-univ.fr/
perimetre: inclus
perimetre_motif: Établissement public à caractère scientifique, culturel et professionnel, cité à l'article D. 711-6 du code de l'éducation et inscrit parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000030047889
  - nom_officiel, statut_juridique, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/id/LEGITEXT000030047859
  - nom_officiel, statut_juridique: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000046673650
  - nom_officiel, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000050696414
  - nom_officiel, site_officiel: https://www.normandie-univ.fr/presentation-2/
  - siege, site_officiel: https://www.normandie-univ.fr/mentions-legales/
  - siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130021330
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130021330
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=130021330
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13002133000019
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 2014-1673 du 29 décembre 2014 (JORFTEXT000030001652, version consolidée LEGITEXT000030047859), article 1er (LEGIARTI000030047889, en vigueur depuis le 1er janvier 2015). Statuts annexés dans leur version issue du décret n° 2022-1504 du 1er décembre 2022 (LEGIARTI000046673650).
- **annee_creation** : 2014, année du décret dont les statuts annexés disposent, à l'article 1er, « Il est institué une communauté d'universités et établissements ». Le décret s'applique depuis le 1er janvier 2015. Il abroge le décret n° 2011-1306 du 14 octobre 2011 (JORFTEXT000024668750), qui avait créé un établissement public de coopération scientifique du même nom. Sirene donne le 29 décembre 2014 comme date de création.
- **tutelle** : introuvable. Les articles et les statuts lus ne désignent pas d'autorité de tutelle, et l'annuaire de l'administration n'a pas de page pour cet établissement. Le PLF 2027 rattache l'établissement au programme 150, ministère « Enseignement supérieur, recherche et espace », ce qui n'est pas présenté comme une tutelle.
- **siege** : Caen selon Sirene et les mentions légales du site. Les statuts (art. 3) prévoient que le siège est fixé par délibération du conseil d'administration.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : l'article D. 711-6 du code de l'éducation (LEGIARTI000050696414, en vigueur depuis le 1er janvier 2025) cite « 7° Normandie Université ». Le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient son SIREN, statut « EPSCP », catégorie « Communautés d'universités et d'établissements ». Son libellé y porte la mention « établissement expérimental », que le décret et l'article D. 711-6 ne reprennent pas. La catégorie a sa propre ligne dans la liste (CUE) ; l'établissement n'y figure pas sous un autre identifiant.
