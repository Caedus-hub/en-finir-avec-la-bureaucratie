"use strict";
// Page de relecture : liste les fiches proposées, affiche chaque information à côté de sa source,
// envoie le verdict du relecteur à la fonction Netlify (/api/relecture), qui écrit sur GitHub.

const API = "/api/relecture";
const CLE_CODE = "relecture-code";
const $ = id => document.getElementById(id);

const LIBELLES = {
  nom_officiel: ["Nom officiel", "Le nom est-il écrit exactement comme sur la source ?"],
  sigle: ["Sigle", "Le sigle figure-t-il sur la source ?"],
  siren: ["SIREN", "Le numéro est-il le même sur la page Sirene, pour la bonne entité ?"],
  categorie_juridique: ["Catégorie juridique", "Le code à 4 chiffres est-il celui de la « nature juridique » sur la page Sirene ?"],
  statut_juridique: ["Statut", "Le statut est-il celui que donne la source ?"],
  tutelle: ["Tutelle", "Les ministères de tutelle sont-ils ceux que cite la source ?"],
  texte_fondateur: ["Texte fondateur", "La référence du texte est-elle exacte ?"],
  annee_creation: ["Année de création", "L'année se lit-elle sur la source ? Attention : la date Sirene est souvent une date d'immatriculation."],
  siege: ["Siège", "La commune du siège est-elle la bonne ?"],
  site_officiel: ["Site officiel", "L'adresse est-elle bien le site de l'entité ?"],
  perimetre: ["Périmètre", "Le classement (inclus, hors-champ, doublon…) est-il justifié par la source ?"],
  perimetre_motif: ["Motif du périmètre", "La justification est-elle factuelle et appuyée par la source ?"],
  rattachement: ["Rattachement", "L'entité de rattachement est-elle la bonne ?"],
  annee_des_donnees: ["Année des données", "L'année correspond-elle aux chiffres de la fiche ?"],
  notes: ["Notes", "Les notes sont-elles factuelles, sans opinion ni nom de personne ?"],
};
const IGNORES = new Set(["entite", "bloc", "sources", "texte_fondateur_url"]);
const LIGNE_SOURCE = /^([a-z_]+(?:\s*,\s*[a-z_]+)*)\s*:\s*(https?:\/\/\S+)$/;

let code = "";
let entites = null;
let courante = null;   // fiche affichée
let verdicts = {};     // champ → { ok: true|false|null, remarque }

