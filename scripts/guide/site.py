"""Generate the offline static HTML/CSS/JS Pokémon Meridian Player's Guide.

Design: a GBA-era field guide. Navy start-menu rail with the ▶ cursor, the
Emerald text-window frame around each page header, sea/sand palette from the
game's own tiles, Pixelify Sans for headings and Atkinson Hyperlegible Next
for reading. Fonts ship in assets/fonts so the guide works fully offline.
"""

from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

FONT_DIR = Path(__file__).resolve().parent / "fonts"


INDEX_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Pokémon Meridian Guide</title>
  <link rel="stylesheet" href="style.css" />
</head>
<body>
  <div class="shell">
    <aside class="rail" id="rail" aria-label="Guide menu">
      <a href="#home" class="brand">
        <span class="brand-name">Meridian</span>
        <span class="brand-sub">Player's guide</span>
      </a>
      <nav class="nav" id="main-nav">
        <a href="#home" data-tab="home">Walkthrough</a>
        <a href="#pokedex" data-tab="pokedex">Pokédex</a>
        <a href="#locations" data-tab="locations">Places</a>
        <a href="#bosses" data-tab="bosses">Battles</a>
        <a href="#items" data-tab="items">Items &amp; TMs</a>
        <a href="#charts" data-tab="charts">Types &amp; levels</a>
        <a href="#checklist" data-tab="checklist">Dex checklist</a>
        <a href="#differences" data-tab="differences">New in Meridian</a>
      </nav>
      <label class="switch" title="Shows the late game, the League, Legendaries and the postgame">
        <input id="spoiler-checkbox" type="checkbox" />
        <span class="track"><span class="knob"></span></span>
        <span>Show spoilers</span>
      </label>
      <label class="progress-pick" title="Hide everything past where you are in the game">I'm at
        <select id="progress-select">
          <option value="">Show all</option>
          <option value="0">The start</option>
          <option value="1">1 badge</option>
          <option value="2">2 badges</option>
          <option value="3">3 badges</option>
          <option value="4">4 badges</option>
          <option value="5">5 badges</option>
          <option value="6">6 badges</option>
          <option value="7">7 badges</option>
          <option value="8">8 badges</option>
          <option value="9">Champion</option>
        </select>
      </label>
      <p class="rail-meta" id="footer-meta"></p>
    </aside>
    <div class="scrim hidden" id="scrim"></div>

    <div class="main-col">
      <header class="topbar">
        <button class="menu-btn" id="menu-btn" type="button" aria-label="Open menu" aria-controls="rail">
          <span></span><span></span><span></span>
        </button>
        <a href="#home" class="topbar-brand">Meridian</a>
        <div class="search-wrap">
          <input id="global-search" type="search" placeholder="Search Pokémon, places, trainers, items" autocomplete="off" aria-label="Search the guide" />
          <kbd class="search-kbd">/</kbd>
          <div id="search-results" class="search-dropdown hidden" role="listbox"></div>
        </div>
      </header>
      <main id="app" tabindex="-1"></main>
    </div>
  </div>

  <div id="lightbox" class="lightbox hidden" onclick="this.classList.add('hidden')">
    <img id="lightbox-img" alt="Zoomed map" />
  </div>

  <script src="data/guide_data.js"></script>
  <script src="app.js"></script>
</body>
</html>
"""


def _frame_svg(outer: str, ring: str, line: str, paper: str) -> str:
    """9-slice pixel window frame (12x12, slice 4) as a CSS url()."""
    svg = (
        "<svg xmlns='http://www.w3.org/2000/svg' width='12' height='12' shape-rendering='crispEdges'>"
        f"<rect x='1' y='0' width='10' height='12' fill='{outer}'/>"
        f"<rect x='0' y='1' width='12' height='10' fill='{outer}'/>"
        f"<rect x='1' y='1' width='10' height='10' fill='{ring}'/>"
        f"<rect x='2' y='2' width='8' height='8' fill='{line}'/>"
        f"<rect x='3' y='3' width='6' height='6' fill='{paper}'/>"
        "</svg>"
    )
    return 'url("data:image/svg+xml,' + svg.replace("#", "%23") + '")'


FRAME_LIGHT = _frame_svg("#18294F", "#FFFFFF", "#8DB5DA", "#FBFCF8")
FRAME_DARK = _frame_svg("#050A14", "#3A5578", "#6F9BD0", "#16243A")


STYLE_CSS = r"""@font-face {
  font-family: "Pixelify Sans";
  src: url("assets/fonts/PixelifySans.ttf") format("truetype");
  font-weight: 400 700;
  font-display: swap;
}
@font-face {
  font-family: "Atkinson Hyperlegible Next";
  src: url("assets/fonts/AtkinsonHyperlegibleNext.ttf") format("truetype");
  font-weight: 200 800;
  font-display: swap;
}

:root {
  --ink: #18294F;
  --text: #1E2B45;
  --muted: #56657D;
  --sea: #2D69B0;
  --sea-soft: #DCE9F5;
  --mist: #E4EEEB;
  --paper: #FBFCF8;
  --paper-2: #F0F4EF;
  --line: #C8D5D4;
  --sand: #F4E3A6;
  --sand-soft: #FBF3D6;
  --sand-deep: #D9B24E;
  --kelp: #2F7D4F;
  --kelp-soft: #DCEFE0;
  --buoy: #B8402F;
  --buoy-soft: #F7E1DC;
  --rail: #18294F;
  --rail-text: #E8EEF7;
  --rail-muted: #9FB0CC;
  --on-ink: #FBFCF8;
  --frame: __FRAME_LIGHT__;
  --display: "Pixelify Sans", "Atkinson Hyperlegible Next", system-ui, sans-serif;
  --body: "Atkinson Hyperlegible Next", "Atkinson Hyperlegible", system-ui, -apple-system, "Segoe UI", sans-serif;
  color-scheme: light;
}
@media (prefers-color-scheme: dark) {
  :root {
    --ink: #CFDDF5;
    --text: #E3EAF5;
    --muted: #9AA8BF;
    --sea: #82B4EE;
    --sea-soft: #1E3352;
    --mist: #0E1828;
    --paper: #16243A;
    --paper-2: #1B2C45;
    --line: #2C3F5C;
    --sand: #4D431D;
    --sand-soft: #2B2714;
    --sand-deep: #D9B24E;
    --kelp: #6CC48D;
    --kelp-soft: #173826;
    --buoy: #F08A78;
    --buoy-soft: #3B1F1C;
    --rail: #0A1322;
    --on-ink: #0E1828;
    --frame: __FRAME_DARK__;
    color-scheme: dark;
  }
}

* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; }
body {
  margin: 0;
  background: var(--mist);
  color: var(--text);
  font: 16px/1.55 var(--body);
  font-variant-ligatures: no-common-ligatures;
}
a { color: var(--sea); text-decoration: none; }
a:hover { text-decoration: underline; text-underline-offset: 3px; }
:focus-visible { outline: 3px solid var(--sand-deep); outline-offset: 2px; border-radius: 4px; }
#app:focus { outline: none; }
h1, h2, h3 {
  font-family: var(--display);
  font-weight: 400;
  color: var(--ink);
  line-height: 1.15;
  margin: 0 0 0.5em;
}
h1 { font-size: 2.25rem; }
h2 { font-size: 1.5rem; }
h3 { font-size: 1.15rem; }
p { margin: 0 0 0.9em; }
small, .muted { color: var(--muted); }
.hidden { display: none !important; }
img.sprite, img.sprite-sm, img.sprite-lg, img.sprite-xl { image-rendering: pixelated; object-fit: contain; }
.sprite { width: 64px; height: 64px; }
.sprite-sm { width: 36px; height: 36px; vertical-align: middle; }
.sprite-lg { width: 96px; height: 96px; }
.sprite-xl { width: 144px; height: 144px; }

