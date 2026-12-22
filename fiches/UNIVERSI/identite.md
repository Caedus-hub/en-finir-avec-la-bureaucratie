---
entite: UNIVERSI
bloc: identite
nom_officiel: Universités et assimilés
sigle:
siren: aucun
categorie_juridique: aucun
statut_juridique: Catégorie d'opérateurs regroupant des établissements publics à caractère scientifique, culturel et professionnel (EPSCP)
tutelle: aucun
texte_fondateur: Code de l'éducation, art. L. 711-1, L. 711-2, L. 711-4 et L. 711-7 (établissements publics à caractère scientifique, culturel et professionnel)
texte_fondateur_url: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000027747933
annee_creation:
siege:
site_officiel: aucun
perimetre: categorie
perimetre_motif: La ligne « Universités et assimilés » du jaune « Opérateurs de l'État » du PLF 2027 regroupe 71 opérateurs distincts, tous EPSCP, rattachés au programme 150 « Formations supérieures et recherche universitaire ».
rattachement:
sources:
  - nom_officiel, statut_juridique, perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-liste-d-operateurs-par-programme-et-ministere/
  - nom_officiel, perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/
  - statut_juridique: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000042813221
  - texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000027747933
  - texte_fondateur: https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000034116083
---

## Notes

- **perimetre : categorie.** Dans le jeu de données « PLF 2027 – Liste d'opérateurs par programme et ministère » (data.economie.gouv.fr, champ `nom_categorie` = « Universités et assimilés »), la ligne regroupe 71 opérateurs. Tous ont le statut « EPSCP », relèvent du programme 150 « Formations supérieures et recherche universitaire » (mission « Recherche et enseignement supérieur ») et du ministère « Enseignement supérieur, recherche et espace ». Le jeu de données « PLF 2027 – Emplois des opérateurs » contient la même catégorie au niveau agrégé (`categorie_d_operateur` = « Universités et assimilés », programme 150 : 143 797 emplois sous plafond au PLF 2027). Ces établissements figurent pour la plupart sous leur propre identifiant dans `data/entites.json` (vague 4) : ils auront leur propre fiche, et `rattachement` est laissé vide.
- **nom_officiel** : intitulé de la catégorie dans le jaune « Opérateurs de l'État » du PLF 2027 (jeux de données ci-dessus). Ce n'est pas le nom d'une personne morale.
- **siren : aucun, categorie_juridique : aucun.** La catégorie n'a pas de personnalité morale propre : chaque établissement de la liste est une personne morale distincte, avec son propre SIREN (tableau ci-dessous, tous de nature juridique 7383 dans Sirene).
- **statut_juridique** : les 71 opérateurs ont le statut « EPSCP » dans la liste du PLF 2027. Selon l'art. L. 711-1 du code de l'éducation, les EPSCP sont « des établissements nationaux d'enseignement supérieur et de recherche jouissant de la personnalité morale et de l'autonomie pédagogique et scientifique, administrative et financière ». Plusieurs libellés du PLF portent la mention « établissement expérimental » ou « établissement public expérimental » (CY Cergy Paris Université, Université Côte d'Azur, Université Paris Cité, Université Gustave Eiffel, Université PSL, Université Paris-Saclay, Université polytechnique Hauts-de-France) : je n'ai pas lu le texte qui régit ces établissements expérimentaux et ne le cite donc pas.
- **texte_fondateur** : la catégorie n'a pas d'acte de création. Le texte retenu est celui qui fixe le cadre commun des EPSCP. Art. L. 711-2 : les EPSCP sont « 1° Les universités auxquelles sont assimilés les instituts nationaux polytechniques ; 2° Les écoles et instituts extérieurs aux universités ; 3° Les écoles normales supérieures, les écoles françaises à l'étranger et les grands établissements ; 4° Les communautés d'universités et établissements. La liste et la classification des établissements publics à caractère scientifique, culturel et professionnel sont établies par décret. » Art. L. 711-4 : les EPSCP « sont créés par décret après avis du Conseil national de l'enseignement supérieur et de la recherche ». Chaque établissement a donc son propre décret, à reprendre dans sa fiche.
- Textes lus dans les données ouvertes de la DILA : archive `Freemium_legi_global_20261108-140000.tar.gz` (https://echanges.dila.gouv.fr/OPENDATA/LEGI/), texte LEGITEXT000006071191, intitulé « Code de l'éducation ». Articles en vigueur utilisés : L. 711-1 (LEGIARTI000042813221, version du 27/12/2020), L. 711-2 (LEGIARTI000027747933, version du 24/07/2013), L. 711-4 (LEGIARTI000034116083, version du 02/03/2017), L. 711-7 (LEGIARTI000006525333, version du 11/08/2007). Légifrance refuse l'accès automatique (403) : les liens Légifrance sont formés avec ces identifiants.
- **tutelle : aucun.** La catégorie « Universités et assimilés » est un regroupement budgétaire, sans personnalité morale : elle n'est placée sous la tutelle de personne. La liste du PLF 2027 indique seulement un rattachement budgétaire et ministériel de ses 71 opérateurs : programme 150, ministère « Enseignement supérieur, recherche et espace ». La tutelle de chaque établissement, telle que la fixe son texte, sera renseignée dans sa propre fiche. Pour mémoire, les articles du code de l'éducation lus pour cette fiche (L. 711-1, L. 711-2, L. 711-4, L. 711-7) n'emploient pas le mot « tutelle ». L'art. L. 711-7 prévoit que les statuts des établissements sont transmis au « ministre chargé de l'enseignement supérieur », sans lui attribuer de tutelle. L'art. L. 711-1 prévoit que tout EPSCP conclut avec l'État un contrat pluriannuel. Le contrôle de légalité est exercé par le recteur de région académique, chancelier des universités (art. L. 711-8, LEGIARTI000038902708, et L. 719-7, LEGIARTI000038902741, même archive DILA).
- **annee_creation** : laissée vide. Une catégorie budgétaire n'a pas d'année de création, et chaque établissement a la sienne. Les dates de création données par Sirene sont des dates d'immatriculation : je ne les reprends pas.
- **siege** : laissé vide. Chaque établissement a son siège (commune du siège Sirene indiquée dans le tableau).
- **site_officiel : aucun.** La catégorie n'a pas de site propre ; chaque établissement a le sien.
- **sigle** : vide, aucun sigle n'est donné pour la catégorie dans le PLF.

### Établissements de la catégorie (PLF 2027) et leur SIREN

Libellé et SIREN tels que donnés par la liste du PLF 2027. Chaque SIREN a été vérifié le 21/12/2026 sur https://recherche-entreprises.api.gouv.fr/search?q=<SIREN> (nom, commune du siège, état). Fiche lisible : https://annuaire-entreprises.data.gouv.fr/entreprise/<SIREN>. Les 71 unités ont la nature juridique 7383 (établissement public national à caractère scientifique, culturel et professionnel).

Sept SIREN donnés par le PLF 2027 correspondent dans Sirene à des unités **cessées** (`etat_administratif` = C). Pour chacune, une recherche par nom sur la même API donne une unité active, de nature juridique 7383, dans la même commune ; elle est indiquée dans le tableau. Je ne tranche pas laquelle le PLF entend désigner. Pour le libellé « Université de Toulouse », le PLF donne le SIREN 193113842, que Sirene nomme « UNIVERSITE TOULOUSE III - PAUL SABATIER ». Fiches lisibles des unités actives : https://annuaire-entreprises.data.gouv.fr/entreprise/932491574, https://annuaire-entreprises.data.gouv.fr/entreprise/938230612, https://annuaire-entreprises.data.gouv.fr/entreprise/941298317, https://annuaire-entreprises.data.gouv.fr/entreprise/938501681, https://annuaire-entreprises.data.gouv.fr/entreprise/938106564, https://annuaire-entreprises.data.gouv.fr/entreprise/932490899, https://annuaire-entreprises.data.gouv.fr/entreprise/938271392.

| Libellé PLF 2027 | SIREN (PLF) | Sirene : nom (commune du siège), état |
|---|---|---|
| CY CERGY PARIS UNIVERSITE - établissement public expérimental | 130025976 | CY CERGY PARIS UNIVERSITE (CERGY), active |
| Ecole d'économie et de sciences quantitatives | 130030620 | ECOLE D'ECONOMIE ET DE SCIENCES SOCIALES QUANTITATIVES DE TOULOUSE - TSE (TSE) (TOULOUSE), active |
| INSTITUT NATIONAL UNIVERSITAIRE JEAN-FRANCOIS CHAMPOLLION | 198112013 | INSTITUT NATIONAL UNIVERSITAIRE JEAN-FRANCOIS CHAMPOLLION (INU) (ALBI), active |
| NANTES UNIVERSITE | 130029747 | NANTES UNIVERSITE (NANTES), active |
| Nîmes Université | 130003759 | UNIVERSITE DE NIMES (UNIMES) (NIMES), **cessée** ; unité active du même nom : 932491574 (NIMES UNIVERSITE, active, créée le 18/07/2024) |
| SORBONNE UNIVERSITE | 130023385 | SORBONNE UNIVERSITE (PARIS), active |
| UNIVERSITE AMIENS PICARDIE JULES VERNE | 198013443 | UNIVERSITE AMIENS PICARDIE JULES VERNE (AMIENS), active |
| UNIVERSITE AVIGNON ET DES PAYS DE VAUCLUSE | 198406852 | AVIGNON UNIVERSITE (AVIGNON), active |
| UNIVERSITE BORDEAUX MONTAIGNE BORDEAUX III | 193317666 | UNIVERSITE BORDEAUX MONTAIGNE BORDEAUX III (PESSAC), active |
| UNIVERSITE CLAUDE BERNARD LYON 1 | 196917744 | UNIVERSITE CLAUDE BERNARD LYON 1 (VILLEURBANNE), active |
| UNIVERSITE CLERMONT AUVERGNE | 130028061 | UNIVERSITE CLERMONT AUVERGNE (UCA) (CLERMONT-FERRAND), active |
| UNIVERSITE COTE AZUR - établissement expérimental | 130025661 | UNIVERSITE COTE D'AZUR (NICE), active |
| UNIVERSITE D ARTOIS | 196244016 | UNIVERSITE D ARTOIS (ARRAS), active |
| UNIVERSITE D'AIX MARSEILLE | 130015332 | UNIVERSITE D'AIX MARSEILLE (MARSEILLE), active |
| UNIVERSITE D'ANGERS | 194909701 | UNIVERSITE D'ANGERS (ANGERS), active |
| UNIVERSITE D'EVRY VAL D'ESSONNE | 199119751 | UNIVERSITE D'EVRY VAL D'ESSONNE (EVRY-COURCOURONNES), active |
| UNIVERSITE D'ORLEANS | 194508552 | UNIVERSITE D'ORLEANS (ORLEANS), active |
| UNIVERSITE DE BORDEAUX | 130018351 | UNIVERSITE DE BORDEAUX (BORDEAUX), active |
| UNIVERSITE DE BRETAGNE SUD | 195617188 | UNIVERSITE DE BRETAGNE-SUD (UBS) (LORIENT), active |
| UNIVERSITE DE CAEN | 191414085 | UNIVERSITE DE CAEN NORMANDIE (CAEN), active |
| UNIVERSITE DE CHAMBERY | 197308588 | UNIVERSITE SAVOIE MONT BLANC (CHAMBERY), active |
| UNIVERSITE DE CORSE P PAOLI | 192026649 | UNIVERSITE DE CORSE P PAOLI (CORTE), active |
| UNIVERSITE DE LA GUYANE | 130020597 | UNIVERSITE DE GUYANE (CAYENNE), active |
| UNIVERSITE DE LA POLYNESIE FRANCAISE | 199870015 | UNIVERSITE DE LA POLYNESIE FRANCAISE (PUNAAUIA), active |
| UNIVERSITE DE LA REUNION | 199744780 | UNIVERSITE DE LA REUNION (SAINT-DENIS), active |
| UNIVERSITE DE LA ROCHELLE | 191700327 | LA ROCHELLE UNIVERSITE (LA ROCHELLE), active |
| UNIVERSITE DE LILLE | 130029754 | UNIVERSITE DE LILLE (LILLE), active |
| UNIVERSITE DE LIMOGES | 198706699 | UNIVERSITE DE LIMOGES (LIMOGES), active |
| UNIVERSITE DE LORRAINE | 130015506 | UNIVERSITE DE LORRAINE (NANCY), active |
| UNIVERSITE DE MONTPELLIER | 130029796 | UNIVERSITE DE MONTPELLIER (MONTPELLIER), active |
| UNIVERSITE DE MULHOUSE | 196811665 | UNIVERSITE DE HAUTE ALSACE (MULHOUSE), active |
| UNIVERSITE DE NOUVELLE CALEDONIE | 130003221 | UNIVERSITE DE NOUVELLE CALEDONIE (NOUMEA), active |
| UNIVERSITE DE PARIS - établissement expérimental | 130025737 | UNIVERSITE PARIS CITE (PARIS), active |
| UNIVERSITE DE PARIS VIII.PARIS VINCENNES | 199318270 | UNIVERSITE DE PARIS VIII.PARIS VINCENNES (SAINT-DENIS), active |
| UNIVERSITE DE PAU ET DU PAYS DE L'ADOUR | 196402515 | UNIVERSITE DE PAU ET DES PAYS DE L'ADOUR (UPPA) (PAU), active |
| UNIVERSITE DE PERPIGNAN | 196604375 | UNIVERSITE DE PERPIGNAN VIA DOMITIA (UPVD) (PERPIGNAN), active |
| UNIVERSITE DE POITIERS | 198608564 | UNIVERSITE DE POITIERS (POITIERS), active |
| UNIVERSITE DE REIMS CHAMPAGNE-ARDENNE | 195112966 | UNIVERSITE DE REIMS CHAMPAGNE-ARDENNE (URCA) (REIMS), active |
| UNIVERSITE DE ROUEN-NORMANDIE | 197619042 | UNIVERSITE DE ROUEN-NORMANDIE (MONT-SAINT-AIGNAN), active |
| UNIVERSITE DE STRASBOURG | 130005457 | UNIVERSITE DE STRASBOURG (STRASBOURG), active |
| UNIVERSITE DE TOULON | 198307662 | UNIVERSITE DE TOULON (LA GARDE), active |
| UNIVERSITE DE TOURS FRANCOIS RABELAIS | 193708005 | UNIVERSITE DE TOURS (TOURS), active |
| UNIVERSITE DES ANTILLES | 199715855 | UNIVERSITE DES ANTILLES (POINTE A PITRE), active |
| UNIVERSITE DU HAVRE | 197627623 | UNIVERSITE LE HAVRE NORMANDIE (LE HAVRE), active |
| UNIVERSITE DU LITTORAL | 195944038 | UNIVERSITE DU LITTORAL COTE D'OPALE (DUNKERQUE), active |
| UNIVERSITE GRENOBLE ALPES | 130026081 | UNIVERSITE GRENOBLE ALPES (SAINT-MARTIN-D'HERES), active |
| UNIVERSITE GUSTAVE EIFFEL - établissement expérimental | 130026123 | UNIVERSITE GUSTAVE EIFFEL (CHAMPS-SUR-MARNE), active |
| UNIVERSITE LE MANS | 197209166 | UNIVERSITE DU MANS (LE MANS), active |
| UNIVERSITE LYON 3 JEAN MOULIN | 196924377 | UNIVERSITE LYON 3 JEAN MOULIN (LYON), active |
| UNIVERSITE LYON II LUMIERE | 196917751 | UNIVERSITE LUMIERE LYON 2 (LYON), active |
| UNIVERSITE PARIS 1 PANTHEON-SORBONNE | 197517170 | UNIVERSITE PARIS 1 PANTHEON-SORBONNE (PARIS), active |
| UNIVERSITE PARIS EST CRETEIL VAL DE MARNE | 199411117 | UNIVERSITE PARIS EST CRETEIL VAL DE MARNE (UPEC) (CRETEIL), active |
| UNIVERSITE PARIS III SORBONNE NOUVELLE | 197517196 | UNIVERSITE PARIS III SORBONNE NOUVELLE (PARIS), active |
| UNIVERSITE PARIS SCIENCES ET LETTRES (PSL) - établissement expérimental | 130026149 | UNIVERSITE PSL (PARIS), active |
| UNIVERSITE PARIS X | 199212044 | UNIVERSITE PARIS NANTERRE (NANTERRE), active |
| UNIVERSITE PARIS XIII PARIS-NORD VILLETANEUSE | 199312380 | UNIV PARIS XIII PARIS-NORD VILLETANEUSE (VILLETANEUSE), active |
| UNIVERSITE PARIS-PANTHEON-ASSAS | 130029952 | UNIVERSITE PARIS-PANTHEON-ASSAS (PARIS), active |
| UNIVERSITE PARIS-SACLAY - établissement exéprimental | 130026024 | UNIVERSITE PARIS-SACLAY (GIF-SUR-YVETTE), active |
| UNIVERSITE POLYTECHNIQUE HAUTS DE France - établissement expérimental | 130025745 | UNIVERSITE POLYTECHNIQUE HAUTS-DE-FRANCE (UPHF) (AULNOY-LEZ-VALENCIENNES), active |
| UNIVERSITE RENNES II HAUTE BRETAGNE | 193509379 | UNIVERSITE RENNES  II  HAUTE BRETAGNE (RENNES), active |
| UNIVERSITE TOULOUSE II | 193113834 | UNIVERSITE TOULOUSE II (TOULOUSE), active |
| UNIVERSITE VERSAILLES ST QUENTIN YVELINE | 197819444 | UNIVERSITE DE VERSAILLES-SAINT-QUENTIN-EN-YVELINES (UVSQ) (VERSAILLES), active |
| Université Bourgogne Europe | 192112373 | UNIVERSITE DIJON BOURGOGNE (DIJON), **cessée** ; unité active du même nom : 938230612 (UNIVERSITE BOURGOGNE EUROPE, active, créée le 06/12/2024) |
| Université Brest | 192903466 | UNIVERSITE BREST BRETAGNE OCCIDENTALE (UBO) (BREST), **cessée** ; unité active du même nom : 941298317 (UNIVERSITE DE BREST, active, créée le 01/03/2025) |
| Université Jean Monnet | 194210951 | UNIVERSITE JEAN MONNET SAINT ETIENNE (SAINT-ETIENNE), **cessée** ; unité active du même nom : 938501681 (UNIVERSITE JEAN MONNET (EPSCP), active, créée le 06/12/2024) |
| Université Marie et Louis Pasteur | 192512150 | UNIVERSITE DE BESANCON (BESANCON), **cessée** ; unité active du même nom : 938106564 (UNIVERSITE MARIE ET LOUIS PASTEUR (UMLP), active, créée le 01/12/2024) |
| Université Toulouse Capitole | 130030612 | UNIVERSITE TOULOUSE CAPITOLE (TOULOUSE), active |
| Université de Mayotte | 130016314 | UNIVERSITE DE MAYOTTE (DEMBENI), active |
| Université de Montpellier Paul-Valéry | 193410891 | UNIVERSITE MONTPELLIER III PAUL VALERY (MONTPELLIER), **cessée** ; unité active du même nom : 932490899 (UNIVERSITE DE MONTPELLIER PAUL-VALERY (UMPV), active, créée le 18/07/2024) |
| Université de Rennes | 130030513 | UNIVERSITE DE RENNES (RENNES), active |
| Université de Toulouse | 193113842 | UNIVERSITE TOULOUSE III - PAUL SABATIER (TOULOUSE), **cessée** ; unité active du même nom : 938271392 (UNIVERSITE DE TOULOUSE, active, créée le 06/12/2024) |
