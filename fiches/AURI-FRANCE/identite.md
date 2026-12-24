---
entite: AURI-FRANCE
bloc: identite
nom_officiel: Etablissement public d'aménagement universitaire de la région Ile-de-France
sigle: EPAURIF
siren: 180092058
categorie_juridique: 7389
statut_juridique: Établissement public national à caractère administratif
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 2006-1543 du 7 décembre 2006 relatif au statut de l'Etablissement public d'aménagement universitaire de la région Ile de France, art. 1er (version en vigueur depuis le 1er septembre 2010)
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000022746319
annee_creation: 1997
siege: Paris
site_officiel: https://www.epaurif.fr/
perimetre: inclus
perimetre_motif: Établissement public national à caractère administratif, inscrit parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, statut_juridique, tutelle, texte_fondateur, siege, perimetre: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000022746319
  - annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000199518
  - nom_officiel, sigle, site_officiel: https://www.epaurif.fr/
  - annee_creation: https://www.epaurif.fr/notre-etablissement/epaurif/
  - nom_officiel, sigle, siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D180092058
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/180092058
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=180092058
  - siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18009205800049
---

## Notes

- **texte_fondateur** : lu dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 2006-1543 du 7 décembre 2006 (JORFTEXT000000274848, version consolidée LEGITEXT000022746309), article 1er (LEGIARTI000022746319) : « établissement public national à caractère administratif placé sous la tutelle du ministre chargé de l'enseignement supérieur. Son siège est à Paris. » L'intitulé est celui de la version en vigueur dans la base LEGI ; jusqu'au 1er septembre 2010, le décret était « relatif au statut de l'Etablissement public du campus de Jussieu » (LEGITEXT000006054860), et c'est encore l'intitulé de sa publication au Journal officiel. Le nom actuel vient du décret n° 2010-965 du 26 août 2010 (LEGITEXT000022744560), en vigueur depuis le 1er septembre 2010.
- **annee_creation** : 1997, année du décret n° 97-356 du 17 avril 1997 portant création de l'Etablissement public du campus de Jussieu (JORFTEXT000000199518), dont l'article 1er dispose « Il est créé sous le nom d'Etablissement public du campus de Jussieu ». Ce décret a été remplacé par celui du 7 décembre 2006 (art. 20). Selon l'article 19 du décret de 2010, les modifications du statut n'ont d'incidence ni sur les biens, droits et obligations de l'établissement, ni sur l'affectation des agents : c'est le même établissement qui a changé de nom. Le site de l'établissement fait remonter ses premiers partenariats à 1997. Un autre établissement, l'Etablissement public d'aménagement universitaire, créé par le décret n° 2006-1219 du 5 octobre 2006, a vu ce décret abrogé en 2010 (décret n° 2010-965, art. 20).
- **nom_officiel** : le décret écrit « Ile de France » à l'article 1er et « Ile-de-France » dans les articles suivants ; la seconde forme est aussi celle du PLF 2027 et du site.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7389, « Établissement public national à caractère administratif » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN de l'établissement, statut « EPA », catégorie « Opérateurs de soutien à l'enseignement supérieur et à la recherche », programme 150. Cette catégorie a sa propre ligne dans la liste (OSESR) ; l'établissement n'y figure pas sous un autre identifiant.
