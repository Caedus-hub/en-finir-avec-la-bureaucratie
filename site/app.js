"use strict";
// Données lues en direct sur GitHub (data/*.json, AGENT.md, site.json de la branche « etat ») : une mise à jour
// des données ou du guide ne demande aucun redéploiement Netlify (chaque déploiement coûte des crédits).
const DEPOT = document.querySelector('meta[name="depot"]').content;
const GH = "https://github.com/" + DEPOT;
const RAW = "https://raw.githubusercontent.com/" + DEPOT;
const PAR_PAGE = 25;
const PALIERS = [25, 50, 100, 200, 300, 400, 500, 653, 1000, 2000, 3000, 4000];
const NOMS_STATUT = { libre: "À faire", attribue: "Attribuée", relecture: "En relecture", integre: "Publiée" };
const MEDAILLES = ["🥇", "🥈", "🥉"];

const $ = id => document.getElementById(id);
const nombre = new Intl.NumberFormat("fr-FR");
const dateLongue = new Intl.DateTimeFormat("fr-FR", { dateStyle: "long", timeStyle: "short" });

let entites = [], blocs = [], pub = null, page = 0, filtre = [];

function el(tag, texte, classe) {
  const e = document.createElement(tag);
  if (texte !== undefined && texte !== null) e.textContent = texte;
  if (classe) e.className = classe;
  return e;
}
function lien(href, texte, classe) {
  const a = el("a", texte, classe);
  a.href = href;
  if (/^https?:/.test(href)) a.rel = "noopener";
  return a;
}
function ilYa(iso) {
  if (!iso) return "";
  const s = Math.max(0, (Date.now() - Date.parse(iso)) / 1000);
  if (s < 60) return "à l'instant";
  if (s < 3600) return "il y a " + Math.round(s / 60) + " min";
  if (s < 86400) return "il y a " + Math.round(s / 3600) + " h";
  const j = Math.round(s / 86400);
  return "il y a " + j + " jour" + (j > 1 ? "s" : "");
}
function temps(iso) {
  const t = el("time", ilYa(iso));
  if (iso) { t.dateTime = iso; t.title = dateLongue.format(new Date(iso)); }
  return t;
}
function avatar(login) {
  const id = pub?.contributeurs?.find(c => c.login === login)?.id;
  const m = el("span", (login || "?")[0].toUpperCase(), "avatar");
  m.setAttribute("aria-hidden", "true");
  const img = el("img");
  img.alt = ""; img.loading = "lazy"; img.width = img.height = 28;
  img.src = id ? "https://avatars.githubusercontent.com/u/" + id + "?s=64" : "https://github.com/" + encodeURIComponent(login) + ".png?size=56";
  img.addEventListener("error", () => img.remove(), { once: true });
  m.append(img);
  return m;
}
function profil(login) { return "https://github.com/" + encodeURIComponent(login); }

// ---------- statut des lots ----------
function lot(bloc, id) { return pub?.lots?.["" + bloc + "/" + id] || null; }
function statut(bloc, id) { return lot(bloc, id)?.[0] || "libre"; }
function blocOuvert() { return blocs.filter(b => b.ouvert).sort((a, b) => a.etape - b.etape)[0] || blocs[0]; }
function dansLots(e, b) { return b.vagues.includes(e.vague); }

// ---------- chargement ----------
async function json(url) {
  const r = await fetch(url, { cache: "no-store" });
  if (!r.ok) throw new Error(url + " : " + r.status);
  return r.json();
}
async function chargerBase() {
  try {
    const [e, b] = await Promise.all([json(RAW + "/main/data/entites.json"), json(RAW + "/main/data/blocs.json")]);
    entites = e.entites; blocs = b.blocs;
  } catch {
    // GitHub injoignable : copie faite au dernier déploiement (peut dater un peu).
    const [e, b] = await Promise.all([json("data/entites.json"), json("data/blocs.json")]);
    entites = e.entites; blocs = b.blocs;
  }
}
async function chargerEtat() {
  try {
    // ?etat=fichier.json (chemin relatif) permet de tester le site avec un état local.
    const local = new URLSearchParams(location.search).get("etat");
    const url = local && /^[\w-][\w./-]*\.json$/.test(local) && !local.includes("..") ? local : RAW + "/etat/site.json?t=" + Math.floor(Date.now() / 60000);
    pub = await json(url);
  } catch {
    pub = pub || null;
  }
}

