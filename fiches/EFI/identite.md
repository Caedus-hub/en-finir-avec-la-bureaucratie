---
entite: EFI
bloc: identite
nom_officiel: Ecoles et formations d'ingénieurs
sigle:
siren: aucun
categorie_juridique: aucun
statut_juridique: Catégorie d'opérateurs regroupant 31 établissements publics à caractère scientifique, culturel et professionnel (EPSCP), un établissement public administratif (EPA) et une association
tutelle: aucun
texte_fondateur: Code de l'éducation, art. L. 711-2 et L. 715-1 (types d'EPSCP, écoles et instituts extérieurs aux universités) et art. D. 711-1, D. 711-2 et D. 711-3 (classification des EPSCP)
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000027747933
annee_creation:
siege:
site_officiel: aucun
perimetre: categorie
perimetre_motif: La ligne « Ecoles et formations d'ingénieurs » du jaune « Opérateurs de l'État » du PLF 2027 regroupe 33 opérateurs distincts (31 EPSCP, 1 EPA, 1 association), tous rattachés au programme 150 « Formations supérieures et recherche universitaire ».
rattachement:
sources:
  - nom_officiel, statut_juridique, perimetre: https://data.economie.gouv.fr/explore/assets/plf-2027-liste-d-operateurs-par-programme-et-ministere/view/?refine=nom_categorie%3AEcoles+et+formations+d%27ing%C3%A9nieurs
  - nom_officiel, perimetre: https://data.economie.gouv.fr/explore/assets/plf-2027-operateurs-emplois-des-operateurs/view/?refine=categorie_d_operateur%3AEcoles+et+formations+d%27ing%C3%A9nieurs
  - nom_officiel, statut_juridique, perimetre: https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/plf-2027-liste-d-operateurs-par-programme-et-ministere/records?refine=nom_categorie:Ecoles%20et%20formations%20d%27ing%C3%A9nieurs&limit=100
  - texte_fondateur, statut_juridique: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000027747933
  - texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000027748055
  - texte_fondateur, statut_juridique: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054870622
  - texte_fondateur, statut_juridique: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000052219585
  - texte_fondateur, statut_juridique: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051247194
---

## Notes

- **perimetre : categorie.** Dans le jeu de données « PLF 2027 – Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr, champ `nom_categorie` = « Ecoles et formations d'ingénieurs »), la ligne regroupe 33 opérateurs : 31 de statut « EPSCP », 1 « EPA » (École nationale supérieure d'informatique pour l'industrie et l'entreprise) et 1 « Association » (Institut d'optique théorique et appliquée). Tous relèvent du programme 150 « Formations supérieures et recherche universitaire » (mission « Recherche et enseignement supérieur ») et du ministère « Enseignement supérieur, recherche et espace ». Le jeu de données « PLF 2027 – Emplois des opérateurs » donne la même catégorie au niveau agrégé (`categorie_d_operateur` = « Ecoles et formations d'ingénieurs », programme 150 : 9 964 emplois sous plafond au PLF 2027). La plupart de ces établissements figurent aussi sous leur propre identifiant dans `data/entites.json` (vague 4, dernière colonne du tableau) : ils auront leur propre fiche, et `rattachement` est laissé vide.
- **nom_officiel** : intitulé de la catégorie dans le jaune « Opérateurs de l'État » du PLF 2027 (jeux de données ci-dessus). Ce n'est pas le nom d'une personne morale.
- **siren : aucun, categorie_juridique : aucun.** La catégorie n'a pas de personnalité morale propre : chaque établissement est une personne morale distincte, avec son propre SIREN (tableau ci-dessous).
- **statut_juridique** : décompte des statuts donnés par la liste du PLF 2027. Le classement des 31 EPSCP se lit dans le code de l'éducation. L'art. L. 711-2 distingue « 1° Les universités auxquelles sont assimilés les instituts nationaux polytechniques ; 2° Les écoles et instituts extérieurs aux universités ; 3° Les écoles normales supérieures, les écoles françaises à l'étranger et les grands établissements […] » et renvoie à un décret pour « la liste et la classification ». Selon cette classification :
  - 26 établissements de la liste sont cités à l'art. D. 711-2 (« statut d'institut et d'école extérieurs aux universités fixé par les articles L. 715-1, L. 715-2 et L. 715-3 ») ;
  - 4 sont cités à l'art. D. 711-3 (« statut de grand établissement fixé par l'article L. 717-1 ») : CentraleSupélec, École nationale supérieure d'arts et métiers, Institut polytechnique de Bordeaux, Institut polytechnique de Grenoble ;
  - l'Institut national polytechnique de Toulouse est cité à l'art. D. 711-1, « II. - Instituts nationaux polytechniques : 1° Toulouse », sous le statut d'université.
  Je n'ai pas lu les textes propres à l'ENSIIE (EPA) ni à l'Institut d'optique (association), et ne les cite donc pas.
