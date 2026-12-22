---
entite: INCA
bloc: identite
nom_officiel: Institut national du cancer
sigle: INCa
siren: 187512777
categorie_juridique: 7410
statut_juridique: Groupement d'intérêt public
tutelle:
  - Ministre chargé de la santé
  - Ministre chargé de la recherche
texte_fondateur: Code de la santé publique, art. L. 1415-2 à L. 1415-7 (issus de l'article 33 de la loi n° 2004-806 du 9 août 2004 relative à la politique de santé publique) et art. D. 1415-1-1 à D. 1415-1-10
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000041397992
annee_creation: 2004
siege: Boulogne-Billancourt
site_officiel: https://www.cancer.fr/
perimetre: inclus
perimetre_motif: Opérateur de l'État rattaché au programme 204 « Prévention, sécurité sanitaire et offre de soins » (programme annexe 172), listé parmi les opérateurs du PLF 2027.
rattachement:
sources:
  - nom_officiel, sigle, siege, site_officiel, annee_creation: https://lannuaire.service-public.gouv.fr/gouvernement/6ea4f4e1-2258-4df7-981c-588d02326211
  - nom_officiel, sigle, siege, site_officiel: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=search(nom,%22Institut%20national%20du%20cancer%22)
  - siren, sigle, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=187512777
  - siren, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/187512777
  - siren, sigle, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/18751277700041
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000041397992
  - nom_officiel, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051829250
  - texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000042795478
  - tutelle, annee_creation, statut_juridique: https://www.senat.fr/rap/r25-857/r25-8571.pdf
  - annee_creation: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000000787078
  - nom_officiel, sigle, statut_juridique, siege: https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000055273168
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-liste-d-operateurs-par-programme-et-ministere/
---

## Notes

- **Textes lus dans les données ouvertes de la DILA** (Légifrance refuse l'accès automatique) :
  - archive LEGI `Freemium_legi_global_20261108-140000.tar.gz`, code de la santé publique (LEGITEXT000006072665), versions en vigueur, sans nouvelle version de ces articles dans les mises à jour quotidiennes LEGI jusqu'au 21/12/2026 :
    - art. L. 1415-3 (LEGIARTI000041397992, en vigueur depuis le 28/12/2019) : « L'Institut national du cancer est constitué, sans limitation de durée, sous la forme d'un groupement d'intérêt public constitué entre l'Etat et des personnes morales publiques et privées intervenant dans le domaine de la santé et de la recherche sur le cancer. » ;
    - art. L. 1415-2 (LEGIARTI000051829250, en vigueur depuis le 02/07/2025, modifié par la loi n° 2025-596 du 30 juin 2025) : missions de l'Institut. Sa première version (LEGIARTI000006687008, en vigueur à partir du 11/08/2004) porte le lien de création « Loi n° 2004-806 du 9 août 2004 - art. 33 », texte JORFTEXT000000787078 : c'est cet identifiant qui forme le lien donné pour `annee_creation` ;
    - art. D. 1415-1-1 (LEGIARTI000042795478, en vigueur depuis le 25/12/2020) : « La convention constitutive de l'Institut national du cancer est approuvée par arrêté des ministres chargés du budget, de la recherche et de la santé. » Les articles D. 1415-1-2 à D. 1415-1-10 suivent (personnalité morale, mandats, emprunts, comptabilité, agrément).
  - archive JORF quotidienne `JORF_20261217-012844.tar.gz` : arrêté du 10 décembre 2026 portant approbation de la modification de la convention constitutive du groupement d'intérêt public « Institut national du cancer » (JORFTEXT000055273168, NOR SFHP2629593A, publié le 17/12/2026), signé pour la ministre chargée de la santé, le ministre de l'action et des comptes publics et le ministre chargé de la recherche. La convention annexée indique : « Le groupement d'intérêt public est dénommé « Institut national du cancer » », « Il est constitué entre : 1. L'Etat, représenté par les ministres chargés de la santé et de la recherche » (suivent la CNAM, la CCMSA, l'INSERM, le CNRS et d'autres membres), et « Le siège de l'Institut est situé 30, cours de l'Ile-Seguin, 92100 Boulogne-Billancourt ».
- **tutelle** : rapport d'information du Sénat n° 857 (session extraordinaire 2025-2026), fait au nom de la commission des finances sur l'Institut national du cancer, enregistré le 7 juillet 2026, page 12 : « Si aucun texte ne le formule expressément, l'INCa est placé sous la tutelle conjointe des ministères de la santé et de la recherche. » La page 14 précise que cette tutelle est exercée prioritairement par le ministère de la santé (direction générale de la santé), avec la direction générale de la recherche et de l'innovation pour le ministère de la recherche, et qu'elle s'exerce par un contrat d'objectifs et de performance. Le même rapport (page 5) indique que l'INCa a été « Créé en 2004 » et (page 49) qu'il l'a été « sous la forme d'un groupement d'intérêt public ». Les textes lus, eux, n'emploient pas le mot « tutelle » : la convention constitutive (arrêté du 10 décembre 2026) désigne l'État, membre du groupement, comme « représenté par les ministres chargés de la santé et de la recherche », et les articles D. 1415-1-1, D. 1415-1-2 et D. 1415-1-5 soumettent la convention, ses modifications et les emprunts à l'approbation des ministres chargés du budget, de la recherche et de la santé. L'article L. 1415-4 précise qu'il n'est pas nommé de commissaire du Gouvernement auprès de l'Institut. Les données du PLF 2027 rattachent l'opérateur au ministère « Santé, familles, autonomie et personnes handicapées » (programme 204), avec le programme 172 (recherche) en annexe. La page « notre organisation » du site cancer.fr, signalée en relecture, n'a pas pu être ouverte le 22/12/2026 (site en maintenance, erreur 404) ; elle n'est donc pas citée.
- **annee_creation** : l'Institut est créé par l'article 33 de la loi du 9 août 2004 ; l'annuaire de l'administration écrit aussi « Créée par la loi de santé publique du 9 août 2004 ». Le groupement a été constitué ensuite : sa convention constitutive a été approuvée par l'arrêté du 22 juin 2005 (JORFTEXT000000261090, NOR SANP0521840A, lu dans l'archive `Freemium_jorf_global_20261108-140000.tar.gz`), et l'article D. 1415-1-2 lui donne la personnalité morale à compter de la publication de cet arrêté. Sirene donne le 24/06/2005 comme date de création de l'unité légale.
- **siege** : l'annuaire de l'administration indique encore le 52, avenue André-Morizet à Boulogne-Billancourt. La convention modifiée en 2026 et Sirene donnent le 30, cours de l'Ile-Seguin, même commune ; l'avis de situation Sirene (page 1) indique pour cet établissement siège « Etablissement actif à partir du 01/01/2027 ».
- **siren, categorie_juridique** : l'avis de situation Sirene (page 1) donne « 7410 - Groupement d'intérêt public (GIP) », le SIREN 187 512 777 et le sigle INCA ; l'API Recherche d'entreprises donne `nature_juridique` 7410 et `etat_administratif` A. L'adresse de l'Annuaire des entreprises est formée avec le SIREN lu dans l'API ; elle m'a été refusée par une protection anti-robots, que je n'ai pas contournée.
- **site_officiel** : adresse donnée par l'annuaire de l'administration. Le 22/12/2026, la page d'accueil de www.cancer.fr affichait « Site en maintenance - Institut National du Cancer ».
