---
entite: VNF
bloc: identite
nom_officiel: Voies navigables de France
sigle: VNF
siren: 130017791
categorie_juridique: 7389
statut_juridique: Établissement public de l'État à caractère administratif
tutelle:
  - Ministre chargé des transports
texte_fondateur: Code des transports, art. L. 4311-1 (statut et missions) et R. 4311-1 (tutelle)
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000025198576
annee_creation: 1991
siege: Béthune
site_officiel: https://www.vnf.fr/vnf/
perimetre: inclus
perimetre_motif: L'article L. 4311-1 du code des transports qualifie Voies navigables de France d'établissement public de l'État à caractère administratif.
rattachement:
sources:
  - nom_officiel, statut_juridique, texte_fondateur, perimetre: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000025198576
  - nom_officiel, statut_juridique, tutelle: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000027233293
  - nom_officiel, sigle, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/6752ec99-dbb0-4085-afad-e3d6b83fc58d
  - siren, sigle, categorie_juridique, siege: https://recherche-entreprises.api.gouv.fr/search?q=130017791
  - siren, sigle, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/130017791
  - siren, sigle, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13001779100018
  - annee_creation, siege: https://www.vnf.fr/vnf/accueil/qui-sommes-nous-vnf/etablissement/
  - annee_creation: https://www.vnf.fr/vnf/accueil/qui-sommes-nous-vnf/etablissement/histoire/
---

## Notes

- texte_fondateur, statut_juridique et tutelle : lu dans les données ouvertes de la DILA, archive Freemium_legi_global_20261108-140000.tar.gz, code des transports (LEGITEXT000023086525). Article L. 4311-1 (LEGIARTI000025198576, en vigueur depuis le 1er janvier 2013) : « L'établissement public de l'Etat à caractère administratif dénommé " Voies navigables de France " […] ». Article R. 4311-1 (LEGIARTI000027233293, en vigueur depuis le 28 mars 2013, issu du décret n° 2013-253 du 25 mars 2013) : « Voies navigables de France est un établissement public administratif placé sous la tutelle du ministre chargé des transports. »
- Avant le 1er janvier 2013, la version antérieure de l'article L. 4311-1 (LEGIARTI000023083113) qualifiait VNF d'établissement public de l'État à caractère industriel et commercial. Le changement de statut résulte de la loi n° 2012-77 du 24 janvier 2012 relative à Voies navigables de France, citée dans les données LEGI (note de l'article R. 4312-1) ; le site de VNF indique aussi « Depuis la loi du 24 janvier 2012, VNF est un EPA ».
- annee_creation : le site de VNF indique « Voies navigables de France (VNF) a été créé en 1991 » (page « L'établissement ») et « En 1991, l'État crée Voies navigables de France, qui reprend les missions de l'ONN » (page « Histoire »). Les données LEGI rattachent l'article L. 4311-1 à l'article 124 de la loi n° 90-1168 du 29 décembre 1990 (lien de concordance), texte que je n'ai pas lu. Sirene donne le 1er janvier 2013 comme date de création de l'unité légale actuelle (SIREN 130017791) : c'est la date du passage au statut d'établissement public administratif. L'ancien établissement industriel et commercial (SIREN 552017303, catégorie 4110) figure dans Sirene comme cessé.
- siren, categorie_juridique et siege : l'avis de situation Sirene du siège (SIRET 13001779100018), page 1, donne la catégorie 7389 « Établissement public national à caractère administratif », une unité active depuis le 01/01/2013 et l'adresse du siège à Béthune. La page de l'Annuaire des entreprises a été formée avec le SIREN lu dans l'API ; elle m'a renvoyé une page de vérification anti-robot, que je n'ai pas contournée.
- La liste des entités contient aussi `VNF-2` (« Voies navigables de France », tirée de l'annuaire de l'administration, id_source 6752ec99-dbb0-4085-afad-e3d6b83fc58d) : c'est la même entité que celle de cette fiche, qui vient du jaune « Opérateurs » du PLF 2027.
