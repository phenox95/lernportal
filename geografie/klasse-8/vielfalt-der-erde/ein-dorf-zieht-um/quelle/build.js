// Baut die Druck-PDFs der Stunde „Ein Dorf zieht um“ aus den HTML-Quellen in diesem Ordner (echter Text, Andika eingebettet).
// Nutzung: im Repository-Stamm "python3 -m http.server 8765" starten, dann hier "node build.js".
// Prüft dabei jede Seite auf Überlauf und bricht dann ab.
const { chromium } = require('playwright');
const path = require('path');
const BASIS = 'http://localhost:8765/geografie/klasse-8/vielfalt-der-erde/ein-dorf-zieht-um/';
const JOBS = [
  ['quelle/ab-ein-dorf-zieht-um.html', 'arbeitsblatt-ein-dorf-zieht-um.pdf'],
  ['quelle/ab-ein-dorf-zieht-um-basis.html', 'arbeitsblatt-ein-dorf-zieht-um-basis.pdf'],
  ['quelle/karten.html', 'karten-ein-dorf-zieht-um.pdf'],
];
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  let fehler = 0;
  for (const [q, z] of JOBS) {
    const r = await p.goto(BASIS + q);
    if (!r || !r.ok()) { console.log('fehlt', q); fehler++; continue; }
    await p.evaluate(() => document.fonts.ready);
    const ueber = await p.evaluate(() => [...document.querySelectorAll('.seite')].map((s, i) => ({ i: i + 1, ueber: s.scrollHeight - s.clientHeight })));
    for (const u of ueber) {
      if (u.ueber > 0) { fehler++; console.log('ÜBERLAUF', q, 'Seite', u.i, u.ueber + 'px'); }
      else console.log('ok', q, 'Seite', u.i);
    }
    await p.pdf({ path: path.join(__dirname, '..', z), format: 'A4', printBackground: true, preferCSSPageSize: true });
  }
  await b.close();
  process.exit(fehler ? 1 : 0);
})();
