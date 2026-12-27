// Fonction Netlify de la page de relecture (/relecture/).
//
// Elle fait le lien entre les relecteurs, qui n'ont pas besoin de compte GitHub, et le dépôt :
//   GET  ?action=moi              → nom du relecteur (vérifie le code)
//   GET  ?action=liste            → PR ouvertes et où en est leur relecture
//   GET  ?action=fiche&pr=N       → contenu de la fiche proposée, contrôle automatique, relectures passées
//   POST ?action=relire           → publie la relecture sur la PR ; si la fiche est validée, la fusionne
//   POST ?action=garder&pr=N      → prolonge le verrou du relecteur sur la fiche (la page l'appelle toutes les 4 min)
//   POST ?action=liberer&pr=N     → rend la fiche aux autres relecteurs
//
// Verrou : ouvrir une fiche la réserve au relecteur pendant 20 min, prolongées tant que sa page reste ouverte
// (2 h au plus). Pendant ce temps, les autres la voient « en cours de relecture » et ne peuvent pas la juger.
// Le verrou est un commentaire marqué sur la PR, supprimé à la fin de la relecture.
//
// Le code personnel du relecteur arrive dans l'en-tête « X-Code-Relecteur ».
// Variables d'environnement (réglages Netlify) :
//   GITHUB_TOKEN_RELECTURE  jeton GitHub limité à ce dépôt (lecture et écriture des PR et commentaires)
//   RELECTEURS              « Prénom:code,Prénom:code » (codes produits par scripts/codes_relecteurs.py)
//   COMPTES_RELECTEURS      facultatif, « Prénom:compte-github,Prénom:compte-github » : un relecteur ne peut pas
//                           relire une fiche déposée par l'un de ses comptes (plusieurs comptes : « a|b »)
//   DEPOT                   facultatif, « propriétaire/dépôt »
//
// Uniquement des API web standard (fetch, Request, Response, crypto) : pas de dépendance.

const DEPOT_DEFAUT = "paulanatolievienne/en-finir-avec-la-bureaucratie";
const MARQUE = "<!-- relecture-bureaucratie ";
const CHEMIN_FICHE = /^fiches\/[A-Z0-9][A-Z0-9-]*\/[a-z][a-z-]*\.md$/;
const VALIDATION = ".github/workflows/valider.yml";
const MAX_FICHIERS = 3;
const VERROU = "<!-- verrou-relecture ";
const MARQUE_AGENT = "<!-- relecture-agent ";
const ETIQUETTE_CONTROLE = "controle-humain";
const ETIQUETTE_HUMAINE = "relecture-humaine"; // relue à la main, sans agent (fiches d'identité restantes, depuis le 27/12)

// Comptes rendus des agents relecteurs publiés sur la PR (format décrit dans AGENT.md).
function lireAgent(commentaire) {
  const corps = (commentaire.body || "").trimStart();
  if (!corps.startsWith(MARQUE_AGENT)) return null;
  try {
    const d = JSON.parse(corps.slice(MARQUE_AGENT.length, corps.indexOf("-->")).trim());
    return { relecteur: commentaire.user?.login, verdict: d.verdict, sha: String(d.sha || ""), url: commentaire.html_url, quand: commentaire.created_at };
  } catch { return null; }
}
// Une fiche n'est proposée aux humains que si l'orchestrateur l'a mise en contrôle humain (étiquette, posée seulement
// après la validation d'un agent) et qu'un agent, autre que son auteur, a validé sa version actuelle. Sinon elle attend
// d'abord un agent relecteur. Si aucun compte rendu d'agent n'est visible (compte GitHub supprimé depuis), on se fie à
// l'étiquette.
function valideeParAgent(pr, agents) {
  return agents.some(a => a.verdict === "valider" && a.sha === pr.head.sha && a.relecteur !== pr.user?.login);
}
function enControleHumain(pr, agents) {
  if ((pr.labels || []).some(l => l.name === ETIQUETTE_HUMAINE)) return true;
  return (pr.labels || []).some(l => l.name === ETIQUETTE_CONTROLE) && (agents.length === 0 || valideeParAgent(pr, agents));
}
const DUREE_VERROU = 20 * 60 * 1000;
const VERROU_MAX = 2 * 3600 * 1000;

export const config = { path: "/api/relecture" };