/* ---------- Shell ---------- */
.shell { display: grid; grid-template-columns: 232px minmax(0, 1fr); min-height: 100vh; }
.rail {
  position: sticky; top: 0; height: 100vh; overflow-y: auto;
  background: var(--rail); color: var(--rail-text);
  display: flex; flex-direction: column; gap: 20px;
  padding: 24px 14px 18px;
}
.brand { display: block; padding: 0 10px; color: var(--rail-text); }
.brand:hover { text-decoration: none; }
.brand-name { display: block; font-family: var(--display); font-size: 2rem; line-height: 1; color: #F4E3A6; }
.brand-sub { display: block; font-size: 0.86rem; color: var(--rail-muted); margin-top: 4px; }
.nav { display: flex; flex-direction: column; gap: 2px; }
.nav a {
  position: relative; display: block;
  padding: 8px 10px 8px 28px; border-radius: 6px;
  font-family: var(--display); font-size: 1.08rem; color: var(--rail-text);
}
.nav a:hover { background: rgba(255,255,255,0.07); text-decoration: none; }
.nav a.active { background: #F4E3A6; color: #18294F; }
.nav a.active::before {
  content: ""; position: absolute; left: 10px; top: 50%; margin-top: -6px;
  border-left: 8px solid #18294F; border-top: 6px solid transparent; border-bottom: 6px solid transparent;
}
.switch { display: flex; align-items: center; gap: 10px; padding: 0 10px; cursor: pointer; font-size: 0.92rem; color: var(--rail-text); margin-top: auto; }
.switch input { position: absolute; opacity: 0; width: 1px; height: 1px; }
.switch .track { position: relative; width: 38px; height: 22px; border-radius: 11px; background: #3A4D73; flex: none; transition: background 0.15s; }
.switch .knob { position: absolute; top: 3px; left: 3px; width: 16px; height: 16px; border-radius: 50%; background: #fff; transition: transform 0.15s; }
.switch input:checked + .track { background: var(--sand-deep); }
.switch input:checked + .track .knob { transform: translateX(16px); }
.switch input:focus-visible + .track { outline: 3px solid var(--sand-deep); outline-offset: 2px; }
.rail-meta { margin: 0; padding: 0 10px; font-size: 0.76rem; color: var(--rail-muted); line-height: 1.4; }

.main-col { min-width: 0; overflow-x: clip; }
.topbar {
  position: sticky; top: 0; z-index: 30;
  display: flex; align-items: center; gap: 12px;
  padding: 12px 32px;
  background: var(--mist);
  border-bottom: 1px solid var(--line);
}
.topbar-brand, .menu-btn { display: none; }
.search-wrap { position: relative; flex: 1; min-width: 0; max-width: 620px; }
#global-search {
  width: 100%; font: inherit; font-size: 1rem;
  padding: 9px 40px 9px 40px;
  border: 2px solid var(--ink); border-radius: 8px;
  background: var(--paper) no-repeat 13px 50% / 16px 16px;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16' shape-rendering='crispEdges'%3E%3Cpath fill='%2356657D' d='M5 1h5v1h2v2h1v5h-1v2h-2v1H5v-1H3V9H2V4h1V2h2zm0 2v1H4v5h1v1h5V9h1V4h-1V3z'/%3E%3Cpath fill='%2356657D' d='M11 11h2v1h1v1h1v2h-2v-1h-1v-1h-1z'/%3E%3C/svg%3E");
  color: var(--text);
}
#global-search::-webkit-search-cancel-button { display: none; }
.search-kbd {
  position: absolute; right: 10px; top: 50%; transform: translateY(-50%);
  font: 600 0.8rem var(--body); color: var(--muted);
  border: 1px solid var(--line); border-bottom-width: 2px; border-radius: 4px; padding: 0 6px;
  pointer-events: none;
}
.search-dropdown {
  position: absolute; left: 0; right: 0; top: calc(100% + 6px);
  background: var(--paper); border: 2px solid var(--ink); border-radius: 8px;
  max-height: min(70vh, 520px); overflow-y: auto; padding: 4px;
  box-shadow: 0 10px 30px rgba(14, 24, 40, 0.18);
}
.search-item { display: flex; align-items: center; gap: 10px; padding: 6px 10px; border-radius: 6px; color: var(--text); min-height: 44px; }
.search-item:hover, .search-item.active { background: var(--sea-soft); text-decoration: none; }
.search-item .si-label { flex: 1; min-width: 0; }
.search-item .si-sub { display: block; font-size: 0.8rem; color: var(--muted); }
.search-item .search-cat { font-size: 0.78rem; color: var(--muted); white-space: nowrap; }
.search-item .si-icon { width: 36px; height: 36px; flex: none; display: grid; place-items: center; }
.search-empty { padding: 12px 14px; color: var(--muted); }

#app { max-width: 1160px; padding: 28px 32px 72px; }

/* ---------- Shared pieces ---------- */
.frame {
  border-style: solid; border-width: 8px; border-color: transparent;
  border-image-source: var(--frame);
  border-image-slice: 4 fill;
  border-image-width: 8px;
  border-image-repeat: stretch;
  padding: 16px 20px;
}
.page-head { margin-bottom: 24px; }
.page-head h1 { margin-bottom: 6px; }
.lede { color: var(--muted); max-width: 68ch; font-size: 1.02rem; margin: 0; }
.back { display: inline-block; margin-bottom: 12px; font-weight: 600; }
.section { margin: 40px 0 0; scroll-margin-top: 80px; }
.section > h2 { border-bottom: 2px solid var(--line); padding-bottom: 8px; margin-bottom: 16px; }
.section > h2 small { font-family: var(--body); font-size: 0.9rem; font-weight: 400; }
.panel { background: var(--paper); border: 1px solid var(--line); border-radius: 10px; padding: 16px 18px; }
.prose { max-width: 70ch; }
.prose p, .prose li { line-height: 1.65; }
.prose ul { margin: 0 0 0.9em; padding-left: 1.3em; }
.prose li { margin: 0.2em 0; }

.btn {
  display: inline-flex; align-items: center; gap: 8px;
  font: 700 0.95rem var(--body); line-height: 1.2;
  padding: 9px 16px; border-radius: 6px; cursor: pointer;
  border: 2px solid var(--ink); background: var(--ink); color: var(--on-ink);
}
.btn:hover { text-decoration: none; filter: brightness(1.15); }
.btn.ghost { background: transparent; color: var(--ink); }
.btn.ghost:hover { background: var(--paper-2); filter: none; }
.btn.small { padding: 5px 10px; font-size: 0.86rem; }
.btn.caught { background: var(--kelp); border-color: var(--kelp); color: #fff; }
.btn-row { display: flex; flex-wrap: wrap; gap: 8px; }
.progress-pick { display: flex; align-items: center; gap: 10px; margin: 12px 0 0 10px; font-size: 0.92rem; color: inherit; white-space: nowrap; }
.progress-pick select { min-width: 0; max-width: 132px; padding: 4px 6px; border-radius: 6px; border: 1px solid rgba(255,255,255,0.35); background: #22325f; color: #fff; font: inherit; }
.map-pins-wrap .map-frame { position: relative; display: inline-block; }
.map-pin { position: absolute; width: 12px; height: 12px; margin: -6px 0 0 -6px; border-radius: 50%; background: #F2C14E; border: 2px solid #18294F; box-shadow: 0 0 0 2px rgba(255,255,255,0.6); pointer-events: auto; }
.map-pin.hid { background: #E0607E; }
.place-pin { position: absolute; min-width: 18px; height: 18px; margin: -9px 0 0 -9px; padding: 0 3px; border-radius: 9px; font: 700 11px/18px system-ui, sans-serif; color: #fff; text-align: center; border: 2px solid #fff; box-shadow: 0 0 0 1px #18294F, 0 1px 3px rgba(0,0,0,0.4); box-sizing: content-box; pointer-events: auto; }
.map-split.side { display: grid; grid-template-columns: auto minmax(240px, 1fr); gap: 20px; align-items: start; }
.map-split.side .map-pins-wrap { position: sticky; top: 84px; }
.map-split:not(.side) #sec-places { margin-top: 14px; }
.map-split.side #sec-places h2 { margin-top: 0; }
.map-split.side .places { grid-template-columns: 1fr; }
.place-pin { cursor: pointer; transition: transform 0.12s; }
.place-pin.lit { transform: scale(1.45); z-index: 3; box-shadow: 0 0 0 2px #18294F, 0 0 0 5px rgba(242,193,78,0.9); }
.places li { padding: 4px 6px; border-radius: 6px; cursor: pointer; }
.places li.lit { background: var(--sand-soft); outline: 1px solid var(--sand-deep); }
.places { list-style: none; margin: 10px 0 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 6px 14px; }
.places li { display: grid; grid-template-columns: 26px 1fr; gap: 8px; align-items: start; }
.places .num { display: inline-block; min-width: 18px; height: 18px; border-radius: 9px; font: 700 11px/18px system-ui, sans-serif; color: #fff; text-align: center; margin-top: 2px; }
.places b { display: block; }
.places small { opacity: 0.85; }
.team-picks { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px 12px; margin-bottom: 12px; }
.team-slot { display: flex; align-items: center; gap: 8px; }
.team-slot select { flex: 1; min-width: 0; }
.team-empty { width: 40px; height: 40px; display: inline-flex; align-items: center; justify-content: center; border: 2px dashed var(--line); border-radius: 8px; color: var(--muted); flex: none; }
.team-table tr.warn td { background: rgba(224, 96, 126, 0.15); }
.stuck-task { border: 2px solid var(--line); border-radius: 8px; padding: 8px 12px; margin: 8px 0; background: var(--paper-2); }
.stuck-task summary { cursor: pointer; font-weight: 700; }
.stuck-task ol { margin: 10px 0; padding-left: 22px; }
.stuck-task li { margin: 6px 0; }
.stuck-task li.hidden { display: none; }
.stuck-pic { display: inline-block; margin: 10px 0 4px; max-width: min(100%, 640px); cursor: zoom-in; }
.stuck-pic img { display: block; max-width: 100%; max-height: 80vh; height: auto; border-radius: 6px; }
.stuck-goal { margin: 10px 0 6px; }
.stuck-words { margin: 6px 0 10px; padding: 8px 10px; border-radius: 6px; background: var(--paper); border: 1px dashed var(--line); display: grid; gap: 4px; }
.stuck-words div { display: block; }
.stuck-words dt { display: inline; font-weight: 700; }
.stuck-words dt::after { content: ":"; }
.stuck-words dd { display: inline; margin: 0 0 0 4px; }
.rematch { margin-top: 12px; border-top: 1px dashed var(--line); padding-top: 8px; }
.rematch summary { cursor: pointer; font-weight: 700; color: var(--sea); }
.rematch h4 { margin: 12px 0 6px; }
.nature-table td, .nature-table th { text-align: center; padding: 6px 8px; }
.nature-table td.neutral { color: var(--muted); }
.nature-table th.row { text-align: right; }
.stop-nav { display: flex; flex-wrap: wrap; gap: 8px; justify-content: flex-end; }

.chip {
  display: inline-flex; align-items: center; gap: 6px;
  padding: 2px 10px; border-radius: 999px;
  background: var(--paper-2); border: 1px solid var(--line);
  font-size: 0.84rem; color: var(--text); white-space: nowrap;
}
a.chip:hover { border-color: var(--sea); text-decoration: none; }
.chip.sand { background: var(--sand); border-color: var(--sand-deep); }
.chip.buoy { background: var(--buoy-soft); border-color: var(--buoy); color: var(--buoy); }
.chip.kelp { background: var(--kelp-soft); border-color: var(--kelp); color: var(--kelp); }
.chip.night { background: #22305A; border-color: #22305A; color: #E3EAF5; }
.chip.day { background: var(--sand-soft); border-color: var(--sand-deep); }
.chips { display: flex; flex-wrap: wrap; gap: 6px; }

.type-pill {
  display: inline-block; min-width: 58px; text-align: center;
  font: 700 0.78rem/1 var(--body); letter-spacing: 0.01em;
  padding: 4px 7px 3px; margin: 1px 4px 1px 0; border-radius: 4px;
  color: #fff; text-shadow: 0 1px 0 rgba(0,0,0,0.3);
  box-shadow: inset 0 -2px 0 rgba(0,0,0,0.2);
}
.type-Normal   { background: #74776C; }
.type-Fighting { background: #C03028; }
.type-Flying   { background: #5B6DD4; }
.type-Poison   { background: #A040A0; }
.type-Ground   { background: #946F1D; }
.type-Rock     { background: #877422; }
.type-Bug      { background: #697E12; }
.type-Ghost    { background: #6B5692; }
.type-Steel    { background: #6C6C87; }
.type-Fire     { background: #C45017; }
.type-Water    { background: #356CD6; }
.type-Grass    { background: #3B8228; }
.type-Electric { background: #E0B41C; color: #2A2410; text-shadow: none; }
.type-Psychic  { background: #D63B6C; }
.type-Ice      { background: #5EBFC4; color: #0E2C30; text-shadow: none; }
.type-Dragon   { background: #6838E8; }
.type-Dark     { background: #685244; }
.type-Fairy    { background: #B65080; }
.cat-pill { display: inline-block; font-size: 0.76rem; font-weight: 700; padding: 2px 7px; border-radius: 4px; }
.cat-Physical { background: #F6DAD2; color: #8E2A1C; }
.cat-Special  { background: #D8E5F7; color: #1F4C8F; }
.cat-Status   { background: #E4E7EA; color: #414B57; }

.table-wrap { overflow-x: auto; -webkit-overflow-scrolling: touch; }
table { width: 100%; border-collapse: collapse; font-size: 0.94rem; }
th {
  text-align: left; font-weight: 700; font-size: 0.82rem; color: var(--muted);
  padding: 8px 10px; border-bottom: 2px solid var(--line); white-space: nowrap;
}
td { padding: 7px 10px; border-bottom: 1px solid var(--line); vertical-align: middle; }
tbody tr:hover { background: var(--paper-2); }
th.sortable { cursor: pointer; user-select: none; }
th.sortable:hover { color: var(--ink); }
th.sorted { color: var(--ink); }
th.sorted::after { content: " ▲"; font-size: 0.7rem; }
th.sorted.desc::after { content: " ▼"; }
td.num, th.num { text-align: right; font-variant-numeric: tabular-nums; }
.mon-link { display: inline-flex; align-items: center; gap: 6px; font-weight: 700; }
.rate { display: inline-flex; align-items: center; gap: 8px; font-variant-numeric: tabular-nums; font-weight: 700; }
.rate i { display: inline-block; height: 6px; border-radius: 3px; background: var(--sea); }

.filters { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin-bottom: 18px; }
.filters input, .filters select, .field select, .team-slot select {
  font: inherit; font-size: 0.95rem; color: var(--text);
  padding: 8px 10px; border: 1px solid var(--line); border-radius: 6px; background: var(--paper);
  min-height: 40px;
}
.filters input[type=search] { flex: 1 1 220px; min-width: 0; }
.filters select { flex: 0 1 auto; max-width: 100%; }
.filters input:focus, .filters select:focus { border-color: var(--sea); outline: none; box-shadow: 0 0 0 3px var(--sea-soft); }
.count { color: var(--muted); font-size: 0.9rem; margin-left: auto; }
.field { display: inline-flex; align-items: center; gap: 8px; font-weight: 600; font-size: 0.92rem; }

.tabs {
  display: flex; flex-wrap: wrap; gap: 4px; padding: 4px;
  background: var(--paper-2); border: 1px solid var(--line); border-radius: 10px;
  width: fit-content; max-width: 100%; margin-bottom: 22px;
}
.tab {
  padding: 7px 14px; border-radius: 7px; border: 0; background: none; cursor: pointer;
  font: 600 0.92rem var(--body); color: var(--text);
}
.tab:hover { background: var(--paper); text-decoration: none; }
.tab.active { background: var(--ink); color: var(--on-ink); }

.spoiler-box {
  padding: 22px; border: 2px dashed var(--line); border-radius: 12px; background: var(--paper);
  text-align: center; margin: 16px 0;
}
.spoiler-box p { color: var(--muted); margin: 0 auto 12px; max-width: 52ch; }
.note { margin-top: 12px; padding: 10px 14px; background: var(--sand-soft); border-left: 4px solid var(--sand-deep); border-radius: 0 8px 8px 0; font-size: 0.93rem; }
.empty { color: var(--muted); padding: 18px 0; }

/* ---------- Walkthrough ---------- */
.home-hero { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 400px); gap: 28px; align-items: center; margin-bottom: 36px; }
.home-hero h1 { font-size: 3rem; margin-bottom: 4px; }
.home-hero .tagline { font-family: var(--display); font-size: 1.2rem; color: var(--sea); margin-bottom: 12px; }
.home-hero .lede { margin-bottom: 16px; }
.home-map { display: block; border: 2px solid #18294F; border-radius: 4px; overflow: hidden; line-height: 0; }
.home-map img { width: 100%; image-rendering: pixelated; }
.where { display: flex; flex-wrap: wrap; align-items: center; gap: 10px; margin-top: 14px; }
.journey { display: grid; grid-template-columns: 240px minmax(0, 1fr); gap: 36px; align-items: start; }
.route-nav { position: sticky; top: 84px; max-height: calc(100vh - 100px); overflow-y: auto; padding-right: 4px; }
.route { list-style: none; margin: 0; padding: 0; position: relative; }
.route::before { content: ""; position: absolute; left: 15px; top: 14px; bottom: 14px; border-left: 2px dashed var(--line); }
.route button {
  position: relative; display: flex; align-items: center; gap: 10px; width: 100%;
  padding: 5px 8px; border: 0; border-radius: 6px; background: none; cursor: pointer;
  font: 0.92rem/1.3 var(--body); color: var(--text); text-align: left;
}
.route button:hover { background: var(--paper-2); }
.route .stop { width: 16px; height: 16px; border-radius: 50%; flex: none; background: var(--paper); border: 3px solid var(--sea); }
.route .stop.badge { border-radius: 3px; background: var(--sea); }
.route .stop.late { border-color: var(--muted); }
.route li.here button { background: var(--sand); font-weight: 700; }
.route li.here .stop { background: var(--sand-deep); border-color: #18294F; }
.route-head { font-family: var(--display); color: var(--muted); font-size: 0.95rem; margin: 0 0 8px 8px; }
.chapter { padding-bottom: 26px; margin-bottom: 26px; border-bottom: 1px solid var(--line); scroll-margin-top: 84px; }
.chapter:last-child { border-bottom: 0; }
.ch-intro { max-width: 76ch; margin: 6px 0 14px; padding: 10px 14px; background: var(--sea-soft); border-left: 4px solid var(--sea); border-radius: 0 8px 8px 0; }
.ch-intro p { margin: 0; }
.steps { list-style: none; margin: 0; padding: 0; display: grid; gap: 10px; max-width: 80ch; }
.step { display: grid; grid-template-columns: 34px minmax(0, 1fr); gap: 12px; padding: 12px 14px; background: var(--paper); border: 1px solid var(--line); border-radius: 10px; scroll-margin-top: 84px; }
.step.opt { border-style: dashed; }
.step h3 { margin: 4px 0 4px; font: 700 1.03rem/1.35 var(--body); display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }
.step p { margin: 0 0 4px; }
.step .tick { width: 32px; height: 32px; border-radius: 50%; border: 2px solid var(--ink); background: var(--paper); color: var(--ink); font: 700 0.92rem var(--body); cursor: pointer; padding: 0; }
.step .tick:hover { background: var(--kelp-soft); }
.step.done .tick { background: var(--kelp); border-color: var(--kelp); color: #fff; }
.step.done .tick .n { display: none; }
.step.done .tick::after { content: "✓"; font-size: 1rem; }
.step.done { background: transparent; }
.step.done h3 { color: var(--muted); text-decoration: line-through; text-decoration-thickness: 1px; }
.step.done .step-body > :not(h3) { display: none; }
.step-links { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; margin-top: 8px; }
.step-links .lbl { min-width: 30px; }
.step-links .lbl, .next-step .lbl, .tip-box .lbl { font: 700 0.72rem var(--body); text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); }
.get-chip { display: inline-flex; align-items: center; gap: 4px; padding: 2px 10px; border-radius: 999px; background: var(--sand-soft); border: 1px solid var(--sand-deep); font-size: 0.86rem; }
.get-chip a { display: inline-flex; align-items: center; color: inherit; text-decoration: none; font-weight: 700; }
.get-chip i { font-style: normal; color: var(--muted); }
.sprite-xs { width: 24px; height: 24px; margin: -4px 0; image-rendering: pixelated; }
.place-chip { text-decoration: none; }
.boss-mini { display: flex; flex-wrap: wrap; align-items: center; gap: 4px 14px; margin-top: 8px; padding: 8px 12px; border: 1px solid var(--line); border-left: 4px solid var(--buoy); border-radius: 0 8px 8px 0; background: var(--mist); color: inherit; text-decoration: none; }
.boss-mini:hover { border-color: var(--buoy); }
.bm-head { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }
.bm-head small { color: var(--muted); }
.bm-party { display: flex; flex-wrap: wrap; gap: 2px; }
.bm-mon { display: inline-flex; flex-direction: column; align-items: center; line-height: 1; }
.bm-mon small { font-size: 0.7rem; color: var(--muted); }
.bm-more { margin-left: auto; font-weight: 700; color: var(--sea); font-size: 0.88rem; }
.next-step { display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 12px; width: 100%; max-width: 80ch; margin: 0 0 14px; padding: 12px 16px; text-align: left; font: inherit; color: var(--text); background: var(--sand-soft); border: 2px solid var(--sand-deep); border-radius: 10px; cursor: pointer; }
.next-step b { font-size: 1.05rem; }
.next-step small { color: var(--muted); }
.tip-box { max-width: 80ch; margin: 0 0 20px; padding: 10px 14px; border: 1px solid var(--line); border-radius: 10px; background: var(--paper); }
.tip-box summary { cursor: pointer; font-weight: 700; display: flex; gap: 10px; align-items: baseline; }
.tip-box .prose { margin-top: 8px; }
.ch-count { margin-left: auto; padding-left: 8px; font-size: 0.75rem; color: var(--muted); }
.chapter h2 { display: flex; flex-wrap: wrap; align-items: center; gap: 10px; }
.chapter.here h2::after { content: "You are here"; font: 700 0.8rem var(--body); padding: 2px 10px; border-radius: 999px; background: var(--sand); border: 1px solid var(--sand-deep); color: var(--text); }

/* ---------- Pokédex ---------- */
.dex-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(148px, 1fr)); gap: 10px; }
.dex-tile {
  position: relative; display: flex; flex-direction: column; align-items: center; gap: 2px;
  padding: 10px 8px 12px; border-radius: 10px;
  background: var(--paper); border: 1px solid var(--line); color: var(--text);
}
.dex-tile:hover { border-color: var(--sea); background: var(--sea-soft); text-decoration: none; }
.dex-tile .no { align-self: flex-start; font-family: var(--display); font-size: 0.86rem; color: var(--muted); }
.dex-tile .sprite { width: 72px; height: 72px; margin: -4px 0 2px; }
.dex-tile .nm { font-weight: 700; }
.dex-tile .types { display: flex; gap: 3px; margin-top: 4px; }
.dex-tile .type-pill { min-width: 0; font-size: 0.72rem; margin: 0; }
.dex-tile .got { position: absolute; top: 8px; right: 8px; width: 20px; height: 20px; border-radius: 50%; background: var(--kelp); color: #fff; font-size: 0.75rem; display: grid; place-items: center; font-weight: 700; }
.view-toggle { display: inline-flex; gap: 2px; padding: 3px; border: 1px solid var(--line); border-radius: 8px; background: var(--paper-2); }
.view-toggle button { border: 0; background: none; padding: 5px 10px; border-radius: 6px; font: 600 0.86rem var(--body); color: var(--text); cursor: pointer; }
.view-toggle button.active { background: var(--ink); color: var(--on-ink); }

/* ---------- Pokémon entry ---------- */
.entry-nav { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px; margin-bottom: 12px; }
.entry-nav .pn { display: flex; gap: 8px; }
.mon-hero { display: grid; grid-template-columns: 220px minmax(0, 1fr); gap: 24px; align-items: center; margin-bottom: 8px; }
.platform { position: relative; display: grid; place-items: center; height: 180px; }
.platform::after { content: ""; position: absolute; bottom: 18px; width: 170px; height: 40px; border-radius: 50%; background: var(--sea-soft); border: 2px solid var(--line); }
.platform img { position: relative; z-index: 1; }
.mon-hero h1 { margin-bottom: 2px; }
.mon-hero .no { font-family: var(--display); color: var(--muted); font-size: 1.1rem; }
.mon-hero .cat { color: var(--muted); margin: 2px 0 8px; }
.mon-hero .desc { max-width: 62ch; margin: 10px 0 12px; }
.facts { display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 10px 18px; margin: 0; }
.facts div { min-width: 0; }
.facts div.wide { grid-column: span 2; }
.facts dt { font-size: 0.8rem; color: var(--muted); }
.facts dd { margin: 0; font-weight: 700; }
.facts dd small { font-weight: 400; display: block; }
.two-col { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 28px; }
.stat-row { display: grid; grid-template-columns: 40px 36px minmax(0, 1fr); gap: 10px; align-items: center; margin: 5px 0; font-variant-numeric: tabular-nums; }
.stat-row b { font-size: 0.86rem; color: var(--muted); }
.stat-bar { height: 10px; border-radius: 2px; background: var(--paper-2); border: 1px solid var(--line); overflow: hidden; }
.stat-fill { height: 100%; }
.stat-total { margin-top: 8px; font-weight: 700; }
.ability { margin-bottom: 10px; }
.ability b { display: inline-block; margin-right: 6px; }
.matchups { display: grid; grid-template-columns: 52px 1fr; gap: 6px 10px; align-items: start; }
.matchups dt { font-family: var(--display); font-size: 1.05rem; color: var(--ink); padding-top: 2px; }
.matchups dd { margin: 0; }
.evo { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }
.evo-node { display: flex; flex-direction: column; align-items: center; padding: 8px 14px; min-width: 104px; border-radius: 10px; border: 1px solid var(--line); background: var(--paper); color: var(--text); font-weight: 700; }
a.evo-node:hover { border-color: var(--sea); text-decoration: none; }
.evo-node.current { border: 2px solid var(--ink); background: var(--sand-soft); }
.evo-step { display: flex; flex-direction: column; align-items: center; font-size: 0.8rem; color: var(--muted); max-width: 120px; text-align: center; }
.evo-step::before { content: ""; border-left: 8px solid var(--muted); border-top: 6px solid transparent; border-bottom: 6px solid transparent; margin-bottom: 4px; }

/* ---------- Places ---------- */
.town-map { border: 2px solid #18294F; border-radius: 6px; overflow: hidden; line-height: 0; background: #000; max-width: 960px; }
.town-map svg { width: 100%; display: block; }
.map-key { display: flex; flex-wrap: wrap; gap: 14px; margin: 10px 0 0; font-size: 0.88rem; color: var(--muted); }
.map-key span { display: inline-flex; align-items: center; gap: 6px; }
.dot { display: inline-block; width: 10px; height: 10px; border-radius: 50%; flex: none; }
.place-list { display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 8px; }
.place {
  display: flex; align-items: center; gap: 10px; padding: 10px 14px;
  border-radius: 8px; background: var(--paper); border: 1px solid var(--line); color: var(--text);
}
.place:hover { border-color: var(--sea); text-decoration: none; }
.place .pl-main { flex: 1; min-width: 0; }
.place strong { display: block; }
.place small { display: block; font-size: 0.8rem; }

.loc-hero { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 14px; margin-bottom: 18px; }
.loc-hero h1 { margin-bottom: 6px; }
.loc-meta { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
.conn { margin-top: 12px; display: flex; flex-wrap: wrap; gap: 6px; align-items: center; font-size: 0.9rem; }
.conn .lbl { color: var(--muted); margin-right: 2px; }
.jump { position: sticky; top: 63px; z-index: 10; display: flex; flex-wrap: wrap; gap: 6px; padding: 10px 0; background: var(--mist); }
.jump button { font: 600 0.86rem var(--body); padding: 5px 12px; border-radius: 999px; border: 1px solid var(--line); background: var(--paper); color: var(--text); cursor: pointer; }
.jump button:hover { border-color: var(--sea); }
.map-frame { display: block; line-height: 0; cursor: zoom-in; }
.map-frame img { display: block; max-width: 100%; height: auto; max-height: 560px; object-fit: contain; object-position: left top; border: 2px solid #18294F; border-radius: 4px; background: #000; image-rendering: pixelated; }
.method-h { display: flex; align-items: center; gap: 8px; margin: 18px 0 6px; font-size: 1.05rem; }
.method-h:first-of-type { margin-top: 0; }
.gift-line { margin: 6px 0; }

/* ---------- Trainers ---------- */
.trainer { background: var(--paper); border: 1px solid var(--line); border-radius: 12px; padding: 16px 18px; margin-bottom: 14px; scroll-margin-top: 120px; }
.trainer.key { border: 2px solid var(--ink); }
.trainer.flash { box-shadow: 0 0 0 4px var(--sand-deep); }
.tr-head { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-start; gap: 6px 16px; }
.tr-class { display: block; font-size: 0.84rem; color: var(--muted); }
.tr-name { font-family: var(--display); font-size: 1.35rem; color: var(--ink); line-height: 1.1; }
.tr-facts { display: flex; flex-wrap: wrap; gap: 4px 18px; margin: 8px 0 12px; font-size: 0.88rem; color: var(--muted); }
.tr-facts b { color: var(--text); }
.party { display: grid; grid-template-columns: repeat(auto-fill, minmax(210px, 1fr)); gap: 8px; }
.slot { background: var(--paper-2); border: 1px solid var(--line); border-radius: 10px; padding: 8px 10px 10px; min-width: 0; }
.slot-head { display: flex; align-items: center; gap: 8px; }
.slot-head .sprite-sm { width: 44px; height: 44px; }
.slot-name { font-weight: 700; color: var(--text); }
.slot-lv { font-family: var(--display); color: var(--muted); margin-left: 4px; }
.slot-sub { font-size: 0.78rem; color: var(--muted); line-height: 1.35; }
.slot-types { display: flex; flex-wrap: wrap; gap: 3px; margin: 3px 0 2px; }
.slot-types .type-pill { min-width: 0; font-size: 0.66rem; padding: 2px 6px 1px; margin: 0; }
.moves { list-style: none; margin: 6px 0 0; padding: 0; display: grid; grid-template-columns: 1fr 1fr; gap: 2px 10px; font-size: 0.85rem; }
.moves li { display: flex; align-items: center; gap: 6px; min-width: 0; }
.tdot { width: 9px; height: 9px; border-radius: 2px; flex: none; }
/* New in Meridian */
.diff-sec, .diff-card { scroll-margin-top: 120px; }
.diff-sec > h2 { display: flex; align-items: center; gap: 10px; }
.diff-n { display: inline-flex; align-items: center; justify-content: center; width: 30px; height: 30px; border-radius: 8px; background: var(--ink); color: var(--on-ink); font: 700 0.95rem var(--body); flex: none; }
.glance { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; margin: 10px 0 18px; }
.glance-tile { display: flex; flex-direction: column; align-items: center; text-align: center; gap: 4px; padding: 14px 10px 12px; background: var(--paper); border: 1px solid var(--line); border-bottom: 4px solid var(--sea); border-radius: 12px; color: var(--text); font: inherit; cursor: pointer; min-width: 0; }
.glance-tile:hover, .glance-tile:focus-visible { border-color: var(--sea); transform: translateY(-1px); }
.glance-tile b { font: 700 1rem var(--body); color: var(--ink); }
.glance-tile span { font-size: 0.85rem; line-height: 1.4; color: var(--muted); }
.glance-art { width: 64px; height: 64px; object-fit: contain; image-rendering: pixelated; }
.diff-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 12px; margin: 10px 0 16px; align-items: start; }
.diff-card { display: grid; grid-template-columns: 48px minmax(0, 1fr); gap: 12px; background: var(--paper); border: 1px solid var(--line); border-top: 4px solid var(--sea); border-radius: 10px; padding: 12px 14px; }
.diff-card.no-art { grid-template-columns: minmax(0, 1fr); }
.diff-art { width: 48px; height: 48px; object-fit: contain; image-rendering: pixelated; }
.diff-card h3 { font: 700 1rem var(--body); margin: 0 0 4px; color: var(--ink); }
.diff-line { margin: 0; font-size: 0.92rem; line-height: 1.5; color: var(--text); }
.diff-card details { margin-top: 8px; font-size: 0.88rem; }
.diff-card summary { cursor: pointer; color: var(--sea); font-weight: 700; }
.diff-card details ul { margin: 6px 0 0; padding-left: 18px; color: var(--text); line-height: 1.5; }
.diff-card details li + li { margin-top: 4px; }
.diff-lead { color: var(--muted); max-width: 70ch; margin: 4px 0 0; }
.diff-sub { font-size: 1.05rem; margin: 18px 0 2px; }
@media (max-width: 640px) {
  .glance { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .diff-grid { grid-template-columns: minmax(0, 1fr); }
}
/* Trainer rows (place pages) and boss cards */
.trainer.row { display: grid; grid-template-columns: 132px minmax(0, 1fr); padding: 0; overflow: hidden; }
.tr-who { position: relative; display: flex; flex-direction: column; align-items: center; text-align: center; gap: 2px; padding: 12px 10px; background: var(--paper-2); border-right: 1px solid var(--line); }
.tr-id { display: flex; flex-direction: column; align-items: center; gap: 1px; min-width: 0; }
.tr-pic { width: 80px; height: 80px; image-rendering: pixelated; flex: none; }
.tr-pic.big { width: 112px; height: 112px; }
.trainer.row .tr-name { font-size: 1.15rem; }
.tr-prize, .tr-note { font-size: 0.8rem; color: var(--muted); }
.tr-prize b { color: var(--text); }
.tr-who .chips { justify-content: center; margin-top: 4px; }
.tr-num, .tr-pin { display: inline-flex; align-items: center; justify-content: center; min-width: 20px; height: 20px; padding: 0 4px; border-radius: 5px; background: #C8323C; color: #fff; font: 700 11px/1 system-ui, sans-serif; border: 2px solid #fff; box-shadow: 0 0 0 1px #18294F; box-sizing: border-box; }
.tr-num { position: absolute; left: 8px; top: 8px; }
.tr-body { padding: 10px 12px; min-width: 0; }
.tr-body .party { grid-template-columns: repeat(auto-fill, minmax(190px, 1fr)); }
.tr-top { display: flex; gap: 14px; align-items: flex-start; margin-bottom: 10px; }
.tr-top-main { flex: 1; min-width: 0; }
.tr-top .tr-facts { margin-bottom: 4px; }
.tr-uses { display: flex; flex-wrap: wrap; align-items: center; gap: 4px 12px; margin-top: 8px; font-size: 0.85rem; color: var(--muted); }
.tr-uses .use { display: inline-flex; align-items: center; gap: 3px; color: var(--text); font-weight: 600; }
.tr-pin { position: absolute; margin: -10px 0 0 -10px; cursor: pointer; pointer-events: auto; z-index: 2; }
.tr-pin:hover { transform: scale(1.3); }
.tr-sight { position: absolute; background: rgba(232, 48, 64, 0.42); box-shadow: inset 0 0 0 2px rgba(200, 30, 45, 0.9); pointer-events: none; }
.tr-key { display: inline-block; width: 12px; height: 12px; border-radius: 3px; background: #C8323C; box-shadow: 6px 0 0 rgba(200, 50, 60, 0.35); margin-right: 8px; flex: none; }
/* Pokémon in a trainer's team */
.slot-id { min-width: 0; }
.slot-held { display: flex; align-items: center; gap: 2px; font-size: 0.8rem; font-weight: 600; margin-top: 4px; }
.slot-held .iicon { width: 22px; height: 22px; margin: 0; }
.mvs { list-style: none; margin: 8px 0 0; padding: 0; display: grid; grid-template-columns: 1fr; gap: 3px; }
.mv { display: flex; align-items: center; gap: 7px; min-width: 0; height: 24px; background: var(--paper); border: 1px solid var(--line); border-radius: 6px; padding: 0 7px 0 0; font-size: 0.8rem; overflow: hidden; }
.mv i { align-self: stretch; width: 5px; flex: none; }
.mv-n { flex: 1; min-width: 0; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; font-weight: 600; color: var(--text); }
.mv-p { font-size: 0.7rem; color: var(--muted); font-variant-numeric: tabular-nums; }
/* Item icons */
.iicon { width: 24px; height: 24px; image-rendering: pixelated; vertical-align: middle; margin-right: 4px; flex: none; }
.item-cell { white-space: nowrap; }
span.item-cell { display: inline-flex; align-items: center; }
.leader-index { display: grid; grid-template-columns: repeat(8, minmax(0, 1fr)); gap: 8px; margin-bottom: 22px; }
.leader-index button { display: flex; flex-direction: column; align-items: flex-start; gap: 2px; padding: 8px 12px; border-radius: 8px; border: 1px solid var(--line); background: var(--paper); cursor: pointer; font: inherit; color: var(--text); text-align: left; }
.leader-index button:hover { border-color: var(--sea); }
.leader-index b { font-family: var(--display); font-weight: 400; font-size: 1.05rem; color: var(--ink); }
.leader-index small { font-size: 0.78rem; }

/* ---------- Items ---------- */
.shops { display: grid; grid-template-columns: repeat(auto-fill, minmax(340px, 1fr)); gap: 14px; align-items: start; }
.shop h3 { margin-bottom: 2px; }
.shop .sub { font-size: 0.85rem; color: var(--muted); margin-bottom: 8px; }
.shop td:first-child { width: 60%; }
.shop .desc { display: block; font-size: 0.8rem; color: var(--muted); font-weight: 400; }
.learners { display: flex; flex-wrap: wrap; gap: 6px; padding: 8px 0; }
.learners a { display: inline-flex; align-items: center; gap: 4px; padding: 2px 10px 2px 2px; border-radius: 999px; background: var(--paper); border: 1px solid var(--line); font-size: 0.86rem; color: var(--text); }
tr.expand > td { background: var(--paper-2); }

/* ---------- Types & levels ---------- */
.calc { display: grid; grid-template-columns: 280px minmax(0, 1fr); gap: 24px; align-items: start; }
.calc .field { display: flex; justify-content: space-between; align-items: center; gap: 12px; margin-bottom: 10px; white-space: nowrap; }
.calc .field select { width: 150px; }
.tc-table { width: auto; border-collapse: separate; border-spacing: 2px; }
.tc-table th, .tc-table td { text-align: center; padding: 0; font-size: 0.78rem; border: 0; }
.tc-table td { width: 34px; height: 28px; border-radius: 3px; background: var(--paper); font-weight: 700; }
.tc-table thead th { padding-bottom: 4px; }
.tc-table thead .type-pill { min-width: 0; width: 34px; padding: 4px 0 3px; font-size: 0.66rem; margin: 0; }
.tc-table tbody th { position: sticky; left: 0; z-index: 2; background: var(--mist); padding-right: 6px; text-align: right; }
.tc-table tbody tr:hover { background: none; }
.tc-table td.eff-2 { background: #CDEBD5; color: #1D5C36; }
.tc-table td.eff-05 { background: #F5D5CF; color: #8E2A1C; }
.tc-table td.eff-0 { background: #2A3550; color: #fff; }
.tc-table .tc-dim { opacity: 0.15; }
.tc-table .tc-hi { box-shadow: inset 0 0 0 2px var(--ink); }
.chart-legend { display: flex; flex-wrap: wrap; gap: 14px; margin: 0 0 10px; font-size: 0.88rem; }
.chart-scroll { overflow-x: auto; }
.chart-svg { width: 100%; min-width: 640px; height: auto; display: block; }

/* ---------- Checklist ---------- */
.progress { display: flex; align-items: center; gap: 14px; margin-bottom: 18px; }
.progress-bar { flex: 1; height: 14px; border-radius: 3px; background: var(--paper); border: 2px solid var(--ink); overflow: hidden; }
.progress-fill { height: 100%; background: var(--kelp); }
.progress b { font-family: var(--display); font-weight: 400; font-size: 1.3rem; color: var(--ink); white-space: nowrap; }
.ck-box { width: 20px; height: 20px; accent-color: var(--kelp); cursor: pointer; }
tr.got td { background: var(--kelp-soft); }

.lightbox { position: fixed; inset: 0; z-index: 100; background: rgba(8, 14, 26, 0.9); display: grid; place-items: center; cursor: zoom-out; padding: 16px; }
.lightbox img { max-width: 100%; max-height: 100%; image-rendering: pixelated; }
.scrim { position: fixed; inset: 0; background: rgba(8, 14, 26, 0.5); z-index: 40; }

/* ---------- Narrow screens ---------- */
@media (max-width: 960px) {
  .shell { grid-template-columns: 1fr; }
  .rail { position: fixed; inset: 0 auto 0 0; width: 264px; z-index: 50; transform: translateX(-100%); transition: transform 0.2s; }
  .rail.open { transform: none; }
  .menu-btn { display: inline-flex; flex-direction: column; justify-content: center; gap: 4px; width: 40px; height: 40px; padding: 0 9px; border: 2px solid var(--ink); border-radius: 8px; background: var(--paper); cursor: pointer; flex: none; }
  .menu-btn span { display: block; height: 2px; background: var(--ink); border-radius: 1px; }
  .topbar-brand { display: block; font-family: var(--display); font-size: 1.3rem; color: var(--ink); }
  .topbar-brand:hover { text-decoration: none; }
  .topbar { padding: 10px 16px; }
  .search-kbd { display: none; }
  #global-search { padding-right: 12px; }
  #app { padding: 20px 16px 56px; }
  .journey, .two-col, .calc { grid-template-columns: minmax(0, 1fr); gap: 20px; }
  .map-split.side { grid-template-columns: minmax(0, 1fr); }
  .map-split.side .map-pins-wrap { position: static; }
  .route-nav { position: static; max-height: none; overflow: visible; }
  .route { display: flex; overflow-x: auto; gap: 4px; padding-bottom: 6px; }
  .route::before { display: none; }
  .route button { white-space: nowrap; }
  .route-head { display: none; }
  .home-hero, .mon-hero { grid-template-columns: 1fr; }
  .jump { top: 61px; }
  .leader-index { grid-template-columns: repeat(4, minmax(0, 1fr)); }
}
@media (min-width: 961px) and (max-width: 1240px) {
  .leader-index { grid-template-columns: repeat(4, minmax(0, 1fr)); }
}
@media (max-width: 560px) {
  .trainer.row { grid-template-columns: 1fr; }
  .tr-who { flex-direction: row; justify-content: flex-start; text-align: left; border-right: 0; border-bottom: 1px solid var(--line); gap: 10px; }
  .tr-id { align-items: flex-start; }
  .tr-who .chips { justify-content: flex-start; }
  .tr-pic { width: 56px; height: 56px; }
  .tr-pic.big { width: 72px; height: 72px; }
  .tr-num { position: static; }
  h1 { font-size: 1.8rem; }
  .home-hero h1 { font-size: 2.3rem; }
  .leader-index { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .facts div.wide { grid-column: auto; }
  .topbar-brand { display: none; }
  .frame { padding: 12px 12px; }
  .shops { grid-template-columns: 1fr; }
  .moves { grid-template-columns: 1fr; }
  .platform { height: 150px; }
  .count { margin-left: 0; }
  .dex-grid { grid-template-columns: repeat(auto-fill, minmax(120px, 1fr)); }
  .team-picks { grid-template-columns: 1fr; }
}
@media (min-width: 561px) and (max-width: 820px) {
  .team-picks { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (prefers-reduced-motion: reduce) {
  * { transition: none !important; scroll-behavior: auto !important; }
}
""".replace("__FRAME_LIGHT__", FRAME_LIGHT).replace("__FRAME_DARK__", FRAME_DARK)


APP_JS = r"""/* Pokémon Meridian Player's Guide: offline single-page app */
(() => {
  const G = window.MERIDIAN_GUIDE;
  const app = document.getElementById("app");
  const spoilerCb = document.getElementById("spoiler-checkbox");
  const searchInput = document.getElementById("global-search");
  const searchDrop = document.getElementById("search-results");
  const rail = document.getElementById("rail");
  const scrim = document.getElementById("scrim");
  const reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  const store = {
    get(k, d) { try { const v = localStorage.getItem(k); return v === null ? d : v; } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch (e) { /* private mode */ } },
  };

  const speciesByKey = Object.fromEntries(G.species.map(s => [s.key, s]));
  const extraSpecies = G.extra_species || {};
  const locById = Object.fromEntries(G.locations.map(l => [l.id, l]));
  // Links often name a building or Gym floor; send them to the place page that holds it.
  const parentOf = {};
  G.locations.forEach(l => (l.trainers || []).forEach(t => { if (t.map && !locById[t.map]) parentOf[t.map] = l.id; }));
  [G.gifts, G.trades, G.items, G.tms, G.daily_events].forEach(list => (Array.isArray(list) ? list : []).forEach(x => {
    if (x && x.map && x.parent_map && !locById[x.map] && locById[x.parent_map]) parentOf[x.map] = x.parent_map;
  }));
  const dexOrder = G.species.filter(s => s.dex).sort((a, b) => a.dex - b.dex);

  let showSpoilers = store.get("meridian_spoilers", "0") === "1";
  spoilerCb.checked = showSpoilers;
  // "I'm at" progress: hide anything that needs more badges than the player has. "" = no limit.
  const progressSel = document.getElementById("progress-select");
  let progress = store.get("meridian_progress", "");
  progressSel.value = progress;
  (G.bosses.gyms || []).forEach((g, i) => { if (typeof g.badge !== "number") g.badge = i; });
  const locByPrefix = (m) => G.locations.filter(l => m && m.startsWith(l.id)).sort((a, b) => b.id.length - a.id.length)[0];
  function badgeOf(x) {
    if (typeof x.badge === "number") return x.badge;
    if (x.availability && x.availability.stage) {
      const st = x.availability.stage;
      const m = st.match(/^(\d+) badge/);
      if (m) return Number(m[1]);
      if (/^(Hall of Fame|Postgame)/.test(st)) return 9;
    }
    const loc = locById[x.parent_map] || locById[x.map] || locByPrefix(x.map);
    return loc ? loc.badge : 0;
  }
  const hidden = (x) => !!x && ((x.spoiler && !showSpoilers) || (progress !== "" && badgeOf(x) > Number(progress)));
  // A row that only names a map (a TM, a wild spot, a link) is hidden when that place is.
  const locHidden = (id) => { const l = locById[resolveLoc(id)]; return !!l && hidden(l); };
  const tmHidden = (tm) => hidden(tm) || locHidden(tm.map);
  const monHidden = (k) => { const s = speciesByKey[k]; return !!s && hidden(s); };
  progressSel.addEventListener("change", () => {
    progress = progressSel.value;
    store.set("meridian_progress", progress);
    renderRoute(false);
  });
  let caughtSet;
  try { caughtSet = new Set(JSON.parse(store.get("meridian_caught", "[]"))); } catch (e) { caughtSet = new Set(); }
  const saveCaught = () => store.set("meridian_caught", JSON.stringify([...caughtSet]));

  document.getElementById("footer-meta").textContent =
    `Read from the game's own data. ROM ${G.meta.rom_sha256_short || G.meta.git_sha}.`;

  spoilerCb.addEventListener("change", () => {
    showSpoilers = spoilerCb.checked;
    store.set("meridian_spoilers", showSpoilers ? "1" : "0");
    renderRoute(false);
  });
  window.revealSpoilers = () => {
    showSpoilers = true;
    spoilerCb.checked = true;
    store.set("meridian_spoilers", "1");
    renderRoute(false);
  };
  app.addEventListener("click", (e) => {
    const btn = e.target.closest(".stuck-task button[data-act]");
    if (!btn) return;
    const task = btn.closest(".stuck-task");
    const hiddenSteps = [...task.querySelectorAll("li.hidden")];
    (btn.dataset.act === "all" ? hiddenSteps : hiddenSteps.slice(0, 1)).forEach(li => li.classList.remove("hidden"));
    if (!task.querySelector("li.hidden")) task.querySelector(".btn-row").remove();
  });
  // Light up one place's pin and list row. From a pin tap, also bring its row into view.
  window.litPlace = (n, fromPin) => {
    app.querySelectorAll(".place-pin.lit, .places li.lit").forEach(el => el.classList.remove("lit"));
    app.querySelectorAll(`.place-pin[data-n="${n}"], .places li[data-n="${n}"]`).forEach(el => el.classList.add("lit"));
    if (fromPin) { const row = app.querySelector(`.places li[data-n="${n}"]`); if (row) row.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "nearest" }); }
  };
  window.goTrainer = (id) => {
    const el = document.getElementById("tr-" + id);
    if (!el) return;
    scrollToEl(el); el.classList.add("flash"); setTimeout(() => el.classList.remove("flash"), 1600);
  };
  window.zoomMap = (src) => {
    document.getElementById("lightbox-img").src = src;
    document.getElementById("lightbox").classList.remove("hidden");
  };

  // Mobile menu
  const setMenu = (open) => {
    rail.classList.toggle("open", open);
    scrim.classList.toggle("hidden", !open);
  };
  document.getElementById("menu-btn").addEventListener("click", () => setMenu(!rail.classList.contains("open")));
  scrim.addEventListener("click", () => setMenu(false));

  // ---------------------------------------------------------------------
  // Helpers
  // ---------------------------------------------------------------------
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const inline = (s) => esc(s).replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
  // Prose: blank lines split paragraphs, "- " lines become lists, two-space "- " lines nest.
  function prose(text) {
    const out = [];
    for (const block of String(text || "").split(/\n\s*\n/)) {
      const lines = block.split("\n").filter(l => l.trim());
      let i = 0;
      while (i < lines.length) {
        if (/^\s*- /.test(lines[i])) {
          let html = "<ul>", subOpen = false;
          while (i < lines.length && /^\s*- /.test(lines[i])) {
            const sub = /^ {2,}- /.test(lines[i]);
            const txt = inline(lines[i].replace(/^\s*- /, ""));
            if (sub) {
              if (!subOpen) { html = html.replace(/<\/li>$/, ""); html += "<ul>"; subOpen = true; }
              html += `<li>${txt}</li>`;
            } else {
              if (subOpen) { html += "</ul></li>"; subOpen = false; }
              html += `<li>${txt}</li>`;
            }
            i++;
          }
          if (subOpen) html += "</ul></li>";
          out.push(html + "</ul>");
        } else {
          const para = [];
          while (i < lines.length && !/^\s*- /.test(lines[i])) para.push(inline(lines[i++]));
          out.push(`<p>${para.join("<br>")}</p>`);
        }
      }
    }
    return out.join("");
  }
  const typePill = (t) => `<span class="type-pill type-${esc(t)}">${esc(t)}</span>`;
  const catPill = (c) => `<span class="cat-pill cat-${esc(c)}">${esc(c)}</span>`;
  const spriteImg = (key, cls = "sprite") => {
    const s = speciesByKey[key];
    const src = (s && s.sprite) || (G.extra_sprites && G.extra_sprites[key]);
    return src ? `<img class="${cls}" src="${src}" alt="" loading="lazy" />` : "";
  };
  const monName = (key) => (speciesByKey[key] ? speciesByKey[key].name : key);
  const monLink = (key, name) => `<a class="mon-link" href="#pokemon/${esc(key)}">${spriteImg(key, "sprite-sm")}${esc(name || monName(key))}</a>`;
  const dexNo = (s) => (s.dex ? "#" + String(s.dex).padStart(3, "0") : "Form");
  const tmTypeByCode = {};
  (G.tms || []).forEach(t => { tmTypeByCode[t.code] = t.type; });
  const iconImg = (u, cls = "iicon") => u ? `<img class="${cls}" src="${u}" alt="" loading="lazy" />` : "";
  const tmIcon = (type) => iconImg((G.tm_icons || {})[type]);
  const itemIcon = (name) => {
    const u = (G.item_icons || {})[name];
    if (u) return iconImg(u);
    const tm = /^((?:TM|HM)\d+)/.exec(name || "");
    return tm && tmTypeByCode[tm[1]] ? tmIcon(tmTypeByCode[tm[1]]) : "";
  };
  const trainerImg = (t, cls = "tr-pic") => t.sprite ? `<img class="${cls}" src="${t.sprite}" alt="" loading="lazy" />` : "";
  const moveList = (moves) => `<ul class="mvs">${moves.map(mv => `<li class="mv" title="${esc(mv.type)}, ${esc(mv.category)}${mv.power ? ", power " + mv.power : ""}"><i class="type-${esc(mv.type)}"></i><span class="mv-n">${esc(mv.name)}</span><span class="mv-p">${mv.category === "Status" ? "Status" : (mv.power || "Varies")}</span></li>`).join("")}</ul>`;
  const usesLine = (t) => {
    if (!t.items || !t.items.length) return "";
    const c = {}; t.items.forEach(i => { c[i] = (c[i] || 0) + 1; });
    return `<div class="tr-uses"><span>Uses in battle:</span>${Object.entries(c).map(([n, k]) => `<span class="use">${itemIcon(n)}${k > 1 ? `${k} ${esc(n)}${/s$/.test(n) ? "" : "s"}` : esc(n)}</span>`).join("")}</div>`;
  };
  const money = (n, cur = "₽") => cur === "BP" ? `${Number(n || 0).toLocaleString()} BP` : `₽${Number(n || 0).toLocaleString()}`;
  const lvRange = (a, b) => (a === b ? `Lv. ${a}` : `Lv. ${a} to ${b}`);
  const timeChip = (t) => `<span class="chip ${t === "Night" ? "night" : t === "Day" ? "day" : ""}">${esc(t === "Any" ? "Any time" : t)}</span>`;
  const statColor = (v) => v >= 120 ? "#2B8C6E" : v >= 90 ? "#4FA34F" : v >= 65 ? "#B9B437" : v >= 45 ? "#D99A2B" : "#C8503A";
  const kindOf = (mt) => ({ MAP_TYPE_TOWN: "Town", MAP_TYPE_CITY: "City", MAP_TYPE_ROUTE: "Route", MAP_TYPE_UNDERGROUND: "Cave", MAP_TYPE_OCEAN_ROUTE: "Sea route", MAP_TYPE_INDOOR: "Building" }[mt] || "Area");
  const pinColor = (mt) => mt === "MAP_TYPE_TOWN" || mt === "MAP_TYPE_CITY" ? "#F2C14E" : mt === "MAP_TYPE_UNDERGROUND" ? "#B07CE0" : mt === "MAP_TYPE_OCEAN_ROUTE" ? "#5CC8F0" : mt === "MAP_TYPE_INDOOR" ? "#F08A78" : "#6CCB6C";
  const scrollToEl = (el) => el && el.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "start" });
  const setTitle = (t) => { document.title = t ? `${t} | Meridian Guide` : "Pokémon Meridian Guide"; };

  function spoilerBanner(label) {
    return `<div class="spoiler-box">
      <h3>Hidden to avoid spoilers</h3>
      <p>${esc(label)} ${/s$/.test(label) ? "are" : "is"} hidden so the late game, the League and the postgame stay a surprise.</p>
      <button class="btn" type="button" onclick="revealSpoilers()">Show spoilers</button>
    </div>`;
  }

  // ---------------------------------------------------------------------
  // Global search
  // ---------------------------------------------------------------------
  const bossLists = [["gyms", G.bosses.gyms], ["rivals", G.bosses.rivals], ["story", G.bosses.story], ["league", G.bosses.league], ["rematches", G.bosses.rematches]];
  const bossSpoiler = (sub, t) => sub === "league" || sub === "rematches" || !!t.spoiler;
  let searchHits = [], searchIdx = -1;

  function buildHits(q) {
    const hits = [];
    const has = (s) => String(s || "").toLowerCase().includes(q);
    for (const s of G.species) {
      if (hidden(s)) continue;
      if (has(s.name) || String(s.dex || "") === q.replace(/^#?0*/, "")) {
        hits.push({ icon: spriteImg(s.key, "sprite-sm"), label: s.name, sub: s.types.join(" / "), cat: dexNo(s), href: `#pokemon/${s.key}`, rank: s.name.toLowerCase().startsWith(q) ? 0 : 1 });
      }
    }
    for (const l of G.locations) {
      if (hidden(l)) continue;
      if (has(l.name)) hits.push({ label: l.name, sub: `${kindOf(l.map_type)}, ${l.act}`, cat: "Place", href: `#location/${l.id}`, rank: l.name.toLowerCase().startsWith(q) ? 0 : 2 });
    }
    const seen = new Set();
    for (const [sub, list] of bossLists) {
      for (const t of list) {
        if (seen.has(t.id) || (bossSpoiler(sub, t) && !showSpoilers) || hidden(t)) continue;
        if (has(t.name) || has(t.badge_label)) {
          seen.add(t.id);
          const subLbl = [t.badge_label || t.map_name || "", t.postgame ? "Postgame" : ""].filter(Boolean).join(", ");
          hits.push({ label: `${t.class} ${t.name}`, sub: subLbl, cat: "Battle", href: `#bosses/${sub}?t=${t.id}`, rank: 1 });
        }
      }
    }
    for (const l of G.locations) {
      if (hidden(l)) continue;
      for (const t of l.trainers) {
        if (seen.has(t.id) || !has(t.name) || hidden(t)) continue;
        seen.add(t.id);
        hits.push({ label: `${t.class} ${t.name}`, sub: t.postgame ? `${l.name}, Postgame` : l.name, cat: "Trainer", href: `#location/${l.id}?t=${t.id}`, rank: 3 });
      }
    }
    for (const tm of G.tms) {
      if (tmHidden(tm)) continue;
      if (has(tm.code) || has(tm.move_name)) hits.push({ label: `${tm.code} ${tm.move_name}`, sub: tm.map_name, cat: "TM", href: `#items/tms?q=${encodeURIComponent(tm.move_name)}`, rank: 2 });
    }
    const itemNames = new Set();
    for (const i of G.items) if (!hidden(i)) itemNames.add(i.name);
    for (const sh of G.shops) if (!hidden(sh)) for (const st of sh.stock) itemNames.add(st.name);
    for (const n of itemNames) {
      if (has(n) && !/^(TM|HM)\d/.test(n)) hits.push({ label: n, sub: "Where to find or buy it", cat: "Item", href: `#items/find?q=${encodeURIComponent(n)}`, rank: n.toLowerCase().startsWith(q) ? 2 : 4 });
    }
    return hits.sort((a, b) => a.rank - b.rank).slice(0, 16);
  }

  function drawSearch() {
    const q = searchInput.value.trim().toLowerCase();
    if (!q) { searchDrop.classList.add("hidden"); searchHits = []; return; }
    searchHits = buildHits(q);
    searchIdx = searchHits.length ? 0 : -1;
    searchDrop.innerHTML = searchHits.length
      ? searchHits.map((h, i) => `<a class="search-item ${i === searchIdx ? "active" : ""}" href="${h.href}" role="option">
          <span class="si-icon">${h.icon || ""}</span>
          <span class="si-label">${esc(h.label)}<span class="si-sub">${esc(h.sub)}</span></span>
          <span class="search-cat">${esc(h.cat)}</span></a>`).join("")
      : `<div class="search-empty">Nothing matches “${esc(searchInput.value.trim())}”. Try a Pokémon, town, trainer or item name.</div>`;
    searchDrop.classList.remove("hidden");
  }
  const closeSearch = () => { searchDrop.classList.add("hidden"); };
  searchInput.addEventListener("input", drawSearch);
  searchInput.addEventListener("focus", () => { if (searchInput.value.trim()) drawSearch(); });
  searchInput.addEventListener("keydown", (e) => {
    const items = [...searchDrop.querySelectorAll(".search-item")];
    if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      if (!items.length) return;
      e.preventDefault();
      searchIdx = (searchIdx + (e.key === "ArrowDown" ? 1 : -1) + items.length) % items.length;
      items.forEach((el, i) => el.classList.toggle("active", i === searchIdx));
      items[searchIdx].scrollIntoView({ block: "nearest" });
    } else if (e.key === "Enter") {
      if (searchHits[searchIdx]) { location.hash = searchHits[searchIdx].href; searchInput.value = ""; closeSearch(); searchInput.blur(); }
    } else if (e.key === "Escape") {
      closeSearch(); searchInput.blur();
    }
  });
  searchDrop.addEventListener("click", (e) => {
    if (e.target.closest("a.search-item")) { searchInput.value = ""; closeSearch(); }
  });
  document.addEventListener("click", (e) => { if (!e.target.closest(".search-wrap")) closeSearch(); });
  document.addEventListener("keydown", (e) => {
    if (e.key === "/" && !/^(INPUT|SELECT|TEXTAREA)$/.test(document.activeElement.tagName)) {
      e.preventDefault(); searchInput.focus();
    }
    if (e.key === "Escape") { setMenu(false); document.getElementById("lightbox").classList.add("hidden"); }
  });

  // ---------------------------------------------------------------------
  // Walkthrough (home)
  // ---------------------------------------------------------------------
  // Steps: what the player has ticked off, by chapter and goal, so edits elsewhere don't shift them.
  let doneSteps;
  try { doneSteps = new Set(JSON.parse(store.get("meridian_steps", "[]"))); } catch (e) { doneSteps = new Set(); }
  const saveSteps = () => store.set("meridian_steps", JSON.stringify([...doneSteps]));
  const stepId = (w, st) => (w.title + "|" + st.goal).toLowerCase().replace(/[^a-z0-9|]+/g, "-");
  const speciesByName = Object.fromEntries(G.species.map(s => [s.name.toLowerCase(), s.key]));
  Object.values(extraSpecies).forEach(x => { if (!speciesByName[x.name.toLowerCase()]) speciesByName[x.name.toLowerCase()] = x.key; });
  const bossById = {};
  bossLists.forEach(([sub, list]) => (list || []).forEach(t => { if (!bossById[t.id]) bossById[t.id] = { sub, t }; }));
  // Place names a step may mention: the full name, and the short form before " (" or ": ".
  function placeAliases() {
    const out = [];
    for (const l of G.locations) {
      if (l.spoiler && !showSpoilers) continue;
      if (l.map_type === "MAP_TYPE_INDOOR") continue;
      const forms = new Set([l.name, l.name.split(" (")[0], l.name.split(": ")[0]]);
      forms.forEach(f => { if (f.length > 3) out.push([f, l]); });
    }
    return out.sort((a, b) => b[0].length - a[0].length);
  }
  function stepPlaces(text, aliases) {
    let rest = text; const found = [];
    for (const [f, l] of aliases) {
      const re = new RegExp("\\b" + f.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "\\b");
      if (re.test(rest)) {
        rest = rest.replace(re, " ");
        if (!found.some(x => x.id === l.id || x.name.split(" (")[0] === l.name.split(" (")[0])) found.push(l);
      }
    }
    return found.slice(0, 4);
  }
  function getChip(g) {
    const parts = g.split(/\s+or\s+/);
    return `<span class="get-chip">${parts.map(part => {
      const egg = / Egg$/.test(part);
      const key = speciesByName[part.replace(/ Egg$/, "").toLowerCase()];
      return key ? `<a href="#pokemon/${esc(key)}">${spriteImg(key, "sprite-xs")}${esc(part)}</a>` : esc(part);
    }).join(` <i>or</i> `)}</span>`;
  }
  function bossMini(id) {
    const hit = bossById[id] || bossById["TRAINER_MERIDIAN_" + id];
    if (!hit) return "";
    const { sub, t } = hit;
    if (bossSpoiler(sub, t) && !showSpoilers) return `<div class="boss-mini muted">${esc(t.class)} battle: team hidden until spoilers are on.</div>`;
    return `<a class="boss-mini" href="#bosses/${sub}?t=${esc(t.id)}">
      <span class="bm-head"><b>${esc(sub === "rivals" ? "Rival" : t.class.replace(/^PkMn /, "Pokémon "))} ${esc(t.name)}</b>${t.postgame ? '<span class="chip buoy">Postgame</span>' : ""}${t.specialty ? typePill(t.specialty.split(" ")[0]) : ""}${t.is_double ? '<span class="chip">Double</span>' : ""}<small>Strongest Lv. ${t.ace_level}</small></span>
      <span class="bm-party">${t.party.map(m => `<span class="bm-mon" title="${esc(m.species)} Lv. ${m.level}">${spriteImg(m.species_key, "sprite-sm")}<small>${m.level}</small></span>`).join("")}</span>
      <span class="bm-more">Team and tips ›</span>
    </a>`;
  }

  function renderHome() {
    setTitle("");
    const all = G.walkthrough.map((w, i) => ({ ...w, i }));
    const tips = all.filter(w => w.tip);
    // Chapters ignore the "I'm at" setting, so the next step is always readable.
    const wt = all.filter(w => !w.tip && (showSpoilers || !w.spoiler));
    const hiddenCh = all.filter(w => !w.tip).length - wt.length;
    const badges = progress === "" ? -1 : Math.min(8, Number(progress));
    const story = all.filter(w => !w.tip);
    const hereIdx = badges >= 0 && story[badges] ? story[badges].i : -1;
    const isBadge = (w) => / Badge$/.test(w.title);
    const aliases = placeAliases();
    const count = (w) => (w.steps || []).filter(st => doneSteps.has(stepId(w, st))).length;
    let next = null;
    for (const w of wt) { const st = (w.steps || []).find(st => !st.optional && !doneSteps.has(stepId(w, st))); if (st) { next = { w, st }; break; } }

    const stepHtml = (w, st, n) => {
      const id = stepId(w, st);
      const done = doneSteps.has(id);
      const places = stepPlaces(st.goal + " " + st.text, aliases);
      return `<li class="step ${done ? "done" : ""} ${st.optional ? "opt" : ""}" id="st-${esc(id)}">
        <button type="button" class="tick" data-sid="${esc(id)}" aria-pressed="${done}" aria-label="${done ? "Mark step not done" : "Mark step done"}"><span class="n">${n}</span></button>
        <div class="step-body">
          <h3>${inline(st.goal)}${st.optional ? ' <span class="chip">Optional</span>' : ""}</h3>
          ${st.text ? `<p>${inline(st.text)}</p>` : ""}
          ${st.battle.map(bossMini).join("")}
          ${st.get.length ? `<div class="step-links"><span class="lbl">Get</span>${st.get.map(getChip).join("")}</div>` : ""}
          ${places.length ? `<div class="step-links"><span class="lbl">Map</span>${places.map(l => `<a class="chip place-chip" href="#location/${l.id}">${esc(l.name.split(" (")[0])} ›</a>`).join("")}</div>` : ""}
        </div>
      </li>`;
    };

    app.innerHTML = `
      <section class="home-hero frame">
        <div>
          <h1>Meridian</h1>
          <div class="tagline">Player's guide</div>
          <p class="lede">The whole journey across the Meridian peninsula, from Seabell Town to Crown Landing, one step at a time. Tick off each step as you go. Every encounter, trainer team, shop and TM here is read straight from the game.</p>
          <div class="btn-row">
            <a class="btn" href="#pokedex">Open the Pokédex</a>
            <a class="btn ghost" href="#locations">Browse places</a>
          </div>
          <div class="where">
            <label class="field" for="badge-sel">Badges you have <small class="muted">(also hides later places and Pokémon)</small></label>
            <div class="filters" style="margin:0">
              <select id="badge-sel">
                <option value="-1" ${badges < 0 ? "selected" : ""}>Choose to mark your place</option>
                ${[0,1,2,3,4,5,6,7,8].map(n => `<option value="${n}" ${badges === n ? "selected" : ""}>${n === 0 ? "None yet" : n === 1 ? "1 badge" : n + " badges"}</option>`).join("")}
              </select>
            </div>
          </div>
        </div>
        <a class="home-map" href="#locations" aria-label="Open the region map">
          <img src="assets/meridian-town-map.png" alt="Town Map of the Meridian peninsula" />
        </a>
      </section>

      <div class="journey">
        <nav class="route-nav" aria-label="Chapters">
          <p class="route-head">Chapters</p>
          <ol class="route">
            ${wt.map(w => `<li class="${w.i === hereIdx ? "here" : ""}"><button type="button" data-ch="${w.i}"><span class="stop ${isBadge(w) ? "badge" : ""} ${w.spoiler ? "late" : ""} ${w.steps && w.steps.length && count(w) === w.steps.length ? "done" : ""}"></span>${esc(w.title)}${w.steps && w.steps.length ? `<small class="ch-count">${count(w)}/${w.steps.length}</small>` : ""}</button></li>`).join("")}
          </ol>
        </nav>
        <div>
          ${next ? `<button type="button" class="next-step" data-goto="st-${esc(stepId(next.w, next.st))}"><span class="lbl">Next step</span><b>${inline(next.st.goal)}</b><small>${esc(next.w.title)}</small></button>` : ""}
          ${tips.map(w => `<details class="tip-box"><summary><span class="lbl">Tip</span>${esc(w.title)}</summary><div class="prose">${prose(w.body)}</div></details>`).join("")}
          ${wt.map(w => `
            <article class="chapter ${w.i === hereIdx ? "here" : ""}" id="ch-${w.i}">
              <h2>${esc(w.title)}</h2>
              ${w.steps && w.steps.length ? `
                ${w.intro ? `<div class="ch-intro">${prose(w.intro)}</div>` : ""}
                <ol class="steps">${w.steps.map((st, si) => stepHtml(w, st, si + 1)).join("")}</ol>
                ${w.outro ? `<div class="prose" style="margin-top:12px">${prose(w.outro)}</div>` : ""}`
              : `<div class="prose">${prose(w.body)}</div>`}
            </article>`).join("")}
          ${hiddenCh ? spoilerBanner(`${hiddenCh} late-game and postgame chapters`) : ""}
        </div>
      </div>
    `;
    app.querySelectorAll(".route button").forEach(b => b.addEventListener("click", () => scrollToEl(document.getElementById("ch-" + b.dataset.ch))));
    const nb = app.querySelector(".next-step");
    if (nb) nb.addEventListener("click", () => scrollToEl(document.getElementById(nb.dataset.goto)));
    app.querySelectorAll(".step .tick").forEach(b => b.addEventListener("click", () => {
      const id = b.dataset.sid;
      if (doneSteps.has(id)) doneSteps.delete(id); else doneSteps.add(id);
      saveSteps();
      const y = window.scrollY;
      renderHome();
      window.scrollTo(0, y);
    }));
    document.getElementById("badge-sel").addEventListener("change", (e) => {
      progress = e.target.value === "-1" ? "" : e.target.value;
      progressSel.value = progress;
      store.set("meridian_progress", progress);
      renderHome();
      const here = app.querySelector(".chapter.here");
      if (here) scrollToEl(here);
    });
  }

  function renderDifferences() {
    setTitle("New in Meridian");
    const all = G.emerald_differences || [];
    const vis = all.filter(s => !hidden(s));
    // Bold is handled by inline(); italics (*Sea Lark*) only appear on this page.
    const rich = (t) => inline(t).replace(/(^|[^*])\*([^*\s][^*]*?)\*(?!\*)/g, "$1<em>$2</em>");
    const art = (url, cls) => url ? `<img class="${cls}" src="${esc(url)}" alt="" loading="lazy" />` : "";
    const glance = [];
    const sectionHtml = (s, si) => (s.blocks || []).map((b, ci) => {
      if (b.kind === "lead") return `<p class="diff-lead">${rich(b.text)}</p>`;
      if (b.kind === "sub") return `<h3 class="diff-sub">${rich(b.text)}</h3>`;
      const id = `diff-card-${si}-${ci}`;
      if (b.glance) glance.push({ id, ...b });
      const more = b.details.length
        ? `<details><summary>More</summary><ul>${b.details.map(d => `<li>${rich(d)}</li>`).join("")}</ul></details>` : "";
      return `<div class="diff-card${b.art_url ? "" : " no-art"}" id="${id}">${art(b.art_url, "diff-art")}<div class="diff-body"><h3>${rich(b.title)}</h3><p class="diff-line">${rich(b.line)}</p>${more}</div></div>`;
    }).join("");
    // Cards go in a grid; lead-ins and subheadings break the grid.
    const grouped = (html) => html.replace(/((?:<div class="diff-card[\s\S]*?<\/div><\/div>)+)/g, '<div class="diff-grid">$1</div>');
    const sections = vis.map((s, i) => `<section class="section diff-sec" id="diff-${i}"><h2><span class="diff-n">${i + 1}</span>${esc(s.title)}</h2>${grouped(sectionHtml(s, i))}</section>`).join("");
    app.innerHTML = `
      <header class="page-head frame">
        <h1>New in Meridian</h1>
        <p class="lede">What changes and what stays familiar if you already know Pokémon Emerald.</p>
      </header>
      ${glance.length ? `<section class="section glance-sec"><h2>At a glance</h2><div class="glance">${glance.map(g => `<button type="button" class="glance-tile" data-to="${g.id}">${art(g.art_url, "glance-art")}<b>${rich(g.title)}</b><span>${rich(g.line)}</span></button>`).join("")}</div></section>` : ""}
      <nav class="jump" aria-label="On this page">${vis.map((s, i) => `<button type="button" data-to="diff-${i}">${esc(s.title)}</button>`).join("")}</nav>
      ${sections}
      ${vis.length < all.length ? spoilerBanner("Postgame and Legendary details") : ""}
    `;
    app.querySelectorAll(".jump button").forEach(b => b.addEventListener("click", () => scrollToEl(document.getElementById(b.dataset.to))));
    app.querySelectorAll(".glance-tile").forEach(b => b.addEventListener("click", () => {
      const card = document.getElementById(b.dataset.to);
      const more = card && card.querySelector("details");
      if (more) more.open = true;
      if (!card) return;
      // Land below the sticky section bar, whose height changes with the screen width.
      const nav = app.querySelector(".jump");
      const cover = nav ? (parseFloat(getComputedStyle(nav).top) || 0) + nav.offsetHeight + 12 : 0;
      window.scrollTo({ top: card.getBoundingClientRect().top + window.scrollY - cover, behavior: reduceMotion ? "auto" : "smooth" });
    }));
  }

  // ---------------------------------------------------------------------
  // Pokédex
  // ---------------------------------------------------------------------
  let dexState = { q: "", type: "", stage: "", method: "", route: "", sort: "dex", dir: 1, view: store.get("meridian_dex_view", "grid") };
  function renderPokedex() {
    setTitle("Pokédex");
    const stages = [...new Set(G.species.filter(s => s.availability && !hidden(s)).map(s => s.availability.stage))];
    const methodCats = ["Grass / Cave", "Surf", "Old Rod", "Good Rod", "Super Rod", "In-Game Trade", "Gift / Starter", "Postgame Survey", "Evolution / Breeding"];
    const routeOpts = G.locations.filter(l => (!hidden(l)) && (l.encounters.length || l.gifts.length || l.trades.length));
    const statCols = [["hp", "HP"], ["atk", "Atk"], ["def", "Def"], ["spa", "SpA"], ["spd", "SpD"], ["spe", "Spe"], ["bst", "Total"]];
    app.innerHTML = `
      <header class="page-head frame">
        <h1>Pokédex</h1>
        <p class="lede">${G.meta.regional_dex_count} Pokémon live in Meridian. Pick one to see where to catch it, how it evolves and what it learns.</p>
      </header>
      <div class="filters">
        <input id="dex-q" type="search" placeholder="Name, number or ability" value="${esc(dexState.q)}" aria-label="Filter Pokémon" />
        <select id="dex-type" aria-label="Type">
          <option value="">Any type</option>
          ${G.type_chart.types.map(t => `<option value="${t}" ${dexState.type === t ? "selected" : ""}>${t}</option>`).join("")}
        </select>
        <select id="dex-stage" aria-label="Available by">
          <option value="">Available any time</option>
          ${stages.map(st => `<option value="${esc(st)}" ${dexState.stage === st ? "selected" : ""}>Available with ${esc(st)}</option>`).join("")}
        </select>
        <select id="dex-method" aria-label="How to get it">
          <option value="">Any method</option>
          ${methodCats.map(m => `<option value="${esc(m)}" ${dexState.method === m ? "selected" : ""}>${esc(m)}</option>`).join("")}
        </select>
        <select id="dex-route" aria-label="Place">
          <option value="">Anywhere</option>
          ${routeOpts.map(l => `<option value="${l.id}" ${dexState.route === l.id ? "selected" : ""}>${esc(l.name)}</option>`).join("")}
        </select>
        <div class="view-toggle" role="group" aria-label="View">
          <button type="button" data-view="grid" class="${dexState.view === "grid" ? "active" : ""}">Grid</button>
          <button type="button" data-view="table" class="${dexState.view === "table" ? "active" : ""}">Stats table</button>
        </div>
        <span id="dex-count" class="count"></span>
      </div>
      <div id="dex-out"></div>
    `;

    function matchesMethod(s, want) {
      if (!want) return true;
      if (want === "Evolution / Breeding") return s.locations.length === 0;
      if (want === "In-Game Trade") return s.locations.some(l => l.method.startsWith("In-Game Trade"));
      if (want === "Postgame Survey") return s.locations.some(l => l.method.includes("Survey") || l.method.includes("Headland Ledge"));
      if (want === "Gift / Starter") return s.locations.some(l => l.method.includes("Gift") || l.method.includes("Starter") || l.method.includes("one-time"));
      return s.locations.some(l => l.method === want);
    }

    function draw() {
      const q = dexState.q.trim().toLowerCase();
      let rows = G.species.filter(s => {
        if (hidden(s)) return false;
        if (dexState.type && !s.types.includes(dexState.type)) return false;
        if (dexState.stage && (!s.availability || s.availability.stage !== dexState.stage)) return false;
        if (!matchesMethod(s, dexState.method)) return false;
        if (dexState.route && !s.locations.some(l => l.map === dexState.route)) return false;
        if (q) {
          const abMatch = s.abilities.some(a => a.name.toLowerCase().includes(q));
          if (!s.name.toLowerCase().includes(q) && !abMatch && String(s.dex || "") !== q.replace(/^#?0*/, "")) return false;
        }
        return true;
      });
      const k = dexState.view === "grid" ? "dex" : dexState.sort;
      const dir = dexState.view === "grid" ? 1 : dexState.dir;
      const val = (s) => k === "dex" ? (s.dex || 999) : k === "name" ? s.name : k === "bst" ? s.bst : s.stats[k];
      rows.sort((a, b) => {
        const va = val(a), vb = val(b);
        return (typeof va === "string" ? va.localeCompare(vb) : va - vb) * dir;
      });
      document.getElementById("dex-count").textContent = `${rows.length} shown`;
      const out = document.getElementById("dex-out");
      if (!rows.length) { out.innerHTML = `<p class="empty">No Pokémon match these filters. Clear one to see more.</p>`; return; }
      if (dexState.view === "grid") {
        out.innerHTML = `<div class="dex-grid">${rows.map(s => `
          <a class="dex-tile" href="#pokemon/${s.key}">
            <span class="no">${dexNo(s)}</span>
            ${caughtSet.has(s.key) ? '<span class="got" title="Caught">✓</span>' : ""}
            ${spriteImg(s.key, "sprite")}
            <span class="nm">${esc(s.name)}</span>
            <span class="types">${s.types.map(typePill).join("")}</span>
          </a>`).join("")}</div>`;
      } else {
        const th = (key, lbl, num) => `<th class="sortable ${num ? "num" : ""} ${dexState.sort === key ? "sorted" + (dexState.dir < 0 ? " desc" : "") : ""}" data-k="${key}">${lbl}</th>`;
        out.innerHTML = `<div class="panel table-wrap"><table>
          <thead><tr>${th("dex", "#")}${th("name", "Pokémon")}<th>Type</th><th>Abilities</th>${statCols.map(([key, lbl]) => th(key, lbl, true)).join("")}<th>Available with</th></tr></thead>
          <tbody>${rows.map(s => `<tr>
            <td class="muted">${dexNo(s)}</td>
            <td>${monLink(s.key, s.name)}</td>
            <td>${s.types.map(typePill).join("")}</td>
            <td style="font-size:0.86rem">${s.abilities.map(a => a.hidden ? `<em>${esc(a.name)} (hidden)</em>` : esc(a.name)).join(", ")}</td>
            ${statCols.map(([key]) => `<td class="num">${key === "bst" ? `<b>${s.bst}</b>` : s.stats[key]}</td>`).join("")}
            <td style="font-size:0.86rem">${s.availability ? esc(s.availability.stage) : ""}</td>
          </tr>`).join("")}</tbody></table></div>`;
        out.querySelectorAll("th.sortable").forEach(h => h.addEventListener("click", () => {
          const key = h.dataset.k;
          if (dexState.sort === key) dexState.dir *= -1;
          else { dexState.sort = key; dexState.dir = key === "dex" || key === "name" ? 1 : -1; }
          draw();
        }));
      }
    }
    const bind = (id, key, ev = "change") => document.getElementById(id).addEventListener(ev, e => { dexState[key] = e.target.value; draw(); });
    bind("dex-q", "q", "input"); bind("dex-type", "type"); bind("dex-stage", "stage"); bind("dex-method", "method"); bind("dex-route", "route");
    app.querySelectorAll(".view-toggle button").forEach(b => b.addEventListener("click", () => {
      dexState.view = b.dataset.view;
      store.set("meridian_dex_view", dexState.view);
      app.querySelectorAll(".view-toggle button").forEach(x => x.classList.toggle("active", x === b));
      draw();
    }));
    draw();
  }

  // ---------------------------------------------------------------------
  // Pokémon entry
  // ---------------------------------------------------------------------
  function computeDefenses(types) {
    const res = {};
    for (const atk of G.type_chart.types) {
      let mult = 1;
      for (const def of types) mult *= G.type_chart.matrix[atk][def];
      res[atk] = mult;
    }
    return res;
  }
  function matchupList(types) {
    const defs = computeDefenses(types);
    const groups = [["4×", 4], ["2×", 2], ["½×", 0.5], ["¼×", 0.25], ["0×", 0]];
    const rows = groups.map(([lbl, m]) => [lbl, Object.keys(defs).filter(t => defs[t] === m)]).filter(([, ts]) => ts.length);
    return `<dl class="matchups">${rows.map(([lbl, ts]) => `<dt>${lbl}</dt><dd>${ts.map(typePill).join("")}</dd>`).join("")}</dl>`;
  }

  // Natures in game order: index = raised * 5 + lowered (Atk, Def, Spe, SpA, SpD); equal = neutral.
  const NATURE_NAMES = ["Hardy","Lonely","Brave","Adamant","Naughty","Bold","Docile","Relaxed","Impish","Lax","Timid","Hasty","Serious","Jolly","Naive","Modest","Mild","Quiet","Bashful","Rash","Calm","Gentle","Sassy","Careful","Quirky"];
  const NATURE_STATS = [["atk", "Attack"], ["def", "Defense"], ["spe", "Speed"], ["spa", "Sp. Atk"], ["spd", "Sp. Def"]];
  const natureName = (up, down) => NATURE_NAMES[up * 5 + down];
  function suggestNature(st) {
    // Raise the main attacking stat (or Speed for fast attackers); lower the attack stat it doesn't use.
    const phys = st.atk >= st.spa;
    const main = phys ? 0 : 3, unused = phys ? 3 : 0;
    const gap = Math.abs(st.atk - st.spa);
    if (gap < 15 && Math.max(st.atk, st.spa) < Math.max(st.def, st.spd)) {
      const up = st.def >= st.spd ? 1 : 4;          // defensive: raise the better defence
      return { name: natureName(up, unused), why: `raises ${NATURE_STATS[up][1]}, lowers ${NATURE_STATS[unused][1]}`, note: "Its attacks are modest, so this leans on its bulk." };
    }
    const fast = st.spe >= 90 && st.spe >= Math.max(st.atk, st.spa) - 10;
    const up = fast ? 2 : main;
    return { name: natureName(up, unused), why: `raises ${NATURE_STATS[up][1]}, lowers ${NATURE_STATS[unused][1]}`,
             note: fast ? "It's fast, so extra Speed lets it move first." : `It hits with ${phys ? "physical" : "special"} moves, so it doesn't need ${NATURE_STATS[unused][1]}.` };
  }
  function natureTable() {
    return `<div class="table-wrap"><table class="nature-table"><thead><tr><th></th>${NATURE_STATS.map(([, l]) => `<th>−${l}</th>`).join("")}</tr></thead>
      <tbody>${NATURE_STATS.map(([, up], i) => `<tr><th class="row">+${up}</th>${NATURE_STATS.map((_, j) => `<td class="${i === j ? "neutral" : ""}">${NATURE_NAMES[i * 5 + j]}</td>`).join("")}</tr>`).join("")}</tbody></table></div>
      <p class="muted" style="margin-top:8px">Find the stat you want raised on the left and the one you can spare along the top. Grey natures change nothing. A raised stat gets 10% more, a lowered one 10% less.</p>`;
  }

  // Big battles have their own cards under Battles; everyone else is on their place page.
  function trainerHref(u) {
    for (const [sub, list] of bossLists) if ((list || []).some(t => t.id === u.id)) return `#bosses/${sub}?t=${esc(u.id)}`;
    return `#location/${esc(resolveLoc(u.map))}?t=${esc(u.id)}`;
  }

  // Pokémon that only trainers use (not in the Meridian Pokédex): a short page.
  function renderTrainerOnlyPokemon(x) {
    setTitle(x.name);
    const statLabels = [["hp", "HP"], ["atk", "Atk"], ["def", "Def"], ["spa", "SpA"], ["spd", "SpD"], ["spe", "Spe"]];
    const users = x.used_by.filter(u => !hidden(u));
    const hiddenCount = x.used_by.length - users.length;
    const gets = x.get.filter(g => !hidden(g));
    const getHtml = x.get.length ? `<section class="section"><h2>How to get it</h2>${gets.length ? `<div class="panel table-wrap"><table>
        <thead><tr><th>Place</th><th>How</th></tr></thead>
        <tbody>${gets.map(g => `<tr><td><a href="#location/${esc(g.map)}"><b>${esc(g.map_name)}</b></a></td><td>${esc(g.method)}</td></tr>`).join("")}</tbody></table></div>` : `<p class="muted">Later in the game. Change "I'm at" or turn on spoilers to see where.</p>`}</section>` : "";
    const usersHtml = users.length ? `<div class="panel table-wrap"><table>
        <thead><tr><th>Trainer</th><th>Where</th><th>Level</th></tr></thead>
        <tbody>${users.map(u => `<tr>
          <td><a href="${trainerHref(u)}"><b>${esc(u.class.replace(/^PkMn /, "Pokémon "))} ${esc(u.name)}</b></a></td>
          <td>${esc(u.map_name)}${u.postgame ? ' <span class="chip buoy">Postgame</span>' : ""}</td>
          <td>Lv. ${u.level}</td>
        </tr>`).join("")}</tbody></table></div>` : "";
    app.innerHTML = `
      <div class="entry-nav"><a class="back" href="#pokedex" style="margin:0">‹ Pokédex</a></div>
      <section class="mon-hero frame">
        <div class="platform">${spriteImg(x.key, "sprite-xl")}</div>
        <div>
          <h1>${esc(x.name)}</h1>
          <div>${x.types.map(typePill).join("")}</div>
          <p class="desc">${x.get.length ? "This Pokémon isn't in the Meridian Pokédex, but you can get one. See below." : "You can't catch this Pokémon in Meridian. Only trainers use it, so it isn't in the Pokédex."}</p>
        </div>
      </section>
      ${getHtml}
      ${x.used_by.length ? `<section class="section"><h2>Trainers who use it</h2>${usersHtml}${hiddenCount ? `<p class="muted">${hiddenCount} more later in the game. Change "I'm at" or turn on spoilers to see them.</p>` : ""}</section>` : ""}
      ${x.brains.length && showSpoilers ? `<section class="section"><h2>Frontier Brains who use it</h2><p>${x.brains.map(esc).join("<br>")} <a href="#bosses/brains">Battle Frontier</a></p></section>` : ""}
      <section class="section"><h2>Type matchups <small>damage it takes</small></h2>${matchupList(x.types)}</section>
      <div class="two-col">
        <section class="section"><h2>Base stats</h2>
          ${statLabels.map(([k, lbl]) => {
            const v = x.stats[k];
            return `<div class="stat-row"><b>${lbl}</b><span>${v}</span><div class="stat-bar"><div class="stat-fill" style="width:${Math.min(100, Math.round(v / 180 * 100))}%;background:${statColor(v)}"></div></div></div>`;
          }).join("")}
          <div class="stat-total">Total ${x.bst}</div>
        </section>
        <section class="section"><h2>Abilities</h2>
          ${x.abilities.map(a => `<div class="ability"><b>${esc(a.name)}</b>${a.hidden ? '<span class="chip">Hidden ability</span>' : ""}<div class="muted">${esc((G.abilities[a.id] && G.abilities[a.id].description) || "")}</div></div>`).join("")}
        </section>
      </div>`;
  }

  function renderPokemon(key) {
    const s = speciesByKey[key];
    if (!s && extraSpecies[key]) { renderTrainerOnlyPokemon(extraSpecies[key]); return; }
    if (!s) { app.innerHTML = `<p class="empty">That Pokémon isn't in this guide. <a href="#pokedex">Back to the Pokédex</a></p>`; return; }
    setTitle(s.name);
    if (hidden(s)) { app.innerHTML = `<a class="back" href="#pokedex">‹ Pokédex</a>` + spoilerBanner(`This Pokémon's entry`); return; }

    const visible = dexOrder.filter(x => !hidden(x));
    const pos = visible.findIndex(x => x.key === s.key);
    const prev = pos > 0 ? visible[pos - 1] : null;
    const next = pos >= 0 && pos < visible.length - 1 ? visible[pos + 1] : null;
    const caught = caughtSet.has(s.key);
    const statLabels = [["hp", "HP"], ["atk", "Atk"], ["def", "Def"], ["spa", "SpA"], ["spd", "SpD"], ["spe", "Spe"]];

    // Whole family: every root-to-last-stage path, so a first stage shows its final form too.
    const evoPaths = (() => {
      let root = s, guard = 0;
      while (root.evolves_from.length && speciesByKey[root.evolves_from[0].from] && guard++ < 5) root = speciesByKey[root.evolves_from[0].from];
      const paths = [];
      const walk = (sp, path) => {
        const kids = (sp.evolutions || []).filter(ev => speciesByKey[ev.to]);
        if (!kids.length || path.length > 4) { paths.push(path); return; }
        kids.forEach(ev => walk(speciesByKey[ev.to], [...path, { method: ev.method, key: ev.to }]));
      };
      walk(root, [{ key: root.key }]);
      return paths.filter(p => p.length > 1);
    })();
    const evoNode = (k) => k === s.key
      ? `<span class="evo-node current">${spriteImg(k, "sprite")}${esc(monName(k))}</span>`
      : `<a class="evo-node" href="#pokemon/${k}">${spriteImg(k, "sprite")}${esc(monName(k))}</a>`;
    const evoHtml = evoPaths.length ? `
      <section class="section"><h2>Evolution</h2>
        ${evoPaths.map(path => `<div class="evo">${path.map((st, i) => (i ? `<span class="evo-step">${esc(st.method)}</span>` : "") + evoNode(st.key)).join("")}</div>`).join("")}
      </section>` : "";

    const locs = s.locations.filter(l => !locHidden(l.map));
    const laterLocs = s.locations.length - locs.length;
    const laterNote = laterLocs ? `<p class="muted">${laterLocs} more place${laterLocs === 1 ? "" : "s"} later in the game. Change "I'm at" or turn on spoilers to see them.</p>` : "";
    const findHtml = locs.length ? `<div class="panel table-wrap"><table>
        <thead><tr><th>Place</th><th>How</th><th>When</th><th>Level</th><th class="num">Chance</th></tr></thead>
        <tbody>${locs.map(l => `<tr>
          <td><a href="#location/${l.map}"><b>${esc(l.map_name)}</b></a></td>
          <td>${esc(l.method)}</td>
          <td>${timeChip(l.time)}</td>
          <td>${l.min_level ? lvRange(l.min_level, l.max_level) : "Fixed"}</td>
          <td class="num"><b>${l.rate}%</b></td>
        </tr>`).join("")}</tbody></table></div>`
      : laterLocs ? "" : `<p>${s.evolves_from.length ? "You get it by evolving the Pokémon above, or by breeding." : "It isn't found in the wild."}${s.availability ? ` ${esc(s.availability.how)}` : ""}</p>`;

    app.innerHTML = `
      <div class="entry-nav">
        <a class="back" href="#pokedex" style="margin:0">‹ Pokédex</a>
        <div class="pn">
          ${prev ? `<a class="btn ghost small" href="#pokemon/${prev.key}">‹ ${dexNo(prev)} ${esc(prev.name)}</a>` : ""}
          ${next ? `<a class="btn ghost small" href="#pokemon/${next.key}">${dexNo(next)} ${esc(next.name)} ›</a>` : ""}
        </div>
      </div>
      <section class="mon-hero frame">
        <div class="platform">${spriteImg(s.key, "sprite-xl")}</div>
        <div>
          <span class="no">${dexNo(s)}</span>
          <h1>${esc(s.name)}</h1>
          <div class="cat">${esc(s.category)} Pokémon</div>
          <div>${s.types.map(typePill).join("")}</div>
          <p class="desc">${esc(s.description)}</p>
          <dl class="facts">
            ${s.availability ? `<div class="wide"><dt>First available</dt><dd>${esc(s.availability.stage)}</dd></div>` : ""}
            <div><dt>Catch rate</dt><dd>${s.catch_rate}</dd></div>
            <div><dt>Growth</dt><dd>${esc(s.growth_rate)}</dd></div>
            <div><dt>Egg groups</dt><dd>${esc(s.egg_groups.join(", "))}</dd></div>
            <div><dt>Base Exp.</dt><dd>${s.exp_yield}</dd></div>
          </dl>
          ${s.dex ? `<div class="btn-row" style="margin-top:14px"><button type="button" class="btn ${caught ? "caught" : "ghost"}" id="toggle-caught">${caught ? "✓ Caught" : "Mark as caught"}</button></div>` : ""}
        </div>
      </section>

      <section class="section"><h2>Where to find it</h2>${findHtml}${laterNote}</section>
      ${evoHtml}

      <div class="two-col">
        <section class="section"><h2>Base stats</h2>
          ${statLabels.map(([k, lbl]) => {
            const v = s.stats[k];
            return `<div class="stat-row"><b>${lbl}</b><span>${v}</span><div class="stat-bar"><div class="stat-fill" style="width:${Math.min(100, Math.round(v / 180 * 100))}%;background:${statColor(v)}"></div></div></div>`;
          }).join("")}
          <div class="stat-total">Total ${s.bst}</div>
          ${(() => { const n = suggestNature(s.stats); return `<div class="note"><b>Suggested nature: ${esc(n.name)}</b> (${esc(n.why)}). ${esc(n.note)} <a href="#charts">All natures</a></div>`; })()}
        </section>
        <section class="section"><h2>Abilities</h2>
          ${s.abilities.map(a => `<div class="ability"><b>${esc(a.name)}</b>${a.hidden ? '<span class="chip">Hidden ability</span>' : ""}<div class="muted">${esc((G.abilities[a.id] && G.abilities[a.id].description) || "")}</div></div>`).join("")}
          ${s.ability_note ? `<div class="note">${esc(s.ability_note)}</div>` : ""}
        </section>
      </div>

      <section class="section"><h2>Type matchups <small>damage it takes</small></h2>${matchupList(s.types)}</section>

      <section class="section"><h2>Moves</h2>
        <div class="tabs" role="tablist">
          <button type="button" class="tab active" data-p="lv">Level-up (${s.level_up.length})</button>
          <button type="button" class="tab" data-p="tm">TMs and HMs (${s.tms.length})</button>
        </div>
        <div class="panel table-wrap" id="p-lv"><table>
          <thead><tr><th>Level</th><th>Move</th><th>Type</th><th>Kind</th><th class="num">Power</th><th class="num">Acc.</th><th class="num">PP</th></tr></thead>
          <tbody>${s.level_up.map(m => `<tr><td><b>${m.level === 0 ? "Evolve" : m.level}</b></td><td>${esc(m.name)}</td><td>${typePill(m.type)}</td><td>${catPill(m.category)}</td><td class="num">${m.power || ""}</td><td class="num">${m.accuracy || ""}</td><td class="num">${m.pp}</td></tr>`).join("")}</tbody>
        </table></div>
        <div class="panel table-wrap hidden" id="p-tm"><table>
          <thead><tr><th>TM</th><th>Move</th><th>Type</th><th>Kind</th><th class="num">Power</th></tr></thead>
          <tbody>${s.tms.map(m => `<tr><td><b>${esc(m.code)}</b></td><td>${esc(m.name)}</td><td>${typePill(m.type)}</td><td>${catPill(m.category)}</td><td class="num">${m.power || ""}</td></tr>`).join("")}</tbody>
        </table></div>
      </section>
    `;
    app.querySelectorAll(".tabs .tab").forEach(b => b.addEventListener("click", () => {
      app.querySelectorAll(".tabs .tab").forEach(x => x.classList.toggle("active", x === b));
      document.getElementById("p-lv").classList.toggle("hidden", b.dataset.p !== "lv");
      document.getElementById("p-tm").classList.toggle("hidden", b.dataset.p !== "tm");
    }));
    const btn = document.getElementById("toggle-caught");
    if (btn) btn.addEventListener("click", () => {
      if (caughtSet.has(s.key)) caughtSet.delete(s.key); else caughtSet.add(s.key);
      saveCaught();
      const now = caughtSet.has(s.key);
      btn.className = "btn " + (now ? "caught" : "ghost");
      btn.textContent = now ? "✓ Caught" : "Mark as caught";
    });
  }

  // ---------------------------------------------------------------------
  // Places
  // ---------------------------------------------------------------------
  let locFilter = { q: "" };
  function townMapSvg() {
    const pinMap = new Map();
    for (const l of G.locations) {
      if (hidden(l)) continue;
      if (l.region_x == null || l.region_y == null) continue;
      const k = `${l.region_x},${l.region_y}`;
      if (!pinMap.has(k)) pinMap.set(k, l);
    }
    const pins = [...pinMap.values()];
    // Pins sit on the in-game Town Map: 240x160 screen, cell (x, y) starts at ((x + 1) * 8, (y + 2) * 8).
    const W = 240, H = 160;
    const px = (l) => (l.region_x + 1) * 8 + 4, py = (l) => (l.region_y + 2) * 8 + 4;
    const isTown = (l) => l.map_type === "MAP_TYPE_TOWN" || l.map_type === "MAP_TYPE_CITY";
    const short = (n) => n.replace(" Town", "").replace(" City", "").replace(" Village", "").replace(" Port", "");
    // Town labels go above the pin; a town with a labelled neighbour within 3 cells on the same row goes below.
    const towns = pins.filter(isTown).sort((a, b) => a.region_x - b.region_x);
    const below = new Set();
    towns.forEach((t, i) => {
      const prev = towns.slice(0, i).reverse().find(o => o.region_y === t.region_y && !below.has(o.id));
      if (prev && t.region_x - prev.region_x <= 3) below.add(t.id);
    });
    // A town with another town in the row just above it also labels below, so the label never sits on that pin.
    towns.forEach(t => { if (towns.some(o => o.region_y === t.region_y - 1 && Math.abs(o.region_x - t.region_x) <= 1)) below.add(t.id); });
    return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Meridian Town Map with clickable places">
      <image href="assets/meridian-town-map.png" x="0" y="0" width="${W}" height="${H}" style="image-rendering:pixelated" />
      ${pins.filter(l => !isTown(l)).concat(pins.filter(isTown)).map(l => {
        const cx = px(l), cy = py(l), town = isTown(l);
        const ly = below.has(l.id) ? cy + 8 : cy - 4.8;
        return `<a href="#location/${l.id}">
          <circle cx="${cx}" cy="${cy}" r="${town ? 3.4 : 2.4}" fill="${pinColor(l.map_type)}" stroke="#18294F" stroke-width="0.9" style="cursor:pointer"><title>${esc(l.name)}</title></circle>
          ${town ? `<text x="${cx}" y="${ly}" text-anchor="middle" font-size="4.6" font-family="Pixelify Sans, sans-serif" fill="#fff" stroke="#18294F" stroke-width="1.4" paint-order="stroke" style="pointer-events:none">${esc(short(l.name))}</text>` : ""}
        </a>`;
      }).join("")}
    </svg>`;
  }

  function renderLocations() {
    setTitle("Places");
    app.innerHTML = `
      <header class="page-head frame">
        <h1>Places</h1>
        <p class="lede">Tap a pin on the Town Map, or pick a place from the list, to see its wild Pokémon, trainers, items and shops.</p>
      </header>
      <div class="town-map">${townMapSvg()}</div>
      <div class="map-key">
        <span><i class="dot" style="background:#F2C14E"></i>Town or city</span>
        <span><i class="dot" style="background:#6CCB6C"></i>Route</span>
        <span><i class="dot" style="background:#5CC8F0"></i>Sea route</span>
        <span><i class="dot" style="background:#B07CE0"></i>Cave</span>
      </div>
      <section class="section">
        <div class="filters"><input id="loc-q" type="search" placeholder="Find a town, route or cave" value="${esc(locFilter.q)}" aria-label="Filter places" /></div>
        <div id="loc-list"></div>
      </section>
    `;
    const acts = ["Act 1", "Act 2", "Act 3", "Postgame"];
    function draw() {
      const q = locFilter.q.trim().toLowerCase();
      const vis = G.locations.filter(l => (!hidden(l)) && (!q || l.name.toLowerCase().includes(q)));
      const hiddenCount = G.locations.filter(l => hidden(l)).length;
      const groups = acts.map(a => [a, vis.filter(l => l.act === a)]).filter(([, ls]) => ls.length);
      const other = vis.filter(l => !acts.includes(l.act));
      if (other.length) groups.push(["Other", other]);
      document.getElementById("loc-list").innerHTML = (groups.length ? groups.map(([a, ls]) => `
        <h2 style="margin-top:22px">${esc(a)}</h2>
        <div class="place-list">${ls.map(l => {
          const bits = [];
          if (l.encounters.length) bits.push("wild Pokémon");
          const nt = l.trainers.filter(t => !hidden(t)).length;
          if (nt) bits.push(`${nt} trainer${nt === 1 ? "" : "s"}`);
          if (l.items.length) bits.push(`${l.items.length} item${l.items.length === 1 ? "" : "s"}`);
          if (l.shops.length) bits.push("shop");
          return `<a class="place" href="#location/${l.id}"><i class="dot" style="background:${pinColor(l.map_type)}"></i>
            <span class="pl-main"><strong>${esc(l.name)}</strong><small class="muted">${esc(kindOf(l.map_type))}${bits.length ? ", " + bits.join(", ") : ""}</small></span></a>`;
        }).join("")}</div>`).join("") : `<p class="empty">No place matches “${esc(locFilter.q)}”.</p>`)
        + (hiddenCount && !q ? spoilerBanner(`${hiddenCount} late-game and postgame places`) : "");
    }
    document.getElementById("loc-q").addEventListener("input", e => { locFilter.q = e.target.value; draw(); });
    draw();
  }

  function monSlot(m) {
    const extras = [m.ability ? esc(m.ability) : "", m.nature ? `${esc(m.nature)} nature` : ""].filter(Boolean).join(", ");
    return `<div class="slot">
      <div class="slot-head">
        <a href="#pokemon/${m.species_key}">${spriteImg(m.species_key, "sprite-sm")}</a>
        <div class="slot-id"><a class="slot-name" href="#pokemon/${m.species_key}">${esc(m.species)}</a>${m.level ? `<span class="slot-lv">Lv. ${m.level}</span>` : ""}
          ${m.types && m.types.length ? `<div class="slot-types">${m.types.map(typePill).join("")}</div>` : ""}</div>
      </div>
      ${m.held_item ? `<div class="slot-held">${itemIcon(m.held_item)}<span>${esc(m.held_item)}</span></div>` : ""}
      ${extras ? `<div class="slot-sub">${extras}</div>` : ""}
      ${m.evs ? `<div class="slot-sub">EVs ${esc(m.evs)}</div>` : ""}
      ${m.moves.length ? moveList(m.moves) : ""}
    </div>`;
  }

  function trainerCard(t, key = false, num = 0) {
    const allDefault = t.party.length && t.party.every(m => m.default_moves);
    const chips = [t.postgame ? '<span class="chip buoy">Postgame</span>' : "", t.badge_label ? `<span class="chip sand">${esc(t.badge_label)}</span>` : "",
      t.specialty ? typePill(t.specialty.split(" ")[0]) : "", t.role ? `<span class="chip">${esc(t.role)}</span>` : "",
      t.is_double ? '<span class="chip">Double battle</span>' : "", t.partner ? `<span class="chip">Two on one with ${esc(t.partner)}</span>` : ""].join("");
    const rem = t.rematches && t.rematches.length ? `<details class="rematch"><summary>VS Seeker rematches (${t.rematches.length})</summary>
        ${t.rematches.map(r => hidden(r) ? `<p class="muted">${esc(r.label)}: hidden until spoilers are on.</p>` : `
          <h4>${esc(r.label)}${r.badge >= 9 ? ' <span class="chip buoy">Postgame</span>' : ""} <small class="muted">strongest Lv. ${r.ace_level}</small></h4>
          <div class="party">${r.party.map(monSlot).join("")}</div>`).join("")}
      </details>` : "";
    const prep = t.prep_tip ? `<div class="note"><b>How to prepare.</b> ${esc(t.prep_tip)}</div>` : "";
    if (!key) return `<article class="trainer row" id="tr-${esc(t.id)}">
      <div class="tr-who">
        ${num ? `<span class="tr-num" title="Number ${num} on the map">${num}</span>` : ""}
        ${trainerImg(t)}
        <div class="tr-id"><span class="tr-class">${esc(t.class)}</span><span class="tr-name">${esc(t.name)}</span>
        ${t.prize_money ? `<span class="tr-prize">Prize <b>${money(t.prize_money)}</b></span>` : ""}
        ${chips ? `<div class="chips">${chips}</div>` : ""}
        ${allDefault ? `<span class="tr-note">Usual moves for their level</span>` : ""}</div>
      </div>
      <div class="tr-body"><div class="party">${t.party.map(monSlot).join("")}</div>${usesLine(t)}${rem}${prep}</div>
    </article>`;
    return `<article class="trainer key" id="tr-${esc(t.id)}">
      <div class="tr-top">
        ${trainerImg(t, "tr-pic big")}
        <div class="tr-top-main">
          <div class="tr-head">
            <div><span class="tr-class">${esc(t.class)}</span><span class="tr-name">${esc(t.name)}</span></div>
            <div class="chips">${chips}</div>
          </div>
          <div class="tr-facts">
            ${t.map_name ? `<span>At <a href="#location/${t.map}">${esc(t.map_name)}</a></span>` : ""}
            <span>Strongest <b>Lv. ${t.ace_level}</b></span>
            ${t.prize_money ? `<span>Prize <b>${money(t.prize_money)}</b></span>` : ""}
            ${t.reward ? `<span>Reward <b>${esc(t.reward)}</b></span>` : ""}
          </div>
          ${usesLine(t)}
          ${allDefault ? `<div class="tr-note">Usual moves for their level</div>` : ""}
        </div>
      </div>
      <div class="party">${t.party.map(monSlot).join("")}</div>
      ${rem}${prep}
    </article>`;
  }

  function resolveLoc(id) {
    if (locById[id]) return id;
    if (parentOf[id]) return parentOf[id];
    const l = G.locations.filter(x => id && id.startsWith(x.id)).sort((a, b) => b.id.length - a.id.length)[0];
    return l ? l.id : id;
  }

  function trainerPin(t, n, mw, mh) {
    const { x, y, sight, move } = t.pos;
    const pct = (v, m) => (v / m * 100).toFixed(2) + "%";
    const D = { DOWN: [0, 1], UP: [0, -1], LEFT: [-1, 0], RIGHT: [1, 0] };
    let dirs = [];
    if (/^FACE_/.test(move)) dirs = move.slice(5).split("_").filter(w => D[w]);
    else if (/LOOK_AROUND|ROTATE/.test(move)) dirs = Object.keys(D);
    if (!/^(FACE_|LOOK_AROUND|ROTATE)/.test(move)) dirs = [];
    const cones = (t.pos.trainer && sight > 0) ? dirs.map(d => {
      const [dx, dy] = D[d];
      const x0 = dx < 0 ? x - sight : dx > 0 ? x + 1 : x, y0 = dy < 0 ? y - sight : dy > 0 ? y + 1 : y;
      const w = dx ? sight : 1, h = dy ? sight : 1;
      return `<span class="tr-sight" data-t="${esc(t.id)}" style="left:${pct(x0, mw)};top:${pct(y0, mh)};width:${pct(w, mw)};height:${pct(h, mh)}"></span>`;
    }).join("") : "";
    return cones + `<span class="tr-pin" data-t="${esc(t.id)}" style="left:${pct(x + 0.5, mw)};top:${pct(y + 0.5, mh)}" title="${n}. ${esc(t.class)} ${esc(t.name)}" onclick="event.stopPropagation();goTrainer('${esc(t.id)}')">${n}</span>`;
  }

  function renderLocation(id, params) {
    const l = locById[resolveLoc(id)];
    if (!l) { app.innerHTML = `<p class="empty">That place isn't in this guide. <a href="#locations">Back to places</a></p>`; return; }
    setTitle(l.name);
    if (hidden(l)) { app.innerHTML = `<a class="back" href="#locations">‹ Places</a>` + spoilerBanner(`This place`); return; }
    const gifts = l.gifts.filter(g => !hidden(g));
    const trainers = l.trainers.filter(t => !hidden(t));
    let trN = 0;
    const trNum = {};
    trainers.forEach(t => { if (t.pos && t.map === l.id && l.map_size) trNum[t.id] = ++trN; });
    const trades = l.trades.filter(tr => !hidden(tr));
    const conns = l.connections.filter(c => !locHidden(c.map));
    const prevStop = l.prev_stop && !locHidden(l.prev_stop.map) ? l.prev_stop : null;
    const nextStop = l.next_stop && !locHidden(l.next_stop.map) ? l.next_stop : null;
    const secs = [];
    const places = (l.places || []).filter(p => !(p.spoiler && !showSpoilers));
    const placeColor = (k) => ({center: "#D94F4F", mart: "#3F7FD9", gym: "#8A5CD1", entrance: "#6B7A90", home: "#9A8A6A"})[k] || "#2E9E8F";
    if (places.length) secs.push(["sec-places", "What's here"]);
    if (l.encounters.length) secs.push(["sec-wild", "Wild Pokémon"]);
    if (trainers.length) secs.push(["sec-trainers", `Trainers (${trainers.length})`]);
    if (l.items.length || gifts.length || trades.length) secs.push(["sec-items", "Items and gifts"]);
    if (l.shops.length) secs.push(["sec-shops", "Shops"]);
    const maxRate = (rows) => Math.max(...rows.map(r => r.rate), 1);

    app.innerHTML = `
      <a class="back" href="#locations">‹ Places</a>
      <section class="frame">
        <div class="loc-hero" style="margin:0">
          <div>
            <h1>${esc(l.name)}</h1>
            <div class="loc-meta">
              <span class="chip">${esc(kindOf(l.map_type))}</span>
              <span class="chip">${esc(l.act)}</span>
              <span class="chip sand">${l.badge === 0 ? "No badges needed" : l.badge === 1 ? "After 1 badge" : `After ${l.badge} badges`}</span>
            </div>
          </div>
          ${(prevStop || nextStop) ? `<div class="stop-nav">
            ${prevStop ? `<a class="btn ghost" href="#location/${prevStop.map}">‹ Previous: ${esc(prevStop.name)}</a>` : ""}
            ${nextStop ? `<a class="btn" href="#location/${nextStop.map}">Next stop: ${esc(nextStop.name)} ›</a>` : ""}
          </div>` : ""}
        </div>
        ${conns.length ? `<div class="conn"><span class="lbl">Leads to</span>${conns.map(c => `<a class="chip" href="#location/${c.map}">${esc(c.direction === "warp" ? "" : (({up: "North", down: "South", left: "West", right: "East"})[c.direction] || c.direction[0].toUpperCase() + c.direction.slice(1)) + ": ")}${esc(c.name)}</a>`).join("")}</div>` : ""}
      </section>

      ${l.stuck && l.stuck.length ? `<section class="section stuck"><h2>Stuck? <small>step-by-step help, one step at a time</small></h2>
        ${l.stuck.map((h, hi) => (h.spoiler && !showSpoilers) ? `<p class="muted">${esc(h.title)}: hidden until spoilers are on.</p>` : `
          <details class="stuck-task" data-task="${hi}"><summary>${esc(h.title)}</summary>
            ${h.goal ? `<p class="stuck-goal"><b>What you're doing:</b> ${esc(h.goal)}</p>` : ""}
            ${h.words && h.words.length ? `<dl class="stuck-words">${h.words.map(([w, m]) => `<div><dt>${esc(w)}</dt><dd>${esc(m)}</dd></div>`).join("")}</dl>` : ""}
            ${h.image ? `<a class="stuck-pic" onclick="zoomMap('${h.image}')"><img src="${h.image}" alt="Route through ${esc(h.title)}" loading="lazy" /></a><p class="muted small">Tap the picture to zoom in.</p>` : ""}
            <ol>${h.steps.map((st, si) => `<li class="${si ? "hidden" : ""}">${esc(st)}</li>`).join("")}</ol>
            ${h.steps.length > 1 ? `<div class="btn-row"><button type="button" class="btn small" data-act="next">Show next step</button><button type="button" class="btn ghost small" data-act="all">Show all</button></div>` : ""}
          </details>`).join("")}
      </section>` : ""}

      ${secs.length > 1 ? `<nav class="jump" aria-label="On this page">${secs.map(([sid, lbl]) => `<button type="button" data-to="${sid}">${esc(lbl)}</button>`).join("")}</nav>` : ""}

      <div class="section map-split ${places.length && l.map_size && l.map_size[0] / l.map_size[1] <= 1.6 ? "side" : ""}" style="margin-top:20px">
        ${(() => {
          const pins = l.map_size ? l.items.filter(i => i.coords && i.map === l.id && !hidden(i)) : [];
          const [mw, mh] = l.map_size || [1, 1];
          return `<div class="map-pins-wrap">
            <a class="map-frame" onclick="zoomMap('${l.map_image}')"><img src="${l.map_image}" alt="Map of ${esc(l.name)}" onerror="this.closest('.map-pins-wrap').style.display='none'" />
            ${pins.map(i => `<span class="map-pin ${i.kind === "Hidden Item" ? "hid" : ""}" style="left:${((i.coords[0] + 0.5) / mw * 100).toFixed(2)}%;top:${((i.coords[1] + 0.5) / mh * 100).toFixed(2)}%" title="${esc(i.name)}${i.kind === "Hidden Item" ? " (hidden)" : ""}"></span>`).join("")}
            ${l.map_size ? trainers.filter(t => trNum[t.id]).map(t => trainerPin(t, trNum[t.id], mw, mh)).join("") : ""}
            ${l.map_size ? places.map(p => `<span class="place-pin" style="background:${placeColor(p.kind)};left:${((p.coords[0] + 0.5) / mw * 100).toFixed(2)}%;top:${((p.coords[1] + 0.5) / mh * 100).toFixed(2)}%" title="${p.n}. ${esc(p.name)}" data-n="${p.n}" onclick="event.stopPropagation();litPlace(${p.n},true)">${p.n}</span>`).join("") : ""}</a>
            ${(pins.length || places.length || trN) ? `<div class="map-key" style="margin-top:6px">${places.length ? `<span><i class="dot" style="background:#D94F4F"></i>Pokémon Center</span><span><i class="dot" style="background:#3F7FD9"></i>Shop</span><span><i class="dot" style="background:#8A5CD1"></i>Gym</span><span><i class="dot" style="background:#2E9E8F"></i>Gift, trade or service</span><span><i class="dot" style="background:#6B7A90"></i>Entrance</span>` : ""}${pins.length ? `<span><i class="dot" style="background:#F2C14E"></i>Item ball</span><span><i class="dot" style="background:#E0607E"></i>Hidden item</span>` : ""}${trN ? `<span><i class="tr-key"></i>Trainer and what they see</span>` : ""}</div>` : ""}
          </div>`; })()}
        ${places.length ? `<section id="sec-places"><h2>What's here</h2><ol class="places">${places.map(p => `<li data-n="${p.n}" tabindex="0" onmouseenter="litPlace(${p.n})" onfocus="litPlace(${p.n})" onclick="litPlace(${p.n})"><span class="num" style="background:${placeColor(p.kind)}">${p.n}</span><span><b>${p.link ? `<a href="#location/${p.link}">${esc(p.name)}</a>` : esc(p.name)}</b><small>${esc(p.note)}</small></span></li>`).join("")}</ol></section>` : ""}
      </div>

      ${l.encounters.length ? `<section class="section" id="sec-wild"><h2>Wild Pokémon</h2>
        ${l.encounters.map(tbl => `
          <h3 class="method-h">${esc(tbl.method)} ${timeChip(tbl.time)}</h3>
          <div class="panel table-wrap"><table>
            <thead><tr><th>Pokémon</th><th>Type</th><th>Level</th><th>Chance</th></tr></thead>
            <tbody>${tbl.rows.map(r => {
              const sp = speciesByKey[r.species_key];
              const mr = maxRate(tbl.rows);
              return `<tr><td>${monLink(r.species_key, r.species)}</td><td>${sp ? sp.types.map(typePill).join("") : ""}</td><td>${lvRange(r.min_level, r.max_level)}</td>
                <td><span class="rate"><i style="width:${Math.max(4, Math.round(r.rate / mr * 64))}px"></i>${r.rate}%</span></td></tr>`;
            }).join("")}</tbody>
          </table></div>`).join("")}
      </section>` : ""}

      ${trainers.length ? `<section class="section" id="sec-trainers"><h2>Trainers</h2>${trN ? `<p class="muted small">Numbers match the trainers on the map. Shaded tiles show what each trainer can see.</p>` : ""}${trainers.map(t => trainerCard(t, false, trNum[t.id] || 0)).join("")}</section>` : ""}

      ${(l.items.length || gifts.length || trades.length) ? `<section class="section" id="sec-items"><h2>Items and gifts</h2>
        ${gifts.map(g => `<p class="gift-line"><span class="chip kelp">Gift Pokémon</span> ${monLink(g.species_key, g.species)} ${esc(g.method)}</p>`).join("")}
        ${trades.map(tr => `<p class="gift-line"><span class="chip">Trade</span> Give ${tr.request_species ? monLink(tr.request_species, tr.request_name) : `<b>${esc(tr.request_name)}</b>`}, get ${monLink(tr.receive_species, tr.receive_name)}${tr.nickname ? ` named ${esc(tr.nickname)}` : ""}${tr.held_item_name ? `, holding <b>${esc(tr.held_item_name)}</b>` : ""}, from ${esc(tr.ot_name)}.</p>`).join("")}
        ${l.items.length ? `<div class="panel table-wrap" style="margin-top:10px"><table>
          <thead><tr><th>Item</th><th class="num">Qty</th><th>How</th><th>What it does</th></tr></thead>
          <tbody>${l.items.map(i => `<tr><td class="item-cell">${itemIcon(i.name)}<b>${esc(i.name)}</b></td><td class="num">${i.qty}</td><td>${esc(i.kind)}${i.coords ? ` <small>at ${i.coords[0]}, ${i.coords[1]}</small>` : ""}</td><td class="muted">${esc(i.description)}</td></tr>`).join("")}</tbody>
        </table></div>` : ""}
      </section>` : ""}

      ${l.shops.length ? `<section class="section" id="sec-shops"><h2>Shops</h2><div class="shops">${l.shops.map(sh => shopBlock(sh)).join("")}</div></section>` : ""}
    `;
    app.querySelectorAll(".jump button").forEach(b => b.addEventListener("click", () => scrollToEl(document.getElementById(b.dataset.to))));
    focusTrainer(params);
  }

  function focusTrainer(params) {
    const t = params && params.get("t");
    if (!t) return;
    const el = document.getElementById("tr-" + t);
    if (!el || restoringScroll) return;
    setTimeout(() => { scrollToEl(el); el.classList.add("flash"); setTimeout(() => el.classList.remove("flash"), 1600); }, 30);
  }

  function shopBlock(sh, hiName) {
    return `<div class="panel shop">
      <h3>${sh.parent_map ? `<a href="#location/${sh.parent_map}">${esc(sh.name)}</a>` : esc(sh.name)}</h3>
      ${sh.act ? `<div class="sub">${esc(sh.act)}, ${sh.badge === 0 ? "from the start" : `after ${sh.badge} badge${sh.badge === 1 ? "" : "s"}`}</div>` : ""}
      <table><tbody>${sh.stock.map(i => `<tr ${hiName && i.name === hiName ? 'style="background:var(--sand-soft)"' : ""}><td><span class="item-cell">${itemIcon(i.name)}<b>${esc(i.name)}</b></span><span class="desc">${esc(i.description)}</span></td><td class="num">${money(i.price, sh.currency || "₽")}</td></tr>`).join("")}</tbody></table>
    </div>`;
  }

  // ---------------------------------------------------------------------
  // Battles
  // ---------------------------------------------------------------------
  function renderBosses(sub, params) {
    setTitle("Battles");
    const tabs = [["gyms", "Gym Leaders"], ["rivals", "Rival"], ["story", "Story bosses"], ["league", "Elite Four and Champion"], ["rematches", "Rematches"], ["brains", "Battle facilities"]];
    if (!tabs.some(([k]) => k === sub)) sub = "gyms";
    let body = "";
    if (sub === "gyms") {
      const wantGym = params && params.get("t");
      const gymsShown = G.bosses.gyms.filter(t => !hidden(t) || t.id === wantGym);
      body = `<div class="leader-index">${gymsShown.map(t => `<button type="button" data-to="tr-${esc(t.id)}"><b>${esc(t.name)}</b><small class="muted">${esc((t.badge_label || "").replace(/^Badge \d+: /, ""))}</small><small>Strongest Lv. ${t.ace_level}</small></button>`).join("")}</div>`
        + gymsShown.map(t => trainerCard(t, true)).join("")
        + (gymsShown.length < G.bosses.gyms.length ? spoilerBanner("Later Gym Leaders") : "");
    } else if (sub === "rivals" || sub === "story") {
      const all = G.bosses[sub];
      // A boss the walkthrough links to stays visible even past your "I'm at" badge count.
      const want = params && params.get("t");
      const list = all.filter(r => !hidden(r) || (r.id === want && !(r.spoiler && !showSpoilers)));
      body = list.map(t => trainerCard(t, true)).join("") + (list.length < all.length ? spoilerBanner(sub === "rivals" ? "Later rival battles" : "Later story bosses") : "");
    } else if (sub === "league" || sub === "rematches") {
      body = showSpoilers ? G.bosses[sub].map(t => trainerCard(t, true)).join("") : spoilerBanner(sub === "league" ? "The Elite Four and Champion teams" : "The rematch teams");
    } else if (sub === "brains") {
      body = !showSpoilers ? spoilerBanner("The battle facility teams") : G.bosses.brains.map(b => `
        <article class="trainer key">
          <div class="tr-head"><div><span class="tr-class">${esc(b.facility)}</span><span class="tr-name">${esc(b.title)} ${esc(b.name)}</span></div><div class="chips"><span class="chip buoy">Postgame</span></div></div>
          ${b.note ? `<p class="muted" style="margin:8px 0 0">${esc(b.note)}</p>` : ""}
          <h3 style="margin:14px 0 8px">Silver symbol team</h3>
          <div class="party">${b.silver.map(monSlot).join("")}</div>
          <h3 style="margin:14px 0 8px">Gold symbol team</h3>
          <div class="party">${b.gold.map(monSlot).join("")}</div>
        </article>`).join("");
    }
    app.innerHTML = `
      <header class="page-head frame">
        <h1>Battles</h1>
        <p class="lede">Full teams, levels, held items and moves for the battles that matter, with tips on what to bring.</p>
      </header>
      <nav class="tabs">${tabs.map(([k, lbl]) => `<a class="tab ${sub === k ? "active" : ""}" href="#bosses/${k}">${esc(lbl)}</a>`).join("")}</nav>
      ${body}
    `;
    app.querySelectorAll(".leader-index button").forEach(b => b.addEventListener("click", () => scrollToEl(document.getElementById(b.dataset.to))));
    focusTrainer(params);
  }

  // ---------------------------------------------------------------------
  // Items & TMs
  // ---------------------------------------------------------------------
  function renderItems(sub, params) {
    setTitle("Items and TMs");
    const tabs = [["find", "Find an item"], ["shops", "Shops"], ["tms", "TMs and HMs"], ["pickups", "Items on the ground"], ["gifts", "Gifts and trades"], ["evo", "Evolution items"], ["services", "Services"], ["daily", "Daily events"]];
    if (!tabs.some(([k]) => k === sub)) sub = "find";
    const q0 = (params && params.get("q")) || "";
    let body = "";
    let after = null;

    if (sub === "find") {
      body = `<div class="filters"><input id="find-q" type="search" placeholder="Item name, like Potion or Mystic Water" value="${esc(q0)}" aria-label="Item name" /></div><div id="find-out"></div>`;
      after = () => {
        const draw = () => {
          const q = document.getElementById("find-q").value.trim().toLowerCase();
          const out = document.getElementById("find-out");
          if (!q) { out.innerHTML = `<p class="empty">Type an item name to see every shop that sells it and every place you can pick it up.</p>`; return; }
          const exact = (n) => n.toLowerCase() === q;
          const match = (n) => n.toLowerCase().includes(q);
          const pick = G.items.filter(i => (!hidden(i)) && match(i.name));
          const sells = [];
          for (const sh of G.shops) {
            if (hidden(sh)) continue;
            for (const st of sh.stock) if (match(st.name)) sells.push({ sh, st });
          }
          const tm = G.tms.filter(t => !tmHidden(t) && (match(t.move_name) || match(t.code)));
          out.innerHTML = `
            <section class="section" style="margin-top:8px"><h2>Buy it <small>${sells.length} shop${sells.length === 1 ? "" : "s"}</small></h2>
              ${sells.length ? `<div class="panel table-wrap"><table><thead><tr><th>Item</th><th>Shop</th><th>Available</th><th class="num">Price</th></tr></thead><tbody>
                ${sells.map(({ sh, st }) => `<tr><td><b>${esc(st.name)}</b></td><td><a href="#location/${sh.parent_map}">${esc(sh.name)}</a></td><td>${esc(sh.act)}, ${sh.badge === 0 ? "from the start" : `${sh.badge} badge${sh.badge === 1 ? "" : "s"}`}</td><td class="num">${money(st.price, sh.currency || "₽")}</td></tr>`).join("")}
              </tbody></table></div>` : `<p class="empty">No shop sells it.</p>`}
            </section>
            <section class="section"><h2>Find it <small>${pick.length} place${pick.length === 1 ? "" : "s"}</small></h2>
              ${pick.length ? `<div class="panel table-wrap"><table><thead><tr><th>Item</th><th class="num">Qty</th><th>How</th><th>Where</th></tr></thead><tbody>
                ${pick.map(i => `<tr><td class="item-cell">${itemIcon(i.name)}<b>${esc(i.name)}</b></td><td class="num">${i.qty}</td><td>${esc(i.kind)}</td><td><a href="#location/${i.parent_map}">${esc(i.map_name)}</a>${i.coords ? ` <small>at ${i.coords[0]}, ${i.coords[1]}</small>` : ""}</td></tr>`).join("")}
              </tbody></table></div>` : `<p class="empty">It isn't lying around anywhere.</p>`}
            </section>
            ${tm.length ? `<section class="section"><h2>TMs</h2><div class="panel table-wrap"><table><tbody>${tm.map(t => `<tr><td><b>${esc(t.code)}</b></td><td>${esc(t.move_name)}</td><td>${typePill(t.type)}</td><td><a href="#location/${t.map}">${esc(t.map_name)}</a> <small>${esc(t.method)}</small></td></tr>`).join("")}</tbody></table></div></section>` : ""}
            ${pick.length || sells.length || tm.length ? "" : ""}
          `;
          void exact;
        };
        document.getElementById("find-q").addEventListener("input", draw);
        draw();
        if (!q0) document.getElementById("find-q").focus();
      };
    } else if (sub === "shops") {
      const list = G.shops.filter(sh => !hidden(sh));
      body = `<div class="shops">${list.map(sh => shopBlock(sh)).join("")}</div>` + (list.length < G.shops.length ? spoilerBanner("Late-game shops") : "");
    } else if (sub === "tms") {
      body = `<div class="filters"><input id="tm-q" type="search" placeholder="TM number, move or type" value="${esc(q0)}" aria-label="Filter TMs" /></div>
        <div class="panel table-wrap"><table>
        <thead><tr><th>TM</th><th>Move</th><th>Type</th><th>Kind</th><th class="num">Power</th><th class="num">Acc.</th><th>Where</th><th>Who learns it</th></tr></thead>
        <tbody id="tm-body"></tbody></table></div>`;
      after = () => {
        const draw = () => {
          const q = document.getElementById("tm-q").value.trim().toLowerCase();
          const rows = G.tms.map((t, idx) => ({ t, idx })).filter(({ t }) => !tmHidden(t)).filter(({ t }) => !q || t.code.toLowerCase().includes(q) || t.move_name.toLowerCase().includes(q) || t.type.toLowerCase() === q);
          document.getElementById("tm-body").innerHTML = rows.map(({ t, idx }) => `<tr>
            <td class="item-cell">${tmIcon(t.type)}<b>${esc(t.code)}</b></td><td><b>${esc(t.move_name)}</b></td><td>${typePill(t.type)}</td><td>${catPill(t.category)}</td>
            <td class="num">${t.power || ""}</td><td class="num">${t.accuracy || ""}</td>
            <td><a href="#location/${t.map}">${esc(t.map_name)}</a><br><small>${esc(t.method)}</small></td>
            <td><button type="button" class="btn ghost small" data-x="${idx}" aria-expanded="false">${t.compatible.filter(k => !monHidden(k)).length} Pokémon</button></td>
          </tr>
          <tr id="tm-x-${idx}" class="expand hidden"><td colspan="8"><div class="learners">${t.compatible.filter(k => !monHidden(k)).map(k => `<a href="#pokemon/${k}">${spriteImg(k, "sprite-sm")}${esc(monName(k))}</a>`).join("")}</div></td></tr>`).join("")
            || `<tr><td colspan="8" class="empty">No TM matches.</td></tr>`;
          document.querySelectorAll("#tm-body button[data-x]").forEach(b => b.addEventListener("click", () => {
            const row = document.getElementById("tm-x-" + b.dataset.x);
            row.classList.toggle("hidden");
            b.setAttribute("aria-expanded", row.classList.contains("hidden") ? "false" : "true");
          }));
        };
        document.getElementById("tm-q").addEventListener("input", draw);
        draw();
      };
    } else if (sub === "pickups") {
      body = `<div class="filters">
          <input id="it-q" type="search" placeholder="Item or place" value="${esc(q0)}" aria-label="Filter items" />
          <select id="it-kind" aria-label="How you get it">
            <option value="">Every source</option>
            <option value="Visible Pickup">On the ground</option>
            <option value="NPC Gift / Reward">Given by someone</option>
            <option value="Hidden Item">Hidden</option>
          </select>
          <span id="it-count" class="count"></span>
        </div>
        <div class="panel table-wrap"><table>
          <thead><tr><th>Item</th><th class="num">Qty</th><th>How</th><th>Where</th><th>What it does</th></tr></thead>
          <tbody id="it-body"></tbody>
        </table></div>`;
      after = () => {
        const draw = () => {
          const q = document.getElementById("it-q").value.trim().toLowerCase();
          const kind = document.getElementById("it-kind").value;
          const rows = G.items.filter(i => (!hidden(i)) && (!kind || i.kind === kind) && (!q || i.name.toLowerCase().includes(q) || i.map_name.toLowerCase().includes(q)));
          document.getElementById("it-count").textContent = `${rows.length} shown`;
          document.getElementById("it-body").innerHTML = rows.map(i => `<tr>
            <td class="item-cell">${itemIcon(i.name)}<b>${esc(i.name)}</b></td><td class="num">${i.qty}</td>
            <td>${esc(i.kind)}${i.coords ? ` <small>at ${i.coords[0]}, ${i.coords[1]}</small>` : ""}</td>
            <td><a href="#location/${i.parent_map}">${esc(i.map_name)}</a></td>
            <td class="muted">${esc(i.description)}</td></tr>`).join("") || `<tr><td colspan="5" class="empty">No item matches.</td></tr>`;
        };
        document.getElementById("it-q").addEventListener("input", draw);
        document.getElementById("it-kind").addEventListener("change", draw);
        draw();
      };
    } else if (sub === "gifts") {
      const gf = G.gifts.filter(g => !hidden(g));
      body = `
        <section class="section" style="margin-top:0"><h2>Gift Pokémon</h2>
          <div class="panel table-wrap"><table>
            <thead><tr><th>Pokémon</th><th>Where</th><th>How</th></tr></thead>
            <tbody>${gf.map(g => `<tr><td>${monLink(g.species_key, g.species)}</td><td><a href="#location/${g.map}">${esc(g.map_name)}</a></td><td>${esc(g.method)}</td></tr>`).join("")}</tbody>
          </table></div>
          ${gf.length < G.gifts.length ? spoilerBanner("Postgame gifts and Legendary encounters") : ""}
        </section>
        <section class="section"><h2>In-game trades</h2>
          <div class="panel table-wrap"><table>
            <thead><tr><th>Where</th><th>Who</th><th>You give</th><th>You get</th><th>Held item</th></tr></thead>
            <tbody>${G.trades.filter(tr => !hidden(tr)).map(tr => `<tr>
              <td><a href="#location/${tr.parent_map}">${esc(tr.map_name)}</a></td><td>${esc(tr.ot_name)}</td>
              <td>${tr.request_species ? monLink(tr.request_species, tr.request_name) : esc(tr.request_name)}</td>
              <td>${monLink(tr.receive_species, tr.receive_name)}${tr.nickname ? ` <small>named ${esc(tr.nickname)}</small>` : ""}</td>
              <td>${tr.held_item_name ? esc(tr.held_item_name) : ""}</td></tr>`).join("")}</tbody>
          </table></div>
        </section>`;
    } else if (sub === "evo") {
      const evoItems = {};
      for (const sp of G.species) {
        if (hidden(sp)) continue;
        for (const ev of (sp.evolutions || [])) {
          if (!ev.item || ev.item === "ITEM_POKE_BALL" || ev.supported === false) continue;
          const to = speciesByKey[ev.to];
          if (to && hidden(to)) continue;
          (evoItems[ev.item] = evoItems[ev.item] || []).push({ from: sp, to: ev.to, toName: to ? to.name : ev.to, method: ev.method });
        }
      }
      const itemName = (id) => { const it = G.items.find(i => i.item === id); if (it) return it.name; for (const sh of G.shops) { const st = sh.stock.find(x => x.id === id); if (st) return st.name; } for (const sp of G.species) { const h = (sp.wild_held || []).find(x => x.id === id); if (h) return h.name; } return id.replace(/^ITEM_/, "").toLowerCase().replace(/_/g, " ").replace(/\b\w/g, c => c.toUpperCase()); };
      const ids = Object.keys(evoItems).sort((a, b) => itemName(a).localeCompare(itemName(b)));
      const sources = (id) => {
        const out = [];
        for (const sh of G.shops) { if (hidden(sh)) continue; const st = sh.stock.find(x => x.id === id); if (st) out.push(`<a href="#location/${sh.parent_map}">${esc(sh.name)}</a> <small>₽${st.price.toLocaleString()}</small>`); }
        for (const it of G.items) { if (it.item !== id || hidden(it)) continue; out.push(`<a href="#location/${it.parent_map}">${esc(it.map_name)}</a> <small>${esc(it.kind === "NPC Gift / Reward" ? "gift" : it.kind === "Hidden Item" ? "hidden" : "on the ground")}</small>`); }
        for (const t of (G.trades || [])) { if (t.held_item !== id || hidden(t)) continue; out.push(`<a href="#location/${t.parent_map}">${esc(t.map_name)}</a> <small>held by ${esc(t.ot_name ? t.ot_name + "'s " : "")}${esc(t.receive_name)} in a trade</small>`); }
        for (const sp of G.species) {
          if (hidden(sp) || !(sp.locations || []).length) continue;
          for (const h of (sp.wild_held || [])) if (h.id === id) out.push(`${monLink(sp.key, sp.name)} <small>wild ones sometimes hold it${h.chance === "rare" ? " (rare)" : ""}</small>`);
        }
        return out;
      };
      const anyHidden = (id) => G.shops.some(sh => hidden(sh) && sh.stock.some(x => x.id === id)) || G.items.some(it => it.item === id && hidden(it)) || (G.trades || []).some(t => t.held_item === id && hidden(t)) || G.species.some(sp => hidden(sp) && (sp.wild_held || []).some(h => h.id === id));
      body = `<p class="lede" style="margin:0 0 10px">Every item that makes a Pokémon evolve, which Pokémon use it, and where to get it.</p>
        <div class="panel table-wrap"><table>
          <thead><tr><th>Item</th><th>Evolves</th><th>Where to get it</th></tr></thead>
          <tbody>${ids.map(id => { const src = sources(id); return `<tr><td><b>${esc(itemName(id))}</b></td>
            <td>${evoItems[id].map(e => `${monLink(e.from.key, e.from.name)} → ${monLink(e.to, e.toName)}${/^use an? /.test(e.method) ? "" : ` <small>${esc(e.method)}</small>`}`).join("<br>")}</td>
            <td>${src.length ? src.join("<br>") : `<span class="muted">${anyHidden(id) ? "Later in the game" : "Not found in Meridian"}</span>`}</td></tr>`; }).join("")}</tbody>
        </table></div>`;
    } else if (sub === "services") {
      const sv = (G.services || []).filter(x => !hidden(x));
      body = `<p class="lede" style="margin:0 0 10px">People who teach, remove or restore moves, raise your Pokémon, or rename them.</p>
        <div class="panel table-wrap"><table>
          <thead><tr><th>Service</th><th>Where</th><th>What it does</th></tr></thead>
          <tbody>${sv.map(x => `<tr><td><b>${esc(x.kind)}</b></td><td><a href="#location/${x.parent_map}">${esc(x.map_name)}</a></td><td>${esc(x.description)}</td></tr>`).join("") || `<tr><td colspan="3" class="empty">No services yet at this point.</td></tr>`}</tbody>
        </table></div>
        ${sv.length < (G.services || []).length ? spoilerBanner("Later services") : ""}`;
    } else if (sub === "daily") {
      body = `<div class="panel table-wrap"><table>
        <thead><tr><th>Event</th><th>Where</th><th>What happens</th></tr></thead>
        <tbody>${G.daily_events.filter(d => !hidden(d)).map(d => `<tr><td><b>${esc(d.title)}</b></td><td><a href="#location/${d.map}">${esc(d.map_name)}</a></td><td>${esc(d.description)}</td></tr>`).join("")}</tbody>
      </table></div>`;
    }

    app.innerHTML = `
      <header class="page-head frame">
        <h1>Items and TMs</h1>
        <p class="lede">Where to buy, find or be given every item, TM and gift Pokémon.</p>
      </header>
      <nav class="tabs">${tabs.map(([k, lbl]) => `<a class="tab ${sub === k ? "active" : ""}" href="#items/${k}">${esc(lbl)}</a>`).join("")}</nav>
      ${body}
    `;
    if (after) after();
  }

  // ---------------------------------------------------------------------
  // Types & levels
  // ---------------------------------------------------------------------
  let chartFilter = { curveCat: "all", atk: "", def: "", eff: "", t1: "Water", t2: "" };
  function renderCharts() {
    setTitle("Types and levels");
    const types = G.type_chart.types;
    const allCurve = G.level_curve.filter(c => !hidden(c));
    const normCat = c => (c === "Gym Leader" || c === "Rival" || c === "Story Boss" || c === "Postgame") ? c : "League";
    const present = new Set(allCurve.map(c => normCat(c.category)));
    const catColor = { "Gym Leader": "#2D69B0", "Rival": "#C9861A", "Story Boss": "#7B4FB8", "League": "#B8402F", "Postgame": "#C2457F" };
    const curveCats = [["all", "Everything"], ["Gym Leader", "Gym Leaders"], ["Rival", "Rival"], ["Story Boss", "Story bosses"], ["League", "League"], ["Postgame", "Postgame"]].filter(([k]) => k === "all" || present.has(k));
    if (chartFilter.curveCat !== "all" && !present.has(chartFilter.curveCat)) chartFilter.curveCat = "all";
    const opt = (sel, v, lbl) => `<option value="${v}" ${sel === v ? "selected" : ""}>${lbl}</option>`;

    app.innerHTML = `
      <header class="page-head frame">
        <h1>Types and levels</h1>
        <p class="lede">Check what hits a Pokémon hard, read the full Gen 9 type chart, and see how strong each big battle is.</p>
      </header>

      <section class="section" style="margin-top:0"><h2>Team planner <small>pick up to six Pokémon</small></h2>
        <div class="team-picks" id="team-picks"></div>
        <div id="team-out"></div>
      </section>

      <section class="section"><h2>Matchup checker</h2>
        <div class="calc">
          <div class="panel">
            <label class="field">First type <select id="calc-t1">${types.map(t => opt(chartFilter.t1, t, t)).join("")}</select></label>
            <label class="field">Second type <select id="calc-t2">${opt(chartFilter.t2, "", "None")}${types.map(t => opt(chartFilter.t2, t, t)).join("")}</select></label>
            <p class="muted" style="margin:0;font-size:0.88rem">Shows how much damage a Pokémon of these types takes from each attacking type.</p>
          </div>
          <div id="calc-out"></div>
        </div>
      </section>

      <section class="section"><h2>Type chart <small>attacker on the left, defender along the top</small></h2>
        <div class="filters">
          <select id="tc-atk" aria-label="Attacking type">${opt(chartFilter.atk, "", "Every attacker")}${types.map(t => opt(chartFilter.atk, t, `${t} attacking`)).join("")}</select>
          <select id="tc-def" aria-label="Defending type">${opt(chartFilter.def, "", "Every defender")}${types.map(t => opt(chartFilter.def, t, `${t} defending`)).join("")}</select>
          <select id="tc-eff" aria-label="Matchup">
            ${opt(chartFilter.eff, "", "Every matchup")}${opt(chartFilter.eff, "2", "Super effective (2×)")}${opt(chartFilter.eff, "0.5", "Not very effective (½×)")}${opt(chartFilter.eff, "0", "No effect (0×)")}
          </select>
          <button type="button" class="btn ghost small" id="tc-reset">Clear</button>
        </div>
        <div class="table-wrap" id="tc-wrap"></div>
      </section>

      <section class="section"><h2>Natures <small>which stat each nature raises and lowers</small></h2>${natureTable()}</section>

      <section class="section"><h2>Level curve <small>strongest Pokémon in each big battle</small></h2>
        <div class="tabs" id="curve-filters">${curveCats.map(([k, lbl]) => `<button type="button" class="tab ${chartFilter.curveCat === k ? "active" : ""}" data-cat="${esc(k)}">${esc(lbl)}</button>`).join("")}</div>
        <div class="chart-legend">${Object.entries(catColor).filter(([k]) => present.has(k)).map(([k, c]) => `<span class="legend-item"><i class="dot" style="background:${c}"></i> ${esc(k)}</span>`).join("")}</div>
        <div class="panel chart-scroll" id="curve-wrap"></div>
        ${!showSpoilers ? `<p class="muted" style="margin-top:10px">Turn on spoilers to add the League and postgame.</p>` : ""}
      </section>
    `;

    // Team planner: shared weaknesses and resistances, plus types the team's own types can't hit hard.
    let team;
    try { team = JSON.parse(store.get("meridian_team", "[]")); } catch (e) { team = []; }
    team = Array.from({ length: 6 }, (_, i) => team[i] || "");
    const pickable = G.species.filter(x => !hidden(x)).sort((a, b) => a.name.localeCompare(b.name));
    document.getElementById("team-picks").innerHTML = team.map((k, i) => `<div class="team-slot">
        ${k && speciesByKey[k] ? spriteImg(k, "sprite-sm") : `<span class="team-empty">${i + 1}</span>`}
        <select data-slot="${i}" aria-label="Team slot ${i + 1}">
          <option value="">Empty</option>${pickable.map(x => `<option value="${x.key}" ${x.key === k ? "selected" : ""}>${esc(x.name)}</option>`).join("")}
        </select></div>`).join("");
    const drawTeam = () => {
      const mons = team.filter(k => speciesByKey[k]).map(k => speciesByKey[k]);
      const out = document.getElementById("team-out");
      if (!mons.length) { out.innerHTML = `<p class="muted">Choose Pokémon above to see where your team is weak.</p>`; return; }
      const defs = mons.map(m => computeDefenses(m.types));
      const rows = types.map(t => {
        const weak = defs.filter(d => d[t] > 1).length, resist = defs.filter(d => d[t] < 1 && d[t] > 0).length, immune = defs.filter(d => d[t] === 0).length;
        return { t, weak, resist, immune, bad: weak >= 2 && weak > resist + immune };
      });
      const stab = [...new Set(mons.flatMap(m => m.types))];
      const unhit = types.filter(def => !stab.some(atk => G.type_chart.matrix[atk][def] > 1));
      out.innerHTML = `<div class="table-wrap"><table class="team-table"><thead><tr><th>Attacking type</th><th class="num">Weak</th><th class="num">Resist</th><th class="num">Immune</th></tr></thead>
        <tbody>${rows.map(r => `<tr class="${r.bad ? "warn" : ""}"><td>${typePill(r.t)}</td><td class="num">${r.weak || ""}</td><td class="num">${r.resist || ""}</td><td class="num">${r.immune || ""}</td></tr>`).join("")}</tbody></table></div>
        ${rows.some(r => r.bad) ? `<p class="note"><b>Watch out:</b> highlighted rows hit two or more of your Pokémon hard, and not enough of the team stands up to them.</p>` : `<p class="note">No attacking type hits two or more of your team hard without something to switch into.</p>`}
        <p><b>Types your team's own types can't hit hard:</b> ${unhit.length ? unhit.map(typePill).join("") : "none, nice coverage."}</p>
        <p class="muted" style="font-size:0.88rem">This uses each Pokémon's types. Moves of other types can fill the gaps.</p>`;
    };
    document.getElementById("team-picks").addEventListener("change", (e) => {
      const sel = e.target.closest("select[data-slot]");
      if (!sel) return;
      team[Number(sel.dataset.slot)] = sel.value;
      store.set("meridian_team", JSON.stringify(team));
      renderCharts();
    });
    drawTeam();

    const drawCalc = () => {
      const t1 = chartFilter.t1, t2 = chartFilter.t2;
      const ts = t2 && t2 !== t1 ? [t1, t2] : [t1];
      document.getElementById("calc-out").innerHTML = `<div style="margin-bottom:10px">${ts.map(typePill).join("")}</div>` + matchupList(ts);
    };
    const drawTypeTable = () => {
      const atkRows = chartFilter.atk ? [chartFilter.atk] : types;
      const defCols = chartFilter.def ? [chartFilter.def] : types;
      const effWant = chartFilter.eff === "" ? null : Number(chartFilter.eff);
      document.getElementById("tc-wrap").innerHTML = `<table class="tc-table">
        <thead><tr><th></th>${defCols.map(t => `<th title="${t}"><span class="type-pill type-${t}">${t.slice(0, 3)}</span></th>`).join("")}</tr></thead>
        <tbody>${atkRows.map(atk => `<tr><th>${typePill(atk)}</th>${defCols.map(def => {
          const m = G.type_chart.matrix[atk][def];
          const cls = m === 0 ? "eff-0" : m === 0.5 ? "eff-05" : m === 2 ? "eff-2" : "";
          const lbl = m === 0 ? "0" : m === 0.5 ? "½" : m === 2 ? "2" : "";
          const dim = effWant !== null && m !== effWant ? " tc-dim" : "";
          const hi = (chartFilter.atk && chartFilter.def) || (effWant !== null && m === effWant) ? " tc-hi" : "";
          return `<td class="${cls}${dim}${hi}" title="${atk} on ${def}: ${m}×">${lbl}</td>`;
        }).join("")}</tr>`).join("")}</tbody></table>`;
    };
    const drawCurve = () => {
      const cat = chartFilter.curveCat;
      const curve = allCurve.filter(c => cat === "all" || normCat(c.category) === cat);
      const wrap = document.getElementById("curve-wrap");
      if (!curve.length) { wrap.innerHTML = `<p class="empty">No battles in this group.</p>`; return; }
      const maxLv = Math.max(60, ...curve.map(c => c.level)) + 4;
      const W = Math.max(640, Math.min(980, curve.length * 46 + 90));
      const H = 320, padL = 46, padR = 24, padT = 22, padB = 90;
      const plotW = W - padL - padR, plotH = H - padT - padB;
      const pts = curve.map((c, i) => ({ ...c, x: padL + (curve.length > 1 ? (i / (curve.length - 1)) * plotW : plotW / 2), y: padT + plotH - (c.level / maxLv) * plotH }));
      wrap.innerHTML = `<svg viewBox="0 0 ${W} ${H}" class="chart-svg" role="img" aria-label="Level curve">
        ${[10, 20, 30, 40, 50, 60, 70].filter(v => v <= maxLv).map(v => {
          const y = padT + plotH - (v / maxLv) * plotH;
          return `<line x1="${padL}" y1="${y}" x2="${W - padR}" y2="${y}" style="stroke:var(--line)" />
            <text x="${padL - 8}" y="${y + 4}" text-anchor="end" font-size="11" style="fill:var(--muted)">Lv. ${v}</text>`;
        }).join("")}
        <polyline fill="none" style="stroke:var(--ink)" stroke-width="2.5" stroke-linejoin="round" points="${pts.map(p => `${p.x.toFixed(1)},${p.y.toFixed(1)}`).join(" ")}" />
        ${pts.map(p => `<g>
          <circle cx="${p.x}" cy="${p.y}" r="6" fill="${catColor[normCat(p.category)]}" style="stroke:var(--paper)" stroke-width="2"><title>${esc(p.label)}: Lv. ${p.level}</title></circle>
          <text x="${p.x}" y="${p.y - 11}" text-anchor="middle" font-size="11" font-weight="700" style="fill:var(--text)">${p.level}</text>
          <text x="${p.x}" y="${H - padB + 16}" text-anchor="end" font-size="10.5" style="fill:var(--muted)" transform="rotate(-38 ${p.x} ${H - padB + 16})">${esc(p.label)}</text>
        </g>`).join("")}
      </svg>`;
    };

    document.getElementById("calc-t1").addEventListener("change", e => { chartFilter.t1 = e.target.value; drawCalc(); });
    document.getElementById("calc-t2").addEventListener("change", e => { chartFilter.t2 = e.target.value; drawCalc(); });
    document.getElementById("tc-atk").addEventListener("change", e => { chartFilter.atk = e.target.value; drawTypeTable(); });
    document.getElementById("tc-def").addEventListener("change", e => { chartFilter.def = e.target.value; drawTypeTable(); });
    document.getElementById("tc-eff").addEventListener("change", e => { chartFilter.eff = e.target.value; drawTypeTable(); });
    document.getElementById("tc-reset").addEventListener("click", () => {
      chartFilter.atk = chartFilter.def = chartFilter.eff = "";
      ["tc-atk", "tc-def", "tc-eff"].forEach(id => { document.getElementById(id).value = ""; });
      drawTypeTable();
    });
    document.querySelectorAll("#curve-filters .tab").forEach(b => b.addEventListener("click", () => {
      chartFilter.curveCat = b.dataset.cat;
      document.querySelectorAll("#curve-filters .tab").forEach(x => x.classList.toggle("active", x === b));
      drawCurve();
    }));
    drawCalc(); drawTypeTable(); drawCurve();
  }

  // ---------------------------------------------------------------------
  // Checklist
  // ---------------------------------------------------------------------
  let ckFilter = { status: "", q: "" };
  function renderChecklist() {
    setTitle("Dex checklist");
    const regional = G.species.filter(s => s.dex && (!hidden(s))).sort((a, b) => a.dex - b.dex);
    app.innerHTML = `
      <header class="page-head frame">
        <h1>Dex checklist</h1>
        <p class="lede">Tick off each Pokémon as you catch it. Your list stays in this browser on this computer.</p>
      </header>
      <div class="progress"><div class="progress-bar"><div class="progress-fill" id="ck-fill"></div></div><b id="ck-num"></b></div>
      <div class="filters">
        <input id="ck-q" type="search" placeholder="Pokémon or how to get it" value="${esc(ckFilter.q)}" aria-label="Filter checklist" />
        <select id="ck-status" aria-label="Show">
          <option value="">Everything</option>
          <option value="uncaught" ${ckFilter.status === "uncaught" ? "selected" : ""}>Still to catch</option>
          <option value="caught" ${ckFilter.status === "caught" ? "selected" : ""}>Caught</option>
        </select>
        <button class="btn ghost small" type="button" id="ck-export">Save a backup file</button>
        <button class="btn ghost small" type="button" id="ck-reset">Clear all ticks</button>
      </div>
      <div class="panel table-wrap"><table>
        <thead><tr><th>Caught</th><th>#</th><th>Pokémon</th><th>Available with</th><th>How to get it</th></tr></thead>
        <tbody id="ck-body"></tbody>
      </table></div>
    `;
    const progress = () => {
      const done = regional.filter(s => caughtSet.has(s.key)).length;
      const pct = regional.length ? Math.round(done / regional.length * 100) : 0;
      document.getElementById("ck-fill").style.width = pct + "%";
      document.getElementById("ck-num").textContent = `${done} / ${regional.length}`;
    };
    function draw() {
      const q = ckFilter.q.trim().toLowerCase();
      const rows = regional.filter(s => {
        const got = caughtSet.has(s.key);
        if (ckFilter.status === "caught" && !got) return false;
        if (ckFilter.status === "uncaught" && got) return false;
        if (q && !s.name.toLowerCase().includes(q) && !(s.availability && s.availability.how.toLowerCase().includes(q))) return false;
        return true;
      });
      document.getElementById("ck-body").innerHTML = rows.map(s => `
        <tr class="${caughtSet.has(s.key) ? "got" : ""}">
          <td><input type="checkbox" class="ck-box" data-key="${s.key}" aria-label="Caught ${esc(s.name)}" ${caughtSet.has(s.key) ? "checked" : ""} /></td>
          <td class="muted">${dexNo(s)}</td>
          <td>${monLink(s.key, s.name)}</td>
          <td style="min-width:170px;font-size:0.88rem">${s.availability ? esc(s.availability.stage) : ""}</td>
          <td style="font-size:0.88rem">${s.availability ? esc(s.availability.how) : ""}</td>
        </tr>`).join("") || `<tr><td colspan="5" class="empty">Nothing here yet.</td></tr>`;
      document.querySelectorAll(".ck-box").forEach(cb => cb.addEventListener("change", () => {
        if (cb.checked) caughtSet.add(cb.dataset.key); else caughtSet.delete(cb.dataset.key);
        saveCaught();
        cb.closest("tr").classList.toggle("got", cb.checked);
        progress();
      }));
      progress();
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
      if (confirm("Clear every tick from your checklist?")) { caughtSet.clear(); saveCaught(); draw(); }
    });
    draw();
  }

  // ---------------------------------------------------------------------
  // Router
  // ---------------------------------------------------------------------
  function renderRoute(scroll = true) {
    const raw = (location.hash || "#home").slice(1);
    const [path, query] = raw.split("?");
    const params = new URLSearchParams(query || "");
    const [route, param] = path.split("/").map(decodeURIComponent);
    document.querySelectorAll("#main-nav a").forEach(a => {
      const tab = a.dataset.tab;
      const active = tab === route || (tab === "pokedex" && route === "pokemon") || (tab === "locations" && route === "location") || (tab === "home" && !["differences", "pokedex", "pokemon", "locations", "location", "bosses", "items", "charts", "checklist"].includes(route));
      a.classList.toggle("active", active);
      if (active) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current");
    });
    setMenu(false);
    if (scroll) window.scrollTo(0, 0);
    if (route === "differences") renderDifferences();
    else if (route === "pokedex") renderPokedex();
    else if (route === "pokemon") renderPokemon(param);
    else if (route === "locations") renderLocations();
    else if (route === "location") renderLocation(param, params);
    else if (route === "bosses") renderBosses(param || "gyms", params);
    else if (route === "items") renderItems(param || "find", params);
    else if (route === "charts") renderCharts();
    else if (route === "checklist") renderChecklist();
    else renderHome();
  }

  // Scroll memory: a link click opens the new page at the top, and Back or Forward
  // returns to where you were on that page.
  const scrollMem = (() => { try { return JSON.parse(sessionStorage.getItem("meridian_scroll") || "{}"); } catch (e) { return {}; } })();
  let restoringScroll = false;
  let freshTarget = null;
  let curHash = location.hash || "#home";
  let saveTimer = 0;
  function saveScroll() {
    scrollMem[curHash] = window.scrollY;
    try { sessionStorage.setItem("meridian_scroll", JSON.stringify(scrollMem)); } catch (e) { /* private mode */ }
  }
  window.addEventListener("scroll", () => { if (restoringScroll) return; clearTimeout(saveTimer); saveTimer = setTimeout(saveScroll, 120); }, { passive: true });
  document.addEventListener("click", (e) => {
    const a = e.target.closest && e.target.closest('a[href^="#"]');
    if (a && e.button === 0 && !e.metaKey && !e.ctrlKey && !e.shiftKey) { saveScroll(); freshTarget = a.getAttribute("href"); }
  }, true);
  if ("scrollRestoration" in history) history.scrollRestoration = "manual";
  function restoreScroll(y) {
    restoringScroll = true;
    const go = () => window.scrollTo(0, y);
    go();
    requestAnimationFrame(go);
    setTimeout(() => { go(); restoringScroll = false; }, 80);
  }
  window.addEventListener("hashchange", () => {
    const newHash = location.hash || "#home";
    const fresh = freshTarget === newHash;
    freshTarget = null;
    if (!restoringScroll) saveScroll();
    const saved = scrollMem[newHash];
    curHash = newHash;
    if (fresh || typeof saved !== "number") { renderRoute(true); return; }
    restoringScroll = true;
    renderRoute(false);
    restoreScroll(saved);
  });
  const firstSaved = scrollMem[curHash];
  if (typeof firstSaved === "number") { restoringScroll = true; renderRoute(false); restoreScroll(firstSaved); }
  else renderRoute(true);
})();
"""


def _undash(s: str) -> str:
    """The guide never shows em or en dashes (Vic, 2026-12-05). Rewrite them in plain words."""
    s = re.sub(r"(\d)\s?[–—]\s?(\d)", r"\1 to \2", s)
    s = re.sub(r"\b(Clay Ridges|Postgame) [–—] ", r"\1: ", s)
    s = s.replace("Pokémon Meridian — Player's Guide", "Pokémon Meridian Player's Guide")
    s = re.sub(r"\s+[–—]\s+", ", ", s)
    return s.replace("—", ", ").replace("–", " to ")


def undash_data(x):
    if isinstance(x, str):
        return _undash(x)
    if isinstance(x, list):
        return [undash_data(v) for v in x]
    if isinstance(x, dict):
        return {k: undash_data(v) for k, v in x.items()}
    return x


def write_site(data: dict, out_dir: Path) -> None:
    data = undash_data(data)
    out_dir.mkdir(parents=True, exist_ok=True)
    data_dir = out_dir / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    # Emit a JS bundle so file:// works with no CORS errors in every browser.
    payload = "window.MERIDIAN_GUIDE = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n"
    (data_dir / "guide_data.js").write_text(payload, encoding="utf-8")
    # Also emit pretty JSON for automated verification and tooling.
    (data_dir / "guide_data.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    fonts_out = out_dir / "assets" / "fonts"
    fonts_out.mkdir(parents=True, exist_ok=True)
    for font in FONT_DIR.iterdir():
        if font.suffix in {".ttf", ".txt"}:
            shutil.copy2(font, fonts_out / font.name)

    (out_dir / "index.html").write_text(INDEX_HTML, encoding="utf-8")
    (out_dir / "style.css").write_text(STYLE_CSS, encoding="utf-8")
    (out_dir / "app.js").write_text(APP_JS, encoding="utf-8")
