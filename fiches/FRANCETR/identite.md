---
entite: FRANCETR
bloc: identite
nom_officiel: France Travail
sigle:
siren: 130005481
categorie_juridique: 7389
statut_juridique: Institution nationale publique dotée de la personnalité morale et de l'autonomie financière ; établissement public à caractère administratif
tutelle:
  - Ministère chargé de l'emploi
texte_fondateur: Code du travail, art. L. 5312-1 (et art. R. 5312-1 pour le statut d'établissement public à caractère administratif)
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000053606086
annee_creation: 2008
siege: Paris
site_officiel: https://www.francetravail.org
perimetre: inclus
perimetre_motif: Opérateur de l'État rattaché au programme 102 « Accès et retour à l'emploi », listé dans le jeu de données « Opérateurs – emplois des opérateurs » du PLF 2027.
rattachement:
sources:
  - nom_officiel, siren, tutelle, annee_creation, siege, site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/cb47a769-8574-403d-9130-0ad9c83c7e22
  - nom_officiel, siren, categorie_juridique, siege: https://api-avis-situation-sirene.insee.fr/identification/pdf/13000548100010
  - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=130005481
  - nom_officiel, statut_juridique, texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000053606086
  - statut_juridique: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000049816450
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/
---

## Notes

- `texte_fondateur`, `statut_juridique`, `nom_officiel` : Légifrance refusant les agents, lu dans les données ouvertes de la DILA (archive LEGI `Freemium_legi_global_20261108-140000.tar.gz`, code du travail LEGITEXT000006072050), avec vérification des mises à jour quotidiennes LEGI jusqu'au 21/12/2026 (aucune nouvelle version de ces articles) :
  - article L. 5312-1, identifiant LEGIARTI000053606086, en vigueur depuis le 1er janvier 2025 : « I. - L'opérateur France Travail est une institution nationale publique dotée de la personnalité morale et de l'autonomie financière qui a pour mission de : … ». Le nom « France Travail » résulte de la loi n° 2023-1196 du 18 décembre 2023 pour le plein emploi (cité dans la note de l'article) ; avant elle, l'article désignait « Pôle emploi » (version LEGIARTI000033856512) ;
  - article R. 5312-1, identifiant LEGIARTI000049816450, en vigueur depuis le 1er juillet 2024 : « L'opérateur France Travail est un établissement public à caractère administratif. »
- `tutelle` : aucun article du code du travail ne désigne la tutelle en ces termes ; l'annuaire de l'administration indique que France Travail « est un établissement public placé sous la tutelle du ministère chargé de l'Emploi ». L'article R. 5312-3 (LEGIARTI000049816443) prévoit que l'opérateur « rend compte au ministre chargé de l'emploi ».
- `annee_creation` : l'annuaire de l'administration indique « Créé en 2008, France travail (anciennement nommé Pôle emploi) […] est issu de la fusion de l'Agence nationale pour l'emploi (ANPE) avec les Assédic ». Sirene donne une activité depuis le 19/12/2008 : c'est la date d'immatriculation de l'unité légale, qui n'est pas reprise ici.
- `siren` : la page Annuaire des entreprises (annuaire-entreprises.data.gouv.fr/entreprise/130005481) a renvoyé une page de protection anti-robots ; elle n'a pas été contournée (règle 6). Le SIREN 130005481 se lit sur la page de l'annuaire de l'administration (« SIREN : 130005481 ») et sur l'avis de situation Sirene ; l'API Sirene donne l'unité active (`etat_administratif` = A), nature juridique 7389.
- `categorie_juridique` : avis de situation Sirene, p. 1 : « 7389 - Établissement public national à caractère administratif ».
- `siege` : annuaire de l'administration et avis de situation Sirene (p. 1-2) : Le Cinétic, 1 avenue du Docteur-Gley, 75020 Paris.
- `site_officiel` : l'annuaire de l'administration liste trois sites : https://www.francetravail.org (site institutionnel, retenu), https://www.francetravail.fr et https://www.pole-emploi.fr.
- `perimetre` : la ligne « France Travail » du jeu de données PLF 2027 (mission « Travail, emploi et administration des ministères sociaux », programme 102) donne 48 232 emplois sous plafond au PLF 2027.
- La liste des entités contient aussi `FRANCETR-2` (France Travail, issu de l'annuaire de l'administration, même identifiant d'annuaire cb47a769-8574-403d-9130-0ad9c83c7e22) : c'est la même entité ; elle relève de son propre lot.
