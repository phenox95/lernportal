// Prueft die eigene Vorausberechnung ohne Seite: node tools/bevoelkerung-modell/pruefen.js
const fs = require('fs'), path = require('path'), W = path.join(__dirname, '../..');
const src = fs.readFileSync(W + '/werkzeuge/bevoelkerung/bevoelkerung.js', 'utf8');
const kern = src.slice(src.indexOf('  var D = null'), src.indexOf('  function stand('));
const M = new Function('daten', kern + `
  D = daten;
  return function (l, k, z) { land = l; var r = raten(); grundKinder = r.b * 7; kinder = k || grundKinder; zuwanderung = z || 0; rechne();
    return { b: grundKinder, ende: r.ende * 7, alt: r.s.F.slice(-2), menge: eigen.reihen.map(function (q) { return (summe(q.M) + summe(q.F)) / 1000; }) }; };
`)(JSON.parse(fs.readFileSync(W + '/daten/bevoelkerung.json', 'utf8')));
const D = JSON.parse(fs.readFileSync(W + '/daten/bevoelkerung.json', 'utf8'));
for (const l of D.laender) {
  const r = M(l), un = t => ['M', 'F'].reduce((s, x) => s + D.daten[l][x].reduce((a, g) => a + g[t], 0), 0) / 1000;
  console.log(l.padEnd(12), 'Kinder', r.b.toFixed(2), '->', r.ende.toFixed(2), '| 2050 eigen', r.menge[6].toFixed(0), 'UN', un(20).toFixed(0), '| 2100 eigen', r.menge[16].toFixed(0), 'UN', un(30).toFixed(0));
}
for (const k of [1.6, 1.8, 1.9, 2.0, 2.1]) console.log('Deutschland 2100 mit', k, 'Kindern:', M('Deutschland', k).menge[16].toFixed(1), 'Mio.');
for (const z of [100, 200]) console.log('Deutschland 2100 mit', z, '000 mehr je Jahr:', M('Deutschland', 1.6, z).menge[16].toFixed(1), 'Mio.');
