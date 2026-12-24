---
entite: UNIVERSI-13
bloc: identite
nom_officiel: Université de Strasbourg
sigle:
siren: 130005457
categorie_juridique: 7383
statut_juridique: Établissement public à caractère scientifique, culturel et professionnel (EPSCP), sous statut d'université
tutelle: introuvable
texte_fondateur: Décret n° 2008-787 du 18 août 2008 portant création de l'université de Strasbourg, art. 1
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000019342384
annee_creation: 2008
siege: Strasbourg
site_officiel: https://www.unistra.fr
perimetre: inclus
perimetre_motif: Établissement public national d'enseignement supérieur, inscrit parmi les universités à l'article D. 711-1 du code de l'éducation (I, 68°, « Strasbourg ») et parmi les opérateurs de l'État du PLF 2027 (programme 150).
rattachement:
sources:
  - nom_officiel, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/8d43f65b-9236-4938-bfa5-1c5c5049b33d
  - nom_officiel, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%228d43f65b-9236-4938-bfa5-1c5c5049b33d%22&limit=1
  - nom_officiel, statut_juridique, texte_fondateur, annee_creation, siege: https://www.unistra.fr/sites/default/files/2025-05/Statuts_Unistra_CA_14.03.2023.pdf
  - nom_officiel, statut_juridique, texte_fondateur, annee_creation: https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000019342384
  - statut_juridique, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
  - siren: https://annuaire-entreprises.data.gouv.fr/entreprise/130005457
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=130005457
  - siren, categorie_juridique: https://api-avis-situation-sirene.insee.fr/identification/pdf/13000545700010
  - perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?where=siren%3D130005457
---

## Notes

- Légifrance refuse l'accès automatique : textes lus dans les données ouvertes de la DILA (bases LEGI et JORF, état au 8 novembre 2026).
- **texte_fondateur** : décret n° 2008-787 du 18 août 2008 portant création de l'université de Strasbourg (JORFTEXT000019341825, JO du 20 août 2008 ; version consolidée LEGITEXT000019342379), article 1 (LEGIARTI000019342384, en vigueur depuis le 21 août 2008) : « L'université de Strasbourg est un établissement public à caractère scientifique, culturel et professionnel […] ».
- **annee_creation** : 2008, année du décret ; les statuts de l'université (art. 1, p. 3 du PDF) disent : « Par décret n° 2008-787 du 18 août 2008 a été créée l'Université de Strasbourg ». L'article 2 du décret (LEGIARTI000019342386), qui lui confie les activités des universités Strasbourg-I, Strasbourg-II et Strasbourg-III « qu'elle regroupe », est en vigueur depuis le 1er janvier 2009 ; la page « 500 ans d'histoire » du site de l'université date la fusion de 2009.
- **statut_juridique** : décret n° 2008-787, art. 1, statuts de l'université, art. 1, et code de l'éducation, art. D. 711-1 (LEGIARTI000051247194, en vigueur depuis le 1er mars 2025), qui applique « le statut d'université » aux EPSCP qu'il énumère, dont Strasbourg (I, 68°).
- **siege** : statuts, art. 1 (p. 3 du PDF) ; l'annuaire et Sirene donnent la même commune.
- **sigle** : laissé vide, ni l'annuaire ni Sirene n'en donnent.
- **tutelle : introuvable.** Les textes lus (décret n° 2008-787 ; statuts de l'université ; code de l'éducation, art. D. 711-1) ne désignent pas d'autorité de tutelle de l'université, et sa page de l'annuaire de l'administration n'en indique pas. Le PLF 2027 donne un rattachement budgétaire au ministère « Enseignement supérieur, recherche et espace », qui n'est pas repris ici comme une tutelle.
- **siren, categorie_juridique** : unité active dans Sirene, catégorie 7383, « Établissement public national à caractère scientifique culturel et professionnel ». Sirene indique une entreprise active depuis le 18 août 2008, date du décret. La page de l'Annuaire des entreprises, qui refuse l'accès automatique, n'a pas été ouverte : les valeurs ont été lues dans l'API Recherche d'entreprises et dans l'avis de situation.
- **perimetre** : le jeu de données « PLF 2027 - Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr) contient le SIREN 130005457, sous le libellé « UNIVERSITE DE STRASBOURG », statut « EPSCP », catégorie « Universités et assimilés », programme 150. La catégorie a sa propre fiche (UNIVERSI) ; l'établissement ne figure pas sous un autre identifiant de la liste.
