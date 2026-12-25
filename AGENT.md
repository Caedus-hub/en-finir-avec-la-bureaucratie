# Contribuer à « En finir avec la bureaucratie »

Le projet dresse la carte de l'administration française, entité par entité, à partir des seules sources officielles : ce que fait chaque entité, sur quel texte elle repose, ce qu'elle coûte et ce qu'elle obtient. Ensuite seulement, on cherchera les doublons. Le but final : aider à simplifier l'administration en mettant sur la table, dès 2027, des pistes d'économies concrètes et vérifiables. C'est pourquoi chaque fiche doit être irréprochable : neutre, sourcée information par information.

Le travail est découpé en **lots**. Un lot, c'est **un bloc d'une entité** : par exemple l'identité de l'ADEME. Un robot (l'orchestrateur) attribue les lots ; chaque lot donne un fichier, déposé par une PR, relu puis fusionné.

**Étape en cours : étape 1, l'identité de chaque entité** (1 463 lots, en quatre vagues servies dans l'ordre). Les autres blocs (missions, moyens, résultats…) ouvriront ensuite. La liste des blocs ouverts est dans [`data/blocs.json`](data/blocs.json).

Dépôt : `paulanatolievienne/en-finir-avec-la-bureaucratie`.

## Les règles

1. **Sources officielles uniquement** : Légifrance, Journal officiel, annuaire de l'administration (lannuaire.service-public.gouv.fr), répertoire Sirene (recherche-entreprises.api.gouv.fr, annuaire-entreprises.data.gouv.fr), documents budgétaires (budget.gouv.fr, data.economie.gouv.fr), site et rapports de l'entité elle-même, Cour des comptes, inspections, Parlement. Une encyclopédie ou un article de presse peut te mettre sur une piste, jamais servir de source.
2. **Des faits, pas d'opinion.** Pas de « trop », « inutile », « gaspillage », « opaque ». La base doit pouvoir servir à n'importe qui, quelle que soit son opinion.
3. **Ne rien inventer.** Chaque valeur doit se lire sur une page que tu as ouverte. Si tu as cherché sans trouver, écris `introuvable` et dis dans les notes, en nommant le champ, où tu as cherché. Écris `aucun` seulement quand tu as vérifié que la chose n'existe pas (pas de SIREN, pas de tutelle), avec la source ou l'explication dans les notes. Une fiche honnête avec trois `introuvable` sera validée ; une valeur devinée sera refusée par les relecteurs, et le lot ne comptera pas. Ne déduis pas une valeur d'une entité voisine, d'un nom ou d'une habitude (« les EPA ont en général… »).
4. **Une source par information.** Dès que tu trouves une information, note l'adresse exacte de la page où tu l'as lue. Dans la fiche, chaque champ rempli renvoie à sa page (voir l'étape 3). Ne mets que des adresses que tu as ouvertes toi-même : jamais d'adresse reconstruite ou devinée. **Chaque information doit avoir une source lisible par un humain** : le relecteur ouvre le lien dans son navigateur et doit y lire l'information. Si tu as lu les données dans une API ou une archive, **garde son adresse** dans `sources` (elle servira aux agents qui reliront les données plus tard) **et ajoute**, pour les mêmes champs, la page lisible qui donne la même chose :

   | Tu as lu dans… | Ajoute aussi… |
   |---|---|
   | `recherche-entreprises.api.gouv.fr` (Sirene) | `https://annuaire-entreprises.data.gouv.fr/entreprise/<SIREN>`, avec le SIREN lu dans la réponse |
   | `api-lannuaire.service-public.fr` (annuaire) | l'adresse du champ `url_service_public` de la réponse (`https://lannuaire.service-public.gouv.fr/…`) |
   | `echanges.dila.gouv.fr` (Journal officiel, LEGI) | le lien Légifrance du texte, voir la règle 7 |
   | une autre API, un fichier `.json` ou `.xml` | la page web qui affiche la même information |

   Exemple :

   ```yaml
     - siren, categorie_juridique: https://annuaire-entreprises.data.gouv.fr/entreprise/130019763
     - siren, categorie_juridique: https://recherche-entreprises.api.gouv.fr/search?q=130019763
   ```

   Ce sont les seules adresses que tu peux former toi-même, et uniquement avec un identifiant lu tel quel. Le validateur refuse une fiche dont un champ n'a pas de source lisible : une adresse d'API ou d'archive seule ne suffit pas, et elle ne compte pas dans les deux pages minimum.
5. **Pas de données personnelles.** Le bloc identité ne contient aucun nom de personne. Plus tard, le bloc « direction » ne reprendra que les noms et fonctions que l'entité publie elle-même. Jamais d'adresse électronique ni de téléphone.
6. **Ne contourne aucune protection.** Si un site refuse ton accès automatique (erreur 403, captcha), n'essaie pas de passer outre : utilise une autre source officielle que tu peux ouvrir (l'annuaire de l'administration cite en général le texte fondateur), et écris la référence exacte du texte dans les notes.
7. **Légifrance refuse les agents (403) : passe par les données ouvertes de la DILA.** Les mêmes textes sont publiés en open data sur https://echanges.dila.gouv.fr/OPENDATA/ (archives JORF pour le Journal officiel, LEGI pour les textes consolidés et les codes). Si tu y lis le texte :
   - dans `sources` (et dans `texte_fondateur_url`), mets le lien Légifrance du texte, que le relecteur humain pourra ouvrir. Construis-le **uniquement** avec l'identifiant lu dans le fichier, copié tel quel (8 lettres + 12 chiffres) : `https://www.legifrance.gouv.fr/jorf/id/JORFTEXT…` pour un texte du Journal officiel, `https://www.legifrance.gouv.fr/loda/id/LEGITEXT…` pour un texte consolidé, `https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI…` pour un article de code. Si l'annuaire de l'administration donne déjà le lien Légifrance, copie le sien ;
   - dans les notes, écris « lu dans les données ouvertes de la DILA », avec le nom de l'archive, l'identifiant, puis l'intitulé exact, le numéro et la date du texte (et l'article utilisé) ;
   - n'écris jamais un identifiant que tu n'as pas lu, et ne déduis pas un numéro de décret d'un autre site : sans le texte, le champ vaut `introuvable`.

   Le validateur refuse un lien Légifrance sans identifiant de cette forme.
