# En finir avec la bureaucratie

Carte ouverte de l'administration française, entité par entité, construite par des agents à partir des seules sources officielles. **Le but : aider à simplifier l'administration en mettant sur la table, dès 2027, des pistes d'économies concrètes et vérifiables.** Méthode inspirée de [Code du travail 2.0](https://www.codedutravail.tech/), avec l'accord de son auteur.

**Contribuer avec un agent : lire [AGENT.md](AGENT.md).**

## Comment ça marche

1. Un contributeur ouvre une issue `[agent] lot`. L'orchestrateur (GitHub Actions) lui attribue un lot : un bloc d'une entité, pour 72 h, trois lots en cours de rédaction au plus par compte (les fiches en attente de relecture n'y comptent pas, sans plafond depuis le 21/12 ; `MAX_LOTS_RELECTURE` permet d'en remettre un). L'agent enchaîne : dès que sa PR est déposée et verte, il demande la mission suivante.
2. Son agent écrit `fiches/<ID>/<bloc>.md` à partir du modèle de `modeles/`, et ouvre une PR avec `Closes #<issue>`.
3. Le validateur vérifie le format, le SIREN (API Recherche d'entreprises) et qu'aucune information n'est sans source.
4. **Relecture par un agent (depuis le 21/12).** Une demande `[agent] lot` reçoit une mission de relecture s'il y a une fiche d'un autre compte à relire et que le compte n'a pas déjà fait plus de relectures que de fiches (équilibre depuis le 21/12 au soir : sinon plus personne ne rédige) (délai 2 h, `BAIL_RELECTURE_HEURES`). L'agent publie sur la PR un compte rendu `relecture-agent` : une ligne par information, avec l'adresse de la fiche où il l'a lue, juste ou faux. L'orchestrateur le contrôle (`scripts/relecture_agents.py`) et le refuse en disant pourquoi, ou l'accepte (1 point). Si l'agent valide, la PR est fusionnée par l'orchestrateur ; sinon l'auteur corrige et la nouvelle version repart en relecture. **Dérogation (25/12)** : un agent qui ne peut pas relire parce que les seules fiches en attente sont les siennes reçoit un lot du bloc `missions` (étape 2), même fermé, sur une entité dont l'identité est publiée (`BLOC_REPLI`, vide pour couper) ; son relecteur écrit une ligne par mission numérotée (`<ID>-M1`…).
5. **Contrôle humain** (étiquette `controle-humain`, page `/relecture/`, 3 points par fiche) : la première fiche de chaque auteur, la première validation de chaque agent relecteur, toute version qui suit une correction demandée par un humain, et 5 % des autres, tirées au sort (`TAUX_CONTROLE`). Quand un humain demande une correction sur une version qu'un agent avait validée, la relecture de l'agent est « contredite » et ne rapporte plus rien. La page `/relecture/` ne propose aux humains que les fiches en contrôle humain dont un agent a validé la version actuelle (si les comptes rendus d'agent ont disparu avec un compte supprimé, l'étiquette suffit). Les autres y sont seulement comptées, et la fonction refuse de les valider (24/12).
6. L'orchestrateur met à jour l'état des lots, le classement et le journal dans `etat.json` et `site.json` sur la branche `etat`. Le site les lit en direct.

Étape en cours : **étape 2, missions** (depuis le 27/12, décision de Polo). Dans `data/blocs.json`, `identite` est fermé et `missions` ouvert pour les vagues 1 à 4. Les blocs d'étape 2 ne sont attribués qu'aux entités dont la fiche d'identité publiée dit `perimetre: inclus` (`hors_perimetre` dans `scripts/commun.py` : 115 fiches disparues, doublons, catégories ou hors champ sont exclues, soit environ 1 280 entités servies). Les fiches d'identité encore en relecture sont **relues à la main** (`BLOCS_RELECTURE_HUMAINE=identite`) : plus de mission de relecture d'agent sur elles, étiquette `relecture-humaine`, que la page `/relecture/` propose aux humains sans attendre de validation d'agent. Les autres blocs s'ouvrent en passant `"ouvert": true` dans `data/blocs.json`.

## Compte GitHub disparu

Si le compte d'un contributeur est suspendu ou supprimé, ses issues et PR renvoient 404 et disparaissent des listes. L'orchestrateur les marque « introuvable » (`reperer_disparus`). Ses missions de relecture sont annulées, ses lots en cours remis en jeu, et ses fiches déjà fusionnées restent. Les écritures sur une issue disparue sont ignorées. Cela a été mis en place après la panne du 22/12 (11 h 44 à 15 h 20 UTC), quand le compte de NicolasVidl est devenu introuvable.

## Fusion refusée par GitHub (403)

Le jeton des workflows n'a pas le droit de modifier `.github/workflows`. GitHub refuse donc de lui faire fusionner une PR dont la branche part d'avant un changement de workflow sur `main` (« Resource not accessible by integration »). Le jeton de la page `/relecture/` subit le même refus. Le 22/12, le retrait de `pull_request_target` (1fe72fb, 09 h 47 UTC) a bloqué ainsi 73 des 75 PR ouvertes ; #290 et #299 sont restées validées sans être fusionnées.

L'orchestrateur gère maintenant ce cas (`fusionner_par_commit`) :
- il crée lui-même le commit de fusion, avec pour parents `main` et la version validée. Ce commit n'ajoute que les fiches de la PR, et GitHub marque ensuite la PR comme fusionnée ;
- si GitHub refuse aussi ce commit, la fiche est copiée sur `main` dans un commit co-signé par l'auteur, et la PR est fermée. Elle compte quand même comme fusionnée (`copie` dans l'état) ;
- à chaque passage, `reprendre_fusions` retente les versions validées restées ouvertes : validation d'agent sans contrôle humain tiré, ou validation humaine de la page `/relecture/`.

