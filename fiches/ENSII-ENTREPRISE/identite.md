---
entite: ENSII-ENTREPRISE
bloc: identite
nom_officiel: École nationale supérieure d'informatique pour l'industrie et l'entreprise
sigle: ENSIIE
siren: 130002140
categorie_juridique: 7384
statut_juridique: Établissement public à caractère administratif
tutelle:
  - Ministre chargé de l'enseignement supérieur
texte_fondateur: Décret n° 2006-805 du 5 juillet 2006 portant création d'une Ecole nationale supérieure d'informatique pour l'industrie et l'entreprise ; Code de l'éducation, art. D. 741-5 (statut actuel)
texte_fondateur_url: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000788862
annee_creation: 2006
siege: Évry-Courcouronnes
site_officiel: https://www.ensiie.fr/
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, cité à l'article D. 741-5 du code de l'éducation et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000788862
  - nom_officiel, statut_juridique, texte_fondateur, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054870598
  - statut_juridique, tutelle: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000034742974
  - texte_fondateur, annee_creation: https://www.hceres.fr/sites/default/files/media/downloads/E2020-EV-0912266U-DEE-ETAB200018495-026179-RD.pdf
  - annee_creation, statut_juridique: https://www.ensiie.fr/lecole/histoire
  - nom_officiel, sigle, siege, site_officiel: https://www.ensiie.fr/
  - siren, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130002140
  - nom_officiel, sigle, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13000214000015
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=130002140
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130002140
---

## Notes

- **texte_fondateur** : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026), Légifrance refusant l'accès automatique. Décret n° 2006-805 du 5 juillet 2006, publié au Journal officiel du 7 juillet 2006 (JORFTEXT000000788862) : son article 1er ajoute l'école à la liste du décret n° 86-641 du 14 mars 1986 (abrogé en 2013), son article 2 lui transfère les moyens, biens, droits et obligations du Conservatoire national des arts et métiers affectés à l'Institut d'informatique d'entreprise. Le statut actuel est fixé par l'article D. 741-5 du code de l'éducation (LEGIARTI000054870598, en vigueur depuis le 20 septembre 2026).
- **annee_creation** : 2006, année du décret portant création de l'école, entré en vigueur le premier jour du mois suivant sa publication (article 4). L'Institut d'informatique d'entreprise, auquel elle succède, avait été créé en 1968 au Conservatoire national des arts et métiers, selon le site de l'école et le Hcéres. Sirene donne le 1er août 2006 comme début d'activité.
- **statut_juridique, tutelle** : l'article D. 741-5 qualifie l'école d'établissement public à caractère administratif associé à l'université Paris-Saclay et à l'Institut Mines-Télécom, régi par le décret n° 86-640 du 14 mars 1986. L'article 1er de ce décret (LEGIARTI000034742974, en vigueur depuis le 12 mai 2017) place les écoles relevant de l'article D. 741-5 « sous la tutelle du ministre chargé de l'enseignement supérieur ».
- **texte_fondateur, annee_creation** (seconde source) : le rapport d'évaluation du Hcéres sur l'école, dans sa présentation de l'établissement, donne le numéro et la date du décret de création et le statut d'établissement public administratif (p. 5 du PDF).
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » contient le SIREN 130002140, statut « EPA », catégorie « Ecoles et formations d'ingénieurs », programme 150. Cette catégorie a sa propre fiche (EFI) ; l'école ne figure pas sous un autre identifiant de la liste.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7384, « Autre établissement public national d'enseignement » (avis de situation, p. 1). La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