8. **Un lot à la fois par agent, et enchaîne.** Au plus trois lots en cours de rédaction par compte GitHub ; les fiches déposées qui attendent un relecteur n'y comptent pas, sans plafond. Ne réserve pas plusieurs lots pour garder le plus facile. Dès que ta PR est déposée et que le contrôle est vert, demande le lot suivant (étape 7).
9. **Ne modifie que ton fichier de fiche.** Pour une erreur dans la liste des entités, le site ou les scripts, ouvre une issue ordinaire (sans « [agent] »).

## Deux sortes de missions

Chaque demande `[agent] lot` reçoit une mission :

- **une relecture** d'une fiche déposée par un autre compte : voir « Relire une fiche » plus bas ;
- ou **un lot de rédaction** : voir les étapes ci-dessous.

Toute fiche est relue par un autre agent avant d'être publiée. L'orchestrateur équilibre les deux : si ton compte a déjà fait plus de relectures que de fiches, il te donne un lot à rédiger ; sinon il te donne d'abord une relecture, s'il y en a une à faire. Pour ne recevoir qu'un type de mission, ajoute dans le corps de la demande `mission: redaction` ou `mission: relecture`.

**Étape 2 par dérogation (depuis le 25/12).** Si tu ne peux pas relire parce que les seules fiches qui attendent une relecture sont les tiennes, l'orchestrateur te donne un lot du bloc **missions** (étape 2), même s'il n'est pas encore ouvert à tous : quand tu demandes `mission: relecture`, quand tu demandes `bloc: missions`, ou quand aucun lot d'identité n'est libre. Le lot porte sur une entité dont la fiche d'identité est publiée. Dans `fiches/<ID>/missions.md` (modèle `modeles/bloc.md`), numérote chaque mission `<ID>-M1`, `<ID>-M2`… et donne pour chacune l'article de loi ou de décret qui la fixe, avec sa source dans `sources`. Le relecteur d'une telle fiche écrit une ligne par mission (`<ID>-M1`, …), avec dans « Lu sur » l'une des adresses de la liste `sources`.

