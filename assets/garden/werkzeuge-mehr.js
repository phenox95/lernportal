/* Garden (Portal-Fassung aus Entwurf 5, geschrieben von tools/garden-uebernehmen.py): zweite Runde der Labor-Nachbauten (Vorlagen in labor/ im echten Portal).
   Bausteine: Familiensprachen, Karteikasten, Quellenblatt. Werkzeuge: Kreuzungsquadrat, Mikroskop, Maßstab, Weltzeit.
   Jedes Werkzeug startet nur, wenn seine Elemente da sind. Gespeichert wird nur auf diesem Gerät. ES5 für alte Tafeln. */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg";
  var main = document.querySelector("[data-werkzeug]");
  if (!main) return;
  var SCHLUESSEL = "garden-werkzeug-" + main.getAttribute("data-werkzeug");
  function $(id) { return document.getElementById(id); }
  function lesen() { try { return JSON.parse(localStorage.getItem(SCHLUESSEL)) || {}; } catch (x) { return {}; } }
  function speichern(f) { try { var s = lesen(); f(s); localStorage.setItem(SCHLUESSEL, JSON.stringify(s)); } catch (x) {} }
  function el(name, at, txt) { var x = document.createElementNS(NS, name); for (var k in at) x.setAttribute(k, at[k]); if (txt != null) x.textContent = txt; return x; }
  function leeren(x) { while (x.firstChild) x.removeChild(x.firstChild); }
  function komma(x, n) { var f = Math.pow(10, n || 0); return String(Math.round(x * f) / f).replace(".", ","); }
  function tausend(x) { return String(Math.round(x)).replace(/\B(?=(\d{3})+(?!\d))/g, " "); }
  function knopf(text, kl) { var b = document.createElement("button"); b.type = "button"; b.className = kl || "knopf"; b.textContent = text; return b; }
  function gruppeWahl(gruppe, cb) {
    var bs = gruppe.querySelectorAll("button");
    [].forEach.call(bs, function (b) {
      b.addEventListener("click", function () { [].forEach.call(bs, function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); }); cb(b); });
      if (!b.hasAttribute("aria-pressed")) b.setAttribute("aria-pressed", "false");
    });
  }
  function gedrueckt(gruppe) { return gruppe.querySelector('[aria-pressed="true"]'); }
  function kopieren(text, b, ok) {
    function nein() { b.textContent = "Bitte selbst markieren und kopieren"; }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(function () { b.textContent = ok || "Kopiert"; }, nein); else nein();
  }

  /* Stimmen: nur lokale Stimmen des Geräts (wie bausteine.js) */
  var stimmen = [];
  function stimmenLaden() { if (window.speechSynthesis) stimmen = speechSynthesis.getVoices() || []; }
  if (window.speechSynthesis) { stimmenLaden(); if (speechSynthesis.addEventListener) speechSynthesis.addEventListener("voiceschanged", stimmenLaden); }
  function stimme(lang) { for (var i = 0; i < stimmen.length; i++) if (stimmen[i].localService && stimmen[i].lang.toLowerCase().indexOf(lang) === 0) return stimmen[i]; return null; }
  function sagen(text, lang) {
    var v = stimme(lang); if (!v) return;
    speechSynthesis.cancel(); var u = new SpeechSynthesisUtterance(text); u.voice = v; u.lang = v.lang; u.rate = 0.9; speechSynthesis.speak(u);
  }

  /* ================= 1 Begriffe in Familiensprachen ================= */
  (function () {
    var tb = $("sp-zeilen"), D = window.BEGRIFFE_SPRACHEN; if (!tb || !D) return;
    var wahl = $("sp-sprache"), suche = $("sp-suche"), kopf = $("sp-kopf");
    $("sp-leiste").hidden = false;
    Object.keys(D.sprachen).forEach(function (k) { var o = document.createElement("option"); o.value = k; o.textContent = D.sprachen[k]; wahl.appendChild(o); });
    var s0 = lesen(); if (s0.sprache && D.sprachen[s0.sprache]) wahl.value = s0.sprache;
    function zeichnen() {
      var l = wahl.value, q = suche.value.trim().toLowerCase(), eigen = (lesen().eigen || {})[l] || {}, rtl = l === "ar" || l === "fa";
      kopf.textContent = D.sprachen[l]; leeren(tb);
      D.begriffe.forEach(function (b) {
        if (q && b.de.toLowerCase().indexOf(q) < 0 && (b[l] || "").toLowerCase().indexOf(q) < 0) return;
        var tr = document.createElement("tr");
        var a = document.createElement("th"); a.scope = "row"; a.textContent = b.de;
        var c = document.createElement("td"); c.lang = l; if (rtl) c.dir = "rtl"; c.className = "sp-fremd"; c.textContent = b[l] || "–";
        var m = document.createElement("td"); var inp = document.createElement("input"); inp.type = "text"; inp.className = "sp-eigen"; inp.lang = l; if (rtl) inp.dir = "rtl";
        inp.setAttribute("aria-label", "Mein Wort für " + b.de); inp.value = eigen[b.de] || "";
        inp.addEventListener("input", function () { speichern(function (s) { s.eigen = s.eigen || {}; s.eigen[l] = s.eigen[l] || {}; s.eigen[l][b.de] = inp.value; }); });
        m.appendChild(inp);
        var v = document.createElement("td"); v.className = "sp-vor";
        if (stimme("de")) { var k1 = knopf("Deutsch"); k1.setAttribute("aria-label", b.de + " auf Deutsch vorlesen"); k1.addEventListener("click", function () { sagen(b.de, "de"); }); v.appendChild(k1); }
        if (b[l] && stimme(l)) { var k2 = knopf(D.sprachen[l]); k2.setAttribute("aria-label", b[l] + " vorlesen"); k2.addEventListener("click", function () { sagen(b[l], l); }); v.appendChild(k2); }
        tr.appendChild(a); tr.appendChild(c); tr.appendChild(m); tr.appendChild(v); tb.appendChild(tr);
      });
      if (!tb.firstChild) tb.innerHTML = '<tr><td colspan="4">Kein Begriff gefunden.</td></tr>';
      $("sp-stimme").textContent = stimme(l) ? "" : "Dieses Gerät hat keine Stimme für " + D.sprachen[l] + ". Deshalb gibt es dafür keinen Vorlesen-Knopf.";
    }
    wahl.addEventListener("change", function () { speichern(function (s) { s.sprache = wahl.value; }); zeichnen(); });
    suche.addEventListener("input", zeichnen);
    zeichnen();
    setTimeout(zeichnen, 800); /* Stimmen kommen auf manchen Geräten später */
  })();

  /* ================= 2 Karteikasten (Leitner) ================= */
  (function () {
    var karte = $("kk-karte"), D = window.STUNDEN_BEGRIFFE; if (!karte || !D || !D.length) return;
    var wahl = $("kk-stunde"), faecher = $("kk-faecher"), stand = $("kk-stand"), INT = [0, 1, 3, 7, 14], K = null, akt = null, st = {}, KEY = "";
    $("kk-leiste").hidden = false;
    var gruppe = null, og = null;
    D.forEach(function (s, i) {
      var g = s.fach + ", Klasse " + s.klasse + ": " + s.reihe;
      if (g !== gruppe) { og = document.createElement("optgroup"); og.label = g; wahl.appendChild(og); gruppe = g; }
      var o = document.createElement("option"); o.value = s.id; o.textContent = s.titel + " (" + s.paare.length + ")"; og.appendChild(o);
    });
    var h = (location.hash || "").replace("#", ""), letzte = lesen().stunde;
    if (h && D.some(function (s) { return s.id === h; })) wahl.value = h; else if (letzte && D.some(function (s) { return s.id === letzte; })) wahl.value = letzte;
    function heute() { var d = new Date(); return Math.floor((d.getTime() - d.getTimezoneOffset() * 60000) / 86400000); }
    function laden() { try { st = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (x) { st = {}; } }
    function sichern() { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (x) {} }
    function fach(p) { return st[p[0]] || { b: 0, f: heute() }; }
    function zaehlen() {
      var n = [0, 0, 0, 0, 0, 0]; K.paare.forEach(function (p) { n[fach(p).b]++; });
      var namen = ["Neu", "Fach 1", "Fach 2", "Fach 3", "Fach 4", "Gelernt"], wieder = ["", "morgen", "in 3 Tagen", "in 7 Tagen", "in 14 Tagen", ""];
      faecher.innerHTML = namen.map(function (nm, i) {
        var hoehe = Math.min(100, n[i] / Math.max(1, K.paare.length) * 100);
        return '<li class="kk-fach' + (i === 5 ? " fertig" : "") + '"><span class="kk-stapel"><span style="height:' + hoehe + '%"></span></span><b>' + n[i] + '</b><span>' + nm + '</span>' + (wieder[i] ? '<span class="klein neben">' + wieder[i] + '</span>' : "") + '</li>';
      }).join("");
    }
    function knoepfe(auf, ja) { $("kk-auf").disabled = !auf; $("kk-ja").disabled = $("kk-nein").disabled = !ja; }
    function naechste() {
      zaehlen();
      var t = heute(), faellig = K.paare.filter(function (p) { var f = fach(p); return f.b < 5 && f.f <= t; });
      if (!faellig.length) {
        akt = null; knoepfe(false, false); karte.className = "kk-karte fertig";
        var nx = null; K.paare.forEach(function (p) { var f = st[p[0]]; if (f && f.b < 5 && (nx === null || f.f < nx)) nx = f.f; });
        karte.innerHTML = "<p><b>Für heute geschafft.</b></p>";
        stand.textContent = nx ? "Die nächste Karte kommt in " + Math.max(1, nx - t) + (nx - t === 1 ? " Tag." : " Tagen.") : "Du hast alle Begriffe gelernt.";
        return;
      }
      akt = faellig[Math.floor(Math.random() * faellig.length)];
      karte.className = "kk-karte"; karte.innerHTML = '<p class="kk-vorn"></p><p class="klein neben">Erkläre den Begriff. Dann dreh die Karte um.</p>';
      karte.querySelector(".kk-vorn").textContent = akt[0];
      knoepfe(true, false);
      stand.textContent = faellig.length === 1 ? "Heute ist noch 1 Karte dran." : "Heute sind noch " + faellig.length + " Karten dran.";
    }
    $("kk-auf").addEventListener("click", function () {
      if (!akt) return; karte.className = "kk-karte hinten";
      karte.innerHTML = '<p class="kk-wort"></p><p class="kk-erkl"></p>'; karte.querySelector(".kk-wort").textContent = akt[0]; karte.querySelector(".kk-erkl").textContent = akt[1];
      knoepfe(false, true); $("kk-ja").focus();
    });
    function bewerten(ok) {
      var f = fach(akt);
      if (ok) { f.b = Math.min(5, Math.max(1, f.b) + 1); f.f = heute() + (INT[Math.min(4, f.b - 1)] || 14); } else { f.b = 1; f.f = heute() + 1; }
      st[akt[0]] = f; sichern(); naechste();
    }
    $("kk-ja").addEventListener("click", function () { bewerten(true); });
    $("kk-nein").addEventListener("click", function () { bewerten(false); });
    $("kk-leeren").addEventListener("click", function () { st = {}; sichern(); naechste(); });
    $("kk-ics").addEventListener("click", function () {
      var t = heute(), nx = null; K.paare.forEach(function (p) { var f = st[p[0]]; if (f && f.b < 5 && (nx === null || f.f < nx)) nx = f.f; }); if (nx === null || nx <= t) nx = t + 1;
      var d = new Date(nx * 86400000), ds = d.getUTCFullYear() + ("0" + (d.getUTCMonth() + 1)).slice(-2) + ("0" + d.getUTCDate()).slice(-2);
      var ics = "BEGIN:VCALENDAR\r\nVERSION:2.0\r\nPRODID:-//Lernportal//Karteikasten//DE\r\nBEGIN:VEVENT\r\nUID:lp-" + K.id + "-" + ds + "\r\nDTSTAMP:" + ds + "T000000Z\r\nDTSTART;VALUE=DATE:" + ds + "\r\nSUMMARY:Begriffe wiederholen (" + K.titel + ")\r\nEND:VEVENT\r\nEND:VCALENDAR\r\n";
      var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([ics], { type: "text/calendar" })); a.download = "karteikasten.ics"; document.body.appendChild(a); a.click(); document.body.removeChild(a);
    });
    function start() {
      K = null; D.forEach(function (s) { if (s.id === wahl.value) K = s; }); if (!K) K = D[0];
      KEY = "garden-kk:" + K.id; laden(); speichern(function (s) { s.stunde = K.id; }); naechste();
    }
    wahl.addEventListener("change", start);
    start();
  })();

  /* ================= 3 Quellenblatt ================= */
  (function () {
    var aus = $("qb-aus"); if (!aus) return;
    var L = [["CC0 1.0 (gemeinfrei)", "https://creativecommons.org/publicdomain/zero/1.0/deed.de"], ["CC BY 4.0", "https://creativecommons.org/licenses/by/4.0/deed.de"],
      ["CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/deed.de"], ["CC BY-NC 4.0", "https://creativecommons.org/licenses/by-nc/4.0/deed.de"],
      ["CC BY-ND 4.0", "https://creativecommons.org/licenses/by-nd/4.0/deed.de"], ["Datenlizenz Deutschland, Namensnennung 2.0", "https://www.govdata.de/dl-de/by-2-0"]];
    var li = $("qb-li");
    L.forEach(function (l, i) { var o = document.createElement("option"); o.value = String(i); o.textContent = l[0]; li.appendChild(o); });
    var s0 = lesen(); li.value = s0.lizenz != null ? String(s0.lizenz) : "1";
    function wert(id, ersatz) { var v = $(id).value.trim(); return v || ersatz; }
    function bauen() {
      var l = L[+li.value], be = $("qb-be").value.trim();
      aus.textContent = "„" + wert("qb-ti", "Titel") + "“ von " + wert("qb-ur", "Urheberin oder Urheber") + ", Lizenz: " + l[0] + " (" + l[1] + "), Quelle: " + wert("qb-qu", "Link zur Seite") + (be ? ". Verändert: " + be + "." : ".");
    }
    ["qb-ti", "qb-ur", "qb-qu", "qb-be"].forEach(function (i) { $(i).addEventListener("input", bauen); });
    li.addEventListener("change", function () { speichern(function (s) { s.lizenz = +li.value; }); bauen(); });
    bauen();
    $("qb-kop").addEventListener("click", function () { kopieren(aus.textContent, $("qb-kop")); });
    var F = [["Ein Bild steht unter CC BY 4.0. Ich nenne Urheber, Lizenz und Quelle auf dem Plakat.", "ja", "Ja. CC BY erlaubt das, wenn du Urheber, Lizenz und Quelle nennst."],
      ["Ein Bild steht unter CC BY-SA 4.0. Ich schneide es zu und nenne alles.", "ja", "Ja, mit Bedingung: Dein zugeschnittenes Bild steht dann auch unter CC BY-SA. Schreib dazu, dass du es zugeschnitten hast."],
      ["Ein Bild steht unter CC BY-ND 4.0. Ich schneide es zu und male Pfeile hinein.", "nein", "Nein. ND heißt: nicht verändern. Zuschneiden und Pfeile sind Veränderungen. Nimm das Bild unverändert oder ein anderes Bild."],
      ["Ein Bild steht unter CC0. Ich verwende es ohne Namen.", "ja", "Ja. CC0 verlangt keinen Namen. Den Namen trotzdem zu nennen ist fair und hilft anderen."],
      ["Ich habe ein Bild über eine Bildersuche gefunden. Eine Lizenz steht nicht dabei.", "nein", "Nein. Ohne Lizenz darfst du es nicht verwenden. Suche die Lizenz auf der Seite, von der das Bild kommt, oder nimm ein anderes Bild."],
      ["Ein Bild steht unter CC BY-NC 4.0. Ich möchte es auf der öffentlichen Webseite der Schule zeigen.", "kommt", "Kommt darauf an. NC heißt: nicht kommerziell. Was das genau bedeutet, ist nicht immer klar. Frag im Zweifel deine Lehrkraft oder nimm ein anderes Bild."]];
    var liste = $("qb-faelle"), punkte = $("qb-punkte"), richtig = 0, getippt = 0;
    F.forEach(function (f) {
      var li2 = document.createElement("li"); li2.className = "qb-fall";
      var p = document.createElement("p"); p.textContent = f[0]; li2.appendChild(p);
      var g = document.createElement("div"); g.className = "qb-wahl"; g.setAttribute("role", "group"); g.setAttribute("aria-label", "Deine Entscheidung");
      var fb = document.createElement("p"); fb.className = "qb-antwort"; fb.setAttribute("aria-live", "polite");
      [["ja", "Ja"], ["nein", "Nein"], ["kommt", "Kommt darauf an"]].forEach(function (o) {
        var b = knopf(o[1], "f-thema"); b.setAttribute("aria-pressed", "false");
        b.addEventListener("click", function () {
          if (li2.getAttribute("data-fertig")) return;
          li2.setAttribute("data-fertig", "1"); getippt++; var ok = o[0] === f[1]; if (ok) richtig++;
          [].forEach.call(g.querySelectorAll("button"), function (x) { x.disabled = true; x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
          li2.className = "qb-fall " + (ok ? "ok" : "nein");
          fb.textContent = (ok ? "✓ Richtig. " : "✗ Nicht ganz. ") + f[2];
          punkte.textContent = "Richtig entschieden: " + richtig + " von " + getippt;
        });
        g.appendChild(b);
      });
      li2.appendChild(g); li2.appendChild(fb); liste.appendChild(li2);
    });
  })();

  /* ================= 4 Kreuzungsquadrat ================= */
  (function () {
    var q = $("kr-quadrat"); if (!q) return;
    var g1 = document.querySelector('[data-elter="1"]'), g2 = document.querySelector('[data-elter="2"]'), gn = document.querySelector("[data-n]").parentNode;
    var Z = [], offen = !!lesen().offen;
    function farbe(g) { return g.indexOf("B") >= 0 ? "schwarz" : "braun"; }
    function sortiert(a, b) { return a === b ? a + b : (a === "B" ? a + b : b + a); }
    function quadrat() {
      var a = gedrueckt(g1).getAttribute("data-g").split(""), b = gedrueckt(g2).getAttribute("data-g").split(""), h = "";
      Z = [];
      h += '<div role="row" class="kr-zeile"><span role="columnheader" class="kr-ecke"><span class="vh">Keimzellen</span></span><span role="columnheader" class="kr-k">' + b[0] + '</span><span role="columnheader" class="kr-k">' + b[1] + '</span></div>';
      for (var i = 0; i < 2; i++) {
        h += '<div role="row" class="kr-zeile"><span role="rowheader" class="kr-k">' + a[i] + '</span>';
        for (var j = 0; j < 2; j++) { var g = sortiert(a[i], b[j]); Z.push(g); h += '<span role="cell" class="kr-z ' + farbe(g) + '"><span class="kr-hund" aria-hidden="true"></span><b>' + g + '</b><span>' + farbe(g) + '</span></span>'; }
        h += "</div>";
      }
      q.innerHTML = h; q.className = "kr-quadrat" + (offen ? "" : " zu");
      var s = Z.filter(function (g) { return farbe(g) === "schwarz"; }).length;
      $("kr-erwartung").textContent = offen ? "Erwartung: " + s + " von 4 schwarz, " + (4 - s) + " von 4 braun. Das sind " + s * 25 + " % schwarz." : "Erst vermuten, dann aufdecken.";
      $("kr-auf").hidden = offen;
    }
    gruppeWahl(g1, quadrat); gruppeWahl(g2, quadrat); gruppeWahl(gn, function () {});
    $("kr-auf").addEventListener("click", function () { offen = true; speichern(function (s) { s.offen = true; }); quadrat(); });
    $("kr-wurf").addEventListener("click", function () {
      var n = +gedrueckt(gn).getAttribute("data-n"), c = 0, box = $("kr-welpen"), h = "";
      for (var i = 0; i < n; i++) { var g = Z[Math.floor(Math.random() * 4)], f = farbe(g); if (f === "schwarz") c++; h += '<span class="kr-welpe ' + f + '"></span>'; }
      box.className = "kr-welpen n" + n; box.innerHTML = h;
      var erw = Z.filter(function (g) { return farbe(g) === "schwarz"; }).length * 25;
      $("kr-wurf-text").textContent = "Gewürfelt: " + c + " schwarz und " + (n - c) + " braun von " + n + " Welpen. Das sind " + komma(c / n * 100, 0) + " % schwarz. Erwartet waren " + erw + " %.";
    });
    quadrat();
  })();

  /* ================= 5 Mikroskop-Foto vermessen ================= */
  (function () {
    var cv = $("mi-cv"); if (!cv || !cv.getContext) return;
    var g = cv.getContext("2d"), bild = null, modus = null, tmp = [], kal = null, mess = [], uebung = true;
    var PX_100 = 150; /* Übungsbild: 100 µm sind 150 Pixel */
    function zufall(s) { return function () { s = (s * 9301 + 49297) % 233280; return s / 233280; }; }
    function uebungsbild() {
      /* Zwiebelhaut, gezeichnet: lange Zellen in versetzten Reihen. Länge 220 bis 360 µm, Breite 50 bis 80 µm (typische Werte, Schätzung). */
      var c = document.createElement("canvas"); c.width = 960; c.height = 600; var x = c.getContext("2d"), r = zufall(11);
      x.fillStyle = "#E9EEDD"; x.fillRect(0, 0, 960, 600);
      var y = -20;
      while (y < 600) {
        var h = (50 + r() * 30) * PX_100 / 100, xx = -r() * 200;
        while (xx < 960) {
          var w = (220 + r() * 140) * PX_100 / 100;
          x.fillStyle = r() < 0.5 ? "#D9E3C6" : "#DFE7CF"; x.fillRect(xx, y, w, h);
          x.strokeStyle = "#5E7150"; x.lineWidth = 3; x.strokeRect(xx + 1.5, y + 1.5, w - 3, h - 3);
          x.fillStyle = "#8C7C52"; x.beginPath(); x.ellipse ? x.ellipse(xx + w * (0.3 + r() * 0.4), y + h / 2, 11, 8, 0, 0, 6.3) : x.arc(xx + w / 2, y + h / 2, 9, 0, 6.3); x.fill();
          xx += w;
        }
        y += h;
      }
      x.fillStyle = "rgba(243,245,233,0.92)"; x.fillRect(680, 540, 270, 44);
      x.fillStyle = "#072311"; x.fillRect(700, 566, PX_100, 8);
      x.font = "bold 20px Andika, sans-serif"; x.fillText("100 µm", 700 + PX_100 + 12, 577);
      var i = new Image(); i.onload = function () { bild = i; zeichnen(); }; i.src = c.toDataURL("image/png");
    }
    function abst(a, b) { return Math.sqrt((a.x - b.x) * (a.x - b.x) + (a.y - b.y) * (a.y - b.y)); }
    function linie(a, b, f, nr) {
      g.strokeStyle = "#FDFDF8"; g.lineWidth = 7; g.beginPath(); g.moveTo(a.x, a.y); g.lineTo(b.x, b.y); g.stroke();
      g.strokeStyle = f; g.lineWidth = 3.5; g.beginPath(); g.moveTo(a.x, a.y); g.lineTo(b.x, b.y); g.stroke();
      [a, b].forEach(function (p) { g.fillStyle = f; g.beginPath(); g.arc(p.x, p.y, 7, 0, 6.3); g.fill(); });
      if (nr) { var mx = (a.x + b.x) / 2 + 12, my = (a.y + b.y) / 2 - 12; g.fillStyle = "#FDFDF8"; g.beginPath(); g.arc(mx, my, 14, 0, 6.3); g.fill(); g.fillStyle = "#072311"; g.font = "bold 18px Andika, sans-serif"; g.textAlign = "center"; g.fillText(nr, mx, my + 6); g.textAlign = "start"; }
    }
    function zeichnen() {
      g.fillStyle = "#222"; g.fillRect(0, 0, cv.width, cv.height); if (bild) g.drawImage(bild, 0, 0, cv.width, cv.height);
      if (kal) linie(kal.a, kal.b, "#C2410C");
      mess.forEach(function (m, i) { linie(m.a, m.b, "#1F6A19", String(i + 1)); });
      tmp.forEach(function (p) { g.fillStyle = "#072311"; g.beginPath(); g.arc(p.x, p.y, 8, 0, 6.3); g.fill(); g.fillStyle = "#FDFDF8"; g.beginPath(); g.arc(p.x, p.y, 4, 0, 6.3); g.fill(); });
    }
    function tabelle() {
      var tb = $("mi-tabelle");
      if (!mess.length) { tb.innerHTML = '<tr><td colspan="2">noch keine Messung</td></tr>'; ["mi-mw", "mi-min", "mi-max"].forEach(function (i) { $(i).textContent = "noch offen"; }); return; }
      var w = mess.map(function (m) { return abst(m.a, m.b) * kal.f; });
      tb.innerHTML = w.map(function (x, i) { return "<tr><td>" + (i + 1) + "</td><td>" + komma(x, 0) + " µm</td></tr>"; }).join("");
      var s = 0; w.forEach(function (x) { s += x; });
      $("mi-mw").textContent = komma(s / w.length, 0) + " µm"; $("mi-min").textContent = komma(Math.min.apply(null, w), 0) + " µm"; $("mi-max").textContent = komma(Math.max.apply(null, w), 0) + " µm";
    }
    function setzen(m) { modus = m; tmp = []; $("mi-kal").setAttribute("aria-pressed", String(m === "kal")); $("mi-mess").setAttribute("aria-pressed", String(m === "mess")); }
    var status = $("mi-status");
    $("mi-kal").addEventListener("click", function () { setzen("kal"); status.textContent = "Maßstab: Tippe auf das eine Ende des Balkens."; });
    $("mi-mess").addEventListener("click", function () { if (!kal) { status.textContent = "Setze zuerst den Maßstab (Knopf 1)."; return; } setzen("mess"); status.textContent = "Messen: Tippe auf die Zellwand am linken Ende der Zelle."; });
    $("mi-loeschen").addEventListener("click", function () { kal = null; mess = []; tmp = []; setzen(null); zeichnen(); tabelle(); status.textContent = "Alle Punkte gelöscht. Beginne mit „1 Maßstab setzen“."; });
    $("mi-laenge").addEventListener("input", function () { if (kal) { var L = parseFloat(String(this.value).replace(",", ".")); if (L > 0) { kal.f = L / abst(kal.a, kal.b); tabelle(); } } });
    $("mi-foto").addEventListener("click", function () { $("mi-datei").click(); });
    $("mi-datei").addEventListener("change", function () {
      var f = this.files[0]; if (!f) return; var u = URL.createObjectURL(f), i = new Image();
      i.onload = function () { bild = i; uebung = false; cv.height = Math.round(cv.width * i.naturalHeight / i.naturalWidth); kal = null; mess = []; tmp = []; setzen(null); zeichnen(); tabelle();
        $("mi-bildtext").textContent = "Dein Foto. Es bleibt auf diesem Gerät."; status.textContent = "Foto geladen. Tippe auf „1 Maßstab setzen“ und markiere eine Strecke, deren Länge du kennst."; };
      i.src = u;
    });
    function pos(ev) { var r = cv.getBoundingClientRect(); return { x: (ev.clientX - r.left) / r.width * cv.width, y: (ev.clientY - r.top) / r.height * cv.height }; }
    cv.addEventListener("pointerdown", function (ev) {
      if (!modus || !bild) { status.textContent = "Wähle zuerst „1 Maßstab setzen“ oder „2 Zelle messen“."; return; }
      ev.preventDefault(); tmp.push(pos(ev));
      if (tmp.length === 2) {
        var a = tmp[0], b = tmp[1]; tmp = [];
        if (modus === "kal") {
          var L = parseFloat(String($("mi-laenge").value).replace(",", "."));
          if (!(L > 0)) { status.textContent = "Gib rechts eine Länge größer als 0 ein."; zeichnen(); return; }
          kal = { a: a, b: b, f: L / abst(a, b) }; setzen("mess");
          status.textContent = "Maßstab gesetzt. Jetzt misst du: Tippe auf die Zellwand am linken Ende der Zelle.";
        } else { mess.push({ a: a, b: b }); status.textContent = "Zelle " + mess.length + ": " + komma(abst(a, b) * kal.f, 0) + " µm. Tippe für die nächste Zelle."; }
        tabelle();
      } else status.textContent = "Jetzt das andere Ende.";
      zeichnen();
    });
    uebungsbild();
  })();

  /* ================= 6 Maßstab ================= */
  (function () {
    var r = $("ma-m"); if (!r) return;
    var M = [1000, 2000, 5000, 10000, 25000, 100000, 1000000];
    function text(cm) { var m = cm / 100; return m >= 1000 ? komma(m / 1000, m >= 10000 ? 0 : 1) + " km" : komma(m, m < 10 ? 1 : 0) + " m"; }
    function rechnen() {
      var m = M[+r.value], k = parseFloat(String($("ma-k").value).replace(",", "."));
      $("ma-m-w").textContent = tausend(m); r.setAttribute("aria-valuetext", "1 : " + tausend(m));
      $("ma-erg").innerHTML = k > 0 ? "<b>" + komma(k, 1) + " cm</b> auf der Karte sind <b>" + text(k * m) + "</b> in Wirklichkeit." : "Gib eine Strecke ein.";
      var svg = $("ma-leiste"); leeren(svg);
      var cm = 90, x0 = 20;
      for (var i = 0; i < 5; i++) {
        svg.appendChild(el("rect", { x: x0 + i * cm, y: 30, width: cm, height: 16, "class": i % 2 ? "ma-hell" : "ma-dunkel" }));
        svg.appendChild(el("text", { x: x0 + i * cm, y: 72, "class": "wz-g-achse stark", "text-anchor": "middle" }, i === 0 ? "0" : text(i * m)));
      }
      svg.appendChild(el("text", { x: x0 + 5 * cm, y: 72, "class": "wz-g-achse stark", "text-anchor": "middle" }, text(5 * m)));
      svg.appendChild(el("text", { x: x0, y: 20, "class": "wz-g-achse" }, "1 cm"));
      svg.appendChild(el("path", { d: "M" + x0 + " 24 H" + (x0 + cm), "class": "wz-g-achslinie" }));
      if (k > 0 && k <= 5) svg.appendChild(el("path", { d: "M" + x0 + " 92 H" + (x0 + k * cm), "class": "ma-strecke" }));
      if (k > 0) svg.appendChild(el("text", { x: x0, y: 112, "class": "wz-g-achse" }, k <= 5 ? "Deine Strecke: " + komma(k, 1) + " cm" : "Deine Strecke ist länger als die Leiste."));
    }
    r.addEventListener("input", rechnen); $("ma-k").addEventListener("input", rechnen); rechnen();
    var A = null, st = $("ma-status");
    function hav(p, q) { var R = 6371000, d = Math.PI / 180, a = Math.sin((q.lat - p.lat) * d / 2), b = Math.sin((q.lon - p.lon) * d / 2), x = a * a + Math.cos(p.lat * d) * Math.cos(q.lat * d) * b * b; return 2 * R * Math.asin(Math.sqrt(x)); }
    function ort(cb) {
      if (!navigator.geolocation) { st.textContent = "Dieses Gerät kann keinen Standort bestimmen."; return; }
      st.textContent = "Suche den Standort …";
      navigator.geolocation.getCurrentPosition(function (p) { cb({ lat: p.coords.latitude, lon: p.coords.longitude, acc: p.coords.accuracy }); },
        function () { st.textContent = "Kein Zugriff auf den Standort. Erlaube ihn im Browser oder miss nur mit Schritten."; }, { enableHighAccuracy: true, timeout: 15000, maximumAge: 0 });
    }
    $("ma-a").addEventListener("click", function () { ort(function (p) { A = p; $("ma-b").disabled = false; st.textContent = "Punkt A gesetzt (Ungenauigkeit etwa " + komma(p.acc, 0) + " m). Geh jetzt zu Punkt B und zähle deine Schritte."; }); });
    $("ma-b").addEventListener("click", function () { ort(function (p) { var d = hav(A, p); $("ma-d").textContent = komma(d, 0) + " m"; $("ma-u").textContent = "± " + komma(A.acc + p.acc, 0) + " m"; $("ma-s").textContent = "etwa " + komma(d / 0.7, 0); st.textContent = "Gemessen. Vergleiche mit deinen Schritten."; }); });
    $("ma-neu").addEventListener("click", function () { A = null; $("ma-b").disabled = true; ["ma-d", "ma-u", "ma-s"].forEach(function (i) { $(i).textContent = "noch offen"; }); st.textContent = "Zurückgesetzt."; });
  })();

  /* ================= 7 Weltzeit ================= */
  (function () {
    var karte = $("wt-karte"); if (!karte || !window.Intl) return;
    var O = [["Berlin", "Europe/Berlin", 13.4, 52.5], ["London", "Europe/London", -0.1, 51.5], ["Madrid", "Europe/Madrid", -3.7, 40.4], ["Kyjiw", "Europe/Kyiv", 30.5, 50.45],
      ["Istanbul", "Europe/Istanbul", 29.0, 41.0], ["Kairo", "Africa/Cairo", 31.2, 30.0], ["Teheran", "Asia/Tehran", 51.4, 35.7], ["Neu-Delhi", "Asia/Kolkata", 77.2, 28.6],
      ["Peking", "Asia/Shanghai", 116.4, 39.9], ["Tokio", "Asia/Tokyo", 139.7, 35.7], ["Sydney", "Australia/Sydney", 151.2, -33.9], ["Reykjavík", "Atlantic/Reykjavik", -21.9, 64.1],
      ["São Paulo", "America/Sao_Paulo", -46.6, -23.5], ["New York", "America/New_York", -74.0, 40.7], ["Los Angeles", "America/Los_Angeles", -118.2, 34.05]];
    function off(zone, t) {
      var o = {}; new Intl.DateTimeFormat("en-US", { timeZone: zone, hourCycle: "h23", year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit", second: "2-digit" })
        .formatToParts(new Date(t)).forEach(function (p) { o[p.type] = p.value; });
      return Math.round((Date.UTC(+o.year, +o.month - 1, +o.day, +o.hour % 24, +o.minute, +o.second) - Math.floor(t / 1000) * 1000) / 60000);
    }
    function zeitpunkt() {
      var d = $("wt-datum").value.split("-"), z = $("wt-zeit").value.split(":"); if (d.length < 3 || z.length < 2) return Date.now();
      var g = Date.UTC(+d[0], +d[1] - 1, +d[2], +z[0], +z[1]); var t = g - off("Europe/Berlin", g) * 60000; return g - off("Europe/Berlin", t) * 60000;
    }
    function utc(m) { var s = m < 0 ? "−" : "+", a = Math.abs(m), h = Math.floor(a / 60), mm = a % 60; return "UTC" + s + h + (mm ? ":" + ("0" + mm).slice(-2) : ""); }
    function sonne(t) {
      var d = new Date(t), start = Date.UTC(d.getUTCFullYear(), 0, 1), n = (t - start) / 86400000;
      var dekl = -23.44 * Math.cos(2 * Math.PI / 365 * (n + 10)), std = d.getUTCHours() + d.getUTCMinutes() / 60;
      return { dekl: dekl, lon: -(std - 12) * 15 };
    }
    function hell(s, lon, lat) { var r = Math.PI / 180; return Math.sin(lat * r) * Math.sin(s.dekl * r) + Math.cos(lat * r) * Math.cos(s.dekl * r) * Math.cos((lon - s.lon) * r) > 0; }
    function x(lon) { return (lon + 180) / 360 * 720; } function y(lat) { return (90 - lat) / 180 * 360; }
    function nacht(s) {
      var r = Math.PI / 180, dk = Math.abs(s.dekl) < 0.2 ? (s.dekl < 0 ? -0.2 : 0.2) : s.dekl, pkt = [];
      for (var lon = -180; lon <= 180; lon += 2) { var lat = Math.atan(-Math.cos((lon - s.lon) * r) / Math.tan(dk * r)) / r; pkt.push(x(lon).toFixed(1) + " " + y(lat).toFixed(1)); }
      var rand = dk > 0 ? 360 : 0;
      return "M0 " + rand + " L" + pkt.join(" L") + " L720 " + rand + " Z";
    }
    var orte = $("wt-orte"), RE = [13, 4, "start"], LI = [-13, 4, "end"], OB = [0, -13, "middle"], UN = [0, 22, "middle"];
    var NAMEN = [OB, LI, LI, RE, RE, UN, RE, UN, OB, RE, LI, OB, RE, RE, UN]; // Lage der Namen, Reihenfolge wie O
    O.forEach(function (o, i) {
      var g = el("g", { "class": "wt-ort", transform: "translate(" + x(o[2]).toFixed(1) + " " + y(o[3]).toFixed(1) + ")" });
      g.appendChild(el("circle", { r: 9 })); g.appendChild(el("text", { y: 4, "text-anchor": "middle" }, String(i + 1))); g.appendChild(el("title", {}, o[0]));
      var n = NAMEN[i]; g.appendChild(el("text", { "class": "wt-name", x: n[0], y: n[1], "text-anchor": n[2] }, o[0])); orte.appendChild(g);
    });
    function zeichnen() {
      var t = zeitpunkt(), s = sonne(t), h = "";
      $("wt-nacht").setAttribute("d", nacht(s));
      $("wt-sonne").setAttribute("transform", "translate(" + x(((s.lon + 540) % 360) - 180).toFixed(1) + " " + y(s.dekl).toFixed(1) + ")");
      O.forEach(function (o, i) {
        var u = new Intl.DateTimeFormat("de-DE", { timeZone: o[1], hour: "2-digit", minute: "2-digit" }).format(new Date(t));
        var tag = new Intl.DateTimeFormat("de-DE", { timeZone: o[1], weekday: "short", day: "2-digit", month: "2-digit" }).format(new Date(t));
        var m = off(o[1], t), erw = Math.round(o[2] / 15 * 2) / 2, diff = m / 60 - erw, licht = hell(s, o[2], o[3]);
        orte.childNodes[i].setAttribute("class", "wt-ort" + (licht ? "" : " nacht"));
        h += "<tr" + (o[0] === "Berlin" ? ' class="wt-heim"' : "") + '><th scope="row"><span class="wt-nr">' + (i + 1) + "</span>" + o[0] + "</th><td><b>" + u + "</b></td><td>" + tag + "</td><td>" + (licht ? "☀ Tag" : "☾ Nacht") +
          "</td><td>" + utc(m) + "</td><td>UTC" + (erw < 0 ? "−" : "+") + komma(Math.abs(erw), 1) + (Math.abs(diff) < 0.26 ? " ✓ passt" : " · " + (diff > 0 ? "+" : "−") + komma(Math.abs(diff), 1) + " h anders") + "</td></tr>";
      });
      $("wt-zeilen").innerHTML = h;
    }
    function setzen(datum, zeit) { $("wt-datum").value = datum; if (zeit) $("wt-zeit").value = zeit; zeichnen(); }
    function jetzt() { var p = new Intl.DateTimeFormat("sv-SE", { timeZone: "Europe/Berlin", year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit", hourCycle: "h23" }).format(new Date()).split(" "); setzen(p[0], p[1]); }
    var so = $("wt-sommer"), wi = $("wt-winter");
    function tasten(b) { so.setAttribute("aria-pressed", String(b === so)); wi.setAttribute("aria-pressed", String(b === wi)); }
    so.addEventListener("click", function () { tasten(so); setzen(new Date().getFullYear() + "-06-21"); });
    wi.addEventListener("click", function () { tasten(wi); setzen(new Date().getFullYear() + "-12-21"); });
    $("wt-jetzt").addEventListener("click", function () { tasten(null); jetzt(); });
    $("wt-datum").addEventListener("input", function () { tasten(null); zeichnen(); }); $("wt-zeit").addEventListener("input", zeichnen);
    jetzt();
  })();
})();
