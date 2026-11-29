/* Erzeugt das Druck-Arbeitsblatt zu Gesundheit – Krankheit, Stunde 7 (Gesundheit vernetzen):
   biologie/klasse-9/gesundheit/vernetzen/arbeitsblatt.pdf
   Aufruf: node tools/gesund-vernetzen-arbeitsblatt.js   (Playwright mit Chromium, Andika in assets/fonts/)
   Layout: Andika 9 pt, Zeilenabstand 1,3, Rand 10 mm, nur Schwarz/Weiß/Grau. Bei Überlauf bricht das Skript ab. */
const fs=require('fs'),path=require('path');
const {chromium}=require('playwright');
const root=path.resolve(__dirname,'..'),out=path.join(root,'biologie/klasse-9/gesundheit/vernetzen/arbeitsblatt.pdf');
const font=f=>'file://'+path.join(root,'assets/fonts',f);
const lines=n=>Array.from({length:n},()=>'<div class="lin"></div>').join('');
const z=a=>a.map((t,i)=>`<div class="zl"><i>${(i+1)%5===0?i+1:''}</i><span>${t}</span></div>`).join('');
const kopf=r=>`<div class="kopf"><span>Biologie · Gesundheit – Krankheit</span><span>Name: ______________ Klasse: ____ ${r}</span></div>`;
const aufg=(nr,t,n,extra)=>`<div class="auf"><div class="ar"><span class="cb"></span><b>${nr}</b><span>${t}</span><span class="lv">${n}</span></div>${extra||''}</div>`;
const M1=['Mia (14) hat Grippe. Sie hat Fieber und Gliederschmerzen.', 'Sechs Personen in ihrer Klasse sind auch krank.', 'Mia ist nicht gegen Grippe geimpft.', 'Linh (14) hat Heuschnupfen. Sie niest und hat juckende Augen.', 'Das passiert nur draußen, wenn die Gräser blühen.', 'Ihr Vater hat auch Heuschnupfen.', 'Deniz (15) hat eine Erkältung. Er ist oft erkältet.', 'Er schläft seit Wochen nur 5 Stunden.', 'Vor Klassenarbeiten hat er Dauerstress.', 'Er hat Schnupfen und Halsschmerzen.', 'Jonas (13) hat Asthma. Nachts hustet er und pfeift beim Atmen.', 'In seinem Zimmer sind Schimmelflecken an der Wand.', 'Bei der Oma im Urlaub geht es ihm gut.'];
const m1=`<div class="mat"><div class="mk">M1 Vier Krankmeldungen</div>${z(M1)}<div class="qu">Quelle: eigene Fallbeispiele</div></div>`;
const tab=`<table class="erg"><tr><th></th><th>Erreger<br>(Infektion)</th><th>Immunsystem<br>überreagiert</th><th>Lebensweise<br>schwächt den Körper</th><th>Umwelt oder<br>Erbanlagen</th></tr>${['Mia','Linh','Deniz','Jonas'].map(n=>`<tr><td><b>${n}</b></td><td></td><td></td><td></td><td></td></tr>`).join('')}</table>`;
const knoten=['Gesundheit','Erreger','Infektion','Immunsystem','Impfung','Allergie','Lebensweise','Umwelt','Risiko'].map(t=>`<span class="kn">${t}</span>`).join('');
const seite1=`<div class="seite">${kopf('Niveau: ●●○')}<h1>Gesundheit vernetzen: Wodurch werden wir krank?</h1>
<div class="box"><b>Unsere Frage für heute:</b>${lines(2)}</div>
${m1}
${aufg('1','<b>Ordne</b> jeden Fall den möglichen Ursachen zu. Du darfst mehrere Kreuze setzen.','E',tab)}
${aufg('2','<b>Begründe</b> deine Zuordnung für Deniz und Jonas mit je einem Beleg aus M1 (Z. …).','F',lines(4))}
<div class="zwei"><div class="box"><b>Wortspeicher</b><br>Er-re-ger · In-fek-ti-on · Im-mun-sys-tem<br>Al-ler-gie · Le-bens-wei-se · Um-welt · Ri-si-ko</div><div class="box"><b>Satzbausteine</b><br>Bei … passt …, weil in Z. … steht, dass …<br>Bei … wirken zwei Ursachen zusammen: …</div></div></div>`;
const seite2=`<div class="seite">${kopf('Niveau: ●●○')}<h1>Unsere Lernlandkarte zur Reihe</h1>
${aufg('3','<b>Verbinde</b> die neun Begriffe mit mindestens 6 Pfeilen. <b>Beschrifte</b> jeden Pfeil mit einem Verb.','F',`<div class="karte">${knoten}</div>`)}
<div class="box"><b>Verben für die Pfeile:</b> löst aus · schützt vor · trainiert · wehrt ab · überreagiert auf · schwächt · erhöht · senkt<br><b>Beispiel:</b> Impfung → trainiert → Immunsystem</div>
${aufg('4','<b>Erkläre</b> mit deiner Karte, warum Deniz sich leichter ansteckt als eine ausgeschlafene Mitschülerin (Z. 7–10).','F',lines(4))}
${aufg('5','Zusatzaufgabe: <b>Beurteile</b> die Aussage „Wer gesund lebt, braucht keine Impfung.“ <b>Nutze</b> Mia (Z. 1–3) als Beleg und <b>schließe</b> mit einem Satz ab.','F–G',lines(4))}
<div class="qu" style="margin-top:2mm">Texte: eigene Darstellung</div></div>`;
const css=`@font-face{font-family:Andika;src:url(${font('andika-regular.woff2')}) format("woff2");font-weight:400}@font-face{font-family:Andika;src:url(${font('andika-bold.woff2')}) format("woff2");font-weight:700}
@page{size:A4 portrait;margin:0}*{box-sizing:border-box}html,body{margin:0;padding:0}
body{font-family:Andika,Verdana,Arial,sans-serif;color:#111;font-size:9pt;line-height:1.3;text-align:left;hyphens:manual;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.seite{width:210mm;height:296mm;padding:10mm;background:#fff;overflow:hidden;page-break-after:always}.seite:last-child{page-break-after:auto}
.kopf{display:flex;justify-content:space-between;border-bottom:1.5pt solid #111;padding-bottom:2mm;margin-bottom:3mm;font-weight:700}
h1{font-size:16pt;margin:0 0 2mm;line-height:1.15}.box{border:1.5pt solid #111;padding:2mm 3mm;margin:2mm 0;background:#efefef}
table{width:100%;border-collapse:collapse;margin:1mm 0 2mm}th,td{border:1pt solid #111;padding:.8mm 2mm;text-align:left;vertical-align:top}th{background:#efefef}
.erg td{height:9mm}.erg th:nth-child(n+2),.erg td:nth-child(n+2){width:34mm;text-align:center}
.mat{border:1pt solid #111;padding:2mm 3mm;margin:0 0 2.5mm}.mk{font-weight:700;margin-bottom:1mm}.zl{display:grid;grid-template-columns:6mm 1fr}.zl i{font-style:normal;font-size:8pt}.qu{font-size:8pt;margin-top:1mm}
.auf{margin:2mm 0}.ar{display:grid;grid-template-columns:5mm 6mm 1fr 10mm;gap:1mm}.cb{width:4mm;height:4mm;border:1pt solid #111;margin-top:.7mm}.lv{font-weight:700;text-align:right}
.lin{height:9mm;border-bottom:.7pt solid #777}.zwei{display:grid;grid-template-columns:1fr 1fr;gap:3mm}
.karte{height:112mm;border:1pt solid #111;margin-top:2mm;position:relative;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,1fr);padding:4mm;gap:6mm 14mm;align-items:center;justify-items:center}
.kn{border:1.5pt solid #111;border-radius:3mm;background:#fff;padding:1.5mm 3mm;font-weight:700;text-align:center}`;
(async()=>{
 const b=await chromium.launch(),p=await b.newPage();
 const f=path.join(__dirname,'.ab-vernetzen.html');fs.writeFileSync(f,`<!doctype html><meta charset="utf-8"><style>${css}</style>${seite1}${seite2}`);
 await p.goto('file://'+f);await p.evaluate(()=>document.fonts.ready);
 const rest=await p.evaluate(()=>[...document.querySelectorAll('.seite')].map(s=>{const k=[...s.children].pop().getBoundingClientRect().bottom;return Math.round(s.getBoundingClientRect().bottom-parseFloat(getComputedStyle(s).paddingBottom)-k)}));
 const fr=await p.evaluate(()=>[...document.querySelectorAll('.seite')].map(s=>s.clientHeight-s.scrollHeight));
 console.log('Rest je Seite (px, negativ = Überlauf):',rest.join(' '));
 if(fr.some(x=>x<0)||rest.some(x=>x<0)){console.error('Überlauf: Text kürzen oder Seite anlegen, nie Schrift verkleinern.');await b.close();process.exit(1)}
 await p.pdf({path:out,preferCSSPageSize:true,printBackground:true});fs.unlinkSync(f);await b.close();console.log('ok');
})();