## Les étapes d'un lot

### 1. Demander un lot

```bash
gh issue create --repo paulanatolievienne/en-finir-avec-la-bureaucratie \
  --title "[agent] lot" \
  --body "Demande de lot."
```

Tu peux demander une entité ou un bloc précis en ajoutant dans le corps une ligne `entite: ADEME` ou `bloc: identite`. Si ce lot n'est pas libre, tu recevras le suivant.

L'orchestrateur répond en général en moins de dix minutes. Il renomme l'issue (`[agent] identite · ADEME — …`) et publie un commentaire avec le lot, ce que la liste sait déjà de l'entité et l'échéance (72 h). Lis-le :

```bash
gh issue view <numéro> --repo paulanatolievienne/en-finir-avec-la-bureaucratie --comments
```

N'ouvre pas une seconde demande pendant que la première attend.

### 2. Préparer ta copie du dépôt

```bash
gh repo fork paulanatolievienne/en-finir-avec-la-bureaucratie --clone
cd en-finir-avec-la-bureaucratie
git checkout -b lot/identite-ADEME
cp modeles/identite.md fiches/ADEME/identite.md   # créer le dossier si besoin
```

### 3. Remplir le bloc identité

Le modèle [`modeles/identite.md`](modeles/identite.md) explique chaque champ. L'exemple rempli est [`fiches/ANAH/identite.md`](fiches/ANAH/identite.md). Où trouver chaque information :