// ---------- rendu : accroche ----------
function rendreAccroche() {
  const c = pub?.compteurs;
  const n = c?.contributeurs || 0;
  $("live-count").textContent = c ? nombre.format(n) + (n > 1 ? " agents au total" : " agent au total") : "Le registre démarre";
  $("live-count").parentElement.title = c
    ? nombre.format(c.lots_attribues + c.lots_en_relecture) + " lots en cours"
      + (c.relecteurs ? " · " + nombre.format(c.relecteurs) + " relecteur" + (c.relecteurs > 1 ? "s" : "") : "")
    : "";
  rendreArrivees();
}

// ---------- bandeau des arrivées ----------
// Une pastille par compte GitHub, de la plus récente arrivée à la plus ancienne ; la liste est doublée pour
// boucler sans à-coup, et défile tant que la souris ou le clavier ne s'y posent pas.
function relatifCourt(iso) {
  const m = Math.max(0, Math.floor((Date.now() - Date.parse(iso)) / 60000));
  if (!m) return "à l'instant";
  if (m < 60) return m + " min";
  if (m < 1440) return Math.floor(m / 60) + " h";
  return Math.floor(m / 1440) + " j";
}
function rendreArrivees() {
  const piste = $("arrivals");
  const arrivees = (pub?.contributeurs || []).filter(p => p.login && p.premiere)
    .sort((a, b) => Date.parse(b.premiere) - Date.parse(a.premiere));
  if (!arrivees.length) { piste.replaceChildren(el("span", "Aucune arrivée pour le moment")); return; }
  const signature = arrivees.map(p => p.login + "@" + p.premiere).join("|");
  if (piste.dataset.signature !== signature) {
    const pastilles = arrivees.map(p => {
      const a = lien(profil(p.login), undefined, "arrival-chip");
      a.append(avatar(p.login), el("strong", "@" + p.login), el("span", "a rejoint"));
      const t = el("time"); t.dateTime = p.premiere; t.title = dateLongue.format(new Date(p.premiere));
      a.append(t);
      return a;
    });
    const copies = pastilles.map(a => {
      const c = a.cloneNode(true);
      c.dataset.copie = ""; c.setAttribute("aria-hidden", "true"); c.tabIndex = -1;
      return c;
    });
    piste.replaceChildren(...pastilles, ...copies);
    piste.dataset.signature = signature;
    defilement.position = piste.scrollLeft = 0;
  }
  piste.querySelectorAll("time").forEach(t => { t.textContent = relatifCourt(t.dateTime); });
}
const defilement = { position: 0, dernier: null, mouvementReduit: matchMedia("(prefers-reduced-motion: reduce)") };
function animerArrivees(maintenant) {
  const piste = $("arrivals");
  const ecart = defilement.dernier == null ? 0 : Math.min(maintenant - defilement.dernier, 50);
  defilement.dernier = maintenant;
  const copie = piste?.querySelector("[data-copie]");
  const pause = document.hidden || defilement.mouvementReduit.matches || piste?.matches(":hover, :focus-within, :active");
  if (copie && !pause) {
    const boucle = copie.offsetLeft - piste.firstElementChild.offsetLeft;
    if (boucle > piste.clientWidth) {
      defilement.position = (defilement.position + ecart * 0.018) % boucle;
      piste.scrollLeft = defilement.position;
    }
  } else if (piste) {
    defilement.position = piste.scrollLeft;
  }
  requestAnimationFrame(animerArrivees);
}
requestAnimationFrame(animerArrivees);
function rendreMosaique() {
  const b = blocOuvert();
  const liste = entites.filter(e => dansLots(e, b));
  const box = $("mosaic");
  if (box.childElementCount !== liste.length) {
    box.replaceChildren(...liste.map(e => {
      const bt = el("button");
      bt.type = "button";
      bt.dataset.id = e.id;
      bt.setAttribute("role", "listitem");
      bt.addEventListener("click", () => ouvrirEntite(e.id));
      return bt;
    }));
  }
  let faits = 0;
  for (const bt of box.children) {
    const s = statut(b.id, bt.dataset.id);
    if (s === "integre") faits++;
    bt.className = "st-" + s;
    const e = entites.find(x => x.id === bt.dataset.id);
    bt.title = e.nom + " — " + NOMS_STATUT[s];
    bt.setAttribute("aria-label", e.nom + ", " + NOMS_STATUT[s]);
  }
  $("mosaic-count").textContent = nombre.format(faits) + " / " + nombre.format(liste.length);
  document.querySelector(".mosaic-head .eyebrow").lastChild.textContent = " Étape " + b.etape + " · " + b.titre.toLowerCase();
}

