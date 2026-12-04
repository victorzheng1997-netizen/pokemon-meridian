"""Generate the offline static HTML/CSS/JS Bulbapedia-style Meridian Player's Guide."""

from __future__ import annotations

import json
from pathlib import Path


INDEX_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Pokémon Meridian — Player's Guide</title>
  <link rel="stylesheet" href="style.css" />
</head>
<body>
  <header class="topbar">
    <div class="topbar-inner">
      <a href="#home" class="brand">
        <span class="brand-badge">M</span>
        <span class="brand-text">
          <strong>Pokémon Meridian</strong>
          <small>Player's Guide</small>
        </span>
      </a>
      <div class="search-wrap">
        <input id="global-search" type="search" placeholder="Search Pokémon, locations, items, TMs, bosses..." autocomplete="off" />
        <div id="search-results" class="search-dropdown hidden"></div>
      </div>
      <label class="spoiler-toggle" title="Reveal late-game story beats, Elite Four, Legendaries, and postgame">
        <input id="spoiler-checkbox" type="checkbox" />
        <span>Spoilers</span>
      </label>
    </div>
    <nav class="main-nav" id="main-nav">
      <a href="#home" data-tab="home">Overview &amp; Walkthrough</a>
      <a href="#differences" data-tab="differences">Meridian vs. Emerald</a>
      <a href="#pokedex" data-tab="pokedex">Pokédex</a>
      <a href="#locations" data-tab="locations">World &amp; Maps</a>
      <a href="#bosses" data-tab="bosses">Bosses &amp; Brains</a>
      <a href="#items" data-tab="items">Items, Shops &amp; TMs</a>
      <a href="#charts" data-tab="charts">Type Chart &amp; Curve</a>
      <a href="#checklist" data-tab="checklist">Dex Checklist</a>
    </nav>
  </header>

  <main id="app" class="container"></main>

  <div id="lightbox" class="lightbox hidden" onclick="this.classList.add('hidden')">
    <img id="lightbox-img" alt="Zoomed map" />
  </div>

  <footer class="footer">
    <div class="container footer-inner">
      <span id="footer-meta">Generated directly from Pokémon Meridian game data.</span>
      <span>100% offline static guide &middot; Zero hand-typed numbers</span>
    </div>
  </footer>

  <script src="data/guide_data.js"></script>
  <script src="app.js"></script>
</body>
</html>
"""

STYLE_CSS = """/* Pokémon Meridian Player's Guide — Offline Bulbapedia-inspired stylesheet */
:root {
  --bg: #f3f6f8;
  --surface: #ffffff;
  --surface-alt: #f8fafb;
  --border: #d5dfe5;
  --text: #182730;
  --muted: #526875;
  --primary: #14495c;
  --primary-dark: #0d3240;
  --accent: #1d7f94;
  --amber: #d97706;
  --amber-soft: #fef3c7;
  --danger: #b91c1c;
  --ok: #15803d;
  --shadow: 0 2px 8px rgba(13, 50, 64, 0.08);
  --radius: 10px;
}