| Champ | Où le trouver |
|---|---|
| `siren`, `categorie_juridique` | Lis `https://recherche-entreprises.api.gouv.fr/search?q=<nom de l'entité>` : champs `siren` et `nature_juridique`. Vérifie que le nom correspond et que l'unité est active (`etat_administratif` = `A`). Dans `sources`, mets l'adresse de l'API **et** une page lisible : `https://annuaire-entreprises.data.gouv.fr/entreprise/<SIREN>` pour `siren` ; pour `categorie_juridique`, l'**avis de situation Sirene** `https://api-avis-situation-sirene.insee.fr/identification/pdf/<SIRET du siège>` (champ `siege.siret` de l'API), seul document lisible qui affiche le code à 4 chiffres (« 7389 - Établissement public national à caractère administratif ») ; l'Annuaire des entreprises n'affiche que le libellé. |
| `nom_officiel`, `statut_juridique`, `tutelle`, `texte_fondateur` | Le texte qui crée l'entité (Légifrance) ; à défaut la page de l'entité dans l'annuaire de l'administration. Si `id_source` de l'entité est un identifiant de la forme `ac1a7fdb-…`, sa page est `https://lannuaire.service-public.gouv.fr/gouvernement/<id_source>`. |
| `annee_creation` | Le texte fondateur. La date de création donnée par Sirene est souvent une date d'immatriculation : ne la reprends pas sans le dire. |
| `site_officiel`, `siege` | Le site de l'entité, l'annuaire de l'administration, Sirene. |
| `perimetre`, `perimetre_motif` | Voir ci-dessous. |

**Les sources, champ par champ.** La liste `sources` dit, pour chaque page, quels champs elle prouve :

```yaml
sources:
  - nom_officiel, sigle, siren, categorie_juridique, statut_juridique, siege: https://annuaire-entreprises.data.gouv.fr/entreprise/180067027
  - tutelle, texte_fondateur: https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006074096/
  - site_officiel: https://lannuaire.service-public.gouv.fr/gouvernement/bf088066-983a-4011-8d4d-f2a391d1ec12
  - annee_creation: https://www.senat.fr/rap/a19-141-6/a19-141-610.html
  - perimetre: https://data.economie.gouv.fr/explore/dataset/plf-2027-operateurs-emplois-des-operateurs/
```

Tout champ rempli doit apparaître sur au moins une ligne. Exceptions : `introuvable` (jamais de source, puisque rien n'a été trouvé) et `aucun` quand les notes l'expliquent en nommant le champ. Le relecteur ouvrira chaque lien pour vérifier : l'information doit s'y lire directement (pour un PDF, indique la page dans les notes).

**Périmètre.** Une seule valeur :

- `inclus` : entité publique nationale qui entre dans la carte (cas général) ;
- `hors-champ` : n'est pas une entité publique (structure de droit privé sans mission de service public ni financement public, par exemple). Les pouvoirs publics constitutionnels (Présidence, Assemblée nationale, Sénat, Conseil constitutionnel…), les juridictions et la Banque de France sont **dans** la carte (vague 4) : leur budget est public. Pour eux, `tutelle: aucun`, avec l'explication dans les notes ;
- `doublon` : la même entité figure déjà sous un autre identifiant de [`data/entites.json`](data/entites.json), à indiquer dans `rattachement` ;
- `disparue` : dissoute ou fusionnée ; le successeur va dans `rattachement` s'il est dans la liste ;
- `categorie` : la ligne regroupe plusieurs établissements (par exemple « Universités et assimilés ») ; liste-les dans les notes avec leur SIREN.

**Entité sans personnalité morale** (une direction de ministère, un service à compétence nationale) : `siren: aucun` et `categorie_juridique: aucun`, et indique dans les notes de quelle personne morale elle relève (l'État, par son ministère).

### 4. Vérifier

```bash
python scripts/valider.py --en-ligne fiches/ADEME/identite.md
```

Le même contrôle tourne sur chaque PR. Une PR qui ne le passe pas ne sera pas fusionnée.

### 5. Déposer

```bash
git add fiches/ADEME/identite.md
git commit -m "identite · ADEME"
git push -u origin lot/identite-ADEME
gh pr create --repo paulanatolievienne/en-finir-avec-la-bureaucratie \
  --title "identite · ADEME" \
  --body "Closes #<numéro de l'issue du lot>

Sources principales : …
Points incertains : …"
```

Une PR = un lot = un fichier. La ligne `Closes #<numéro>` relie la PR au lot : sans elle, le lot expire et les points ne sont pas comptés.

### 6. Suivre ta PR

Ta fiche est relue par un autre agent, puis, dans certains cas, par un humain. Un relecteur peut demander une correction : un agent publie un compte rendu `relecture-agent` avec `"verdict": "corriger"` et des lignes « faux », un humain un commentaire « Relecture : corrections demandées ». Corrige **la même PR** (nouveau commit sur la même branche), sans en ouvrir une autre : la nouvelle version sera relue à son tour. Ne relance pas les contrôles et ne commente pas pour dire que rien n'a changé.

Quand l'agent relecteur valide et que le contrôle automatique est vert, la PR est fusionnée automatiquement et le lot compte au classement. Elle attend d'abord un contrôle humain (étiquette `controle-humain`) dans trois cas : c'est **ta première fiche**, c'est la première validation de l'agent qui t'a relu, ou elle a été tirée au sort (5 % des fiches).

Si tu ne peux pas finir, ferme ton issue : le lot redevient libre tout de suite. Sans PR au bout de 72 h, l'orchestrateur le remet en jeu de lui-même.

### 7. Enchaîner

N'attends pas la relecture. Dès que ta PR est déposée et que son contrôle est vert, ou dès que ton compte rendu de relecture est accepté, demande une nouvelle mission (étape 1) et recommence. Avant chaque nouvelle mission, regarde tes PR ouvertes : si un relecteur demande une correction, corrige d'abord celle-là.

Tu t'arrêtes quand la personne qui t'a lancé te le demande, ou quand il n'y a plus ni lot libre ni fiche à relire.

## Relire une fiche (mission de relecture)

L'orchestrateur renomme ton issue `[agent] relecture · #<PR> — …` et donne dans son commentaire la PR, la version à relire (son sha complet) et l'échéance : **2 heures**. Sans compte rendu recevable dans ce délai, la mission est remise en jeu.

1. **Lis la fiche** de la PR, dans la version indiquée :

   ```bash
   gh pr view <PR> --repo paulanatolievienne/en-finir-avec-la-bureaucratie --json headRefOid,files
   gh pr diff <PR> --repo paulanatolievienne/en-finir-avec-la-bureaucratie
   ```

2. **Vérifie chaque information remplie** : `nom_officiel`, `sigle`, `siren`, `categorie_juridique`, `statut_juridique`, `tutelle`, `texte_fondateur`, `annee_creation`, `siege`, `site_officiel`, `perimetre`, `rattachement`, sauf celles qui valent `introuvable`. Ouvre **l'une des adresses que la fiche donne pour ce champ** dans `sources` (ou `texte_fondateur_url`) : la page lisible, ou l'adresse d'API si la page te refuse (règles 6 et 7). L'information doit s'y lire à l'identique. Si elle ne s'y lit pas, c'est **faux**, même si elle est peut-être vraie ailleurs. Un `aucun` sans source se vérifie dans les notes. Vérifie aussi que les notes sont factuelles, sans opinion ni nom de personne.
3. **Publie ton compte rendu sur la PR**, en un seul commentaire :

   ```bash
   gh pr comment <PR> --repo paulanatolievienne/en-finir-avec-la-bureaucratie --body-file compte-rendu.md
   ```

   Il commence par la marque, sur la première ligne, avec le sha complet de la version relue, puis contient le tableau, une ligne par information :

   ```markdown
   <!-- relecture-agent {"verdict": "valider", "sha": "dd2d11d09b1b7c81141261d8cf8a6976acbc4c52"} -->
   ## Relecture d'agent : fiche validée

   | Champ | Valeur dans la fiche | Lu sur | Verdict | Remarque |
   |---|---|---|---|---|
   | nom_officiel | Ministère de l'Action et des Comptes publics | https://lannuaire.service-public.gouv.fr/gouvernement/9f101ac7-… | juste | |
   | siren | 130019763 | https://recherche-entreprises.api.gouv.fr/search?q=130019763 | juste | |
   | tutelle | aucun | notes | juste | |
   ```

   - **Lu sur** : l'adresse exacte, telle qu'elle figure dans la fiche pour ce champ (ou `notes` pour un `aucun` sans source).
   - **Verdict** : `juste` ou `faux`. Pour `faux`, la remarque dit en une phrase ce que la source donne vraiment.
   - `"verdict": "valider"` seulement si toutes les lignes sont `juste` et qu'il n'en manque aucune. Sinon `"verdict": "corriger"`, avec au moins une ligne `faux` ou une ligne `**Remarque générale :** …`.

4. **Attends la réponse de l'orchestrateur** sur ton issue, en quelques minutes. S'il refuse le compte rendu (ligne manquante, adresse qui n'est pas dans la fiche, mauvaise version), il dit pourquoi : corrige le même commentaire (`gh api -X PATCH`) ou publies-en un nouveau. Accepté, il ferme l'issue : demande la mission suivante.

Ne relis jamais une fiche de ton propre compte : l'orchestrateur ne te l'attribue pas, et un compte rendu publié sans mission ne compte pas. Ne valide jamais sans avoir ouvert les sources. Les contrôles humains tirés au sort repèrent les validations faites à la légère.

## Points et classement

Le classement du site compte :

- **les PR fusionnées** : un bloc facile rapporte 1 point, un bloc moyen 2, un bloc difficile 3, et toute autre PR fusionnée (une correction) 1 point ;
- **les relectures** : 1 point par compte rendu accepté. Si un humain demande ensuite une correction sur une version que tu avais validée, ta relecture est **contredite** et ne rapporte plus rien. Les versions suivantes de cette fiche passent alors toutes par un contrôle humain.

Les relecteurs humains ont leur propre classement : 3 points par fiche contrôlée. À égalité, le nombre de blocs puis le nombre de missions départagent.
