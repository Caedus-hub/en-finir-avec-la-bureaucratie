---
entite: BANQUEFR
bloc: identite
nom_officiel: Banque de France
sigle: BDF
siren: 572104891
categorie_juridique: 4160
statut_juridique: Institution dont le capital appartient à l'État
tutelle: aucun
texte_fondateur: Code monétaire et financier, art. L. 142-1
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006645662
annee_creation: 1800
siege: Paris
site_officiel: https://www.banque-france.fr
perimetre: inclus
perimetre_motif: Institution dont le capital appartient à l'État et qui fait partie intégrante du Système européen de banques centrales (code monétaire et financier, art. L. 141-1 et L. 142-1).
rattachement:
sources:
  - nom_officiel, sigle, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/57210489100013
  - siren, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=572104891
  - statut_juridique, texte_fondateur, perimetre: https://www.banque-france.fr/system/files/2023-08/banque_de_france_espace_declarants_code-monetaire-et-financier-statut-banque-de-france.pdf
  - nom_officiel, annee_creation, siege, site_officiel: https://lannuaire.service-public.gouv.fr/institutions-juridictions/15c373bd-3034-4296-a990-533d0238a6ab
  - annee_creation: https://www.banque-france.fr/en/banque-de-france/independent-trusted-institution
  - statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006645662
---

## Notes

- siren, categorie_juridique, sigle : avis de situation Sirene daté du 24/12/2026 (p. 1), catégorie « 4160 - Institution Banque de France ».
- statut_juridique, texte_fondateur : article L. 142-1 du code monétaire et financier (LEGIARTI000006645662, en vigueur depuis le 01/01/2001), lu dans les données ouvertes de la DILA (LEGI, archive Freemium_legi_global_20261108-140000.tar.gz) : « La Banque de France est une institution dont le capital appartient à l'Etat. » L'extrait du code publié par la Banque (mis à jour en août 2008, page 4 du PDF) donne la même rédaction.
- texte_fondateur : le texte retenu est celui qui fixe le statut, et non l'acte de 1800.
- annee_creation : l'annuaire de l'administration indique « Créée en 1800 » ; le site de la Banque donne le 18 janvier 1800. La date du 01/01/1957 portée par Sirene n'est pas une date de création et n'est pas reprise.
- tutelle : aucun. L'article L. 141-1 (page 1 du même PDF) prévoit que, pour les missions relevant du Système européen de banques centrales, la Banque ne peut ni solliciter ni accepter d'instructions du Gouvernement. Aucune tutelle ministérielle n'est désignée dans ce PDF ni dans la fiche de l'annuaire. Le guide de contribution du projet classe la Banque de France avec les institutions à noter « aucun ».
