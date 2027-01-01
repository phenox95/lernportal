// Prueft das Modell ohne Seite: baut die Rechenteile aus der Datei nach
const fs=require('fs');
let src=fs.readFileSync(require('path').join(__dirname, '../../werkzeuge/hochwasser/hochwasser.js'),'utf8');
// Rechenteil herausschneiden (bis "---------- Zeichnen")
let kern=src.split('/* ---------- Zeichnen')[0].replace(/^[\s\S]*?var STD =/,'var STD =');
const f=new Function('var SPREE_LAUF=null;'+kern+`
  var aus={};
  this.setze=function(r,s,t,w){regen=r;siegel=s;talsperre=t;spreewald=w;rechne();};
  this.spitze=spitze; this.stand=stand; this.PEGEL=PEGEL; this.STD=STD;
`);
const M=new f();
function zeig(titel,r,s,t,w){
  M.setze(r,s,t,w);
  let z=titel.padEnd(40);
  for(const p of M.PEGEL){const sp=M.spitze(p.id);z+=` | ${p.id} ${sp.q.toFixed(0)} m3/s Tag ${(sp.t/24+1).toFixed(1)} (${M.stand(p.id,sp.t).toFixed(2)} m)`;}
  console.log(z);
}
zeig('Grundfall 60 mm, 10% versiegelt',60,10,17,1);
zeig('wenig Regen 20 mm',20,10,17,1);
zeig('Starkregen 120 mm',120,10,17,1);
zeig('120 mm, 40% versiegelt',120,40,17,1);
zeig('120 mm, Talsperre leer (38)',120,10,38,1);
zeig('120 mm, Talsperre voll (0)',120,10,0,1);
zeig('120 mm, Spreewald Umfluter',120,10,17,0);
zeig('120 mm, 40% + Umfluter + keine TS',120,40,0,0);