// ---------- outils ----------
function el(tag, texte, classe) {
  const n = document.createElement(tag);
  if (texte !== undefined && texte !== null) n.textContent = texte;
  if (classe) n.className = classe;
  return n;
}
function lienExterne(href, texte) {
  const a = el("a", texte);
  if (/^https?:\/\//.test(href)) { a.href = href; a.target = "_blank"; a.rel = "noopener noreferrer"; }
  return a;
}
function icone(nom) {
  const s = document.createElementNS("http://www.w3.org/2000/svg", "svg");
  s.setAttribute("class", "icon"); s.setAttribute("aria-hidden", "true");
  const u = document.createElementNS("http://www.w3.org/2000/svg", "use");
  u.setAttribute("href", "#icon-" + nom);
  s.append(u);
  return s;
}
function ilYa(iso) {
  if (!iso) return "";
  const m = Math.round((Date.now() - new Date(iso)) / 60000);
  if (m < 2) return "à l'instant";
  if (m < 60) return "il y a " + m + " min";
  const h = Math.round(m / 60);
  if (h < 36) return "il y a " + h + " h";
  return "il y a " + Math.round(h / 24) + " j";
}
function hote(url) { try { return new URL(url).hostname.replace(/^www\./, ""); } catch { return url; } }
const heure = iso => new Date(iso).toLocaleTimeString("fr-FR", { hour: "2-digit", minute: "2-digit" });

// ---------- sources : la page lisible d'abord, l'adresse d'API en second (pour les agents) ----------
const NOMS_SITES = {
  "annuaire-entreprises.data.gouv.fr": "Annuaire des entreprises (Sirene)",
  "lannuaire.service-public.gouv.fr": "Annuaire de l'administration",
  "legifrance.gouv.fr": "Légifrance",
  "data.economie.gouv.fr": "data.economie.gouv.fr",
};
const UUID = /[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/;
function estMachine(url) {
  return /^https?:\/\/(recherche-entreprises\.api\.gouv\.fr|api-lannuaire\.service-public\.fr|echanges\.dila\.gouv\.fr)\//i.test(url)
    || /^https?:\/\/(api\.[^/?#]*|[^/?#]*\.api\.[^/?#]*)([/?#]|$)|^https?:\/\/[^/?#]+\/([^?#]*\/)?api\/|\.(json|xml|zip|gz)([?#]|$)/i.test(url);
}
// Page lisible équivalente à une adresse d'API, pour les fiches déposées avant la règle des deux liens.
function equivalentLisible(url, ent, toutes) {
  try {
    const u = new URL(url);
    if (u.hostname === "recherche-entreprises.api.gouv.fr") {
      const q = (u.searchParams.get("q") || "").replace(/\s/g, "");
      const siren = /^\d{9}$/.test(q) ? q : (/^\d{9}$/.test(ent.siren || "") ? ent.siren : "");
      return siren ? "https://annuaire-entreprises.data.gouv.fr/entreprise/" + siren : null;
    }
    if (u.hostname === "api-lannuaire.service-public.fr") {
      const id = (decodeURIComponent(url).match(UUID) || [])[0];
      if (!id) return null;
      return toutes.find(x => x.includes("lannuaire.service-public.gouv.fr") && x.includes(id))
        || "https://lannuaire.service-public.gouv.fr/gouvernement/" + id;
    }
    if (u.hostname === "echanges.dila.gouv.fr")
      return /legifrance\.gouv\.fr/.test(ent.texte_fondateur_url || "") ? ent.texte_fondateur_url : null;
  } catch { /* adresse illisible */ }
  return null;
}
function nomSite(url) { const h = hote(url); return NOMS_SITES[h] || h; }

async function api(action, { methode = "GET", params = {}, corps } = {}) {
  const q = new URLSearchParams({ action, ...params });
  const r = await fetch(API + "?" + q, {
    method: methode,
    headers: { "X-Code-Relecteur": code, ...(corps ? { "Content-Type": "application/json" } : {}) },
    body: corps ? JSON.stringify(corps) : undefined,
    cache: "no-store",
  });
  let d = {};
  try { d = await r.json(); } catch { /* réponse vide */ }
  if (r.status === 401) { deconnecter(d.erreur || "Code inconnu."); throw new Error("401"); }
  if (!r.ok) throw new Error(d.erreur || "Erreur " + r.status);
  return d;
}

function vue(nom) {
  for (const v of ["login", "liste", "fiche"]) $("v-" + v).hidden = v !== nom;
  window.scrollTo(0, 0);
}

// ---------- fiche Markdown ----------
function lireEntete(texte) {
  texte = (texte || "").replace(/^﻿/, "").replace(/\r\n/g, "\n");
  if (!texte.startsWith("---\n")) return [{}, texte];
  const fin = texte.indexOf("\n---", 4);
  if (fin < 0) return [{}, texte];
  const ent = {};
  let cle = null;
  for (const l of texte.slice(4, fin).split("\n")) {
    if (!l.trim() || l.trim().startsWith("#")) continue;
    const item = l.match(/^\s+-\s?(.*)$/);
    if (item && cle) {
      if (!Array.isArray(ent[cle])) ent[cle] = [];
      const v = item[1].trim().replace(/^(["'])(.*)\1$/, "$2");
      if (v) ent[cle].push(v);
      continue;
    }
    const kv = l.match(/^([a-z_]+):\s*(.*)$/);
    if (kv) { cle = kv[1]; ent[cle] = kv[2].trim().replace(/^(["'])(.*)\1$/, "$2"); }
  }
  return [ent, texte.slice(fin + 4)];
}

function sourcesParChamp(ent) {
  const parChamp = {}, libres = [];
  const toutes = (Array.isArray(ent.sources) ? ent.sources : []).map(s => (s.match(LIGNE_SOURCE) || [])[2] || s);
  const ajouter = (c, u) => { const l = (parChamp[c] ||= []); if (!l.includes(u)) l.push(u); };
  for (const s of Array.isArray(ent.sources) ? ent.sources : []) {
    const m = s.match(LIGNE_SOURCE);
    if (m) for (const c of m[1].split(",")) ajouter(c.trim(), m[2]);
    else if (/^https?:\/\//.test(s)) libres.push(s);
  }
  if (ent.texte_fondateur_url && /^https?:\/\//.test(ent.texte_fondateur_url)) ajouter("texte_fondateur", ent.texte_fondateur_url);
  // Un champ qui n'a qu'une adresse d'API reçoit sa page lisible équivalente (fiches anciennes).
  for (const [c, l] of Object.entries(parChamp)) {
    if (l.some(u => !estMachine(u))) continue;
    for (const u of [...l]) { const e = equivalentLisible(u, ent, toutes); if (e) ajouter(c, e); }
  }
  // La page lisible d'abord, l'adresse d'API ensuite.
  for (const l of Object.values(parChamp)) l.sort((a, b) => estMachine(a) - estMachine(b));
  if (parChamp.perimetre) parChamp.perimetre_motif ||= parChamp.perimetre;
  return { parChamp, libres };
}

function enLigne(texte, parent) {
  const re = /\*\*(.+?)\*\*|\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)|(https?:\/\/[^\s)]+)/g;
  let i = 0, m;
  while ((m = re.exec(texte))) {
    parent.append(texte.slice(i, m.index));
    if (m[1]) parent.append(el("strong", m[1]));
    else parent.append(lienExterne(m[3] || m[4], m[2] || m[4]));
    i = re.lastIndex;
  }
  parent.append(texte.slice(i));
}
function markdown(md, parent) {
  let ul = null;
  for (const brut of md.split("\n")) {
    const l = brut.trimEnd();
    const h = l.match(/^#{2,4}\s+(.*)/);
    const li = l.match(/^\s*[-*]\s+(.*)/);
    if (li) { if (!ul) { ul = el("ul"); parent.append(ul); } const x = el("li"); enLigne(li[1], x); ul.append(x); continue; }
    ul = null;
    if (h) parent.append(el("h3", h[1]));
    else if (l.trim()) { const p = el("p"); enLigne(l, p); parent.append(p); }
  }
}

// Découpe le corps en sections « ## Titre ». Pour le bloc identité, tout le corps forme les « notes ».
function sections(corps, bloc) {
  const propre = corps.replace(/<!--[\s\S]*?-->/g, "").trim();
  if (!propre) return [];
  if (bloc === "identite") return [{ cle: "notes", titre: "Notes", texte: propre.replace(/^##\s+Notes\s*\n/, "") }];
  const res = [];
  for (const morceau of ("\n" + propre).split(/\n(?=##\s)/)) {
    const m = morceau.trim().match(/^##\s+(.*)\n?([\s\S]*)$/);
    if (m && m[2].trim()) res.push({ cle: "section:" + m[1].trim(), titre: m[1].trim(), texte: m[2].trim() });
    else if (!m && morceau.trim()) res.push({ cle: "section:introduction", titre: "Introduction", texte: morceau.trim() });
  }
  return res;
}

// ---------- connexion ----------
function deconnecter(message) {
  code = "";
  localStorage.removeItem(CLE_CODE);
  $("who").hidden = $("logout").hidden = true;
  vue("login");
  $("login-error").hidden = !message;
  $("login-error").textContent = message || "";
}

async function connecter(nouveau) {
  code = nouveau.trim();
  const d = await api("moi");
  localStorage.setItem(CLE_CODE, code);
  $("who").textContent = d.nom;
  $("who").hidden = $("logout").hidden = false;
  return d.nom;
}

// ---------- liste ----------
const GROUPES = [
  { id: "a_relire", titre: "À contrôler", aide: "Validées par un agent, elles attendent un humain : première fiche d'un agent, première validation d'un agent relecteur, ou tirage au sort (5 %). Contrôle humain : 3 points par fiche. Depuis le 27/12, les fiches d'identité qui restaient à relire y sont aussi : elles se relisent à la main, sans agent.", situations: ["a_relire", "corrigee"], humain: true },
  { id: "validee", titre: "Validées, publication en attente", aide: "La fusion automatique n'a pas abouti : un mainteneur s'en charge.", situations: ["validee"] },
  { id: "en_correction", titre: "En attente de correction par l'agent", aide: "Une fois corrigées, elles seront relues par un agent, puis reviendront ici dans « À contrôler ».", situations: ["en_correction"] },
];

function nomEntite(titre) {
  const m = (titre || "").match(/^\s*([a-z-]+)\s*·\s*([A-Z0-9-]+)/);
  if (!m) return { titre, sous: "" };
  const e = entites?.get(m[2]);
  return { titre: e ? e.nom + (e.sigle && e.sigle !== e.nom ? " (" + e.sigle + ")" : "") : m[2], sous: "Bloc « " + m[1] + " » · " + m[2] };
}

async function afficherListe() {
  liberer();
  vue("liste");
  history.replaceState(null, "", location.pathname);
  $("liste-status").hidden = false;
  $("liste-status").textContent = "Chargement des fiches…";
  $("liste-groupes").replaceChildren();
  let d;
  try { d = await api("liste"); } catch (e) { if (e.message !== "401") $("liste-status").textContent = e.message; return; }
  const box = $("liste-groupes");
  // Les fiches qu'aucun agent n'a encore validées ne sont pas proposées aux humains : on indique seulement leur nombre.
  const enAttente = p => ["a_relire", "corrigee"].includes(p.situation) && !p.controle_humain;
  const attente = d.prs.filter(enAttente).length;
  const visibles = d.prs.length - attente;
  $("liste-status").textContent = visibles ? "" : "Aucune fiche n'attend de contrôle humain pour le moment. Reviens un peu plus tard !";
  $("liste-status").hidden = !!visibles;
  for (const g of GROUPES) {
    // Les fiches qu'un autre relecteur a ouvertes passent en fin de liste.
    const prs = d.prs.filter(p => g.situations.includes(p.situation) && (g.humain === undefined || !!p.controle_humain === g.humain))
      .sort((a, b) => !!((a.verrou && !a.verrou.a_moi) || a.propre) - !!((b.verrou && !b.verrou.a_moi) || b.propre));
    if (!prs.length) continue;
    const sec = el("section", undefined, "groupe");
    sec.append(el("h2", g.titre + " (" + prs.length + ")"), el("p", g.aide));
    const ul = el("ul", undefined, "cartes");
    for (const p of prs) {
      const li = el("li", undefined, "carte");
      const t = el("div", undefined, "carte-texte");
      const n = nomEntite(p.titre);
      const titre = el("div", n.titre, "carte-titre");
      if (p.situation === "corrigee") titre.append(el("span", "corrigée", "badge b-corrigee"));
      const pris = (p.verrou && !p.verrou.a_moi) || p.propre;
      if (p.propre) titre.append(el("span", "ta fiche", "badge b-verrou"));
      if (p.verrou && !p.verrou.a_moi) titre.append(el("span", "en cours de relecture par " + p.verrou.relecteur, "badge b-verrou"));
      if (p.verrou?.a_moi) titre.append(el("span", "tu la relis", "badge b-corrigee"));
      t.append(titre, el("div", [n.sous, "proposée par @" + p.auteur, ilYa(p.cree),
        p.dernier_relecteur ? "dernière relecture : " + p.dernier_relecteur : ""].filter(Boolean).join(" · "), "carte-sous"));
      const relire = g.id === "a_relire" && !pris;
      const b = el("button", relire ? "Relire" : "Voir", "button " + (relire ? "primary" : "secondary"));
      b.type = "button";
      b.addEventListener("click", () => afficherFiche(p.pr));
      li.append(t, b);
      ul.append(li);
    }
    sec.append(ul);
    box.append(sec);
  }
  if (attente) box.append(el("p", attente + (attente > 1 ? " autres fiches attendent" : " autre fiche attend")
    + " d'abord la relecture d'un agent. Elles apparaîtront dans « À contrôler » si un contrôle humain est demandé.", "vides"));
}

// ---------- une fiche ----------
function alerte(classe, contenu) {
  const d = el("div", undefined, "alerte " + classe);
  if (typeof contenu === "string") d.textContent = contenu; else d.append(...contenu);
  return d;
}

function ligneChamp(cle, titre, aide, remplirValeur, sources, exigerSource) {
  const li = el("li", undefined, "ligne");
  li.dataset.champ = cle;
  const c = el("div", titre, "l-champ");
  if (aide) c.append(el("span", aide, "l-aide"));
  const v = el("div", undefined, "l-valeur");
  remplirValeur(v);
  if (sources.length) {
    const s = el("div", undefined, "l-sources");
    const lisibles = sources.filter(u => !estMachine(u)), machines = sources.filter(estMachine);
    lisibles.forEach((u, i) => { const a = lienExterne(u, "Source" + (lisibles.length > 1 ? " " + (i + 1) : "") + " : " + nomSite(u)); a.append(icone("external")); s.append(a); });
    if (!lisibles.length) s.append(el("span", "Pas de page lisible pour cette information : demande-la à l'agent.", "sans-source"));
    machines.forEach(u => { const a = lienExterne(u, "données brutes pour les agents (" + hote(u) + ")"); a.className = "source-machine"; s.append(a); });
    v.append(s);
  } else if (exigerSource) {
    v.append(el("div", "Aucune source pour cette information.", "sans-source"));
  }
  const choix = el("div", undefined, "l-choix");
  const bOk = el("button", "✓ Juste", "choix c-ok");
  const bKo = el("button", "✗ Faux", "choix c-faux");
  for (const b of [bOk, bKo]) { b.type = "button"; b.setAttribute("aria-pressed", "false"); }
  bOk.setAttribute("aria-label", "Juste : " + titre);
  bKo.setAttribute("aria-label", "Faux : " + titre);
  const rem = el("div", undefined, "l-remarque");
  const ajout = el("button", "Ajouter une remarque", "ajout-remarque");
  ajout.type = "button";
  const zone = el("textarea");
  zone.rows = 2; zone.maxLength = 1000; zone.hidden = true;
  zone.placeholder = "Ce qui ne va pas, en une phrase (par exemple : la source donne 1972).";
  zone.setAttribute("aria-label", "Remarque sur " + titre);
  rem.append(ajout, zone);
  verdicts[cle] = { ok: null, remarque: "" };
  const regler = ok => {
    verdicts[cle].ok = verdicts[cle].ok === ok ? null : ok;
    bOk.setAttribute("aria-pressed", String(verdicts[cle].ok === true));
    bKo.setAttribute("aria-pressed", String(verdicts[cle].ok === false));
    li.classList.toggle("ok", verdicts[cle].ok === true);
    li.classList.toggle("faux", verdicts[cle].ok === false);
    if (verdicts[cle].ok === false) { zone.hidden = false; ajout.hidden = true; zone.focus(); }
    majVerdict();
  };
  bOk.addEventListener("click", () => regler(true));
  bKo.addEventListener("click", () => regler(false));
  ajout.addEventListener("click", () => { zone.hidden = false; ajout.hidden = true; zone.focus(); });
  zone.addEventListener("input", () => { verdicts[cle].remarque = zone.value; majVerdict(); });
  choix.append(bOk, bKo);
  li.append(c, v, choix, rem);
  return li;
}

function valeurTexte(v) { return Array.isArray(v) ? v.join(" ; ") : (v || ""); }

function rendreFichier(f, box) {
  const [ent, corps] = lireEntete(f.contenu);
  const [avant] = f.avant ? lireEntete(f.avant) : [null];
  const { parChamp, libres } = sourcesParChamp(ent);
  const parSource = ent.bloc === "identite";
  if ((courante.fichiers || []).length > 1) box.append(el("h2", f.chemin, "fichier-titre"));
  const ul = el("ul", undefined, "lignes");
  const vides = [], introuvables = [];
  for (const [k, v] of Object.entries(ent)) {
    if (IGNORES.has(k)) continue;
    if (v === "" || (Array.isArray(v) && !v.length)) { vides.push(LIBELLES[k]?.[0] || k); continue; }
    if (v === "introuvable") { introuvables.push(LIBELLES[k]?.[0] || k); continue; }
    const [titre, aide] = LIBELLES[k] || [k, ""];
    const ancien = avant && valeurTexte(avant[k]) !== valeurTexte(v) ? valeurTexte(avant[k]) : null;
    const sources = parChamp[k] || (parSource ? [] : libres);
    ul.append(ligneChamp(k, titre, aide, n => {
      if (Array.isArray(v)) { const l = el("ul"); v.forEach(x => { const i = el("li"); enLigne(x, i); l.append(i); }); n.append(l); }
      else enLigne(v, n);
      if (ancien !== null) { const a = el("span", "Avant : ", "l-avant"); a.append(el("s", ancien || "(vide)")); n.append(a); }
    }, sources, parSource && v !== "aucun" && k !== "perimetre_motif"));
  }
  for (const s of sections(corps, ent.bloc)) {
    const [titre, aide] = LIBELLES[s.cle] || [s.titre, "Chaque chiffre est-il daté et renvoie-t-il à une source ?"];
    ul.append(ligneChamp(s.cle, titre, aide, n => markdown(s.texte, n), parSource ? [] : libres, false));
  }
  box.append(ul);
  if (introuvables.length) box.append(el("p", "Marqués « introuvable » par l'agent (il explique dans les notes où il a cherché) : " + introuvables.join(", ") + ". C'est permis : mieux vaut une case vide qu'une valeur inventée. Si tu trouves l'information dans une source officielle, donne le lien dans la remarque générale.", "vides"));
  if (vides.length) box.append(el("p", "Champs laissés vides par l'agent : " + vides.join(", ") + ". Si l'un d'eux se trouve facilement, dis-le dans la remarque générale.", "vides"));
}

function majVerdict() {
  const valeurs = Object.values(verdicts);
  const tousJustes = valeurs.length > 0 && valeurs.every(v => v.ok === true);
  const unFaux = valeurs.some(v => v.ok === false);
  const restants = valeurs.filter(v => v.ok === null).length;
  const remarque = $("remarque").value.trim();
  const c = courante;
  const bloque = !c.fusion_auto_possible ? "Cette PR touche d'autres fichiers : un mainteneur la publiera."
    : !c.controle_humain ? "Un agent doit d'abord relire et valider cette version : la validation humaine sera possible ensuite."
    : c.controle.etat === "echec" ? "Le contrôle automatique a trouvé des erreurs : demande une correction."
    : c.controle.etat === "approbation" ? "Le contrôle automatique attend l'autorisation d'un mainteneur sur GitHub."
    : c.controle.etat !== "succes" ? "Le contrôle automatique n'est pas terminé : la validation sera possible dans quelques minutes." : "";
  $("b-valider").disabled = !tousJustes || unFaux || !!bloque;
  $("b-corriger").disabled = !(unFaux || remarque);
  let aide;
  if (unFaux) aide = "Au moins une information est fausse : demande une correction.";
  else if (restants) aide = restants + " information" + (restants > 1 ? "s" : "") + " à vérifier avant de pouvoir valider.";
  else aide = bloque || "Tout est juste : tu peux valider. La fiche sera publiée tout de suite.";
  $("verdict-aide").textContent = aide;
}

// ---------- verrou : une fiche n'est relue que par une personne à la fois ----------
let garde = null, prVerrou = null;
function liberer() {
  clearInterval(garde); garde = null;
  if (!prVerrou || !code) return;
  const n = prVerrou; prVerrou = null;
  fetch(API + "?action=liberer&pr=" + n, { method: "POST", keepalive: true, headers: { "X-Code-Relecteur": code } }).catch(() => {});
}
function surveiller(numero) {
  prVerrou = numero;
  garde = setInterval(async () => {
    try {
      const r = await api("garder", { methode: "POST", params: { pr: numero } });
      if (!r.verrou?.a_moi) perdreVerrou(r.verrou);
    } catch { /* réseau : on réessaiera */ }
  }, 4 * 60 * 1000);
}
function perdreVerrou(v) {
  clearInterval(garde); garde = null; prVerrou = null;
  $("verdict").hidden = true;
  $("fiche-alertes").prepend(alerte("ko", v
    ? v.relecteur + " a repris cette fiche : ta relecture ne peut plus être envoyée. Choisis une autre fiche."
    : "Ta réservation de cette fiche a expiré (plus de 2 h). Recharge la page pour la reprendre si personne d'autre ne l'a ouverte."));
}

async function afficherFiche(numero) {
  liberer();
  vue("fiche");
  history.replaceState(null, "", "#pr-" + numero);
  verdicts = {};
  courante = null;
  $("fiche-title").textContent = "Chargement…";
  for (const id of ["fiche-meta", "fiche-alertes", "fiche-corps"]) $(id).replaceChildren();
  $("fiche-entite").hidden = true;
  $("verdict").hidden = true;
  $("resultat").hidden = true;
  $("remarque").value = "";
  let d;
  try { d = await api("fiche", { params: { pr: numero } }); }
  catch (e) { if (e.message !== "401") $("fiche-title").textContent = e.message; return; }
  courante = d;
  const n = nomEntite(d.titre);
  $("fiche-title").textContent = n.titre;
  const meta = $("fiche-meta");
  meta.append((n.sous ? n.sous + " · " : "") + "proposée par @" + d.auteur + " " + ilYa(d.cree) + " · ");
  meta.append(lienExterne(d.url, "PR n° " + d.pr + " sur GitHub"));

  const alertes = $("fiche-alertes");
  const pris = (d.verrou && !d.verrou.a_moi) || d.propre;
  if (d.propre) alertes.append(alerte("ko", "Cette fiche a été déposée par ton compte GitHub (@" + d.auteur + ") : un autre relecteur doit la relire. Tu peux la lire, pas la juger."));
  else if (pris) alertes.append(alerte("ko", d.verrou.relecteur + " relit cette fiche en ce moment (réservée jusqu'à " + heure(d.verrou.jusqu)
    + " au moins). Pour ne pas faire le travail en double, choisis une autre fiche : tu peux lire celle-ci, pas la juger."));
  else if (d.verrou?.a_moi) alertes.append(alerte("info", "Cette fiche t'est réservée tant que cette page reste ouverte : les autres relecteurs la voient « en cours de relecture »."));
  if (d.etat === "open" && !d.propre && !d.controle_humain) alertes.append(alerte("", "Aucun agent n'a encore validé cette version de la fiche : tu peux la lire ou demander une correction, mais la validation humaine n'est possible qu'après celle d'un agent."));
  if (d.etat !== "open") alertes.append(alerte("info", d.etat === "fusionnee" ? "Cette fiche est déjà publiée." : "Cette PR est fermée."));
  const ctl = d.controle;
  if (ctl.etat === "succes") alertes.append(alerte("ok", "Contrôle automatique réussi : le format, le SIREN et la présence des sources sont bons. À toi de vérifier le contenu."));
  else if (ctl.etat === "echec") alertes.append(alerte("ko", ["Le contrôle automatique a trouvé des erreurs. ", lienExterne(ctl.url, "Voir le détail"), " — demande une correction."]));
  else if (ctl.etat === "approbation") alertes.append(alerte("", ["Premier envoi de ce contributeur : GitHub attend qu'un mainteneur autorise le contrôle automatique (", lienExterne(ctl.url, "bouton « Approve and run »"), "). Tu peux relire dès maintenant ; la validation sera possible ensuite."]));
  else alertes.append(alerte("", "Le contrôle automatique tourne encore. Tu peux commencer à relire ; la validation sera possible quand il sera terminé (recharge la page)."));
  if (!d.fusion_auto_possible && d.etat === "open") alertes.append(alerte("ko", "Cette PR modifie d'autres fichiers que des fiches" + (d.autres_fichiers.length ? " (" + d.autres_fichiers.join(", ") + ")" : "") + " : tu peux la relire, mais c'est un mainteneur qui la publiera."));
  if (d.agents?.length) {
    const ul = el("ul");
    for (const r of d.agents) {
      const li = el("li");
      li.append((r.verdict === "valider" ? "Validée" : r.verdict === "corriger" ? "Corrections demandées" : "Compte rendu")
        + " par l'agent @" + r.relecteur + " " + ilYa(r.quand) + (r.sha === d.sha ? " (sur cette version)" : " (sur une version précédente)") + " · ");
      li.append(lienExterne(r.url, "voir son compte rendu"));
      ul.append(li);
    }
    alertes.append(alerte(d.controle_humain ? "info" : "", [el("strong", d.controle_humain
      ? "Contrôle humain : vérifie toi-même chaque information, sans te fier au compte rendu de l'agent. Si tu trouves une erreur qu'il a validée, sa relecture ne lui rapportera pas de point. "
      : "Relectures d'agents : "), ul]));
  }
  if (d.relectures.length) {
    const ul = el("ul");
    for (const r of d.relectures) {
      const li = el("li");
      li.append((r.verdict === "valider" ? "Validée" : "Corrections demandées") + " par " + r.relecteur + " " + ilYa(r.quand) + (r.sha === d.sha ? " (sur cette version)" : " (sur une version précédente)") + " · ");
      li.append(lienExterne(r.url, "voir"));
      ul.append(li);
    }
    alertes.append(alerte(d.situation === "corrigee" ? "info" : "", [el("strong", d.situation === "corrigee" ? "L'agent a corrigé sa fiche depuis la dernière relecture. " : "Relectures précédentes : "), ul]));
  }

  const m = (d.titre || "").match(/·\s*([A-Z0-9-]+)/);
  const e = m && entites?.get(m[1]);
  if (e) {
    const box = $("fiche-entite");
    box.append(el("strong", "Ce que la liste de départ sait de cette entité : "),
      [e.nom, e.sigle, e.tutelle && "tutelle : " + e.tutelle, e.type].filter(Boolean).join(" · ") + ". ");
    if (/^[0-9a-f-]{36}$/.test(e.id_source || "")) box.append(lienExterne("https://lannuaire.service-public.gouv.fr/gouvernement/" + e.id_source, "Fiche dans l'annuaire de l'administration"));
    box.hidden = false;
  }

  const corps = $("fiche-corps");
  if (!d.fichiers.length) corps.append(el("p", "Cette PR ne contient pas de fiche."));
  for (const f of d.fichiers) rendreFichier(f, corps);
  if (d.description.trim()) {
    const det = el("details");
    det.append(el("summary", "Message de l'agent"), el("div", d.description, "description"));
    corps.append(det);
  }
  if (d.etat === "open" && d.fichiers.length && !pris) { $("verdict").hidden = false; majVerdict(); }
  if (d.verrou?.a_moi) surveiller(d.pr);
}

async function envoyer(verdict) {
  const d = courante;
  const champs = Object.entries(verdicts).map(([champ, v]) => ({ champ, ok: v.ok === true, remarque: v.remarque.trim() }));
  for (const b of [$("b-valider"), $("b-corriger")]) b.disabled = true;
  $("verdict-aide").textContent = "Envoi…";
  try {
    const r = await api("relire", { methode: "POST", corps: { pr: d.pr, sha: d.sha, verdict, champs, remarque: $("remarque").value.trim() } });
    clearInterval(garde); garde = null; prVerrou = null;   // la fonction a déjà rendu la fiche
    $("verdict").hidden = true;
    const res = $("resultat");
    res.replaceChildren(alerte(r.fusion || verdict === "corriger" ? "ok" : "", r.message));
    const suite = el("button", "Fiche suivante", "button primary");
    suite.type = "button";
    suite.addEventListener("click", afficherListe);
    res.append(suite);
    res.hidden = false;
    res.scrollIntoView({ block: "center" });
  } catch (e) {
    if (e.message === "401") return;
    $("verdict-aide").textContent = e.message;
    majVerdict();
    $("verdict-aide").textContent = e.message;
  }
}

// ---------- démarrage ----------
async function chargerEntites() {
  try {
    const r = await fetch("https://raw.githubusercontent.com/paulanatolievienne/en-finir-avec-la-bureaucratie/main/data/entites.json", { cache: "no-store" });
    const d = await r.json();
    entites = new Map(d.entites.map(e => [e.id, e]));
  } catch { entites = new Map(); }
}

function brancher() {
  $("login-form").addEventListener("submit", async ev => {
    ev.preventDefault();
    $("login-error").hidden = true;
    try { await connecter($("code").value); await afficherListe(); }
    catch (e) { if (e.message !== "401") { $("login-error").textContent = e.message; $("login-error").hidden = false; } }
  });
  $("logout").addEventListener("click", () => { liberer(); deconnecter(); });
  window.addEventListener("pagehide", liberer);
  $("back").addEventListener("click", afficherListe);
  $("remarque").addEventListener("input", () => courante && majVerdict());
  $("b-valider").addEventListener("click", () => envoyer("valider"));
  $("b-corriger").addEventListener("click", () => envoyer("corriger"));
}

(async function demarrer() {
  brancher();
  const ent = chargerEntites();
  const frag = new URLSearchParams(location.hash.slice(1));
  const duLien = frag.get("code");
  const pr = (location.hash.match(/^#pr-(\d+)$/) || [])[1];
  if (duLien) history.replaceState(null, "", location.pathname);
  const enregistre = duLien || localStorage.getItem(CLE_CODE);
  if (!enregistre) { vue("login"); return; }
  try { await connecter(enregistre); } catch (e) { if (e.message !== "401") deconnecter(e.message); return; }
  await ent;
  if (pr) afficherFiche(Number(pr)); else afficherListe();
})();
