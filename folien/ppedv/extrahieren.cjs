// Liest jede Folie im laufenden Slidev (npm run dev) in jedem Klick-Zustand aus.
// Aufruf: node ppedv/extrahieren.cjs folien.json  (Slidev muss auf Port 3030 laufen)
const { chromium } = require('playwright-chromium');
const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1280,height:720}});
  await p.goto('http://localhost:3030/1', {waitUntil:'networkidle'});
  await p.waitForTimeout(1000);
  const total = await p.evaluate(() => window.__slidev__.nav.total);
  const out = [];
  for (let n = 1; n <= total; n++) {
    await p.goto(`http://localhost:3030/${n}?clicks=0`, {waitUntil:'networkidle'});
    await p.waitForTimeout(400);
    const meta = await p.evaluate((n) => {
      const nav = window.__slidev__.nav; const s = nav.slides[n-1];
      const fm = s.meta?.slide?.frontmatter || {};
      return { n, clicksTotal: nav.clicksTotal, layout: fm.layout || 'default', fm, note: s.meta?.slide?.note || '' };
    }, n);
    const states = [];
    for (let k = 0; k <= meta.clicksTotal; k++) {
      if (k > 0) { await p.goto(`http://localhost:3030/${n}?clicks=${k}`, {waitUntil:'networkidle'}); await p.waitForTimeout(250); }
      const st = await p.evaluate((n) => {
        const page = document.querySelector(`.slidev-page-${n}`);
        const hidden = (el) => { for (let e = el; e && e !== page; e = e.parentElement) { if (e.classList && e.classList.contains('slidev-vclick-hidden')) return true; } return false; };
        const runs = (el) => { const r = []; const walk = (node, code) => { for (const c of node.childNodes) { if (c.nodeType === 3) { if (c.textContent) r.push({t: c.textContent, code}); } else if (c.nodeType === 1) { if (c.tagName === 'BR') r.push({t:'\n', code}); else walk(c, code || c.tagName === 'CODE'); } } }; walk(el, false); return r; };
        const pr = page.getBoundingClientRect();
        const h = page.querySelector('h1, h2');
        const svgs = [...page.querySelectorAll('svg.diagramm')].map((svg) => {
          const vb = svg.viewBox.baseVal; const br = svg.getBoundingClientRect();
          const els = [...svg.querySelectorAll('rect, text, line, path, polygon, circle, polyline')].filter(e => !e.closest('defs') && !e.closest('marker')).map((e) => {
            const cs = getComputedStyle(e); const a = {};
            for (const at of e.attributes) a[at.name] = at.value;
            return { tag: e.tagName, a, cls: e.getAttribute('class') || '', text: e.tagName === 'text' ? e.textContent : null,
              fill: cs.fill, stroke: cs.stroke, sw: cs.strokeWidth, dash: cs.strokeDasharray, fs: cs.fontSize, ff: cs.fontFamily, fw: cs.fontWeight, anchor: cs.textAnchor, op: cs.opacity,
              me: cs.markerEnd, ms: cs.markerStart, hid: hidden(e), ctm: (()=>{const m=e.getCTM(); const r=svg.getCTM(); return m && r ? [m.a/r.a, m.e/r.a - r.e/r.a, m.d/r.d, m.f/r.d - r.f/r.d] : null})() };
          });
          return { vb: [vb.x, vb.y, vb.width, vb.height], box: [br.x - pr.x, br.y - pr.y, br.width, br.height], els };
        });
        // html blocks outside svg
        const blocks = [...page.querySelectorAll('.karte, p, li, h3, pre')].filter(e => !e.closest('svg')).map(e => { const r = e.getBoundingClientRect(); return { tag: e.tagName, cls: e.className, runs: runs(e), box: [r.x-pr.x, r.y-pr.y, r.width, r.height], hid: hidden(e) }; });
        return { title: h ? runs(h) : null, titleTag: h?.tagName, svgs, blocks, pw: pr.width };
      }, n);
      states.push(st);
    }
    out.push({ ...meta, states });
    process.stderr.write(`${n} `);
  }
  fs.writeFileSync(process.argv[2], JSON.stringify(out));
  await b.close();
})();
