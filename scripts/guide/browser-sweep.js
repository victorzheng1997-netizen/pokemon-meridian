// Browser sweep of the built Player's Guide (Vic, 2026-12-06).
// Opens every page the guide links to and reports dead links ("isn't in this guide"),
// missing trainer anchors, broken images, "undefined"/"NaN"/"null" text, dashes and
// console errors. Exits 1 when it finds anything.
//
// Needs playwright-core (any recent version) and a Chromium build:
//   mkdir -p <scratch>/pw && cd <scratch>/pw && npm install playwright-core@1.57.0
//   NODE_PATH=<scratch>/pw/node_modules node scripts/guide/browser-sweep.js <guide dir> [spoilers-on|spoilers-off] [badges]
// Run it twice: spoilers-on with no badge limit, then spoilers-off with a badge count (for example 3).
const { chromium } = require('playwright-core');
(async () => {
  const guideDir = require('path').resolve(process.argv[2]);
  const spoilers = process.argv[3] === 'spoilers-off' ? '0' : '1';
  const progress = process.argv[4] || '';
  const base = 'file://' + guideDir + '/index.html';
  const b = await chromium.launch({ executablePath: process.env.CHROME || (process.env.HOME + '/Library/Caches/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-mac-arm64/chrome-headless-shell'), args: ['--allow-file-access-from-files'] });
  const ctx = await b.newContext({ viewport: { width: 1100, height: 900 } });
  // spoilers on + no progress limit so every page renders
  await ctx.addInitScript(([s, pr]) => { try { localStorage.setItem('meridian_spoilers', s); localStorage.setItem('meridian_progress', pr); } catch (e) {} }, [spoilers, progress]);
  const p = await ctx.newPage();
  let errs = []; p.on('pageerror', e => errs.push('pageerror ' + String(e))); p.on('console', m => { if (m.type() === 'error') errs.push('console ' + m.text()); });
  p.on('requestfailed', r => errs.push('reqfail ' + r.url().replace(base.replace('index.html', ''), '')));
  await p.goto(base + '#home'); await p.waitForTimeout(500);
  const seen = new Set(), queue = ['#home', '#pokedex', '#locations', '#bosses/gyms', '#items', '#charts', '#checklist', '#differences'];
  const problems = []; const linkFrom = {};
  // clicks on tabs/buttons inside a page that reveal hidden links are not followed; we read all anchors in DOM
  while (queue.length) {
    const h = queue.shift(); if (seen.has(h)) continue; seen.add(h);
    errs = [];
    await p.evaluate(x => { location.hash = x; }, h);
    await p.waitForTimeout(60);
    const r = await p.evaluate(() => {
      const app = document.getElementById('app');
      const txt = app.innerText;
      const empty = [...app.querySelectorAll('.empty')].map(e => e.innerText.trim());
      const links = [...document.querySelectorAll('#app a[href^="#"]')].map(a => a.getAttribute('href'));
      const bad = [];
      if (/\bundefined\b|\bNaN\b|\bnull\b|\[object Object\]/.test(txt)) bad.push('bad-token: ' + (txt.match(/.{0,40}(\bundefined\b|\bNaN\b|\bnull\b|\[object Object\]).{0,30}/) || [''])[0]);
      if (/[–—]/.test(txt)) bad.push('dash: ' + (txt.match(/.{0,30}[–—].{0,20}/) || [''])[0]);
      const imgs = [...app.querySelectorAll('img')].filter(i => i.complete && i.naturalWidth === 0).map(i => i.getAttribute('src'));
      const noSrc = [...app.querySelectorAll('img')].filter(i => !i.getAttribute('src')).length;
      const t = new URLSearchParams((location.hash.split('?')[1]) || '').get('t');
      if (t && !document.getElementById('tr-' + t)) bad.push('missing trainer anchor ' + t);
      // buttons that scroll to ids
      const dataTo = [...app.querySelectorAll('[data-to]')].map(e => e.dataset.to).filter(id => !document.getElementById(id));
      if (dataTo.length) bad.push('data-to missing: ' + dataTo.slice(0, 3).join(','));
      return { empty, links, bad, imgs, noSrc, len: txt.length };
    });
    if (r.len < 20) problems.push([h, 'near-empty page']);
    for (const e of r.empty) if (/isn't in this guide|Nothing here yet/.test(e)) problems.push([h, 'empty: ' + e, 'from ' + (linkFrom[h] || '?')]);
    for (const x of r.bad) problems.push([h, x, 'from ' + (linkFrom[h] || '?')]);
    if (r.imgs.length) problems.push([h, 'broken img: ' + r.imgs.slice(0, 3).join(',')]);
    if (r.noSrc) problems.push([h, 'img without src x' + r.noSrc]);
    for (const e of errs) problems.push([h, e]);
    for (const l of r.links) { if (!seen.has(l)) { if (!linkFrom[l]) linkFrom[l] = h; queue.push(l); } }
  }
  console.log(JSON.stringify({ pages: seen.size, problems }, null, 1));
  await b.close();
  process.exit(problems.length ? 1 : 0);
})();