- **Écarts entre le PLF et Sirene** : l'ENSIIE (130002140) et l'École nationale supérieure de chimie de Rennes (193500774) ont la nature juridique 7384 dans Sirene ; les 30 autres EPSCP de la liste ont la nature 7383 (« établissement public national à caractère scientifique, culturel et professionnel »). L'École nationale supérieure de chimie de Rennes est pourtant classée EPSCP par le PLF 2027 et citée à l'art. D. 711-2 (20°) ; l'art. D. 715-10 (LEGIARTI000054870605) cite pour elle le « décret n° 2026-878 du 17 septembre 2026 relatif à l'Ecole nationale supérieure de chimie de Rennes ». L'Institut d'optique (784616989) a la nature juridique 9230 dans Sirene (nom Sirene : « INSTITUT D OPTIQUE »).
- **texte_fondateur** : la catégorie n'a pas d'acte de création. Les textes retenus sont ceux qui fixent le cadre commun : L. 711-2 (types d'EPSCP), L. 715-1 (organisation des « instituts et écoles », « dans des conditions fixées par décret en Conseil d'Etat ») et la classification des art. D. 711-1 à D. 711-3. Les décrets propres à une partie des établissements sont cités aux art. D. 715-1, D. 715-10 et D. 717-1 ; ils sont à reprendre dans la fiche de chaque établissement.
- Textes lus dans les données ouvertes de la DILA : archive `Freemium_legi_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/LEGI/), texte LEGITEXT000006071191, intitulé « Code de l'éducation ». Articles en vigueur utilisés : L. 711-2 (LEGIARTI000027747933, version du 24/07/2013), L. 711-7 (LEGIARTI000006525333, version du 11/08/2007), L. 715-1 (LEGIARTI000027748055, version du 24/07/2013), D. 711-1 (LEGIARTI000051247194, version du 01/03/2025), D. 711-2 (LEGIARTI000054870622, version du 20/09/2026), D. 711-3 (LEGIARTI000052219585, version du 10/09/2025), D. 715-10 (LEGIARTI000054870605, version du 20/09/2026), D. 717-1 (LEGIARTI000052219591, version du 10/09/2025). J'ai aussi parcouru les archives quotidiennes LEGI du 08/11/2026 au 21/12/2026 (`LEGI_20261108-210452` à `LEGI_20261221-220843`) : aucune n'y crée de nouvelle version de ces articles. Légifrance refuse l'accès automatique (403) : les liens Légifrance sont formés avec ces identifiants.
- **tutelle : aucun.** La catégorie est un regroupement budgétaire sans personnalité morale : elle n'a pas de tutelle propre. La tutelle de chaque établissement est à établir dans sa fiche. Ce qui se lit dans les sources : la liste du PLF 2027 rattache les 33 opérateurs, pour le budget, au ministère « Enseignement supérieur, recherche et espace » (programme 150) ; l'art. L. 711-7 du code de l'éducation prévoit que les statuts des EPSCP « sont transmis au ministre chargé de l'enseignement supérieur », ce qui ne concerne ni l'ENSIIE (EPA) ni l'Institut d'optique (association) ; l'art. D. 717-1 vise les « grands établissements placés sous la tutelle du ministre chargé de l'enseignement supérieur », dont seulement trois établissements de la liste (École nationale supérieure d'arts et métiers, Institut polytechnique de Grenoble, Institut polytechnique de Bordeaux). Pour l'ENSIIE et l'Institut d'optique, je n'ai lu aucun texte qui fixe une tutelle.
- **annee_creation** : laissée vide. Une catégorie budgétaire n'a pas d'année de création, et chaque établissement a la sienne. Les dates de création données par Sirene sont des dates d'immatriculation : je ne les reprends pas.
- **siege** : laissé vide. Chaque établissement a son siège (commune du siège Sirene dans le tableau).
- **site_officiel : aucun.** La catégorie n'a pas de site propre ; chaque établissement a le sien.
- **sigle** : vide, aucun sigle n'est donné pour la catégorie dans le PLF.

### Établissements de la catégorie (PLF 2027) et leur SIREN

Libellé, statut et SIREN tels que donnés par la liste du PLF 2027. Chaque SIREN a été vérifié le 22/12/2026 sur https://recherche-entreprises.api.gouv.fr/search?q=<SIREN> (nom, commune du siège, nature juridique, état) ; les 33 unités sont actives. Fiche lisible de chacune : https://annuaire-entreprises.data.gouv.fr/entreprise/<SIREN>. La colonne « Classement » renvoie aux art. D. 711-1 à D. 711-3 du code de l'éducation ; la correspondance entre libellé du PLF et libellé du code se fait sur le nom. La dernière colonne donne l'identifiant de `data/entites.json` dont le nom correspond, sans vérification de fond ; pour Tarbes, deux lignes portent un nom proche (« Université de technologie -Tarbes - Occitanie Pyrénées », « Ecole nationale d'ingénieurs de Tarbes ») et je ne tranche pas ; pour l'Institut national polytechnique de Bretagne, je n'ai trouvé aucune ligne de nom correspondant.

| Libellé PLF 2027 | Statut (PLF) | SIREN | Sirene : nom (commune du siège), nature juridique, état | Classement (code de l'éducation) | Identifiant voisin dans `data/entites.json` |
|---|---|---|---|---|---|
| CENTRALE LILLE INSTITUT | EPSCP | 195903497 | CENTRALE LILLE INSTITUT (VILLENEUVE D'ASCQ), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | CLI |
| CENTRALESUPELEC | EPSCP | 130020761 | CENTRALESUPELEC (GIF-SUR-YVETTE), 7383, active | D. 711-3 (grand établissement) | CENTRALE |
| CLERMONT AUVERGNE INP | EPSCP | 130021918 | CLERMONT AUVERGNE INP (AUBIERE), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | CA-INP |
| ECOLE CENTRALE DE LYON | EPSCP | 196901870 | ECOLE CENTRALE DE LYON (ECL) (ECULLY), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | ECL |
| ECOLE CENTRALE DE MARSEILLE | EPSCP | 191333400 | ECOLE CENTRALE DE MARSEILLE (CENTRALE MARSEILLE) (MARSEILLE), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | ECM |
| ECOLE CENTRALE DE NANTES | EPSCP | 194401006 | ECOLE CENTRALE DE NANTES (NANTES), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | ECN |
| ECOLE NATIONALE SUPERIEURE D' INFORMATIQUE POUR L' INDUSTRIE ET L' ENTREPRISE | EPA | 130002140 | ECOLE NATIONALE SUPERIEURE D'INFORMATIQUE POUR L'INDUSTRIE ET L'ENTREPRISE (ENSIIE) (EVRY-COURCOURONNES), 7384, active | non EPSCP | ENSII-ENTREPRISE |
| ECOLE NATIONALE SUPERIEURE DE CHIMIE DE MONTPELLIER | EPSCP | 193401122 | ECOLE NATIONALE SUPERIEURE DE CHIMIE DE MONTPELLIER (MONTPELLIER), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | ENSC-MONTPELLIER |
| ECOLE NATIONALE SUPERIEURE DE CHIMIE DE PARIS | EPSCP | 130021421 | ECOLE NATIONALE SUPERIEURE DE CHIMIE DE PARIS (PARIS), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | ENSCP |
| ECOLE NATIONALE SUPERIEURE DE CHIMIE DE RENNES | EPSCP | 193500774 | ECOLE NATIONALE SUPERIEURE DE CHIMIE (ENSCR) (RENNES), 7384, active | D. 711-2 (école ou institut extérieur aux universités) | ENSC-RENNES |
| ECOLE NATIONALE SUPERIEURE DE L'ELECTRONIQUE ET DE SES APPLICATIONS | EPSCP | 199513763 | ECOLE NATIONALE SUPERIEURE DE L'ELECTRONIQUE ET DE SES APPLICATIONS (ENSEA) (CERGY), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | ENSESA-CERGY |
| ECOLE NATIONALE SUPERIEURE DE MECANIQUE ET DES MICROTECHNIQUES | EPSCP | 192500825 | ECOLE NATIONALE SUPERIEURE DE MECANIQUE ET DES MICROTECHNIQUES (ENSMM) (BESANCON), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | SUPMICROTECHENSMM |
| ECOLE NATIONALE SUPERIEURE DES ARTS ET INDUSTRIES TEXTILES | EPSCP | 195903380 | ECOLE NATIONALE SUPERIEURE DES ARTS ET INDUSTRIES TEXTILES (ENSAIT) (ROUBAIX), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | ENSAI-TEXTILES |
| ECOLE NATIONALE SUPERIEURE DES ARTS ET METIERS (ENSAM) | EPSCP | 197534720 | ECOLE NATIONALE SUPERIEURE D'ARTS ET METIERS (ENSAM) (ENSAM) (PARIS), 7383, active | D. 711-3 (grand établissement) | AMENS |
| ECOLE NATIONALE SUPERIEURE INGENIEURS DE CAEN | EPSCP | 191417203 | ECOLE NATIONALE SUPERIEURE D'INGENIEURS DE CAEN (ENSICAEN) (CAEN), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | ENSI-CAEN |
| ECOLE NATIONALE SUPERIEURE MECANIQUE ET AEROTECHNIQUE | EPSCP | 198600736 | ECOLE NATIONALE SUPERIEURE DE MECANIQUE ET D'AEROTECHNIQUE DE POITIERS (ENSMA) (CHASSENEUIL-DU-POITOU), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | ENSMA-POITIERS |
| INSTITUT D OPTIQUE THEORIQUE APPLIQUEE | Association | 784616989 | INSTITUT D OPTIQUE (PALAISEAU), 9230, active | non EPSCP | IOT-APPLIQUEE |
| INSTITUT NATIONAL DES SCIENCES APPLIQUEES CENTRE VAL DE LOIRE | EPSCP | 130018336 | INSTITUT NATIONAL DES SCIENCES APPLIQUEES CENTRE VAL DE LOIRE (INSA) (BOURGES), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | INSACV-LOIRE |
| INSTITUT NATIONAL DES SCIENCES APPLIQUEES HAUTS-DE-FRANCE | EPSCP | 130025752 | INSTITUT NATIONAL DES SCIENCES APPLIQUEES HAUTS-DE-FRANCE (AULNOY-LEZ-VALENCIENNES), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | INSAH-FRANCE |
| INSTITUT NATIONAL DES SCIENCES APPLIQUEES LYON | EPSCP | 196901920 | INSTITUT NATIONAL DES SCIENCES APPLIQUEES DE LYON (INSA) (VILLEURBANNE), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | INSA-LYON |
| INSTITUT NATIONAL DES SCIENCES APPLIQUEES RENNES | EPSCP | 193500972 | INSTITUT NATIONAL DES SCIENCES APPLIQUEES DE RENNES (INSA) (RENNES), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | INSA-RENNES |
| INSTITUT NATIONAL DES SCIENCES APPLIQUEES ROUEN | EPSCP | 197601651 | INSTITUT NATIONAL DES SCIENCES APPLIQUEES DE ROUEN (INSA) (SAINT-ETIENNE-DU-ROUVRAY), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | INSA-ROUEN |
| INSTITUT NATIONAL DES SCIENCES APPLIQUEES STRASBOURG | EPSCP | 196727671 | INSTITUT NATIONAL DES SCIENCES APPLIQUEES DE STRASBOURG (INSA) (STRASBOURG), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | INSA-STRASBOURG |
| INSTITUT NATIONAL DES SCIENCES APPLIQUEES TOULOUSE | EPSCP | 193101524 | INSTITUT NATIONAL DES SCIENCES APPLIQUEES DE TOULOUSE (INSA) (TOULOUSE), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | INSA-TOULOUSE |
| Institut National Polytechnique de Bretagne | EPSCP | 192901197 | BRETAGNE INP (PLOUZANE), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | — |
| INSTITUT NATIONAL POLYTECHNIQUE DE TOULOUSE | EPSCP | 193113818 | INSTITUT NATIONAL POLYTECHNIQUE DE TOULOUSE (INPT) (TOULOUSE), 7383, active | D. 711-1, II (institut national polytechnique, assimilé aux universités) | INP-TOULOUSE |
| INSTITUT POLYTECHNIQUE DE BORDEAUX | EPSCP | 130006356 | INSTITUT POLYTECHNIQUE DE BORDEAUX (IPB) (TALENCE), 7383, active | D. 711-3 (grand établissement) | IP-BORDEAUX |
| INSTITUT POLYTECHNIQUE DE GRENOBLE | EPSCP | 193819125 | INSTITUT POLYTECHNIQUE DE GRENOBLE (IPG) (GRENOBLE), 7383, active | D. 711-3 (grand établissement) | IP-GRENOBLE |
| INSTITUT SUPERIEUR DE MECANIQUE DE PARIS | EPSCP | 199306036 | INSTITUT SUPERIEUR DE MECANIQUE DE PARIS (ISAE-SUPMECA) (SAINT-OUEN-SUR-SEINE), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | ISAESUPMECA |
| UNIVERSITE DE TECHNOLOGIE DE COMPIEGNE | EPSCP | 196012231 | UNIVERSITE DE TECHNOLOGIE DE COMPIEGNE (UTC) (COMPIEGNE), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | UT-COMPIEGNE |
| UNIVERSITE DE TECHNOLOGIE DE TROYES | EPSCP | 191010602 | UNIVERSITE DE TECHNOLOGIE DE TROYES (UTT) (TROYES), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | UT-TROYES |
| UNIVERSITE TECHNOLOGIE BELFORT MONTBELIARD | EPSCP | 199003567 | UNIVERSITE DE TECHNOLOGIE DE BELFORT-MONTBELIARD (UTBM) (SEVENANS), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | UTB-MONTBELIARD |
| Université de technologie de Tarbes | EPSCP | 196500482 | UNIVERSITE DE TECHNOLOGIE DE TARBES (TARBES), 7383, active | D. 711-2 (école ou institut extérieur aux universités) | UTTOP ou ENI-TARBES (non tranché) |