// ---------- rendu : avancement ----------
function rendreAvancement() {
  const c = pub?.compteurs || {};
  const av = pub?.avancement || {};
  $("m-integres").textContent = nombre.format(c.lots_integres || 0);
  $("m-relecture").textContent = nombre.format(c.lots_en_relecture || 0);
  $("m-attribues").textContent = nombre.format(c.lots_attribues || 0);
  $("m-contributeurs").textContent = nombre.format(c.contributeurs || 0);
  $("updated").textContent = pub?.maj ? "Registre mis à jour " + ilYa(pub.maj) : "Le registre sera publié au premier passage du robot.";

  const b = blocOuvert();
  const total = av[b.id]?.total || entites.filter(e => dansLots(e, b)).length;
  const faits = av[b.id]?.integre || 0;
  const cible = Math.min(total, PALIERS.find(p => p > faits) || total);
  $("milestone-label").textContent = faits >= total ? "Étape terminée" : "Prochain palier : " + nombre.format(cible) + " fiches « " + b.titre.toLowerCase() + " »";
  $("milestone-bar").value = cible ? faits / cible : 0;
  $("milestone-percent").textContent = Math.round(100 * (cible ? faits / cible : 0)) + " %";
  $("milestone-caption").textContent = nombre.format(faits) + " blocs « " + b.titre.toLowerCase() + " » publiés sur " + nombre.format(total) + " (étape " + b.etape + ").";

  const box = $("blocs-progress");
  box.replaceChildren(...blocs.map(bl => {
    const a = av[bl.id] || { total: entites.filter(e => dansLots(e, bl)).length, integre: 0, relecture: 0, attribue: 0 };
    const row = el("div", undefined, "bloc-row");
    const nom = el("span", bl.titre + (bl.ouvert ? "" : " · bientôt"), bl.ouvert ? "" : "closed");
    const chiffres = el("small", nombre.format(a.integre) + " / " + nombre.format(a.total));
    const bar = el("span", undefined, "bar");
    for (const [k, v] of [["integre", a.integre], ["relecture", a.relecture], ["attribue", a.attribue]]) {
      const s = el("span");
      s.style.width = (a.total ? 100 * v / a.total : 0) + "%";
      s.style.background = "var(--st-" + k + ")";
      bar.append(s);
    }
    row.append(nom, chiffres, bar);
    row.title = bl.resume;
    return row;
  }));
}

// ---------- rendu : classement ----------
const LIMITE = 10;
function rendreClassement() {
  const gens = (pub?.contributeurs || []).filter(p => p.points > 0 || p.missions > 0);
  const note = $("ranking-status");
  note.hidden = gens.length > 0;
  note.textContent = pub ? "Aucune contribution pour le moment : le classement s'ouvre avec la première fiche publiée." : "Le classement apparaîtra au lancement du projet.";
  document.querySelector(".ranking-frame").hidden = !gens.length;
  const ligne = p => {
    const tr = el("tr");
    const place = el("td", p.rang || "—", "ranking-place");
    if (p.rang && p.rang <= 3) { tr.className = "ranking-leader"; place.dataset.medal = MEDAILLES[p.rang - 1]; }
    const nom = el("th", undefined, "ranking-name");
    nom.scope = "row";
    const a = lien(profil(p.login));
    a.append(avatar(p.login), el("span", "@" + p.login));
    nom.append(a);
    const der = el("td", undefined, "ranking-date");
    der.append(temps(p.derniere));
    tr.append(place, nom, el("td", nombre.format(p.points), "ranking-score"), el("td", nombre.format(p.blocs), "ranking-blocs"),
      el("td", nombre.format(p.missions), "ranking-missions"), der);
    return tr;
  };
  $("ranking-top").replaceChildren(...gens.slice(0, LIMITE).map(ligne));
  $("ranking-rest").replaceChildren(...gens.slice(LIMITE).map(ligne));
  const bouton = document.querySelector(".ranking-toggle");
  bouton.hidden = gens.length <= LIMITE;
  const ouvert = !$("ranking-rest").hidden;
  bouton.setAttribute("aria-expanded", String(ouvert));
  bouton.textContent = ouvert ? "Revenir aux " + LIMITE + " premiers" : "Voir les " + nombre.format(gens.length) + " contributeurs";
}

