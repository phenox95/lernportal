/* Prüft alle Präsentationen und Seiten auf verschobene Texte:
   - Wörter, die mitten im Wort umbrechen (ohne Bindestrich, ohne Silbentrennung)
   - Textteile, die rechts oder unten aus der Folie ragen
   Aufruf im Repo-Stamm:  node tools/umbruch-pruefen.js [pfad-filter]   (Playwright mit Chromium)
   Bilder der Fundstellen landen in /tmp/umbruch-pruefen/. Exit-Code 1 bei Funden.
   Hintergrund: docs/praesentationen.md, Abschnitt „Bewegung“ (Klassen-Kollision lp-teil, 07.12.2026). */
const fs = require('fs'), path = require('path'), http = require('http');
const { chromium } = require('playwright');
const root = path.resolve(__dirname, '..'), aus = '/tmp/umbruch-pruefen';
const filter = process.argv[2] || '';
const TYP = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf' };

function seiten(dir, liste = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (e.name.startsWith('.') || e.name === 'node_modules' || e.name === 'lehrkraft') continue;
    const p = path.join(dir, e.name);
    if (e.isDirectory()) seiten(p, liste);
    else if (e.name.endsWith('.html')) liste.push(path.relative(root, p).split(path.sep).join('/'));
  }
  return liste;
}

/* läuft im Browser */
function pruefe(scope, folie) {
  const funde = [], erlaubt = /[-­‐‑–\/.]/;
  const w = document.createTreeWalker(scope, NodeFilter.SHOW_TEXT);
  let n;
  while ((n = w.nextNode())) {
    const el = n.parentElement;
    if (!el || el.closest('script,style,svg,noscript,[hidden],.lsg-box,.lz-box,details:not([open])>:not(summary)')) continue;
    if (/:\/\/|www\./.test(n.data)) continue;                       // Adressen dürfen umbrechen
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || cs.hyphens === 'auto') continue; // Silbentrennung setzt einen Strich
    const re = /[A-Za-zÄÖÜäöüß­-]{2,}/g;
    let m;
    while ((m = re.exec(n.data))) {
      const r = document.createRange();
      r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length);
      const rs = [...r.getClientRects()].filter(x => x.width > 0);
      if (rs.length < 2 || new Set(rs.map(x => Math.round(x.top))).size < 2) continue;
      let vor = null, vorI = 0, bruch = false;
      for (let i = 0; i < m[0].length; i++) {
        const c = document.createRange();
        c.setStart(n, m.index + i); c.setEnd(n, m.index + i + 1);
        const crs = [...c.getClientRects()], cr = crs[crs.length - 1]; // letzte Box: am Trennstrich liefert Chrome zwei
        if (!cr) continue;
        const top = Math.round(cr.top);
        if (vor !== null && Math.abs(top - vor) > 3 && !erlaubt.test(m[0].slice(vorI, i))) bruch = true; // weiches Trennzeichen hat oft keine eigene Box
        vor = top; vorI = i;
      }
      if (bruch) funde.push('Wortbruch: „' + m[0].replace(/­/g, '') + '“');
    }
  }
  if (folie) {
    const sr = scope.getBoundingClientRect();
    for (const e of scope.querySelectorAll('*')) {
      if (e.children.length || !e.textContent.trim() || e.closest('[hidden],.lsg-box,.lz-box,svg,details:not([open])>:not(summary)')) continue;
      const r = e.getBoundingClientRect();
      if (r.width && r.height && (r.right > sr.right + 4 || r.bottom > sr.bottom + 4))
        funde.push('ragt aus der Folie: „' + e.textContent.trim().slice(0, 40) + '“');
    }
  }
  return funde;
}

(async () => {
  const server = http.createServer((req, res) => {
    let p = decodeURIComponent(req.url.split(/[?#]/)[0]);
    if (p.endsWith('/')) p += 'index.html';
    const f = path.join(root, p);
    if (!f.startsWith(root) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end(); }
    res.writeHead(200, { 'Content-Type': TYP[path.extname(f).toLowerCase()] || 'application/octet-stream' });
    fs.createReadStream(f).pipe(res);
  });
  await new Promise(r => server.listen(0, '127.0.0.1', r));
  const base = `http://127.0.0.1:${server.address().port}/`;
  fs.mkdirSync(aus, { recursive: true });
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 }, reducedMotion: 'reduce' });
  const liste = seiten(root).filter(p => p.includes(filter));
  let anzahl = 0;
  for (const pfad of liste) {
    const p = await ctx.newPage();
    try {
      await p.goto(base + pfad, { waitUntil: 'load', timeout: 30000 });
      await p.evaluate(() => document.fonts.ready);
      await p.waitForTimeout(300);
      const z = await p.evaluate(() => document.querySelectorAll('#stage .slide').length);
      const ziele = z ? [...Array(z).keys()] : [null];
      for (const i of ziele) {
        const funde = await p.evaluate(([i, src]) => {
          const f = eval('(' + src + ')');
          if (i === null) return f(document.body, false);
          const sl = [...document.querySelectorAll('#stage .slide')];
          sl.forEach((s, j) => s.classList.toggle('on', j === i));
          return f(sl[i], true);
        }, [i, pruefe.toString()]);
        if (!funde.length) continue;
        anzahl++;
        const name = pfad.replace(/\//g, '__') + (i === null ? '' : '__' + (i + 1)) + '.png';
        if (i === null) await p.screenshot({ path: path.join(aus, name), fullPage: true });
        else await p.locator('#stage .slide.on').screenshot({ path: path.join(aus, name) });
        console.log(pfad + (i === null ? '' : ' #' + (i + 1)) + '\n  ' + [...new Set(funde)].slice(0, 6).join('\n  '));
      }
    } catch (e) { if (!/navigation/.test(String(e))) console.log(pfad + '\n  nicht prüfbar: ' + String(e).split('\n')[0]); } // Weiterleitungsseiten überspringen
    await p.close();
  }
  await b.close(); server.close();
  console.log(`\n${liste.length} Seiten geprüft, ${anzahl} mit Funden.` + (anzahl ? ` Bilder: ${aus}` : ''));
  process.exit(anzahl ? 1 : 0);
})();