* { box-sizing: border-box; }
html, body { max-width: 100%; overflow-x: clip; }
body {
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  background: var(--bg);
  color: var(--text);
  line-height: 1.5;
}
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
code { background: #e8eff3; padding: 2px 5px; border-radius: 4px; font-size: 0.9em; }

.topbar {
  position: sticky;
  top: 0;
  z-index: 40;
  background: linear-gradient(135deg, var(--primary-dark), var(--primary));
  color: #fff;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.16);
}
.topbar-inner {
  max-width: 1240px;
  margin: 0 auto;
  padding: 10px 18px;
  display: flex;
  align-items: center;
  gap: 16px;
  flex-wrap: wrap;
}
.brand {
  display: flex;
  align-items: center;
  gap: 10px;
  color: #fff;
  text-decoration: none;
}
.brand:hover { text-decoration: none; opacity: 0.94; }
.brand-badge {
  width: 36px; height: 36px;
  border-radius: 8px;
  background: linear-gradient(135deg, #2fb5c8, #f59e0b);
  display: grid; place-items: center;
  font-weight: 800; font-size: 1.2rem; color: #0b2530;
}
.brand-text { display: flex; flex-direction: column; line-height: 1.15; }
.brand-text small { color: #b7d7e2; font-size: 0.78rem; }

.search-wrap { position: relative; flex: 1; min-width: 220px; max-width: 480px; }
#global-search {
  width: 100%;
  padding: 8px 12px;
  border-radius: 8px;
  border: 1px solid rgba(255,255,255,0.22);
  background: rgba(255,255,255,0.12);
  color: #fff;
  font-size: 0.92rem;
}
#global-search::placeholder { color: #c7e1ea; }
#global-search:focus { outline: none; background: #fff; color: var(--text); }

.search-dropdown {
  position: absolute; top: calc(100% + 4px); left: 0; right: 0;
  background: var(--surface);
  color: var(--text);
  border: 1px solid var(--border);
  border-radius: 8px;
  box-shadow: 0 10px 26px rgba(0,0,0,0.2);
  max-height: 360px; overflow-y: auto;
  z-index: 60;
}
.search-item {
  display: flex; align-items: center; justify-content: space-between;
  padding: 8px 12px; border-bottom: 1px solid #eef2f5;
  color: var(--text);
}
.search-item:hover { background: #eef6f9; text-decoration: none; }
.search-cat {
  font-size: 0.72rem; text-transform: uppercase; letter-spacing: 0.04em;
  background: #e6eff3; color: var(--primary); padding: 2px 6px; border-radius: 4px;
}

.spoiler-toggle {
  display: flex; align-items: center; gap: 6px;
  background: rgba(255,255,255,0.12);
  padding: 6px 11px; border-radius: 20px;
  font-size: 0.85rem; cursor: pointer; user-select: none;
  border: 1px solid rgba(255,255,255,0.2);
}
.spoiler-toggle input { accent-color: #f59e0b; cursor: pointer; }

.main-nav {
  max-width: 1240px; margin: 0 auto; padding: 0 18px;
  display: flex; gap: 4px; overflow-x: auto;
  border-top: 1px solid rgba(255,255,255,0.12);
}
.main-nav a {
  color: #cfe4ec; padding: 9px 13px; font-size: 0.88rem; font-weight: 600;
  white-space: nowrap; border-bottom: 3px solid transparent;
}
.main-nav a:hover { color: #fff; text-decoration: none; background: rgba(255,255,255,0.06); }
.main-nav a.active { color: #fff; border-bottom-color: #f59e0b; }

.container { max-width: 1240px; margin: 0 auto; padding: 20px 18px; }
.hidden { display: none !important; }

.card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius);
  box-shadow: var(--shadow);
  padding: 18px 20px;
  margin-bottom: 18px;
}
.card h1, .card h2, .card h3 { margin-top: 0; color: var(--primary-dark); }
.page-header {
  display: flex; align-items: center; justify-content: space-between;
  flex-wrap: wrap; gap: 12px; margin-bottom: 16px;
}
.page-header h1 { margin: 0; font-size: 1.65rem; color: var(--primary-dark); }

.stats-strip {
  display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
  gap: 12px; margin-bottom: 18px;
}
.stat-tile {
  background: var(--surface); border: 1px solid var(--border);
  border-radius: var(--radius); padding: 14px; text-align: center;
  box-shadow: var(--shadow);
}
.stat-tile .num { font-size: 1.6rem; font-weight: 800; color: var(--primary); }
.stat-tile .lbl { font-size: 0.8rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; }

.controls {
  display: flex; flex-wrap: wrap; gap: 10px; align-items: center;
  margin-bottom: 14px;
}
.controls input, .controls select, .btn {
  padding: 7px 11px; border-radius: 7px; border: 1px solid var(--border);
  background: #fff; color: var(--text); font-size: 0.88rem;
}
.btn {
  cursor: pointer; font-weight: 600; background: var(--primary); color: #fff; border-color: var(--primary);
}
.btn:hover { background: var(--primary-dark); }
.btn-secondary { background: #eef3f6; color: var(--primary-dark); border-color: var(--border); }
.btn-secondary:hover { background: #dfe8ed; }
.subtabs { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 16px; }
.subtab {
  padding: 7px 13px; border-radius: 20px; border: 1px solid var(--border);
  background: #fff; color: var(--primary-dark); cursor: pointer; font-weight: 600; font-size: 0.86rem;
}
.subtab.active { background: var(--primary); color: #fff; border-color: var(--primary); }

table { width: 100%; border-collapse: collapse; font-size: 0.9rem; }
th, td { padding: 8px 10px; border-bottom: 1px solid #e7edf1; text-align: left; vertical-align: middle; }
th { background: var(--surface-alt); color: var(--primary-dark); font-weight: 700; position: sticky; top: 0; }
th.sortable { cursor: pointer; user-select: none; }
th.sortable:hover { background: #e8f1f5; }
tr:hover td { background: #f5fafc; }
.table-wrap { max-width: 100%; overflow-x: auto; -webkit-overflow-scrolling: touch; }

.sprite {
  width: 48px; height: 48px; image-rendering: pixelated; object-fit: contain; vertical-align: middle;
}
.sprite-lg { width: 96px; height: 96px; image-rendering: pixelated; object-fit: contain; }
.sprite-sm { width: 34px; height: 34px; image-rendering: pixelated; object-fit: contain; vertical-align: middle; }

/* Official-inspired Type Badges */
.type-pill {
  display: inline-block; padding: 2px 8px; border-radius: 5px;
  font-size: 0.74rem; font-weight: 700; color: #fff; text-transform: uppercase;
  letter-spacing: 0.03em; margin-right: 4px; text-shadow: 0 1px 1px rgba(0,0,0,0.25);
}
.type-Normal   { background: #9da095; }
.type-Fighting { background: #c03028; }
.type-Flying   { background: #8998f0; }
.type-Poison   { background: #a040a0; }
.type-Ground   { background: #d4b054; }
.type-Rock     { background: #b8a038; }
.type-Bug      { background: #98b020; }
.type-Ghost    { background: #6b5692; }
.type-Steel    { background: #9898b0; }
.type-Fire     { background: #e86c25; }
.type-Water    { background: #4b82e6; }
.type-Grass    { background: #5eb844; }
.type-Electric { background: #e0b41c; color: #1b2226; text-shadow: none; }
.type-Psychic  { background: #f04c7e; }
.type-Ice      { background: #6cc8cc; color: #0e2c30; text-shadow: none; }
.type-Dragon   { background: #6838e8; }
.type-Dark     { background: #685244; }
.type-Fairy    { background: #e086ad; }

.cat-pill {
  display: inline-block; padding: 2px 7px; border-radius: 4px;
  font-size: 0.72rem; font-weight: 700;
}
.cat-Physical { background: #fee2e2; color: #991b1b; }
.cat-Special  { background: #dbeafe; color: #1e40af; }
.cat-Status   { background: #e5e7eb; color: #374151; }

.badge-chip {
  display: inline-block; padding: 2px 8px; border-radius: 12px;
  font-size: 0.76rem; font-weight: 600; background: #e6f2f6; color: var(--primary);
}
.badge-chip.night { background: #1e293b; color: #e2e8f0; }
.badge-chip.day { background: #fef3c7; color: #92400e; }
.badge-chip.spoiler-chip { background: #fce7f3; color: #9d174d; }

/* Pokédex entry layout */
.dex-grid { display: grid; grid-template-columns: 300px 1fr; gap: 18px; }
.dex-grid > *, .grid-2 > *, .card { min-width: 0; max-width: 100%; }
@media (max-width: 820px) { .dex-grid { grid-template-columns: 1fr; } }
.infobox {
  background: var(--surface-alt); border: 1px solid var(--border);
  border-radius: var(--radius); padding: 16px; text-align: center;
}
.stat-row { display: grid; grid-template-columns: 46px 40px 1fr; align-items: center; gap: 8px; margin: 6px 0; }
.stat-bar-bg { height: 12px; background: #e4ecef; border-radius: 6px; overflow: hidden; }
.stat-bar-fill { height: 100%; border-radius: 6px; transition: width 0.25s; }

.evo-chain { display: flex; flex-wrap: wrap; align-items: center; gap: 10px; }
.evo-node {
  display: flex; align-items: center; gap: 8px; padding: 8px 12px;
  background: var(--surface-alt); border: 1px solid var(--border); border-radius: 8px;
}
.evo-arrow { font-size: 0.82rem; color: var(--muted); text-align: center; padding: 0 4px; }

/* Boss party cards */
.party-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(230px, 100%), 1fr)); gap: 12px; margin-top: 10px; }
.mon-card {
  background: var(--surface-alt); border: 1px solid var(--border);
  border-radius: 8px; padding: 10px 12px;
}
.mon-head { display: flex; align-items: center; gap: 8px; margin-bottom: 6px; }
.mon-moves { display: grid; grid-template-columns: 1fr 1fr; gap: 4px; margin-top: 6px; }
.move-chip {
  font-size: 0.76rem; padding: 3px 6px; border-radius: 5px; background: #fff;
  border: 1px solid var(--border); display: flex; justify-content: space-between; align-items: center;
}

/* Maps */
.map-frame {
  border: 1px solid var(--border); border-radius: 8px; overflow: hidden;
  background: #1c2c33; text-align: center; cursor: zoom-in;
}
.map-frame img { max-width: 100%; max-height: 460px; display: block; margin: 0 auto; }
.region-svg { width: 100%; max-height: 520px; border: 1px solid var(--border); border-radius: 8px; background: #fff; }
.lightbox {
  position: fixed; inset: 0; background: rgba(10, 22, 28, 0.88);
  display: grid; place-items: center; z-index: 100; padding: 24px; cursor: zoom-out;
}
.lightbox img { max-width: 96vw; max-height: 92vh; border-radius: 6px; box-shadow: 0 12px 40px rgba(0,0,0,0.5); }

/* Spoiler curtain */
.spoiler-box {
  background: linear-gradient(135deg, #fdf2f8, #fff7ed);
  border: 1px dashed #d97706; border-radius: var(--radius);
  padding: 22px; text-align: center; margin-bottom: 16px;
}

/* Type chart & level curve */
.tc-table th, .tc-table td { text-align: center; padding: 5px 4px; font-size: 0.75rem; min-width: 34px; }
.tc-table th:first-child { position: sticky; left: 0; z-index: 2; background: var(--surface-alt); }
.tc-table thead th:first-child { z-index: 3; }
.tc-table .tc-dim { opacity: 0.16; }
.tc-table .tc-hi { box-shadow: inset 0 0 0 2px var(--accent); }
.eff-0   { background: #334155; color: #f8fafc; font-weight: 700; }
.eff-025 { background: #fca5a5; color: #7f1d1d; font-weight: 700; }
.eff-05  { background: #fee2e2; color: #991b1b; font-weight: 700; }
.eff-2   { background: #dcfce7; color: #166534; font-weight: 700; }
.eff-4   { background: #86efac; color: #14532d; font-weight: 800; }

.chart-scroll { overflow-x: auto; -webkit-overflow-scrolling: touch; }
.chart-svg { width: 100%; min-width: 620px; max-width: 900px; display: block; margin: 0 auto; }
.chart-legend { display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 10px; font-size: 0.8rem; color: var(--muted); }
.legend-item { display: inline-flex; align-items: center; gap: 5px; }
.legend-dot { width: 10px; height: 10px; border-radius: 50%; display: inline-block; }

.note-box {
  margin-top: 10px; padding: 10px 12px; border-radius: 7px;
  background: #eef8fb; border: 1px solid #bae0ec; border-left: 4px solid var(--accent);
  font-size: 0.85rem; color: var(--primary-dark);
}

/* Progress bar */
.progress-bar { height: 14px; background: #dfe8ed; border-radius: 8px; overflow: hidden; }
.progress-fill { height: 100%; background: linear-gradient(90deg, #1d7f94, #10b981); transition: width 0.25s; }

.grid-2 { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(320px, 100%), 1fr)); gap: 16px; }
.loc-cards { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(250px, 100%), 1fr)); gap: 12px; }
.loc-card {
  display: block; background: var(--surface); border: 1px solid var(--border);
  border-radius: 8px; padding: 12px; color: var(--text);
}
.loc-card:hover { border-color: var(--accent); text-decoration: none; box-shadow: var(--shadow); }
.footer { border-top: 1px solid var(--border); background: var(--surface); margin-top: 32px; color: var(--muted); font-size: 0.82rem; }
.footer-inner { display: flex; justify-content: space-between; flex-wrap: wrap; gap: 8px; }

/* Phone-width responsiveness */
@media (max-width: 640px) {
  .topbar-inner { padding: 8px 12px; gap: 8px; }
  .brand-badge { width: 32px; height: 32px; font-size: 1.05rem; }
  .brand-text strong { font-size: 0.94rem; }
  .brand-text small { font-size: 0.72rem; }
  .search-wrap { order: 3; flex: 1 1 100%; min-width: 0; max-width: none; }
  .spoiler-toggle { margin-left: auto; font-size: 0.78rem; padding: 5px 9px; }
  .main-nav { padding: 0 8px; -webkit-overflow-scrolling: touch; }
  .main-nav a { padding: 8px 10px; font-size: 0.82rem; }
  .container { padding: 12px 10px; }
  .card { padding: 14px 12px; margin-bottom: 14px; }
  .page-header { margin-bottom: 12px; gap: 8px; }
  .page-header h1 { font-size: 1.28rem; }
  .stats-strip { grid-template-columns: repeat(2, 1fr); gap: 8px; }
  .stat-tile { padding: 10px 8px; }
  .stat-tile .num { font-size: 1.32rem; }
  .controls { gap: 8px; }
  .controls input, .controls select { flex: 1 1 140px; min-width: 0; max-width: 100%; font-size: 0.85rem; }
  .controls label { display: flex; align-items: center; gap: 6px; flex: 1 1 140px; font-size: 0.84rem; }
  .controls label select { flex: 1; }
  .subtabs { gap: 5px; }
  .subtab { padding: 6px 10px; font-size: 0.8rem; }
  th, td { padding: 6px 7px; font-size: 0.83rem; }
  .evo-chain { gap: 6px; }
  .evo-node { padding: 6px 8px; font-size: 0.84rem; }
  .mon-moves { grid-template-columns: 1fr; }
}
"""

APP_JS = r"""/* Pokémon Meridian Player's Guide — Interactive offline SPA */
(() => {
  const G = window.MERIDIAN_GUIDE;
  const app = document.getElementById("app");
  const spoilerCb = document.getElementById("spoiler-checkbox");
  const searchInput = document.getElementById("global-search");
  const searchDrop = document.getElementById("search-results");

  const speciesByKey = Object.fromEntries(G.species.map(s => [s.key, s]));
  const locById = Object.fromEntries(G.locations.map(l => [l.id, l]));

  let showSpoilers = localStorage.getItem("meridian_spoilers") === "1";
  spoilerCb.checked = showSpoilers;

  let caughtSet = new Set(JSON.parse(localStorage.getItem("meridian_caught") || "[]"));
  function saveCaught() {
    localStorage.setItem("meridian_caught", JSON.stringify([...caughtSet]));
  }

  document.getElementById("footer-meta").textContent =
    `Generated from Pokémon Meridian ROM (${G.meta.rom_sha256_short || G.meta.git_sha}) · ${G.meta.regional_dex_count} Regional Pokémon · ${G.meta.total_maps} Maps · ${G.meta.total_trainers} Trainers`;

  spoilerCb.addEventListener("change", () => {
    showSpoilers = spoilerCb.checked;
    localStorage.setItem("meridian_spoilers", showSpoilers ? "1" : "0");
    renderRoute();
  });

  window.revealSpoilers = () => {
    showSpoilers = true;
    spoilerCb.checked = true;
    localStorage.setItem("meridian_spoilers", "1");
    renderRoute();
  };

  window.zoomMap = (src) => {
    const lb = document.getElementById("lightbox");
    document.getElementById("lightbox-img").src = src;
    lb.classList.remove("hidden");
  };

  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, c => ({ "&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;" }[c]));
  // Walkthrough prose: escape, then render **bold** and "- " bullets (two-space indent = sub-bullet).
  const wtBody = (s) => esc(s).replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>").replace(/^ {2,}- /gm, "\u2003◦ ").replace(/^- /gm, "• ");
  const typePill = (t) => `<span class="type-pill type-${esc(t)}">${esc(t)}</span>`;
  const catPill = (c) => `<span class="cat-pill cat-${esc(c)}">${esc(c)}</span>`;
  const spriteImg = (key, cls = "sprite") => {
    const s = speciesByKey[key];
    const src = (s && s.sprite) || (G.extra_sprites && G.extra_sprites[key]);
    return src ? `<img class="${cls}" src="${src}" alt="${esc(s ? s.name : key)}" loading="lazy" />` : "";
  };
  const money = (n, cur = "₽") => cur === "BP" ? `${Number(n || 0).toLocaleString()} BP` : `₽${Number(n || 0).toLocaleString()}`;
  const statColor = (v) => v >= 120 ? "#0d9488" : v >= 95 ? "#16a34a" : v >= 70 ? "#84cc16" : v >= 50 ? "#eab308" : "#ef4444";

  function spoilerBanner(label) {
    return `<div class="spoiler-box">
      <h3>Spoiler-Protected Section</h3>
      <p>${esc(label)} is hidden to protect story beats, Legendaries, and postgame surprises.</p>
      <button class="btn" onclick="revealSpoilers()">Reveal Spoilers</button>
    </div>`;
  }

  // Global search
  searchInput.addEventListener("input", () => {
    const q = searchInput.value.trim().toLowerCase();
    if (!q) { searchDrop.classList.add("hidden"); return; }
    const hits = [];
    for (const s of G.species) {
      if (s.spoiler && !showSpoilers) continue;
      if (s.name.toLowerCase().includes(q) || String(s.dex || "") === q) {
        hits.push({ label: `${s.dex ? "#" + String(s.dex).padStart(3,"0") + " " : ""}${s.name}`, cat: "Pokémon", href: `#pokemon/${s.key}` });
      }
    }
    for (const l of G.locations) {
      if (l.spoiler && !showSpoilers) continue;
      if (l.name.toLowerCase().includes(q)) hits.push({ label: l.name, cat: "Location", href: `#location/${l.id}` });
    }
    for (const tm of G.tms) {
      if (tm.code.toLowerCase().includes(q) || tm.move_name.toLowerCase().includes(q)) {
        hits.push({ label: `${tm.code} — ${tm.move_name}`, cat: "TM/HM", href: `#items/tms` });
      }
    }
    for (const gb of G.bosses.gyms) {
      if (gb.name.toLowerCase().includes(q) || gb.badge_label.toLowerCase().includes(q)) {
        hits.push({ label: `${gb.name} (${gb.badge_label})`, cat: "Gym Leader", href: `#bosses/gyms` });
      }
    }
    for (const sh of G.shops) {
      if (sh.spoiler && !showSpoilers) continue;
      if (sh.name.toLowerCase().includes(q)) hits.push({ label: sh.name, cat: "Shop", href: `#items/shops` });
    }
    if (!hits.length) {
      searchDrop.innerHTML = `<div class="search-item"><span>No matches found.</span></div>`;
    } else {
      searchDrop.innerHTML = hits.slice(0, 14).map(h =>
        `<a class="search-item" href="${h.href}"><span>${esc(h.label)}</span><span class="search-cat">${esc(h.cat)}</span></a>`
      ).join("");
    }
    searchDrop.classList.remove("hidden");
  });
  searchDrop.addEventListener("click", (e) => {
    if (e.target.closest("a.search-item")) {
      searchDrop.classList.add("hidden");
      searchInput.blur();
    }
  });
  searchInput.addEventListener("keydown", (e) => {
    if (e.key === "Escape") {
      searchDrop.classList.add("hidden");
      searchInput.blur();
    }
  });
  window.addEventListener("hashchange", () => searchDrop.classList.add("hidden"));
  document.addEventListener("click", (e) => {
    if (!e.target.closest(".search-wrap")) searchDrop.classList.add("hidden");
  });

  // -------------------------------------------------------------------------
  // Views
  // -------------------------------------------------------------------------

  function renderHome() {
    const wt = G.walkthrough.filter(w => showSpoilers || !w.spoiler);
    const hiddenWt = G.walkthrough.filter(w => w.spoiler).length;
    app.innerHTML = `
      <div class="stats-strip">
        <div class="stat-tile"><div class="num">${G.meta.regional_dex_count}</div><div class="lbl">Regional Pokémon</div></div>
        <div class="stat-tile"><div class="num">${G.meta.total_maps}</div><div class="lbl">Native Maps</div></div>
        <div class="stat-tile"><div class="num">${G.meta.total_trainers}</div><div class="lbl">Trainers</div></div>
        <div class="stat-tile"><div class="num">${G.meta.total_shops}</div><div class="lbl">Shops &amp; Marts</div></div>
        <div class="stat-tile"><div class="num">${G.meta.total_tms}</div><div class="lbl">TMs &amp; HMs</div></div>
        <div class="stat-tile"><div class="num">${caughtSet.size}/${G.meta.regional_dex_count}</div><div class="lbl">Your Dex Progress</div></div>
      </div>

      <div class="card">
        <h2>The Meridian Peninsula</h2>
        <p>Welcome to the data-generated player's guide for <strong>Pokémon Meridian</strong>. Every base stat, learnset, encounter rate, shop price, TM, and trainer party on this site is extracted directly from the game's own data.</p>
        <div style="text-align:center;margin:12px 0">
          <img class="region-svg" src="assets/meridian-region-plan.svg" alt="Meridian Region Plan" onclick="zoomMap(this.src)" style="cursor:zoom-in" />
        </div>
        <div class="controls" style="justify-content:center;margin-top:10px">
          <a class="btn" href="#pokedex">Browse Pokédex</a>
          <a class="btn btn-secondary" href="#differences">Meridian vs. Emerald</a>
          <a class="btn btn-secondary" href="#locations">Explore Locations</a>
          <a class="btn btn-secondary" href="#bosses">Gym Leaders &amp; Bosses</a>
          <a class="btn btn-secondary" href="#checklist">Completion Checklist</a>
        </div>
      </div>

      <div class="card">
        <h2>Story Walkthrough</h2>
        <p style="color:var(--muted)">Main journey from Seabell Town through Crown Landing${showSpoilers ? ", the League, and all postgame chapters" : ""}. Toggle <strong>Spoilers</strong> in the top bar to reveal late-game and postgame chapters.</p>
        ${wt.map(s => `
          <div style="padding:12px 0;border-top:1px solid #e7edf1">
            <h3 style="margin-bottom:6px">${esc(s.title)} ${s.spoiler ? `<span class="badge-chip spoiler-chip">${s.title.startsWith("Postgame") ? "Postgame" : "Spoiler"}</span>` : ""}</h3>
            <p style="margin:0;white-space:pre-line">${wtBody(s.body)}</p>
          </div>
        `).join("")}
        ${!showSpoilers && hiddenWt ? spoilerBanner(`${hiddenWt} late-game and postgame walkthrough chapters`) : ""}
      </div>
    `;
  }

  function renderDifferences() {
    const all = G.emerald_differences || [];
    const vis = all.filter(s => showSpoilers || !s.spoiler);
    const hidden = all.filter(s => s.spoiler).length;
    app.innerHTML = `
      <div class="card">
        <h2>Meridian vs. Emerald</h2>
        <p style="color:var(--muted)">What's new and what stays familiar if you already know Pokémon Emerald.${showSpoilers ? " Postgame and Legendary spoilers are shown." : " Toggle <strong>Spoilers</strong> in the top bar to reveal postgame and Legendary details."}</p>
        ${vis.map(s => `
          <div style="padding:12px 0;border-top:1px solid #e7edf1">
            <h3 style="margin-bottom:6px">${esc(s.title)} ${s.spoiler ? '<span class="badge-chip spoiler-chip">Postgame</span>' : ""}</h3>
            <p style="margin:0;white-space:pre-line">${wtBody(s.body)}</p>
          </div>
        `).join("")}
        ${!showSpoilers && hidden ? spoilerBanner(`${hidden} postgame & Legendary section`) : ""}
      </div>
    `;
  }

  // Pokédex List
  let dexState = { q: "", type: "", stage: "", method: "", route: "", sort: "dex", dir: 1 };
  function renderPokedex() {
    const stages = [...new Set(G.species.filter(s => s.availability).map(s => s.availability.stage))];
    const methodCats = ["Grass / Cave", "Surf", "Old Rod", "Good Rod", "Super Rod", "In-Game Trade", "Gift / Starter", "Postgame Survey", "Evolution / Breeding"];
    const routeOpts = G.locations.filter(l => (showSpoilers || !l.spoiler) && (l.encounters.length || l.gifts.length || l.trades.length));
    app.innerHTML = `
      <div class="page-header">
        <h1>Meridian Regional Pokédex</h1>
        <span class="badge-chip">${G.meta.regional_dex_count} Regional Entries + Forms</span>
      </div>
      <div class="card">
        <div class="controls">
          <input id="dex-q" type="search" placeholder="Filter by name or ability..." value="${esc(dexState.q)}" />
          <select id="dex-type">
            <option value="">All Types</option>
            ${G.type_chart.types.map(t => `<option value="${t}" ${dexState.type===t?"selected":""}>${t}</option>`).join("")}
          </select>
          <select id="dex-stage">
            <option value="">All Badges / Stages</option>
            ${stages.map(st => `<option value="${esc(st)}" ${dexState.stage===st?"selected":""}>${esc(st)}</option>`).join("")}
          </select>
          <select id="dex-method">
            <option value="">All Methods</option>
            ${methodCats.map(m => `<option value="${esc(m)}" ${dexState.method===m?"selected":""}>${esc(m)}</option>`).join("")}
          </select>
          <select id="dex-route">
            <option value="">All Routes / Locations</option>
            ${routeOpts.map(l => `<option value="${l.id}" ${dexState.route===l.id?"selected":""}>${esc(l.name)}</option>`).join("")}
          </select>
          <span id="dex-count" style="color:var(--muted);font-size:0.86rem;margin-left:auto"></span>
        </div>
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th class="sortable" data-k="dex">#</th>
                <th>Sprite</th>
                <th class="sortable" data-k="name">Pokémon</th>
                <th>Types</th>
                <th>Abilities</th>
                <th class="sortable" data-k="hp">HP</th>
                <th class="sortable" data-k="atk">Atk</th>
                <th class="sortable" data-k="def">Def</th>
                <th class="sortable" data-k="spa">SpA</th>
                <th class="sortable" data-k="spd">SpD</th>
                <th class="sortable" data-k="spe">Spe</th>
                <th class="sortable" data-k="bst">BST</th>
                <th>Earliest Access</th>
              </tr>
            </thead>
            <tbody id="dex-body"></tbody>
          </table>
        </div>
      </div>
    `;

    function matchesMethod(s, want) {
      if (!want) return true;
      if (want === "Evolution / Breeding") return s.locations.length === 0;
      if (want === "In-Game Trade") return s.locations.some(l => l.method.startsWith("In-Game Trade"));
      if (want === "Postgame Survey") return s.locations.some(l => l.method.includes("Survey") || l.method.includes("Headland Ledge"));
      if (want === "Gift / Starter") return s.locations.some(l => l.method.includes("Gift") || l.method.includes("Starter") || l.method.includes("one-time"));
      return s.locations.some(l => l.method === want);
    }

    function drawRows() {
      const q = dexState.q.toLowerCase();
      let rows = G.species.filter(s => {
        if (s.spoiler && !showSpoilers) return false;
        if (dexState.type && !s.types.includes(dexState.type)) return false;
        if (dexState.stage && (!s.availability || s.availability.stage !== dexState.stage)) return false;
        if (!matchesMethod(s, dexState.method)) return false;
        if (dexState.route && !s.locations.some(l => l.map === dexState.route)) return false;
        if (q) {
          const abMatch = s.abilities.some(a => a.name.toLowerCase().includes(q));
          if (!s.name.toLowerCase().includes(q) && !abMatch && String(s.dex || "") !== q) return false;
        }
        return true;
      });
      rows.sort((a, b) => {
        const k = dexState.sort;
        let va = k === "dex" ? (a.dex || 999) : k === "name" ? a.name : k === "bst" ? a.bst : a.stats[k];
        let vb = k === "dex" ? (b.dex || 999) : k === "name" ? b.name : k === "bst" ? b.bst : b.stats[k];
        if (typeof va === "string") return va.localeCompare(vb) * dexState.dir;
        return (va - vb) * dexState.dir;
      });
      document.getElementById("dex-count").textContent = `Showing ${rows.length} entries`;
      document.getElementById("dex-body").innerHTML = rows.map(s => `
        <tr>
          <td><strong>${s.dex ? "#" + String(s.dex).padStart(3,"0") : "Form"}</strong></td>
          <td><a href="#pokemon/${s.key}">${spriteImg(s.key, "sprite")}</a></td>
          <td><a href="#pokemon/${s.key}"><strong>${esc(s.name)}</strong></a>${s.spoiler ? ' <span class="badge-chip spoiler-chip">Postgame</span>' : ""}</td>
          <td>${s.types.map(typePill).join("")}</td>
          <td style="font-size:0.83rem">${s.abilities.map(a => a.hidden ? `<em>${esc(a.name)} (HA)</em>` : esc(a.name)).join(", ")}</td>
          <td>${s.stats.hp}</td><td>${s.stats.atk}</td><td>${s.stats.def}</td>
          <td>${s.stats.spa}</td><td>${s.stats.spd}</td><td>${s.stats.spe}</td>
          <td><strong>${s.bst}</strong></td>
          <td style="font-size:0.83rem">${s.availability ? esc(s.availability.stage) : "—"}</td>
        </tr>
      `).join("");
    }

    document.getElementById("dex-q").addEventListener("input", e => { dexState.q = e.target.value; drawRows(); });
    document.getElementById("dex-type").addEventListener("change", e => { dexState.type = e.target.value; drawRows(); });
    document.getElementById("dex-stage").addEventListener("change", e => { dexState.stage = e.target.value; drawRows(); });
    document.getElementById("dex-method").addEventListener("change", e => { dexState.method = e.target.value; drawRows(); });
    document.getElementById("dex-route").addEventListener("change", e => { dexState.route = e.target.value; drawRows(); });
    document.querySelectorAll("th.sortable").forEach(th => {
      th.addEventListener("click", () => {
        const k = th.dataset.k;
        if (dexState.sort === k) dexState.dir *= -1;
        else { dexState.sort = k; dexState.dir = k === "dex" || k === "name" ? 1 : -1; }
        drawRows();
      });
    });
    drawRows();
  }

  // Single Pokémon Entry
  function computeDefenses(types) {
    const res = {};
    for (const atk of G.type_chart.types) {
      let mult = 1;
      for (const def of types) mult *= G.type_chart.matrix[atk][def];
      res[atk] = mult;
    }
    return res;
  }

  function renderPokemon(key) {
    const s = speciesByKey[key];
    if (!s) { app.innerHTML = `<div class="card"><h2>Pokémon not found</h2><a href="#pokedex">Back to Pokédex</a></div>`; return; }
    if (s.spoiler && !showSpoilers) { app.innerHTML = spoilerBanner(s.name); return; }

    const defs = computeDefenses(s.types);
    const groups = { "4×": [], "2×": [], "½×": [], "¼×": [], "0×": [] };
    for (const [t, m] of Object.entries(defs)) {
      if (m === 4) groups["4×"].push(t);
      else if (m === 2) groups["2×"].push(t);
      else if (m === 0.5) groups["½×"].push(t);
      else if (m === 0.25) groups["¼×"].push(t);
      else if (m === 0) groups["0×"].push(t);
    }

    const statLabels = [["hp","HP"],["atk","Atk"],["def","Def"],["spa","SpA"],["spd","SpD"],["spe","Spe"]];
    const caught = caughtSet.has(s.key);

    app.innerHTML = `
      <div class="page-header">
        <h1>${s.dex ? "#" + String(s.dex).padStart(3,"0") + " " : ""}${esc(s.name)}</h1>
        <div>
          ${s.dex ? `<button class="btn ${caught ? "" : "btn-secondary"}" id="toggle-caught">${caught ? "✓ Caught in Checklist" : "+ Mark Caught"}</button>` : ""}
          <a class="btn btn-secondary" href="#pokedex">← Pokédex</a>
        </div>
      </div>

      <div class="dex-grid">
        <div class="infobox">
          ${spriteImg(s.key, "sprite-lg")}
          <div style="margin:8px 0">${s.types.map(typePill).join("")}</div>
          <div style="color:var(--muted);font-size:0.86rem;margin-bottom:10px">${esc(s.category)} Pokémon</div>
          <p style="font-size:0.86rem;text-align:left;background:#fff;padding:10px;border-radius:6px;border:1px solid var(--border)">${esc(s.description)}</p>
          <table style="font-size:0.83rem;margin-top:8px">
            <tr><th>Catch Rate</th><td>${s.catch_rate}</td></tr>
            <tr><th>Base Exp</th><td>${s.exp_yield}</td></tr>
            <tr><th>Growth Rate</th><td>${esc(s.growth_rate)}</td></tr>
            <tr><th>Egg Groups</th><td>${esc(s.egg_groups.join(", "))}</td></tr>
            ${s.availability ? `<tr><th>Earliest</th><td><strong>${esc(s.availability.stage)}</strong><br><small>${esc(s.availability.how)}</small></td></tr>` : ""}
          </table>
        </div>

        <div>
          <div class="card">
            <h3>Base Stats (Total: ${s.bst})</h3>
            ${statLabels.map(([k, lbl]) => {
              const v = s.stats[k];
              const pct = Math.min(100, Math.round((v / 200) * 100));
              return `<div class="stat-row">
                <strong>${lbl}</strong>
                <span>${v}</span>
                <div class="stat-bar-bg"><div class="stat-bar-fill" style="width:${pct}%;background:${statColor(v)}"></div></div>
              </div>`;
            }).join("")}
          </div>

          <div class="card">
            <h3>Abilities</h3>
            ${s.abilities.map(a => {
              const desc = (G.abilities[a.id] && G.abilities[a.id].description) || "";
              return `<div style="margin-bottom:8px"><strong>${esc(a.name)}</strong> ${a.hidden ? '<span class="badge-chip">Hidden Ability</span>' : ""} — <span style="color:var(--muted)">${esc(desc)}</span></div>`;
            }).join("")}
            ${s.ability_note ? `<div class="note-box">${esc(s.ability_note)}</div>` : ""}
          </div>

          <div class="card">
            <h3>Type Defenses (Gen 9 Chart)</h3>
            ${Object.entries(groups).filter(([,ts]) => ts.length).map(([mult, ts]) =>
              `<div style="margin-bottom:6px"><strong style="display:inline-block;width:36px">${mult}</strong> ${ts.map(typePill).join("")}</div>`
            ).join("")}
          </div>
        </div>
      </div>

      ${(s.evolves_from.length || s.evolutions.length) ? `
        <div class="card">
          <h3>Evolution Line</h3>
          <div class="evo-chain">
            ${s.evolves_from.map(ef => {
              const ps = speciesByKey[ef.from];
              return `<a class="evo-node" href="#pokemon/${ef.from}">${spriteImg(ef.from,"sprite-sm")}<strong>${esc(ps ? ps.name : ef.from)}</strong></a><div class="evo-arrow">→<br><small>${esc(ef.method)}</small></div>`;
            }).join("")}
            <div class="evo-node" style="border-color:var(--accent);background:#eef8fb">${spriteImg(s.key,"sprite-sm")}<strong>${esc(s.name)}</strong></div>
            ${s.evolutions.map(ev => {
              const ts = speciesByKey[ev.to];
              return `<div class="evo-arrow">→<br><small>${esc(ev.method)}</small></div><a class="evo-node" href="#pokemon/${ev.to}">${spriteImg(ev.to,"sprite-sm")}<strong>${esc(ts ? ts.name : ev.to)}</strong></a>`;
            }).join("")}
          </div>
        </div>
      ` : ""}

      <div class="card">
        <h3>Where to Find ${esc(s.name)}</h3>
        ${s.locations.length ? `
          <div class="table-wrap"><table>
            <thead><tr><th>Location</th><th>Method</th><th>Time</th><th>Levels</th><th>Rate</th></tr></thead>
            <tbody>
              ${s.locations.map(l => `<tr>
                <td><a href="#location/${l.map}"><strong>${esc(l.map_name)}</strong></a></td>
                <td>${esc(l.method)}</td>
                <td><span class="badge-chip ${l.time==="Night"?"night":l.time==="Day"?"day":""}">${esc(l.time)}</span></td>
                <td>${l.min_level ? (l.min_level === l.max_level ? `Lv. ${l.min_level}` : `Lv. ${l.min_level}–${l.max_level}`) : "Fixed"}</td>
                <td><strong>${l.rate}%</strong></td>
              </tr>`).join("")}
            </tbody>
          </table></div>
        ` : `<p style="color:var(--muted)">Obtained via evolution or breeding. ${s.availability ? `<strong>Availability:</strong> ${esc(s.availability.stage)} — ${esc(s.availability.how)}` : ""}</p>`}
      </div>

      <div class="grid-2">
        <div class="card">
          <h3>Level-Up Learnset (${s.level_up.length})</h3>
          <div class="table-wrap"><table>
            <thead><tr><th>Lv.</th><th>Move</th><th>Type</th><th>Cat.</th><th>Pwr</th><th>Acc</th><th>PP</th></tr></thead>
            <tbody>
              ${s.level_up.map(m => `<tr>
                <td><strong>${m.level === 0 ? "Evo" : m.level}</strong></td>
                <td>${esc(m.name)}</td>
                <td>${typePill(m.type)}</td>
                <td>${catPill(m.category)}</td>
                <td>${m.power || "—"}</td>
                <td>${m.accuracy || "—"}</td>
                <td>${m.pp}</td>
              </tr>`).join("")}
            </tbody>
          </table></div>
        </div>

        <div class="card">
          <h3>TM / HM Compatibility (${s.tms.length})</h3>
          <div class="table-wrap"><table>
            <thead><tr><th>TM/HM</th><th>Move</th><th>Type</th><th>Cat.</th><th>Pwr</th></tr></thead>
            <tbody>
              ${s.tms.map(m => `<tr>
                <td><strong>${esc(m.code)}</strong></td>
                <td>${esc(m.name)}</td>
                <td>${typePill(m.type)}</td>
                <td>${catPill(m.category)}</td>
                <td>${m.power || "—"}</td>
              </tr>`).join("")}
            </tbody>
          </table></div>
        </div>
      </div>
    `;

    const btn = document.getElementById("toggle-caught");
    if (btn) {
      btn.addEventListener("click", () => {
        if (caughtSet.has(s.key)) caughtSet.delete(s.key);
        else caughtSet.add(s.key);
        saveCaught();
        renderPokemon(key);
      });
    }
  }

  // Locations Directory + Clickable Interactive Regional Map
  let locFilter = { q: "", act: "" };
  function renderLocations() {
    const acts = ["Act 1", "Act 2", "Act 3", "Postgame"];
    // Deduplicate primary clickable pins by (region_x, region_y)
    const pinMap = new Map();
    for (const l of G.locations) {
      if (l.spoiler && !showSpoilers) continue;
      if (l.region_x == null || l.region_y == null) continue;
      const key = `${l.region_x},${l.region_y}`;
      if (!pinMap.has(key)) pinMap.set(key, l);
    }
    const pins = [...pinMap.values()];
    // Pins sit on the in-game Town Map: 240x160 screen, cell (x, y) starts at ((x + 1) * 8, (y + 2) * 8).
    const W = 240, H = 160;
    const px = (l) => (l.region_x + 1) * 8 + 4, py = (l) => (l.region_y + 2) * 8 + 4;
    const pinColor = (mt) => mt === "MAP_TYPE_TOWN" || mt === "MAP_TYPE_CITY" ? "#f59e0b" : mt === "MAP_TYPE_UNDERGROUND" ? "#a855f7" : mt === "MAP_TYPE_OCEAN_ROUTE" ? "#38bdf8" : "#22c55e";
    const isTown = (l) => l.map_type === "MAP_TYPE_TOWN" || l.map_type === "MAP_TYPE_CITY";
    const short = (n) => n.replace(" Town","").replace(" City","").replace(" Village","").replace(" Port","");
    // Town labels go above the pin; a town with a labelled neighbour within 3 cells on the same row goes below.
    const towns = pins.filter(isTown).sort((a, b) => a.region_x - b.region_x);
    const below = new Set();
    towns.forEach((t, i) => { const prev = towns.slice(0, i).reverse().find(o => o.region_y === t.region_y && !below.has(o.id));
      if (prev && t.region_x - prev.region_x <= 3) below.add(t.id); });
    // A town with another town in the row just above it also labels below, so the label never sits on that pin.
    towns.forEach(t => { if (towns.some(o => o.region_y === t.region_y - 1 && Math.abs(o.region_x - t.region_x) <= 1)) below.add(t.id); });

    app.innerHTML = `
      <div class="page-header"><h1>World &amp; Locations</h1></div>
      <div class="card">
        <h2>Interactive Meridian Region Map</h2>
        <p style="color:var(--muted);margin-top:0">Click any town (amber), route (green), ocean route (blue), or cave/dungeon (purple) pin to open its full encounter, trainer, item, and map page. Pins sit on the in-game Town Map. Hover a pin for its name.</p>
        <div style="overflow-x:auto">
          <svg viewBox="0 0 ${W} ${H}" style="width:100%;max-width:960px;display:block;margin:0 auto;border-radius:10px;border:1px solid var(--border)">
            <image href="assets/meridian-town-map.png" x="0" y="0" width="${W}" height="${H}" style="image-rendering:pixelated" />
            ${pins.filter(l => !isTown(l)).concat(pins.filter(isTown)).map(l => {
              const cx = px(l), cy = py(l), town = isTown(l);
              const ly = below.has(l.id) ? cy + 8 : cy - 4.8;
              return `<a href="#location/${l.id}">
                <circle cx="${cx}" cy="${cy}" r="${town ? 3.4 : 2.4}" fill="${pinColor(l.map_type)}" stroke="#fff" stroke-width="0.8" style="cursor:pointer">
                  <title>${esc(l.name)} (${esc(l.act)} · Badge ${l.badge}+)</title>
                </circle>
                ${town ? `<text x="${cx}" y="${ly}" text-anchor="middle" font-size="4.4" font-weight="700" fill="#fff" stroke="#0f172a" stroke-width="1.3" paint-order="stroke" style="pointer-events:none">${esc(short(l.name))}</text>` : ""}
              </a>`;
            }).join("")}
          </svg>
        </div>
      </div>

      <div class="card">
        <div class="controls">
          <input id="loc-q" type="search" placeholder="Filter towns, routes, caves..." value="${esc(locFilter.q)}" />
          <select id="loc-act">
            <option value="">All Acts</option>
            ${acts.map(a => `<option value="${a}" ${locFilter.act===a?"selected":""}>${a}</option>`).join("")}
          </select>
        </div>
        <div id="loc-list" class="loc-cards"></div>
      </div>
    `;
    function draw() {
      const q = locFilter.q.toLowerCase();
      const list = G.locations.filter(l => {
        if (l.spoiler && !showSpoilers) return false;
        if (locFilter.act && l.act !== locFilter.act) return false;
        if (q && !l.name.toLowerCase().includes(q)) return false;
        return true;
      });
      document.getElementById("loc-list").innerHTML = list.map(l => `
        <a class="loc-card" href="#location/${l.id}">
          <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:4px">
            <strong>${esc(l.name)}</strong>
            <span class="badge-chip">${esc(l.act)}</span>
          </div>
          <div style="font-size:0.8rem;color:var(--muted)">
            ${l.encounters.length ? `${l.encounters.length} enc. tables · ` : ""}${l.trainers.length} trainers · ${l.items.length} items${l.shops.length ? ` · ${l.shops.length} shop` : ""}
          </div>
        </a>
      `).join("");
    }
    document.getElementById("loc-q").addEventListener("input", e => { locFilter.q = e.target.value; draw(); });
    document.getElementById("loc-act").addEventListener("change", e => { locFilter.act = e.target.value; draw(); });
    draw();
  }

  function renderTrainerParty(t) {
    return `
      <div class="card" style="padding:14px 16px">
        <div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;align-items:center">
          <div>
            <strong>${esc(t.class)} ${esc(t.name)}</strong>
            ${t.badge_label ? ` <span class="badge-chip">${esc(t.badge_label)}</span>` : ""}
            ${t.role ? ` <span class="badge-chip spoiler-chip">${esc(t.role)}</span>` : ""}
            ${t.specialty ? ` ${typePill(t.specialty.split(" ")[0])}` : ""}
            ${t.is_double ? ' <span class="badge-chip">Double Battle</span>' : ""}
          </div>
          <div style="font-size:0.84rem;color:var(--muted)">
            ${t.map_name ? `<a href="#location/${t.map}">${esc(t.map_name)}</a> · ` : ""}
            Ace Lv. ${t.ace_level}${t.prize_money ? ` · Prize ${money(t.prize_money)}` : ""}
            ${t.reward ? ` · Reward: <strong>${esc(t.reward)}</strong>` : ""}
          </div>
        </div>
        <div class="party-grid">
          ${t.party.map(m => `
            <div class="mon-card">
              <div class="mon-head">
                <a href="#pokemon/${m.species_key}">${spriteImg(m.species_key, "sprite-sm")}</a>
                <div>
                  <a href="#pokemon/${m.species_key}"><strong>${esc(m.species)}</strong></a>
                  <span style="color:var(--muted);font-size:0.84rem">Lv. ${m.level}</span>
                  <div style="font-size:0.76rem;color:var(--muted)">
                    ${m.held_item ? `@ ${esc(m.held_item)}` : ""}${m.ability ? ` · ${esc(m.ability)}` : ""}${m.nature ? ` · ${esc(m.nature)}` : ""}
                  </div>
                </div>
              </div>
              ${m.evs ? `<div style="font-size:0.72rem;color:var(--muted)">EVs: ${esc(m.evs)}</div>` : ""}
              <div class="mon-moves">
                ${m.moves.map(mv => `<div class="move-chip"><span>${esc(mv.name)}</span>${typePill(mv.type)}</div>`).join("")}
              </div>
            </div>
          `).join("")}
        </div>
        ${t.prep_tip ? `<div class="note-box"><strong>Preparation &amp; Type Coverage:</strong> ${esc(t.prep_tip)}</div>` : ""}
      </div>
    `;
  }

  function renderLocation(id) {
    const l = locById[id];
    if (!l) { app.innerHTML = `<div class="card"><h2>Location not found</h2><a href="#locations">Back to Locations</a></div>`; return; }
    if (l.spoiler && !showSpoilers) { app.innerHTML = spoilerBanner(l.name); return; }

    app.innerHTML = `
      <div class="page-header">
        <div>
          <h1>${esc(l.name)}</h1>
          <span class="badge-chip">${esc(l.act)} · Badge ${l.badge}+</span>
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap">
          ${l.next_stop ? `<a class="btn" href="#location/${l.next_stop.map}">Next Stop: ${esc(l.next_stop.name)} →</a>` : ""}
          <a class="btn btn-secondary" href="#locations">← All Locations</a>
        </div>
      </div>

      <div class="card">
        <div class="map-frame" onclick="zoomMap('${l.map_image}')">
          <img src="${l.map_image}" alt="${esc(l.name)} map" onerror="this.parentElement.style.display='none'" />
        </div>
        ${l.connections.length ? `
          <div style="margin-top:12px;display:flex;flex-wrap:wrap;gap:8px;align-items:center">
            <strong style="font-size:0.86rem">Connected Areas:</strong>
            ${l.connections.map(c => `<a class="badge-chip" href="#location/${c.map}">${esc(c.direction)}: ${esc(c.name)}</a>`).join("")}
          </div>
        ` : ""}
      </div>

      ${l.encounters.length ? `
        <div class="card">
          <h2>Wild Encounters</h2>
          ${l.encounters.map(tbl => `
            <h3 style="margin:12px 0 6px">${esc(tbl.method)} <span class="badge-chip ${tbl.time==="Night"?"night":tbl.time==="Day"?"day":""}">${esc(tbl.time)}</span></h3>
            <div class="table-wrap"><table>
              <thead><tr><th>Pokémon</th><th>Types</th><th>Levels</th><th>Rate</th></tr></thead>
              <tbody>
                ${tbl.rows.map(r => {
                  const sp = speciesByKey[r.species_key];
                  return `<tr>
                    <td><a href="#pokemon/${r.species_key}">${spriteImg(r.species_key,"sprite-sm")} <strong>${esc(r.species)}</strong></a></td>
                    <td>${sp ? sp.types.map(typePill).join("") : ""}</td>
                    <td>Lv. ${r.min_level === r.max_level ? r.min_level : `${r.min_level}–${r.max_level}`}</td>
                    <td><strong>${r.rate}%</strong></td>
                  </tr>`;
                }).join("")}
              </tbody>
            </table></div>
          `).join("")}
        </div>
      ` : ""}

      ${l.shops.length ? `
        <div class="card">
          <h2>Shops &amp; Marts</h2>
          ${l.shops.map(sh => `
            <h3>${esc(sh.name)}</h3>
            <div class="table-wrap"><table>
              <thead><tr><th>Item</th><th>Price</th><th>Description</th></tr></thead>
              <tbody>
                ${sh.stock.map(i => `<tr><td><strong>${esc(i.name)}</strong></td><td>${money(i.price)}</td><td style="color:var(--muted)">${esc(i.description)}</td></tr>`).join("")}
              </tbody>
            </table></div>
          `).join("")}
        </div>
      ` : ""}

      ${(l.items.length || l.gifts.length || l.trades.length) ? `
        <div class="card">
          <h2>Items, Gifts &amp; Trades</h2>
          ${l.gifts.length ? `<div style="margin-bottom:10px">${l.gifts.filter(g => showSpoilers || !g.spoiler).map(g =>
            `<div style="margin:4px 0"><span class="badge-chip">Pokémon Gift</span> <a href="#pokemon/${g.species_key}"><strong>${esc(g.species)}</strong></a> — ${esc(g.method)}</div>`
          ).join("")}</div>` : ""}
          ${l.trades.length ? `<div style="margin-bottom:10px">${l.trades.map(tr =>
            `<div style="margin:4px 0"><span class="badge-chip">In-Game Trade</span> Trade ${tr.request_species ? `<a href="#pokemon/${tr.request_species}"><strong>${esc(tr.request_name)}</strong></a>` : `<strong>${esc(tr.request_name)}</strong>`} → Receive <a href="#pokemon/${tr.receive_species}"><strong>${esc(tr.receive_name)}</strong></a>${tr.nickname ? ` (${esc(tr.nickname)})` : ""}${tr.held_item_name ? ` (holding <strong>${esc(tr.held_item_name)}</strong>)` : ""} from ${esc(tr.ot_name)}</div>`
          ).join("")}</div>` : ""}
          ${l.items.length ? `<div class="table-wrap"><table>
            <thead><tr><th>Item</th><th>Qty</th><th>Source</th><th>Description</th></tr></thead>
            <tbody>
              ${l.items.map(i => `<tr>
                <td><strong>${esc(i.name)}</strong></td>
                <td>×${i.qty}</td>
                <td><span class="badge-chip">${esc(i.kind)}</span> ${i.coords ? `<small>(${i.coords[0]}, ${i.coords[1]})</small>` : ""}</td>
                <td style="color:var(--muted)">${esc(i.description)}</td>
              </tr>`).join("")}
            </tbody>
          </table></div>` : ""}
        </div>
      ` : ""}

      ${l.trainers.length ? `
        <div class="card">
          <h2>Trainers (${l.trainers.length})</h2>
          ${l.trainers.map(renderTrainerParty).join("")}
        </div>
      ` : ""}
    `;
  }

  // Bosses & Frontier Brains
  function renderBosses(sub = "gyms") {
    const tabs = [
      ["gyms", "Gym Leaders (8)"],
      ["rivals", "Rival Encounters"],
      ["story", "Story Bosses"],
      ["league", "Elite Four & Champion"],
      ["rematches", "Rematch Hall"],
      ["brains", "Gauntlet Brains"],
    ];
    let body = "";
    if (sub === "gyms") {
      body = G.bosses.gyms.map(renderTrainerParty).join("");
    } else if (sub === "rivals") {
      const list = G.bosses.rivals.filter(r => showSpoilers || !r.spoiler);
      body = list.map(renderTrainerParty).join("") + (!showSpoilers && list.length < G.bosses.rivals.length ? spoilerBanner("Late-game Rival battles") : "");
    } else if (sub === "story") {
      const list = G.bosses.story.filter(s => showSpoilers || !s.spoiler);
      body = list.map(renderTrainerParty).join("") + (!showSpoilers && list.length < G.bosses.story.length ? spoilerBanner("Late-game & Postgame Story Bosses") : "");
    } else if (sub === "league") {
      body = showSpoilers ? G.bosses.league.map(renderTrainerParty).join("") : spoilerBanner("Elite Four & Champion parties");
    } else if (sub === "rematches") {
      body = showSpoilers ? G.bosses.rematches.map(renderTrainerParty).join("") : spoilerBanner("Gull's Rest Rematch Hall parties");
    } else if (sub === "brains") {
      if (!showSpoilers) {
        body = spoilerBanner("Gull's Rest Gauntlet Frontier Brains");
      } else {
        body = G.bosses.brains.map(b => `
          <div class="card">
            <h2>${esc(b.facility)} — ${esc(b.title)} ${esc(b.name)}</h2>
            ${b.note ? `<p style="color:var(--muted)">${esc(b.note)}</p>` : ""}
            <h3>Silver Symbol Team</h3>
            <div class="party-grid">${b.silver.map(m => `
              <div class="mon-card">
                <div class="mon-head"><a href="#pokemon/${m.species_key}">${spriteImg(m.species_key,"sprite-sm")}</a><div><a href="#pokemon/${m.species_key}"><strong>${esc(m.species)}</strong></a><div style="font-size:0.76rem;color:var(--muted)">${m.held_item ? `@ ${esc(m.held_item)}` : ""} · ${esc(m.nature || "")}</div></div></div>
                ${m.evs ? `<div style="font-size:0.72rem;color:var(--muted)">EVs: ${esc(m.evs)}</div>` : ""}
                <div class="mon-moves">${m.moves.map(mv => `<div class="move-chip"><span>${esc(mv.name)}</span>${typePill(mv.type)}</div>`).join("")}</div>
              </div>`).join("")}</div>
            <h3 style="margin-top:14px">Gold Symbol Team</h3>
            <div class="party-grid">${b.gold.map(m => `
              <div class="mon-card">
                <div class="mon-head"><a href="#pokemon/${m.species_key}">${spriteImg(m.species_key,"sprite-sm")}</a><div><a href="#pokemon/${m.species_key}"><strong>${esc(m.species)}</strong></a><div style="font-size:0.76rem;color:var(--muted)">${m.held_item ? `@ ${esc(m.held_item)}` : ""} · ${esc(m.nature || "")}</div></div></div>
                ${m.evs ? `<div style="font-size:0.72rem;color:var(--muted)">EVs: ${esc(m.evs)}</div>` : ""}
                <div class="mon-moves">${m.moves.map(mv => `<div class="move-chip"><span>${esc(mv.name)}</span>${typePill(mv.type)}</div>`).join("")}</div>
              </div>`).join("")}</div>
          </div>
        `).join("");
      }
    }

    app.innerHTML = `
      <div class="page-header"><h1>Bosses, Rivals &amp; Frontier Brains</h1></div>
      <div class="subtabs">
        ${tabs.map(([k, lbl]) => `<a class="subtab ${sub===k?"active":""}" href="#bosses/${k}">${esc(lbl)}</a>`).join("")}
      </div>
      ${body}
    `;
  }

  // Items, Shops, TMs, Gifts, Trades, Daily Events
  function renderItems(sub = "shops") {
    const tabs = [
      ["shops", `Shops & Marts (${G.shops.length})`],
      ["tms", `TMs & HMs (${G.tms.length})`],
      ["pickups", `Overworld & Hidden Items (${G.items.length})`],
      ["gifts", "Gifts & Trades"],
      ["daily", "Daily Events"],
    ];
    let body = "";
    if (sub === "shops") {
      body = G.shops.filter(sh => showSpoilers || !sh.spoiler).map(sh => `
        <div class="card">
          <h3><a href="#location/${sh.parent_map}">${esc(sh.name)}</a> <span class="badge-chip">${esc(sh.act)} · Badge ${sh.badge}+</span></h3>
          <div class="table-wrap"><table>
            <thead><tr><th>Item</th><th>Price</th><th>Description</th></tr></thead>
            <tbody>${sh.stock.map(i => `<tr><td><strong>${esc(i.name)}</strong></td><td>${money(i.price, sh.currency || "₽")}</td><td style="color:var(--muted)">${esc(i.description)}</td></tr>`).join("")}</tbody>
          </table></div>
        </div>
      `).join("");
    } else if (sub === "tms") {
      body = `<div class="card"><div class="table-wrap"><table>
        <thead><tr><th>Code</th><th>Move</th><th>Type</th><th>Cat.</th><th>Pwr</th><th>Acc</th><th>Location &amp; Method</th><th>Regional Learners</th></tr></thead>
        <tbody>${G.tms.map((t, idx) => `<tr>
          <td><strong>${esc(t.code)}</strong></td>
          <td><strong>${esc(t.move_name)}</strong></td>
          <td>${typePill(t.type)}</td>
          <td>${catPill(t.category)}</td>
          <td>${t.power || "—"}</td>
          <td>${t.accuracy || "—"}</td>
          <td><a href="#location/${t.map}">${esc(t.map_name)}</a> (${esc(t.method)})</td>
          <td><button class="btn btn-secondary" style="padding:4px 9px;font-size:0.8rem" onclick="document.getElementById('tm-compat-${idx}').classList.toggle('hidden')">${t.compatible_count} Pokémon ▾</button></td>
        </tr>
        <tr id="tm-compat-${idx}" class="hidden">
          <td colspan="8" style="background:var(--surface-alt)">
            <div style="display:flex;flex-wrap:wrap;gap:6px;padding:6px 0">
              ${t.compatible.filter(k => showSpoilers || !(speciesByKey[k] && speciesByKey[k].spoiler)).map(k => {
                const sp = speciesByKey[k];
                return `<a class="badge-chip" href="#pokemon/${k}" style="display:inline-flex;align-items:center;gap:4px">${spriteImg(k,"sprite-sm")} ${esc(sp ? sp.name : k)}</a>`;
              }).join("")}
            </div>
          </td>
        </tr>`).join("")}</tbody>
      </table></div></div>`;
    } else if (sub === "pickups") {
      body = `<div class="card">
        <div class="controls">
          <input id="it-q" type="search" placeholder="Search item or location..." />
          <select id="it-kind">
            <option value="">All Sources</option>
            <option value="Visible Pickup">Visible Pickups</option>
            <option value="NPC Gift / Reward">NPC Gifts / Rewards</option>
            <option value="Hidden Item">Hidden Items</option>
          </select>
        </div>
        <div class="table-wrap"><table>
          <thead><tr><th>Item</th><th>Qty</th><th>Source</th><th>Location</th><th>Description</th></tr></thead>
          <tbody id="it-body"></tbody>
        </table></div>
      </div>`;
    } else if (sub === "gifts") {
      const gf = G.gifts.filter(g => showSpoilers || !g.spoiler);
      body = `
        <div class="card">
          <h2>In-Game Trades (${G.trades.length})</h2>
          <div class="table-wrap"><table>
            <thead><tr><th>Location</th><th>NPC</th><th>You Give</th><th>You Receive</th><th>Held Item</th></tr></thead>
            <tbody>${G.trades.map(tr => `<tr>
              <td><a href="#location/${tr.parent_map}">${esc(tr.map_name)}</a></td>
              <td>${esc(tr.ot_name)}</td>
              <td>${tr.request_species ? `<a href="#pokemon/${tr.request_species}">${spriteImg(tr.request_species,"sprite-sm")} ${esc(tr.request_name)}</a>` : esc(tr.request_name)}</td>
              <td><a href="#pokemon/${tr.receive_species}">${spriteImg(tr.receive_species,"sprite-sm")} <strong>${esc(tr.receive_name)}</strong></a> <small>(${esc(tr.nickname)})</small></td>
              <td>${tr.held_item_name ? `<strong>${esc(tr.held_item_name)}</strong>` : "—"}</td>
            </tr>`).join("")}</tbody>
          </table></div>
        </div>
        <div class="card">
          <h2>Pokémon Gifts &amp; Special Encounters</h2>
          <div class="table-wrap"><table>
            <thead><tr><th>Pokémon</th><th>Location</th><th>Details</th></tr></thead>
            <tbody>${gf.map(g => `<tr>
              <td><a href="#pokemon/${g.species_key}">${spriteImg(g.species_key,"sprite-sm")} <strong>${esc(g.species)}</strong></a></td>
              <td><a href="#location/${g.map}">${esc(g.map_name)}</a></td>
              <td>${esc(g.method)}</td>
            </tr>`).join("")}</tbody>
          </table></div>
          ${!showSpoilers && gf.length < G.gifts.length ? spoilerBanner("Postgame gifts & Legendary survey encounters") : ""}
        </div>
      `;
    } else if (sub === "daily") {
      body = `<div class="card">
        <h2>Daily Events</h2>
        <div class="table-wrap"><table>
          <thead><tr><th>Event</th><th>Location</th><th>Details</th></tr></thead>
          <tbody>${G.daily_events.map(d => `<tr>
            <td><strong>${esc(d.title)}</strong></td>
            <td><a href="#location/${d.map}">${esc(d.map_name)}</a></td>
            <td>${esc(d.description)}</td>
          </tr>`).join("")}</tbody>
        </table></div>
      </div>`;
    }

    app.innerHTML = `
      <div class="page-header"><h1>Items, Shops, TMs, Gifts &amp; Trades</h1></div>
      <div class="subtabs">
        ${tabs.map(([k, lbl]) => `<a class="subtab ${sub===k?"active":""}" href="#items/${k}">${esc(lbl)}</a>`).join("")}
      </div>
      ${body}
    `;

    if (sub === "pickups") {
      const drawItems = () => {
        const q = document.getElementById("it-q").value.trim().toLowerCase();
        const kind = document.getElementById("it-kind").value;
        const rows = G.items.filter(i => {
          if (i.spoiler && !showSpoilers) return false;
          if (kind && i.kind !== kind) return false;
          if (q && !i.name.toLowerCase().includes(q) && !i.map_name.toLowerCase().includes(q)) return false;
          return true;
        });
        document.getElementById("it-body").innerHTML = rows.map(i => `<tr>
          <td><strong>${esc(i.name)}</strong></td>
          <td>×${i.qty}</td>
          <td><span class="badge-chip">${esc(i.kind)}</span>${i.coords ? ` <small>(${i.coords[0]},${i.coords[1]})</small>` : ""}</td>
          <td><a href="#location/${i.parent_map}">${esc(i.map_name)}</a></td>
          <td style="color:var(--muted)">${esc(i.description)}</td>
        </tr>`).join("");
      };
      document.getElementById("it-q").addEventListener("input", drawItems);
      document.getElementById("it-kind").addEventListener("change", drawItems);
      drawItems();
    }
  }

  // Type Chart + Level Curve Graph
  let chartFilter = { curveCat: "all", atk: "", def: "", eff: "" };
  function renderCharts() {
    const types = G.type_chart.types;
    const allCurve = G.level_curve.filter(c => showSpoilers || !c.spoiler);
    const normCat = c => (c === "Gym Leader" || c === "Rival" || c === "Story Boss" || c === "Postgame") ? c : "League";
    const presentCats = new Set(allCurve.map(c => normCat(c.category)));
    const allCurveCats = [
      ["all", "All Milestones"],
      ["Gym Leader", "Gym Leaders"],
      ["Rival", "Rival"],
      ["Story Boss", "Story Bosses"],
      ["League", "League"],
      ["Postgame", "Postgame"],
    ];
    const curveCats = allCurveCats.filter(([k]) => k === "all" || presentCats.has(k));
    if (chartFilter.curveCat !== "all" && !presentCats.has(chartFilter.curveCat)) {
      chartFilter.curveCat = "all";
    }
    const catColor = {
      "Gym Leader": "#1d7f94",
      "Rival": "#d97706",
      "Story Boss": "#9333ea",
      "League": "#b91c1c",
      "Postgame": "#db2777",
    };

    app.innerHTML = `
      <div class="page-header"><h1>Type Chart &amp; Level Curve</h1></div>

      <div class="card">
        <h2>Meridian Level Curve (Ace Levels)</h2>
        <p style="color:var(--muted)">Plotted directly from compiled trainer data in the Meridian ROM.${!showSpoilers ? " Toggle <strong>Spoilers</strong> to include the Elite Four, Champion, and Postgame rematches." : ""}</p>
        <div class="subtabs" id="curve-filters">
          ${curveCats.map(([k, lbl]) => `<button type="button" class="subtab ${chartFilter.curveCat===k?"active":""}" data-cat="${esc(k)}">${esc(lbl)}</button>`).join("")}
        </div>
        <div class="chart-legend">
          ${Object.entries(catColor).filter(([k]) => presentCats.has(k)).map(([k, col]) =>
            `<span class="legend-item"><span class="legend-dot" style="background:${col}"></span>${esc(k)}</span>`
          ).join("")}
        </div>
        <div class="chart-scroll" id="curve-wrap"></div>
      </div>

      <div class="card">
        <h2>Dual-Type Defense Calculator</h2>
        <div class="controls">
          <label>Type 1: <select id="calc-t1">${types.map(t => `<option value="${t}">${t}</option>`).join("")}</select></label>
          <label>Type 2: <select id="calc-t2"><option value="">(None)</option>${types.map(t => `<option value="${t}">${t}</option>`).join("")}</select></label>
        </div>
        <div id="calc-out"></div>
      </div>

      <div class="card">
        <h2>Gen 9 Type Effectiveness Chart (Attacking Row → Defending Column)</h2>
        <div class="controls">
          <label>Attacking:
            <select id="tc-atk">
              <option value="">All Types</option>
              ${types.map(t => `<option value="${t}" ${chartFilter.atk===t?"selected":""}>${t}</option>`).join("")}
            </select>
          </label>
          <label>Defending:
            <select id="tc-def">
              <option value="">All Types</option>
              ${types.map(t => `<option value="${t}" ${chartFilter.def===t?"selected":""}>${t}</option>`).join("")}
            </select>
          </label>
          <label>Matchup:
            <select id="tc-eff">
              <option value="" ${chartFilter.eff===""?"selected":""}>All</option>
              <option value="2" ${chartFilter.eff==="2"?"selected":""}>Super Effective (2×)</option>
              <option value="0.5" ${chartFilter.eff==="0.5"?"selected":""}>Not Very Effective (½×)</option>
              <option value="0" ${chartFilter.eff==="0"?"selected":""}>No Effect (0×)</option>
            </select>
          </label>
          <button type="button" class="btn btn-secondary" id="tc-reset">Reset</button>
        </div>
        <div class="table-wrap" id="tc-wrap"></div>
      </div>
    `;

    const drawCurve = () => {
      const cat = chartFilter.curveCat;
      const curve = allCurve.filter(c => {
        if (cat === "all") return true;
        if (cat === "League") return c.category !== "Gym Leader" && c.category !== "Rival" && c.category !== "Story Boss" && c.category !== "Postgame";
        return c.category === cat;
      });
      if (!curve.length) {
        document.getElementById("curve-wrap").innerHTML = `<p style="color:var(--muted)">No milestones in this filter.</p>`;
        return;
      }
      const maxLv = Math.max(60, ...curve.map(c => c.level)) + 4;
      const W = Math.max(640, Math.min(900, curve.length * 46 + 90));
      const H = 310, padL = 46, padR = 24, padT = 20, padB = 82;
      const plotW = W - padL - padR, plotH = H - padT - padB;
      const pts = curve.map((c, i) => {
        const x = padL + (curve.length > 1 ? (i / (curve.length - 1)) * plotW : plotW / 2);
        const y = padT + plotH - (c.level / maxLv) * plotH;
        return { ...c, x, y };
      });
      const poly = pts.map(p => `${p.x.toFixed(1)},${p.y.toFixed(1)}`).join(" ");
      document.getElementById("curve-wrap").innerHTML = `
        <svg viewBox="0 0 ${W} ${H}" class="chart-svg">
          ${[10,20,30,40,50,60,70].filter(v => v <= maxLv).map(v => {
            const y = padT + plotH - (v / maxLv) * plotH;
            return `<line x1="${padL}" y1="${y}" x2="${W-padR}" y2="${y}" stroke="#e2e8f0" />
                    <text x="${padL-8}" y="${y+4}" text-anchor="end" font-size="11" fill="#64748b">Lv.${v}</text>`;
          }).join("")}
          <polyline fill="none" stroke="#14495c" stroke-width="2.5" points="${poly}" />
          ${pts.map(p => {
            const col = catColor[p.category] || catColor["League"];
            return `<g>
              <circle cx="${p.x}" cy="${p.y}" r="5.5" fill="${col}" stroke="#fff" stroke-width="1.5"><title>${esc(p.label)} (${esc(p.category)}): Lv. ${p.level}</title></circle>
              <text x="${p.x}" y="${p.y-9}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#182730">${p.level}</text>
              <text x="${p.x}" y="${H-padB+14}" text-anchor="end" font-size="10" fill="#475569" transform="rotate(-38 ${p.x} ${H-padB+14})">${esc(p.label)}</text>
            </g>`;
          }).join("")}
        </svg>
      `;
    };

    const drawTypeTable = () => {
      const atkRows = chartFilter.atk ? [chartFilter.atk] : types;
      const defCols = chartFilter.def ? [chartFilter.def] : types;
      const effWant = chartFilter.eff === "" ? null : Number(chartFilter.eff);
      document.getElementById("tc-wrap").innerHTML = `
        <table class="tc-table">
          <thead>
            <tr><th>Atk \\ Def</th>${defCols.map(t => `<th><span class="type-pill type-${t}" style="padding:2px 4px;font-size:0.65rem">${t.slice(0,3)}</span></th>`).join("")}</tr>
          </thead>
          <tbody>
            ${atkRows.map(atk => `<tr>
              <th>${typePill(atk)}</th>
              ${defCols.map(def => {
                const m = G.type_chart.matrix[atk][def];
                const cls = m === 0 ? "eff-0" : m === 0.5 ? "eff-05" : m === 2 ? "eff-2" : "";
                const lbl = m === 0 ? "0" : m === 0.5 ? "½" : m === 2 ? "2" : "";
                const dim = effWant !== null && m !== effWant ? " tc-dim" : "";
                const hi = (chartFilter.atk && chartFilter.def) || (effWant !== null && m === effWant) ? " tc-hi" : "";
                return `<td class="${cls}${dim}${hi}">${lbl}</td>`;
              }).join("")}
            </tr>`).join("")}
          </tbody>
        </table>
      `;
    };

    document.querySelectorAll("#curve-filters .subtab").forEach(btn => {
      btn.addEventListener("click", () => {
        chartFilter.curveCat = btn.dataset.cat;
        document.querySelectorAll("#curve-filters .subtab").forEach(b => b.classList.toggle("active", b === btn));
        drawCurve();
      });
    });

    const drawCalc = () => {
      const t1 = document.getElementById("calc-t1").value;
      const t2 = document.getElementById("calc-t2").value;
      const ts = t2 && t2 !== t1 ? [t1, t2] : [t1];
      const defs = computeDefenses(ts);
      const buckets = { "4×": [], "2×": [], "½×": [], "¼×": [], "0×": [] };
      for (const [atk, m] of Object.entries(defs)) {
        if (m === 4) buckets["4×"].push(atk);
        else if (m === 2) buckets["2×"].push(atk);
        else if (m === 0.5) buckets["½×"].push(atk);
        else if (m === 0.25) buckets["¼×"].push(atk);
        else if (m === 0) buckets["0×"].push(atk);
      }
      document.getElementById("calc-out").innerHTML = Object.entries(buckets).filter(([,v]) => v.length)
        .map(([k, v]) => `<div style="margin:6px 0"><strong style="display:inline-block;width:36px">${k}</strong> ${v.map(typePill).join("")}</div>`).join("");
    };
    document.getElementById("calc-t1").addEventListener("change", drawCalc);
    document.getElementById("calc-t2").addEventListener("change", drawCalc);
    document.getElementById("tc-atk").addEventListener("change", e => { chartFilter.atk = e.target.value; drawTypeTable(); });
    document.getElementById("tc-def").addEventListener("change", e => { chartFilter.def = e.target.value; drawTypeTable(); });
    document.getElementById("tc-eff").addEventListener("change", e => { chartFilter.eff = e.target.value; drawTypeTable(); });
    document.getElementById("tc-reset").addEventListener("click", () => {
      chartFilter.atk = ""; chartFilter.def = ""; chartFilter.eff = "";
      document.getElementById("tc-atk").value = "";
      document.getElementById("tc-def").value = "";
      document.getElementById("tc-eff").value = "";
      drawTypeTable();
    });
    drawCurve();
    drawCalc();
    drawTypeTable();
  }

  // Interactive Pokédex Checklist
  let ckFilter = { status: "", q: "" };
  function renderChecklist() {
    const regional = G.species.filter(s => s.dex && (showSpoilers || !s.spoiler));
    const total = regional.length;
    const done = regional.filter(s => caughtSet.has(s.key)).length;
    const pct = total ? Math.round((done / total) * 100) : 0;

    app.innerHTML = `
      <div class="page-header">
        <h1>Pokédex Completion Checklist</h1>
        <div style="display:flex;gap:8px">
          <button class="btn btn-secondary" id="ck-export">Export JSON</button>
          <button class="btn btn-secondary" id="ck-reset">Clear All</button>
        </div>
      </div>
      <div class="card">
        <div style="display:flex;justify-content:space-between;margin-bottom:6px">
          <strong>Progress: ${done} / ${total} (${pct}%)</strong>
          <span style="color:var(--muted);font-size:0.84rem">Saved automatically in your browser</span>
        </div>
        <div class="progress-bar"><div class="progress-fill" style="width:${pct}%"></div></div>
        <div class="controls" style="margin-top:14px">
          <input id="ck-q" type="search" placeholder="Search Pokémon or method..." value="${esc(ckFilter.q)}" />
          <select id="ck-status">
            <option value="">All</option>
            <option value="uncaught" ${ckFilter.status==="uncaught"?"selected":""}>Missing Only</option>
            <option value="caught" ${ckFilter.status==="caught"?"selected":""}>Caught Only</option>
          </select>
        </div>
        <div class="table-wrap"><table>
          <thead><tr><th>Caught</th><th>#</th><th>Pokémon</th><th>Earliest Stage</th><th>How to Obtain</th></tr></thead>
          <tbody id="ck-body"></tbody>
        </table></div>
      </div>
    `;

    function draw() {
      const q = ckFilter.q.toLowerCase();
      const rows = regional.filter(s => {
        const isC = caughtSet.has(s.key);
        if (ckFilter.status === "caught" && !isC) return false;
        if (ckFilter.status === "uncaught" && isC) return false;
        if (q && !s.name.toLowerCase().includes(q) && !(s.availability && s.availability.how.toLowerCase().includes(q))) return false;
        return true;
      });
      document.getElementById("ck-body").innerHTML = rows.map(s => `
        <tr>
          <td><input type="checkbox" class="ck-box" data-key="${s.key}" ${caughtSet.has(s.key) ? "checked" : ""} /></td>
          <td>#${String(s.dex).padStart(3,"0")}</td>
          <td><a href="#pokemon/${s.key}">${spriteImg(s.key,"sprite-sm")} <strong>${esc(s.name)}</strong></a></td>
          <td><span class="badge-chip">${s.availability ? esc(s.availability.stage) : "—"}</span></td>
          <td style="font-size:0.85rem">${s.availability ? esc(s.availability.how) : "—"}</td>
        </tr>
      `).join("");
      document.querySelectorAll(".ck-box").forEach(cb => {
        cb.addEventListener("change", () => {
          if (cb.checked) caughtSet.add(cb.dataset.key);
          else caughtSet.delete(cb.dataset.key);
          saveCaught();
          renderChecklist();
        });
      });
    }
    document.getElementById("ck-q").addEventListener("input", e => { ckFilter.q = e.target.value; draw(); });
    document.getElementById("ck-status").addEventListener("change", e => { ckFilter.status = e.target.value; draw(); });
    document.getElementById("ck-export").addEventListener("click", () => {
      const blob = new Blob([JSON.stringify([...caughtSet], null, 2)], { type: "application/json" });
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "meridian-pokedex-progress.json";
      a.click();
    });
    document.getElementById("ck-reset").addEventListener("click", () => {
      if (confirm("Clear all checked Pokémon from your local checklist?")) {
        caughtSet.clear(); saveCaught(); renderChecklist();
      }
    });
    draw();
  }

  // Router
  function renderRoute() {
    const hash = (location.hash || "#home").slice(1);
    const [route, param] = hash.split("/");
    document.querySelectorAll("#main-nav a").forEach(a => {
      const tab = a.dataset.tab;
      const active = tab === route || (tab === "pokedex" && route === "pokemon") || (tab === "locations" && route === "location");
      a.classList.toggle("active", active);
    });
    window.scrollTo(0, 0);
    if (route === "differences") renderDifferences();
    else if (route === "pokedex") renderPokedex();
    else if (route === "pokemon") renderPokemon(param);
    else if (route === "locations") renderLocations();
    else if (route === "location") renderLocation(param);
    else if (route === "bosses") renderBosses(param || "gyms");
    else if (route === "items") renderItems(param || "shops");
    else if (route === "charts") renderCharts();
    else if (route === "checklist") renderChecklist();
    else renderHome();
  }

  window.addEventListener("hashchange", renderRoute);
  renderRoute();
})();
"""


def write_site(data: dict, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    data_dir = out_dir / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    # Emit JS bundle so file:// works with zero CORS errors in every browser!
    payload = "window.MERIDIAN_GUIDE = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n"
    (data_dir / "guide_data.js").write_text(payload, encoding="utf-8")
    # Also emit pretty JSON for automated verification / tooling
    (data_dir / "guide_data.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    (out_dir / "index.html").write_text(INDEX_HTML, encoding="utf-8")
    (out_dir / "style.css").write_text(STYLE_CSS, encoding="utf-8")
    (out_dir / "app.js").write_text(APP_JS, encoding="utf-8")