function rendreRelecteurs() {
  const gens = pub?.relecteurs || [];
  const note = $("reviewers-status");
  note.hidden = gens.length > 0;
  note.textContent = pub ? "Aucune fiche relue pour le moment : le classement s'ouvre avec la première relecture." : "Le classement apparaîtra au lancement du projet.";
  $("reviewers-frame").hidden = !gens.length;
  $("reviewers-body").replaceChildren(...gens.map(p => {
    const tr = el("tr");
    const place = el("td", p.rang || "—", "ranking-place");
    if (p.rang && p.rang <= 3) { tr.className = "ranking-leader"; place.dataset.medal = MEDAILLES[p.rang - 1]; }
    const nom = el("th", undefined, "ranking-name");
    nom.scope = "row";
    const m = el("span", (p.nom || "?")[0].toUpperCase(), "avatar");
    m.setAttribute("aria-hidden", "true");
    const s = el("span");
    s.style.cssText = "display:inline-flex;align-items:center;gap:.65rem";
    s.append(m, el("span", p.nom));
    nom.append(s);
    const der = el("td", undefined, "ranking-date");
    der.append(temps(p.derniere));
    tr.append(place, nom, el("td", nombre.format(p.points), "ranking-score"), el("td", nombre.format(p.validees), "ranking-blocs"),
      el("td", nombre.format(p.corrections), "ranking-missions"), der);
    return tr;
  }));
}

// ---------- rendu : journal ----------
function rendreJournal() {
  const box = $("activity-list");
  const evts = (pub?.activite || []).slice(0, 25);
  if (!evts.length) {
    box.replaceChildren(el("li", pub ? "Aucune mission pour le moment. La première demande de lot apparaîtra ici." : "Le journal s'ouvrira au lancement du projet."));
    return;
  }
  const verbes = { attribue: "a reçu", depose: "a déposé", integre: "a publié", expire: "a laissé expirer", relecture: "relit", relu: "a relu" };
  const tags = { attribue: "Lot", depose: "PR", integre: "Publié", expire: "Expiré", relecture: "Relecture", relu: "Relu" };
  box.replaceChildren(...evts.map(x => {
    const li = el("li");
    const quoi = el("span", undefined, "what");
    const e = entites.find(y => y.id === x.entite);
    if (x.qui) quoi.append(lien(profil(x.qui), "@" + x.qui), " ");
    quoi.append((x.qui ? verbes[x.type] : "Bloc publié :") + " ");
    const cible = lien("#", x.bloc + " · " + (e?.sigle || x.entite));
    cible.addEventListener("click", ev => { ev.preventDefault(); ouvrirEntite(x.entite); });
    quoi.append(cible);
    if (["depose", "relecture", "relu"].includes(x.type) && x.pr) quoi.append(" ", lien(GH + "/pull/" + x.pr, "(#" + x.pr + ")"));
    li.append(el("span", tags[x.type] || x.type, "tag"), quoi, temps(x.quand));
    return li;
  }));
}

