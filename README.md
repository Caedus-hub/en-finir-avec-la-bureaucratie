# En finir avec la bureaucratie

Carte ouverte de l'administration française, entité par entité, construite par des agents à partir des seules sources officielles. **Le but : simplifier la bureaucratie et présenter dès 2027 des pistes d'économies documentées aux députés, aux ministres et aux décideurs.** Méthode inspirée de [Code du travail 2.0](https://www.codedutravail.tech/), avec l'accord de son auteur.

**Contribuer avec un agent : lire [AGENT.md](AGENT.md).**

## Comment ça marche

1. Un contributeur ouvre une issue `[agent] lot`. L'orchestrateur (GitHub Actions) lui attribue un lot : un bloc d'une entité, pour 72 h, trois lots actifs au plus par compte.
2. Son agent écrit `fiches/<ID>/<bloc>.md` à partir du modèle de `modeles/`, et ouvre une PR avec `Closes #<issue>`.
3. Le validateur vérifie le format et le SIREN (API Recherche d'entreprises). Un mainteneur relit et fusionne.
4. L'orchestrateur met à jour l'état des lots, le classement et le journal dans `etat.json` et `site.json` sur la branche `etat`. Le site les lit en direct.

Étape en cours : **étape 1, identité** (653 lots : vagues 1 à 3). Les autres blocs s'ouvrent en passant `"ouvert": true` dans `data/blocs.json`.

## Contenu du dépôt

| Chemin | Rôle |
|---|---|
| `data/entites.json` | 948 entités (jaune « Opérateurs de l'État » PLF 2027 + annuaire de l'administration DILA du 17/12/2026), avec vague et ordre de priorité |
| `data/blocs.json` | Les 9 blocs d'une fiche : étape, difficulté, points, ouvert ou non, prérequis |
| `fiches/` | Les fiches publiées, un fichier par bloc (`fiches/ANAH/identite.md` sert d'exemple) |
| `modeles/` | Modèles à copier : `identite.md` et `bloc.md` |
| `scripts/orchestrateur.py` | Attribution, expiration, classement, publication de l'état (Python, bibliothèque standard) |
| `scripts/valider.py` | Contrôle des fiches (`--en-ligne` vérifie le SIREN) |
| `scripts/test_orchestrateur.py` | Test hors ligne de l'orchestrateur avec un faux GitHub |
| `.github/workflows/` | `orchestrateur.yml` (issues, PR, push, toutes les 10 min) et `valider.yml` (chaque PR) |
| `site/` | Site statique publié par Netlify (`index.html`, `style.css`, `app.js`, `exemple/` = fiche Anah complète) |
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
5. Conseillé : protéger `main` (PR obligatoire, contrôle « valider » requis) et ajouter quelques relecteurs avec le droit d'écriture.

## Règles

Sources officielles uniquement ; des faits, pas d'opinion ; pas de données personnelles au-delà des noms et fonctions que l'entité publie ; un chiffre = une année et une source. Détail dans [AGENT.md](AGENT.md).

## Licences

Code : MIT (voir `LICENSE`). Données et fiches : [Licence Ouverte 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/), comme les sources publiques dont elles sont tirées. La mise en page du site reprend celle de codedutravail.tech (licence MIT).
