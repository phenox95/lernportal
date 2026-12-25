// Rechnet fuer jede Art 30 Jahre ohne sie: node tools/nahrungsnetz-modell/pruefen.js
const s = require('fs').readFileSync(require('path').join(__dirname, '../../werkzeuge/nahrungsnetz/nahrungsnetz.js'), 'utf8');
const m = new Function(s.slice(s.indexOf('var A = ['), s.indexOf('/* --- Zeichnen')) +
  'return function (k) { start(); if (k) { weg[k] = true; N[k] = 0; } for (var i = 0; i < 3000; i++) schritt(.01); return N; };')();
console.log('Start im Gleichgewicht:', Object.values(m()).every(x => Math.abs(x - 100) < .1));
for (const k of Object.keys(m())) console.log(('ohne ' + k).padEnd(20), Object.entries(m(k)).filter(([q, x]) => q !== k && (x > 125 || x < 80)).map(([q, x]) => q + ' ' + Math.round(x)).join(', '));