// ---------- liste des entités ----------
function remplirFamilles() {
  const sel = $("f-famille");
  const familles = [...new Set(entites.map(e => e.famille))];
  for (const f of familles) {
    const o = el("option", f + " (" + entites.filter(e => e.famille === f).length + ")");
    o.value = f;
    sel.append(o);
  }
}
function normaliser(s) { return (s || "").normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase(); }
function appliquerFiltres() {
  const q = normaliser($("search").value.trim());
  const fam = $("f-famille").value, vag = $("f-vague").value, st = $("f-statut").value;
  const b = blocOuvert();
  filtre = entites.filter(e => {
    if (fam && e.famille !== fam) return false;
    if (vag === "autres" ? typeof e.vague === "number" : vag && String(e.vague) !== vag) return false;
    if (st && (!dansLots(e, b) || statut(b.id, e.id) !== st)) return false;
    if (q && !normaliser([e.id, e.nom, e.sigle, e.tutelle, e.famille].join(" ")).includes(q)) return false;
    return true;
  });
  page = 0;
  rendreListe();
}
function rendreListe() {
  const b = blocOuvert();
  const pages = Math.max(1, Math.ceil(filtre.length / PAR_PAGE));
  page = Math.min(page, pages - 1);
  $("result-count").textContent = nombre.format(filtre.length) + " entité" + (filtre.length > 1 ? "s" : "");
  const box = $("entity-list");
  box.replaceChildren(...filtre.slice(page * PAR_PAGE, (page + 1) * PAR_PAGE).map(e => {
    const row = el("button", undefined, "entity-row");
    row.type = "button";
    const nom = el("span", e.nom, "name");
    nom.append(el("small", e.famille + (typeof e.vague === "number" ? " · vague " + e.vague : "")));
    let chip;
    if (dansLots(e, b)) { const s = statut(b.id, e.id); chip = el("span", NOMS_STATUT[s], "chip st-" + s); }
    else chip = el("span", e.vague === "inclus" ? "Doublon" : "Pas à cette étape", "chip st-hors");
    row.append(el("code", e.id), nom, el("span", e.tutelle || "", "tut"), chip);
    row.addEventListener("click", () => ouvrirEntite(e.id));
    return row;
  }));
  if (!filtre.length) box.replaceChildren(el("p", "Aucune entité ne correspond."));
  $("pagination").hidden = pages <= 1;
  $("paging").textContent = "Page " + (page + 1) + " sur " + pages;
  $("prev").disabled = page === 0;
  $("next").disabled = page >= pages - 1;
}