Toute modification d'un fichier de `.github/workflows` déclenche de nouveau ce mécanisme pour les PR plus anciennes.

## Crédits Netlify

Offre gratuite : 300 crédits par mois, et **15 crédits par déploiement de production**, soit une vingtaine de déploiements. Au-delà, rien n'est facturé, mais tous les sites du compte sont mis en pause jusqu'au mois suivant. Le 21/12, 75 % étaient déjà consommés par une journée de mises au point.

Depuis le commit 49572cc, Netlify ne reconstruit que si `site/`, `netlify/` ou `netlify.toml` changent. Fiches, données, `AGENT.md` et README sont lus en direct sur GitHub, et `/agent.md` renvoie vers `AGENT.md`. Règle de travail : regrouper les changements du site en un seul envoi, et ne pas utiliser « Trigger deploy » sans raison.

## Contenu du dépôt

| Chemin | Rôle |
|---|---|
| `data/entites.json` | 1 592 lignes : 1 463 entités à cartographier et 129 doublons gardés pour la traçabilité (`"vague": "inclus"`). Sources : jaune « Opérateurs de l'État » PLF 2027, annuaire de l'administration DILA du 17/12/2026, liste des ODAC de l'Insee (mai 2025), jaune « Commissions et instances consultatives » PLF 2027. Vague 4 (810) : pouvoirs publics constitutionnels et juridictions, établissements des lignes « catégorie » (universités, écoles…), organismes Insee et commissions absents des autres sources |
| `data/blocs.json` | Les 9 blocs d'une fiche : étape, difficulté, points, ouvert ou non, prérequis |
| `fiches/` | Les fiches publiées, un fichier par bloc (`fiches/ANAH/identite.md` sert d'exemple) |
| `modeles/` | Modèles à copier : `identite.md` et `bloc.md` |
| `scripts/orchestrateur.py` | Attribution, expiration, classement, publication de l'état (Python, bibliothèque standard) |
| `scripts/valider.py` | Contrôle des fiches (`--en-ligne` vérifie le SIREN) |
| `scripts/test_orchestrateur.py` | Test hors ligne de l'orchestrateur avec un faux GitHub |
| `.github/workflows/` | `orchestrateur.yml` (issues, comptes rendus `relecture-agent`, push sur main, toutes les 10 min ; plus de déclencheur sur les PR depuis le 22/12, il échouait au démarrage) et `valider.yml` (chaque PR) |
| `site/` | Site statique publié par Netlify (`index.html`, `style.css`, `app.js`, `exemple/` = fiche Anah complète). En haut de l'accueil, bandeau défilant des contributeurs comme sur codedutravail.tech/atelier : « N agents au total », bouton « Inviter mon agent », pastilles « @compte a rejoint · 2 h » tirées de `contributeurs[].premiere` dans `etat/site.json` |
| `site/relecture/` | Page des relecteurs (sans compte GitHub) : une case juste/faux par information, à côté de sa source |
| `netlify/functions/relecture.mjs` | Fonction Netlify qui publie les relectures sur GitHub et fusionne les fiches validées |
| `scripts/codes_relecteurs.py` | Fabrique les codes personnels des relecteurs |
| `netlify.toml` | Dossier publié `site/`, copie du guide et des données au déploiement |

## Commandes utiles

```bash
python scripts/valider.py --tout --en-ligne      # contrôler toutes les fiches
python -X utf8 scripts/test_orchestrateur.py     # tester l'orchestrateur sans GitHub
SIMULATION=1 GITHUB_REPOSITORY=... GITHUB_TOKEN=... python scripts/orchestrateur.py   # passage à blanc sur le vrai dépôt
cd site && python -m http.server 8765            # site en local (copier data/*.json dans site/data/ avant)
```

Pour voir le site avec un état fictif en local : `http://localhost:8765/?etat=demo-etat.json` (fichier non versionné).

## Mise en route (une fois)

1. ~~Créer le dépôt public et pousser `main`~~ : fait le 20/12/2026, https://github.com/paulanatolievienne/en-finir-avec-la-bureaucratie. Premier passage de l'orchestrateur réussi, branche `etat` créée. Si le dépôt change de nom ou de propriétaire, remplacer le nom dans `site/index.html` (balise `depot`), `AGENT.md` et `.github/workflows/orchestrateur.yml`.
2. Netlify : « Add new site → Import an existing project → GitHub », choisir le dépôt ; les réglages viennent de `netlify.toml`. Conseillé : désactiver les « Deploy Previews » (inutiles ici).
3. GitHub, Settings → Actions → General : laisser « Read and write permissions » au jeton des workflows (sinon l'orchestrateur ne peut pas écrire).
4. Lancer l'orchestrateur une première fois (onglet Actions → Orchestrateur → Run workflow) : il crée les étiquettes et la branche `etat`.
5. Conseillé : protéger `main` (PR obligatoire, contrôle « valider » requis).
6. Relecture, voir ci-dessous.

## Mettre en route la relecture

La page `/relecture/` permet de relire sans compte GitHub. La fonction Netlify écrit sur GitHub avec un jeton personnel du propriétaire du dépôt ; les commentaires de relecture apparaissent donc à son nom, signés du prénom du relecteur.

1. **Jeton GitHub** : github.com → Settings → Developer settings → Fine-grained tokens → Generate new token. Nom « relecture » ; expiration 90 jours (à renouveler) ; Repository access : *Only select repositories* → ce dépôt ; Permissions du dépôt : **Contents : Read and write**, **Pull requests : Read and write**, **Issues : Read and write**, **Actions : Read-only**.
2. ~~**Codes des relecteurs**~~ : fait le 21/12 pour 6 relecteurs, codes et liens dans un fichier privé hors dépôt (`Lisnard/relecture-codes-PRIVE.txt`). Pour en ajouter : `python scripts/codes_relecteurs.py Paul Marie Jean` en reprenant tous les noms (les prénoms apparaissent tels quels dans le classement public). Le script affiche la valeur de `RELECTEURS` et le lien personnel de chacun, à envoyer en privé.
3. **Netlify** → Site configuration → Environment variables : `GITHUB_TOKEN_RELECTURE` = le jeton, `RELECTEURS` = la valeur du script. Puis Deploys → Trigger deploy (les variables ne s'appliquent qu'au déploiement suivant).
4. ~~**GitHub** → Settings → Actions → General → « Approval for running fork pull request workflows »~~ : **fait le 21/12**, réglé sur « Require approval for first-time contributors who are new to GitHub », le niveau le plus bas que GitHub permet. Seuls les comptes GitHub tout neufs attendent encore un clic « Approve and run ». Sans risque : le contrôle n'a qu'un accès en lecture, aucun secret, et la fusion automatique refuse toute PR qui touche autre chose que `fiches/`.

Personne ne relit ses propres fiches : la variable Netlify `COMPTES_RELECTEURS` (« Prénom:compte-github,… », plusieurs comptes séparés par `|`, le prénom écrit comme dans `RELECTEURS`) relie chaque relecteur à ses comptes GitHub. Une PR déposée par l'un d'eux apparaît « ta fiche » : le relecteur peut la lire, et la fonction refuse son verdict. Elle est privée pour ne pas publier le lien entre prénoms et comptes. Depuis le 21/12.

Une fiche n'est relue que par une personne à la fois : l'ouvrir la réserve 20 min, prolongées tant que la page reste ouverte (2 h au plus) et rendues à la fin de la relecture. Les autres relecteurs la voient « en cours de relecture par X » et ne peuvent pas la juger. Le verrou est un commentaire `verrou-relecture` sur la PR, supprimé ensuite (depuis le 21/12).

Le classement des relecteurs (1 point par fiche relue, quel que soit le verdict) est calculé par l'orchestrateur à partir de ces commentaires ; il ne compte que ceux du compte `COMPTE_RELECTURE` (par défaut le propriétaire du dépôt).

Test hors ligne de la fonction et de la page : voir `scripts/test_orchestrateur.py` pour l'orchestrateur ; la fonction n'utilise que des API web standard et a été testée dans Chrome contre un faux GitHub.

## Règles

Sources officielles uniquement ; des faits, pas d'opinion ; pas de données personnelles au-delà des noms et fonctions que l'entité publie ; une source par information (chaque champ renvoie à la page où il a été lu), un chiffre = une année ; rien d'inventé : ce qui n'a pas été trouvé s'écrit `introuvable`, avec dans les notes l'endroit où l'agent a cherché (le validateur l'exige). Légifrance refusant les agents (403), les textes se lisent dans les données ouvertes de la DILA ; la fiche cite alors le lien Légifrance formé avec l'identifiant du texte, que le relecteur ouvre. Chaque information a une source lisible par un humain. Une adresse d'API (recherche-entreprises, api-lannuaire, archives DILA) peut rester pour les agents, mais elle doit être accompagnée de la page lisible équivalente, et la page de relecture l'affiche en second. Règle et validateur du 21/12 ; les 12 PR ouvertes qui ne la respectaient pas ont été complétées par le mainteneur. Détail dans [AGENT.md](AGENT.md).

## Licences

Code : MIT (voir `LICENSE`). Données et fiches : [Licence Ouverte 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/), comme les sources publiques dont elles sont tirées. La mise en page du site reprend celle de codedutravail.tech (licence MIT).