function env(cle) {
  return globalThis.Netlify?.env?.get(cle) ?? globalThis.process?.env?.[cle] ?? "";
}

function reponse(statut, corps) {
  return new Response(JSON.stringify(corps), {
    status: statut,
    headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store" },
  });
}

class Erreur extends Error {
  constructor(statut, message) { super(message); this.statut = statut; }
}

// ---------- relecteurs ----------
function relecteurs() {
  const table = new Map();
  for (const morceau of env("RELECTEURS").split(",")) {
    const i = morceau.lastIndexOf(":");
    if (i <= 0) continue;
    const nom = morceau.slice(0, i).trim().replace(/[^\p{L}\p{N} .'-]/gu, "").slice(0, 40);
    const code = morceau.slice(i + 1).trim();
    if (nom && code.length >= 12) table.set(code, nom);
  }
  return table;
}

// Comptes GitHub de chaque relecteur, pour l'empêcher de relire ses propres fiches.
function comptesDe(nom) {
  for (const morceau of env("COMPTES_RELECTEURS").split(",")) {
    const i = morceau.lastIndexOf(":");
    if (i <= 0) continue;
    const n = morceau.slice(0, i).trim().replace(/[^\p{L}\p{N} .'-]/gu, "").slice(0, 40);
    if (n === nom) return new Set(morceau.slice(i + 1).split("|").map(c => c.trim().toLowerCase()).filter(Boolean));
  }
  return new Set();
}
function estSaFiche(nom, auteur) { return !!auteur && comptesDe(nom).has(String(auteur).toLowerCase()); }

async function empreinte(texte) {
  const h = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(texte));
  return new Uint8Array(h);
}

async function identifier(req) {
  const code = (req.headers.get("X-Code-Relecteur") || "").trim();
  if (!code) throw new Erreur(401, "Code de relecteur manquant.");
  const donne = await empreinte(code);
  let trouve = null;
  for (const [c, nom] of relecteurs()) {
    const attendu = await empreinte(c);
    let diff = 0;
    for (let i = 0; i < attendu.length; i++) diff |= attendu[i] ^ donne[i];
    if (diff === 0) trouve = nom;
  }
  if (!trouve) {
    await new Promise(r => setTimeout(r, 400));
    throw new Erreur(401, "Code de relecteur inconnu.");
  }
  return trouve;
}

// ---------- GitHub ----------
function gh(chemin, { methode = "GET", corps, brut = false, ok404 = false } = {}) {
  const jeton = env("GITHUB_TOKEN_RELECTURE");
  if (!jeton) throw new Erreur(500, "Le jeton GitHub de la relecture n'est pas configuré sur Netlify.");
  const base = env("GITHUB_API") || "https://api.github.com";
  const url = chemin.startsWith("http") ? chemin : base + chemin;
  return fetch(url, {
    method: methode,
    headers: {
      Accept: brut ? "application/vnd.github.raw+json" : "application/vnd.github+json",
      Authorization: "Bearer " + jeton,
      "X-GitHub-Api-Version": "2022-11-28",
      "User-Agent": "relecture-bureaucratie",
      ...(corps ? { "Content-Type": "application/json" } : {}),
    },
    body: corps ? JSON.stringify(corps) : undefined,
  }).then(async r => {
    if (r.status === 404 && ok404) return null;
    const texte = await r.text();
    if (!r.ok) {
      let detail = "";
      try { detail = JSON.parse(texte).message || ""; } catch { /* pas du JSON */ }
      const e = new Erreur(502, `GitHub ${r.status} sur ${methode} ${chemin.split("?")[0]}` + (detail ? ` (${detail.slice(0, 160)})` : ""));
      e.github = r.status;
      e.detail = texte.slice(0, 300);
      throw e;
    }
    return brut ? texte : (texte ? JSON.parse(texte) : null);
  });
}

async function pages(chemin, max = 10) {
  const tout = [];
  for (let p = 1; p <= max; p++) {
    const lot = await gh(chemin + (chemin.includes("?") ? "&" : "?") + `per_page=100&page=${p}`);
    tout.push(...lot);
    if (lot.length < 100) break;
  }
  return tout;
}

let compteMemo = null;
async function compte() {
  if (!compteMemo) compteMemo = (await gh("/user")).login;
  return compteMemo;
}

function lireMarque(commentaire, login) {
  const corps = commentaire.body || "";
  if (!corps.startsWith(MARQUE) || commentaire.user?.login !== login) return null;
  try {
    const d = JSON.parse(corps.slice(MARQUE.length, corps.indexOf(" -->")));
    return { ...d, quand: commentaire.created_at, url: commentaire.html_url, texte: corps.slice(corps.indexOf("-->") + 3).trim() };
  } catch { return null; }
}

// ---------- verrou de relecture ----------
function lireVerrou(commentaire, login) {
  const corps = commentaire.body || "";
  if (!corps.startsWith(VERROU) || commentaire.user?.login !== login) return null;
  try {
    const d = JSON.parse(corps.slice(VERROU.length, corps.indexOf(" -->")));
    if (!d.relecteur || !d.jusqu) return null;
    return { id: commentaire.id, relecteur: d.relecteur, debut: d.debut || commentaire.created_at, jusqu: d.jusqu };
  } catch { return null; }
}

// Le plus ancien verrou encore valable l'emporte (deux relecteurs qui ouvrent la fiche à la même seconde).
function verrouActif(verrous, maintenant = Date.now()) {
  return verrous.filter(v => Date.parse(v.jusqu) > maintenant).sort((a, b) => a.id - b.id)[0] || null;
}

const heureParis = new Intl.DateTimeFormat("fr-FR", { timeZone: "Europe/Paris", hour: "2-digit", minute: "2-digit" });

function texteVerrou(nom, debut, jusqu) {
  return VERROU + JSON.stringify({ v: 1, relecteur: nom, debut, jusqu }) + " -->\n"
    + `🔒 **${cellule(nom)}** relit cette fiche (réservée jusqu'à ${heureParis.format(new Date(jusqu))}, heure de Paris, `
    + "prolongée tant que sa page est ouverte). Ce message disparaît à la fin de la relecture.";
}

async function verrousDe(depot, numero, login, commentaires) {
  const liste = commentaires || await pages(`/repos/${depot}/issues/${numero}/comments`, 5);
  return liste.map(c => lireVerrou(c, login)).filter(Boolean);
}

async function supprimer(depot, ids) {
  for (const id of ids) await gh(`/repos/${depot}/issues/comments/${id}`, { methode: "DELETE", ok404: true }).catch(() => {});
}

function vueVerrou(v, nom) {
  return v ? { relecteur: v.relecteur, jusqu: v.jusqu, a_moi: v.relecteur === nom } : null;
}

// Ouvre (creer = true) ou prolonge le verrou du relecteur. Renvoie le verrou en vigueur, à lui ou à un autre.
async function prendreVerrou(depot, nom, numero, { creer, commentaires } = {}) {
  const login = await compte();
  const maintenant = Date.now();
  const verrous = await verrousDe(depot, numero, login, commentaires);
  await supprimer(depot, verrous.filter(v => Date.parse(v.jusqu) <= maintenant).map(v => v.id));
  const actif = verrouActif(verrous, maintenant);
  if (actif && actif.relecteur !== nom) return vueVerrou(actif, nom);
  const jusqu = new Date(maintenant + DUREE_VERROU).toISOString();
  if (actif) {
    if (maintenant - Date.parse(actif.debut) > VERROU_MAX) return vueVerrou(actif, nom);
    await gh(`/repos/${depot}/issues/comments/${actif.id}`, { methode: "PATCH", corps: { body: texteVerrou(nom, actif.debut, jusqu) } });
    return vueVerrou({ ...actif, jusqu }, nom);
  }
  if (!creer) return null;
  const debut = new Date(maintenant).toISOString();
  const cree = await gh(`/repos/${depot}/issues/${numero}/comments`, { methode: "POST", corps: { body: texteVerrou(nom, debut, jusqu) } });
  const gagnant = verrouActif(await verrousDe(depot, numero, login));
  if (gagnant && gagnant.id !== cree.id) {
    await supprimer(depot, [cree.id]);
    return vueVerrou(gagnant, nom);
  }
  return { relecteur: nom, jusqu, a_moi: true };
}

async function libererVerrou(depot, nom, numero) {
  const login = await compte();
  const verrous = await verrousDe(depot, numero, login);
  await supprimer(depot, verrous.filter(v => v.relecteur === nom || Date.parse(v.jusqu) <= Date.now()).map(v => v.id));
  return { ok: true };
}

function situation(pr, relectures) {
  const der = relectures[relectures.length - 1];
  if (!der) return "a_relire";
  if (der.verdict === "valider") return der.sha === pr.head.sha ? "validee" : "a_relire";
  return der.sha === pr.head.sha ? "en_correction" : "corrigee";
}

// ---------- actions ----------
async function liste(depot, nom) {
  const prs = (await pages(`/repos/${depot}/pulls?state=open&sort=created&direction=asc`, 5)).filter(p => !p.draft);
  const login = await compte();
  // Seules les fiches étiquetées « contrôle humain » peuvent être proposées aux humains : on ne lit que leurs
  // commentaires (relectures, verrous, comptes rendus d'agents), PR par PR, dix à la fois. Lire tous les commentaires
  // du dépôt depuis la plus ancienne PR ouverte dépassait la limite de pages et oubliait les plus récents.
  const etiquetees = prs.filter(p => (p.labels || []).some(l => l.name === ETIQUETTE_CONTROLE || l.name === ETIQUETTE_HUMAINE));
  const commentairesParPr = new Map();
  for (let i = 0; i < etiquetees.length; i += 10)
    await Promise.all(etiquetees.slice(i, i + 10).map(async p =>
      commentairesParPr.set(p.number, await pages(`/repos/${depot}/issues/${p.number}/comments`, 5))));
  return prs.map(p => {
    const com = commentairesParPr.get(p.number) || [];
    const rel = com.map(c => lireMarque(c, login)).filter(Boolean);
    return {
      pr: p.number, titre: p.title, auteur: p.user?.login, cree: p.created_at, maj: p.updated_at,
      sha: p.head.sha, situation: situation(p, rel), relectures: rel.length,
      dernier_relecteur: rel.length ? rel[rel.length - 1].relecteur : null,
      verrou: vueVerrou(verrouActif(com.map(c => lireVerrou(c, login)).filter(Boolean)), nom),
      propre: estSaFiche(nom, p.user?.login),
      controle_humain: enControleHumain(p, com.map(lireAgent).filter(Boolean)),
    };
  });
}

async function etatControle(depot, sha) {
  const r = await gh(`/repos/${depot}/actions/runs?head_sha=${sha}&per_page=30`);
  const runs = (r.workflow_runs || []).filter(w => w.path === VALIDATION || (w.path || "").startsWith(VALIDATION + "@"));
  runs.sort((a, b) => (b.run_started_at || b.created_at).localeCompare(a.run_started_at || a.created_at));
  const d = runs[0];
  if (!d) return { etat: "absent" };
  if (d.status === "waiting" || d.status === "action_required" || d.conclusion === "action_required")
    return { etat: "approbation", url: d.html_url };
  if (d.status !== "completed") return { etat: "en_cours", url: d.html_url };
  return { etat: d.conclusion === "success" ? "succes" : "echec", url: d.html_url };
}

function fichiersAcceptables(fichiers) {
  return fichiers.length > 0 && fichiers.length <= MAX_FICHIERS &&
    fichiers.every(f => CHEMIN_FICHE.test(f.filename) && f.status !== "removed" && f.status !== "renamed");
}

async function fiche(depot, numero, nom) {
  const pr = await gh(`/repos/${depot}/pulls/${numero}`);
  const fichiers = await gh(`/repos/${depot}/pulls/${numero}/files?per_page=100`);
  const login = await compte();
  const commentaires = await pages(`/repos/${depot}/issues/${numero}/comments`, 5);
  const relectures = commentaires.map(c => lireMarque(c, login)).filter(Boolean);
  const contenus = [];
  for (const f of fichiers.filter(f => CHEMIN_FICHE.test(f.filename) && f.status !== "removed").slice(0, MAX_FICHIERS)) {
    const contenu = await gh(f.contents_url, { brut: true });
    const avant = f.status === "added" ? null
      : await gh(`/repos/${depot}/contents/${f.filename}?ref=${pr.base.ref}`, { brut: true, ok404: true });
    contenus.push({ chemin: f.filename, statut: f.status, contenu, avant });
  }
  return {
    pr: pr.number, titre: pr.title, auteur: pr.user?.login, url: pr.html_url, etat: pr.merged ? "fusionnee" : pr.state,
    sha: pr.head.sha, cree: pr.created_at, description: (pr.body || "").slice(0, 3000),
    fichiers: contenus, autres_fichiers: fichiers.filter(f => !CHEMIN_FICHE.test(f.filename)).map(f => f.filename),
    fusion_auto_possible: fichiersAcceptables(fichiers),
    controle: await etatControle(depot, pr.head.sha),
    relectures, situation: situation(pr, relectures),
    propre: estSaFiche(nom, pr.user?.login),
    controle_humain: enControleHumain(pr, commentaires.map(lireAgent).filter(Boolean)),
    agents: commentaires.map(lireAgent).filter(Boolean),
    ...(await (async () => {
      if (pr.state !== "open" || estSaFiche(nom, pr.user?.login)) return { verrou: null };
      try { return { verrou: await prendreVerrou(depot, nom, numero, { creer: true, commentaires }) }; }
      catch (e) { return { verrou: null, verrou_erreur: e.message }; }
    })()),
  };
}

function cellule(t) {
  return String(t || "").replace(/\r?\n/g, " ").replace(/\|/g, "\\|").replace(/</g, "&lt;").replace(/>/g, "&gt;").trim();
}

function texteRelecture(nom, d, sha) {
  const valide = d.verdict === "valider";
  const marque = MARQUE + JSON.stringify({ v: 1, relecteur: nom, verdict: d.verdict, sha }) + " -->";
  let t = marque + "\n" + (valide ? "## Relecture : fiche validée ✅\n\n" : "## Relecture : corrections demandées\n\n");
  t += `Relu par **${cellule(nom)}** sur la version \`${sha.slice(0, 7)}\`.\n\n`;
  const fautes = d.champs.filter(c => !c.ok);
  if (fautes.length) {
    t += "| Champ | À corriger |\n|---|---|\n";
    for (const c of fautes) t += `| \`${cellule(c.champ)}\` | ${cellule(c.remarque) || "valeur ou source à revoir"} |\n`;
    t += "\n";
  }
  const justes = d.champs.filter(c => c.ok).map(c => "`" + cellule(c.champ) + "`");
  if (justes.length) t += `Vérifiés contre leur source : ${justes.join(", ")}.\n\n`;
  const remarques = d.champs.filter(c => c.ok && c.remarque);
  for (const c of remarques) t += `- \`${cellule(c.champ)}\` : ${cellule(c.remarque)}\n`;
  if (remarques.length) t += "\n";
  if (d.remarque) t += `**Remarque générale :** ${cellule(d.remarque)}\n\n`;
  t += valide ? "La fiche est fusionnée automatiquement si le contrôle automatique est vert."
    : "Corrige **la même PR** (nouveau commit sur la même branche) : la fiche sera relue de nouveau.";
  return t;
}

function lireDemande(d) {
  if (!d || typeof d !== "object") throw new Erreur(400, "Demande illisible.");
  const pr = Number(d.pr);
  if (!Number.isInteger(pr) || pr <= 0) throw new Erreur(400, "Numéro de PR manquant.");
  if (typeof d.sha !== "string" || !/^[0-9a-f]{40}$/.test(d.sha)) throw new Erreur(400, "Version de la fiche manquante.");
  if (!["valider", "corriger"].includes(d.verdict)) throw new Erreur(400, "Verdict inconnu.");
  if (!Array.isArray(d.champs) || d.champs.length > 80) throw new Erreur(400, "Liste des champs illisible.");
  const champs = d.champs.map(c => ({
    champ: String(c?.champ || "").slice(0, 60),
    ok: c?.ok === true,
    remarque: String(c?.remarque || "").slice(0, 1000),
  })).filter(c => c.champ);
  const remarque = String(d.remarque || "").slice(0, 3000);
  if (d.verdict === "valider" && (!champs.length || champs.some(c => !c.ok)))
    throw new Erreur(400, "Pour valider, chaque champ doit être coché « juste ».");
  if (d.verdict === "corriger" && !champs.some(c => !c.ok) && !remarque.trim())
    throw new Erreur(400, "Indique au moins un champ faux ou une remarque.");
  return { pr, sha: d.sha, verdict: d.verdict, champs, remarque };
}

async function relire(depot, nom, demande) {
  const d = lireDemande(demande);
  const pr = await gh(`/repos/${depot}/pulls/${d.pr}`);
  if (pr.state !== "open") throw new Erreur(409, pr.merged ? "Cette fiche a déjà été fusionnée." : "Cette PR est fermée.");
  if (estSaFiche(nom, pr.user?.login))
    throw new Erreur(403, "Tu ne peux pas relire une fiche que tu as déposée : un autre relecteur s'en chargera.");
  if (pr.head.sha !== d.sha)
    throw new Erreur(409, "La fiche a été modifiée pendant ta relecture : recharge-la pour relire la nouvelle version.");
  const autre = verrouActif(await verrousDe(depot, d.pr, await compte()));
  if (autre && autre.relecteur !== nom)
    throw new Erreur(409, `${autre.relecteur} relit cette fiche en ce moment : choisis-en une autre.`);
  const fichiers = await gh(`/repos/${depot}/pulls/${d.pr}/files?per_page=100`);
  if (d.verdict === "valider") {
    const agents = (await pages(`/repos/${depot}/issues/${d.pr}/comments`, 5)).map(lireAgent).filter(Boolean);
    if (!enControleHumain(pr, agents))
      throw new Erreur(409, "Un agent doit d'abord relire et valider cette version de la fiche : elle n'est pas encore en contrôle humain.");
    if (!fichiersAcceptables(fichiers))
      throw new Erreur(422, "Cette PR touche d'autres fichiers que des fiches : elle doit être fusionnée par un mainteneur.");
    const controle = await etatControle(depot, d.sha);
    if (controle.etat === "approbation")
      throw new Erreur(409, "Le contrôle automatique attend l'autorisation d'un mainteneur sur GitHub (premier envoi de ce contributeur).");
    if (controle.etat === "en_cours" || controle.etat === "absent")
      throw new Erreur(409, "Le contrôle automatique n'est pas terminé : réessaie dans quelques minutes.");
    if (controle.etat !== "succes")
      throw new Erreur(409, "Le contrôle automatique a trouvé des erreurs : demande plutôt une correction.");
    if (pr.mergeable === false) throw new Erreur(409, "La PR est en conflit avec la branche principale : demande une correction.");
  }
  await gh(`/repos/${depot}/issues/${d.pr}/comments`, { methode: "POST", corps: { body: texteRelecture(nom, d, d.sha) } });
  await libererVerrou(depot, nom, d.pr).catch(() => {});
  if (d.verdict !== "valider") return { ok: true, fusion: false, message: "Corrections demandées : l'agent va les reprendre." };
  try {
    await gh(`/repos/${depot}/pulls/${d.pr}/merge`, {
      methode: "PUT",
      corps: { merge_method: "squash", sha: d.sha, commit_title: `${pr.title} (#${d.pr})`, commit_message: `Relu et validé par ${nom}.` },
    });
    return { ok: true, fusion: true, message: "Fiche validée et publiée. Merci !" };
  } catch (e) {
    return { ok: true, fusion: false, message: "Relecture enregistrée, mais la fusion a échoué (" + (e.github || "?") + ") : un mainteneur la fera." };
  }
}

export default async function relecture(req) {
  try {
    const url = new URL(req.url);
    const action = url.searchParams.get("action");
    const depot = env("DEPOT") || DEPOT_DEFAUT;
    const nom = await identifier(req);
    if (req.method === "GET" && action === "moi") return reponse(200, { nom });
    if (req.method === "GET" && action === "liste") return reponse(200, { nom, prs: await liste(depot, nom) });
    if (["fiche", "garder", "liberer"].includes(action)) {
      const n = Number(url.searchParams.get("pr"));
      if (!Number.isInteger(n) || n <= 0) throw new Erreur(400, "Numéro de PR manquant.");
      if (req.method === "GET" && action === "fiche") return reponse(200, await fiche(depot, n, nom));
      if (req.method === "POST" && action === "garder") return reponse(200, { verrou: await prendreVerrou(depot, nom, n, { creer: false }) });
      if (req.method === "POST" && action === "liberer") return reponse(200, await libererVerrou(depot, nom, n));
    }
    if (req.method === "POST" && action === "relire") {
      let corps;
      try { corps = await req.json(); } catch { throw new Erreur(400, "Demande illisible."); }
      return reponse(200, await relire(depot, nom, corps));
    }
    throw new Erreur(404, "Action inconnue.");
  } catch (e) {
    if (e instanceof Erreur) return reponse(e.statut, { erreur: e.message });
    return reponse(500, { erreur: "Erreur inattendue." });
  }
}
