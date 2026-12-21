---
entite: MIN-PREMIE
bloc: identite
nom_officiel: Premier ministre
sigle:
siren: 110001013
categorie_juridique: 7111
statut_juridique: Autorité constitutionnelle
tutelle: aucun
texte_fondateur: Constitution du 4 octobre 1958, titre III « Le Gouvernement », art. 20 à 23
texte_fondateur_url: https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000571356#LEGISCTA000006095823
annee_creation:
siege: Paris
site_officiel: https://www.info.gouv.fr
perimetre: inclus
perimetre_motif: Pouvoir public constitutionnel (Constitution du 4 octobre 1958, art. 21), recensé par l'annuaire de l'administration (fiche modifiée le 19 mars 2026) et unité active dans Sirene ; les pouvoirs publics constitutionnels sont dans la carte (AGENT.md).
rattachement:
sources:
  - nom_officiel, siren, siege, site_officiel, texte_fondateur, perimetre: https://lannuaire.service-public.gouv.fr/gouvernement/a515667c-6dc0-4544-a1a8-2cf13d7da23b
  - nom_officiel, siren, texte_fondateur: https://api-lannuaire.service-public.fr/api/explore/v2.1/catalog/datasets/api-lannuaire-administration/records?where=id%3D%22a515667c-6dc0-4544-a1a8-2cf13d7da23b%22&limit=1
  - siren, categorie_juridique, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/110001013
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=110001013
  - categorie_juridique, statut_juridique: https://www.insee.fr/fr/statistiques/fichier/2028129/cj_septembre_2022.xls
  - texte_fondateur, perimetre: https://www.conseil-constitutionnel.fr/le-bloc-de-constitutionnalite/texte-integral-de-la-constitution-du-4-octobre-1958-en-vigueur
---

## Notes

- **siren, categorie_juridique** : l'API Recherche d'entreprises donne, pour le SIREN 110001013, « GOUVERNEMENT PREMIER MINISTRE », nature juridique 7111, unité active (`etat_administratif` = A), siège à l'hôtel Matignon, 57 rue de Varenne, 75007 Paris. La page de l'annuaire de l'administration affiche le même SIREN (110001013). Les ministres délégués auprès du Premier ministre ont leurs propres SIREN (par exemple 110007093 et 130023310), non repris ici. La page annuaire-entreprises.data.gouv.fr/entreprise/110001013 renvoie une protection anti-robot aux agents : je ne l'ai pas contournée ; son adresse, formée avec le SIREN lu dans l'API, est citée pour le relecteur humain à côté de l'API (AGENT.md, règle 4).
- **statut_juridique** : dans la nomenclature des catégories juridiques de l'INSEE (fichier `cj_septembre_2022.xls`, publié sur https://www.insee.fr/fr/information/2028129), le code 7111 est « Autorité constitutionnelle », au niveau II 71 « Administration de l'état ». L'annuaire de l'administration, lui, classe l'entité en `type_organisme` « Administration centrale (ou Ministère) » ; j'ai retenu la catégorie de Sirene, qui correspond au fondement constitutionnel ci-dessous.
- **tutelle : aucun**. Le Premier ministre est un pouvoir public constitutionnel : selon l'article 21 de la Constitution, « Le Premier ministre dirige l'action du Gouvernement » ; il n'est placé sous la tutelle d'aucun ministère. Dans l'enregistrement de données ouvertes de l'annuaire, sa hiérarchie ne compte que des liens « Service Fils » (30), aucun service parent (secrétariat général du Gouvernement, SGDSN, DILA, SGAE, etc.).
- **texte_fondateur** : l'annuaire de l'administration cite, sous « Textes de loi et références », « Rôle et compétences du Gouvernement et du Premier ministre », avec le lien https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000571356#LEGISCTA000006095823, repris tel quel dans `texte_fondateur_url`. Légifrance refuse l'accès automatique (403). Lu dans les données ouvertes de la DILA : archive `Freemium_jorf_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/JORF/), fichiers `texte/version/JORF/TEXT/00/00/00/57/13/JORFTEXT000000571356.xml` et `texte/struct/…/JORFTEXT000000571356.xml` : identifiant JORFTEXT000000571356, intitulé « Constitution du 4 octobre 1958 », nature CONSTITUTION, datée du 4 octobre 1958, publiée au JORF du 5 octobre 1958. Dans cette archive, le bloc d'articles commençant à l'article 20 (JORFARTI000002068488) n'a que des mots-clés (« GOUVERNEMENT », « PREMIER MINISTRE »…) et un contenu vide : j'ai donc lu le texte des articles 20 à 23 (titre III, « Le Gouvernement ») sur la page du Conseil constitutionnel citée dans les sources. Article 21 : « Le Premier ministre dirige l'action du Gouvernement. Il est responsable de la défense nationale. Il assure l'exécution des lois. Sous réserve des dispositions de l'article 13, il exerce le pouvoir réglementaire et nomme aux emplois civils et militaires. […] » L'annuaire cite aussi le décret de nomination du Premier ministre (JORFTEXT000052380519) et le décret relatif à la composition du Gouvernement (JORFTEXT000052382035), que je n'ai pas lus : ils concernent les personnes nommées, pas le statut de l'entité.
- **annee_creation** : laissé vide. La Constitution du 4 octobre 1958 définit la fonction actuelle de Premier ministre, mais je n'ai pas lu de source officielle qui dise si cette fonction a été créée en 1958 ou si le titre existait auparavant : je ne retiens donc pas 1958 comme année de création. Sirene donne le 8 janvier 1959 comme date de création de l'unité légale et l'annuaire le 30 juin 2008 comme date de création de sa fiche : ce ne sont pas des dates de création de l'entité.
- **site_officiel** : l'annuaire donne un seul site, https://www.info.gouv.fr.
- **siege** : hôtel Matignon, 57 rue de Varenne, 75007 Paris (annuaire et Sirene) ; adresse postale 75700 Paris SP 07 (annuaire).