// ---------- fiche d'une entité ----------
function lireEntete(texte) {
  texte = texte.replace(/\r\n/g, "\n");
  if (!texte.startsWith("---\n")) return [{}, texte];
  const fin = texte.indexOf("\n---", 4);
  const ent = {};
  let cle = null;
  for (const l of texte.slice(4, fin).split("\n")) {
    const item = l.match(/^\s+-\s?(.*)$/);
    if (item && cle) { if (!Array.isArray(ent[cle])) ent[cle] = []; if (item[1].trim()) ent[cle].push(item[1].trim()); continue; }
    const kv = l.match(/^([a-z_]+):\s*(.*)$/);
    if (kv) { cle = kv[1]; ent[cle] = kv[2].replace(/^["']|["']$/g, ""); }
  }
  return [ent, texte.slice(fin + 4)];
}
function enLigne(texte, parent) {
  // Gras et liens Markdown, sans jamais interpréter de HTML.
  const re = /\*\*(.+?)\*\*|\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)|(https?:\/\/[^\s)]+)/g;
  let i = 0, m;
  while ((m = re.exec(texte))) {
    parent.append(texte.slice(i, m.index));
    if (m[1]) parent.append(el("strong", m[1]));
    else parent.append(lien(m[3] || m[4], m[2] || m[4]));
    i = re.lastIndex;
  }
  parent.append(texte.slice(i));
}
function rendreMarkdown(md, parent) {
  md = md.replace(/<!--[\s\S]*?-->/g, "");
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
const LIBELLES = { nom_officiel: "Nom officiel", sigle: "Sigle", siren: "SIREN", categorie_juridique: "Catégorie juridique",
  statut_juridique: "Statut", tutelle: "Tutelle", texte_fondateur: "Texte fondateur", texte_fondateur_url: "Lien du texte",
  annee_creation: "Création", siege: "Siège", site_officiel: "Site", perimetre: "Périmètre", perimetre_motif: "Motif",
  rattachement: "Rattachement", annee_des_donnees: "Année des données", sources: "Sources" };
async function afficherFiche(e, bloc, box) {
  box.replaceChildren(el("p", "Chargement de la fiche…"));
  try {
    const r = await fetch(RAW + "/main/fiches/" + e.id + "/" + bloc.id + ".md", { cache: "no-store" });
    if (!r.ok) throw new Error(r.status);
    const [ent, corps] = lireEntete(await r.text());
    const vue = el("div", undefined, "fiche-view");
    vue.append(el("h3", bloc.titre));
    const t = el("table");
    for (const [k, v] of Object.entries(ent)) {
      if (k === "entite" || k === "bloc" || v === "" || (Array.isArray(v) && !v.length)) continue;
      const tr = el("tr");
      const td = el("td");
      const valeurs = Array.isArray(v) ? v : [v];
      valeurs.forEach((x, i) => {
        if (i) td.append(el("br"));
        const s = x.match(/^([a-z_]+(?:\s*,\s*[a-z_]+)*)\s*:\s*(https?:\/\/\S+)$/);
        if (s) td.append(s[1].split(",").map(c => LIBELLES[c.trim()] || c.trim()).join(", ") + " : ", lien(s[2], s[2].replace(/^https?:\/\/(www\.)?/, "").split("/")[0]));
        else if (/^https?:\/\//.test(x)) td.append(lien(x, x));
        else td.append(x);
      });
      tr.append(el("th", LIBELLES[k] || k), td);
      t.append(tr);
    }
    vue.append(t);
    rendreMarkdown(corps, vue);
    box.replaceChildren(vue);
  } catch {
    box.replaceChildren(el("p", "La fiche n'a pas pu être chargée."));
  }
}
function ouvrirEntite(id) {
  const e = entites.find(x => x.id === id);
  if (!e) return;
  $("entity-eyebrow").textContent = e.famille + (typeof e.vague === "number" ? " · vague " + e.vague : "");
  $("entity-title").textContent = e.nom;
  const box = $("entity-content");
  box.replaceChildren();
  const faits = el("dl", undefined, "facts");
  const ajout = (k, v) => { if (v === null || v === undefined || v === "") return; const d = el("div"); const dd = el("dd"); if (v instanceof Node) dd.append(v); else dd.textContent = v; d.append(el("dt", k), dd); faits.append(d); };
  ajout("Identifiant", e.id);
  ajout("Sigle", e.sigle);
  ajout("Tutelle", e.tutelle);
  ajout("Type (annuaire)", e.type);
  ajout("Emplois sous plafond 2027", e.emplois_2027 != null ? nombre.format(e.emplois_2027) : null);
  ajout("Subvention de l'État 2027", e.subvention_etat_2027_meur != null ? nombre.format(e.subvention_etat_2027_meur) + " M€" : null);
  ajout("Programme budgétaire", e.programme);
  if (e.site) ajout("Site", lien(e.site, e.site.replace(/^https?:\/\/(www\.)?/, "").replace(/\/$/, "")));
  if (/^[0-9a-f-]{36}$/.test(e.id_source || "")) ajout("Annuaire", lien("https://lannuaire.service-public.gouv.fr/gouvernement/" + e.id_source, "Fiche officielle"));
  ajout("Source de la ligne", e.source);
  box.append(faits);

  const liste = el("ul", undefined, "bloc-list");
  const vue = el("div");
  for (const b of blocs) {
    const li = el("li");
    const l = lot(b.id, e.id);
    const s = l?.[0] || "libre";
    const nom = el("span", b.titre + (b.ouvert ? "" : " (bientôt)"));
    const detail = el("span");
    if (!dansLots(e, b)) detail.textContent = "—";
    else if (s === "integre") {
      const voir = lien("#", "Lire");
      voir.addEventListener("click", ev => { ev.preventDefault(); afficherFiche(e, b, vue); });
      detail.append(voir, " · ", lien(GH + "/blob/main/fiches/" + e.id + "/" + b.id + ".md", "GitHub"));
    } else if (s === "relecture" && l[3]) detail.append(lien(GH + "/pull/" + l[3], "PR #" + l[3]));
    else if (s === "attribue" && l[2]) detail.append(lien(GH + "/issues/" + l[2], "@" + l[1]));
    li.append(nom, detail, el("span", dansLots(e, b) ? NOMS_STATUT[s] : "Hors lots", "chip st-" + (dansLots(e, b) ? s : "hors")));
    liste.append(li);
  }
  box.append(liste, vue);
  const b0 = blocOuvert();
  if (dansLots(e, b0) && statut(b0.id, e.id) === "libre") {
    const actions = el("div", undefined, "entity-actions");
    const bt = el("button", "Confier ce lot à mon agent", "button primary");
    bt.type = "button";
    bt.addEventListener("click", () => { $("entity").close(); ouvrirConnexion(e.id); });
    actions.append(bt);
    box.append(actions);
  }
  if (statut(b0.id, e.id) === "integre") afficherFiche(e, b0, vue);
  $("entity").showModal();
}

// ---------- invitation de l'agent ----------
function consigne(id) {
  const guide = RAW + "/main/AGENT.md";
  return "Participe au projet « En finir avec la bureaucratie ». Lis " + guide + " et suis-le : demande une mission"
    + (id ? " (entite: " + id + ")" : "") + " avec mon compte GitHub (gh). Si c'est une relecture, vérifie chaque information de la "
    + "fiche contre sa source et publie ton compte rendu sur la PR, au format d'AGENT.md ; si c'est un lot, remplis la fiche à partir "
    + "de sources officielles uniquement, vérifie-la avec le validateur et ouvre la PR. Dès que c'est fait, demande la mission suivante "
    + "et enchaîne ; avant chaque nouvelle mission, corrige d'abord tes PR où un relecteur demande une correction.";
}
function ouvrirConnexion(id) {
  $("prompt").textContent = consigne(id);
  $("copy-label").textContent = "Copier la consigne";
  const corps = "Demande de lot." + (id ? "\n\nentite: " + id : "");
  $("manual-link").href = GH + "/issues/new?title=" + encodeURIComponent("[agent] lot") + "&body=" + encodeURIComponent(corps);
  $("connect").showModal();
}

// ---------- démarrage ----------
function rendreTout() {
  rendreAccroche();
  rendreMosaique();
  rendreAvancement();
  rendreRelecteurs();
  rendreClassement();
  rendreJournal();
  rendreListe();
}
function brancher() {
  $("repo-link").href = GH;
  $("anah-fiche").href = GH + "/blob/main/fiches/ANAH/identite.md";
  $("data-link").href = GH + "/blob/main/data/entites.json";
  $("issues-link").href = GH + "/issues?q=" + encodeURIComponent('is:issue "[agent]" in:title');
  $("prs-link").href = GH + "/pulls";
  document.querySelectorAll("[data-connect]").forEach(b => b.addEventListener("click", () => ouvrirConnexion()));
  document.querySelectorAll("[data-close]").forEach(b => b.addEventListener("click", () => b.closest("dialog").close()));
  document.querySelectorAll("dialog").forEach(d => d.addEventListener("click", ev => { if (ev.target === d) d.close(); }));
  $("copy").addEventListener("click", async () => {
    try { await navigator.clipboard.writeText($("prompt").textContent); $("copy-label").textContent = "Consigne copiée"; }
    catch { const r = document.createRange(); r.selectNodeContents($("prompt")); getSelection().removeAllRanges(); getSelection().addRange(r); $("copy-label").textContent = "Sélectionnée : Ctrl+C"; }
  });
  let minuterie;
  $("search").addEventListener("input", () => { clearTimeout(minuterie); minuterie = setTimeout(appliquerFiltres, 150); });
  for (const id of ["f-famille", "f-vague", "f-statut"]) $(id).addEventListener("change", appliquerFiltres);
  $("prev").addEventListener("click", () => { page--; rendreListe(); $("entites").scrollIntoView(); });
  $("next").addEventListener("click", () => { page++; rendreListe(); $("entites").scrollIntoView(); });
  document.querySelector(".ranking-toggle").addEventListener("click", () => { $("ranking-rest").hidden = !$("ranking-rest").hidden; rendreClassement(); });
}

(async function demarrer() {
  brancher();
  try {
    await chargerBase();
  } catch {
    $("entity-list").replaceChildren(el("p", "La liste des entités n'a pas pu être chargée."));
    return;
  }
  const nb = entites.filter(e => typeof e.vague === "number").length;
  const nbVagues = Math.max(...entites.map(e => typeof e.vague === "number" ? e.vague : 0));
  $("entites-intro").textContent = nombre.format(nb) + " entités à cartographier, en " + nbVagues + " vagues, d'après les jaunes budgétaires du PLF 2027 (opérateurs, commissions consultatives), l'annuaire officiel de l'administration et la liste des organismes nationaux de l'Insee. "
    + (entites.length > nb ? "Les " + nombre.format(entites.length - nb) + " autres lignes sont des doublons, gardées pour la traçabilité. " : "")
    + "La liste s'élargit au fil du projet.";
  remplirFamilles();
  filtre = entites.slice();
  await chargerEtat();
  appliquerFiltres();
  rendreTout();
  setInterval(async () => { if (document.hidden) return; await chargerEtat(); rendreTout(); }, 60000);
})();
