/* Kalender im Garden-Stil. Daten live aus kalender.json und projects.json.
   Gemerkt wird nur die gewählte Lerngruppe (localStorage). Nichts wird gesendet. ES5 für ältere Boards. */
(function () {
  var $ = function (id) { return document.getElementById(id); };
  /* Portal-Fassung: Daten live aus kalender.json und projects.json (wie bisher assets/js/kalender.js), nichts eingefroren */
  var ROOT = document.body.getAttribute("data-root") || "../";
  var sicher = function (p) { return typeof p === "string" && /^[a-z0-9][a-z0-9\-_\/]*\/$/i.test(p) && p.indexOf("..") < 0 ? p : ""; };
  function holen(u, fertig, fehler) {
    var x = new XMLHttpRequest();
    x.open("GET", ROOT + u);
    x.onload = function () {
      if (x.status < 200 || x.status >= 300) return fehler();
      var d; try { d = JSON.parse(x.responseText); } catch (e) { return fehler(); }
      fertig(d);
    };
    x.onerror = fehler;
    x.send();
  }
  function stundenTitel(t) {
    ["Die Zelle – ", "Gesundheit – Krankheit – ", "Der Hundezuchtverein – "].forEach(function (w) { if (t.indexOf(w) === 0) t = t.slice(w.length); });
    return t.replace(/ – /g, ": ").replace(/^Stunde \d+: /, "");
  }
  function laden(weiter) {
    var fehler = function () { var z = $("kal-naechste"); if (z) z.textContent = "Der Kalender konnte gerade nicht geladen werden. Lade die Seite später noch einmal."; };
    holen("kalender.json", function (kal) {
      holen("projects.json", function (proj) {
        proj = Object.prototype.toString.call(proj) === "[object Array]" ? proj : (proj.projects || []);
        var material = {};
        proj.forEach(function (p) {
          var pfad = sicher(p.path);
          if (!pfad) return;
          material[pfad] = { t: stundenTitel(p.title || ""), art: p.type || "", url: ROOT + pfad,
            lesen: /pr[äa]sentation/i.test(p.type || "") ? ROOT + pfad + "?ansicht=lesen" : "" };
        });
        weiter({ lerngruppen: kal.lerngruppen || [], eintraege: kal.eintraege || [], frei: kal.frei || [], material: material });
      }, fehler);
    }, fehler);
  }
  laden(function (daten) {
  var WT = ["Mo", "Di", "Mi", "Do", "Fr"];
  var WT_LANG = ["Sonntag", "Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag"];
  var MONAT = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"];
  var GK = "garden-kalender-gruppe";

  function neu(tag, klasse, text) { var e = document.createElement(tag); if (klasse) e.className = klasse; if (text !== undefined) e.textContent = text; return e; }
  function zwei(n) { return (n < 10 ? "0" : "") + n; }
  function iso(d) { return d.getFullYear() + "-" + zwei(d.getMonth() + 1) + "-" + zwei(d.getDate()); }
  function ausIso(s) { var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || ""); return m ? new Date(+m[1], +m[2] - 1, +m[3]) : null; }
  function langDatum(d) { return WT_LANG[d.getDay()] + ", " + d.getDate() + ". " + MONAT[d.getMonth()] + " " + d.getFullYear(); }
  function stundenText(st) { return st.length === 1 ? st[0] + ". Stunde" : st.join(". und ") + ". Stunde"; }
  function finde(a, f) { for (var i = 0; i < a.length; i++) if (f(a[i])) return a[i]; return null; }

  var heute = new Date(); heute.setHours(0, 0, 0, 0);
  var monat = new Date(heute.getFullYear(), heute.getMonth(), 1);
  var gewaehlt = iso(heute), gruppe = null;

  function freiAm(d) { var s = iso(d); return daten.frei.filter(function (f) { return f.von <= s && s <= f.bis; }); }
  function planAm(d) { return gruppe ? finde(gruppe.woche, function (w) { return w.tag === d.getDay(); }) : null; }
  function rhythmus(d) { return freiAm(d).length ? null : planAm(d); }
  function freiText(l) { var n = []; l.forEach(function (f) { if (n.indexOf(f.name) < 0) n.push(f.name); }); return n.join(", "); }
  function eintraegeAm(s) { return daten.eintraege.filter(function (e) { return gruppe && e.gruppe === gruppe.id && e.datum === s && e.datum <= iso(heute); }); }

  function karte(e, d) {
    var k = neu("article", "kal-g-karte");
    var w = rhythmus(d);
    k.appendChild(neu("p", "kal-g-datum", langDatum(d) + (w ? ", " + stundenText(w.stunden) : "")));
    (e.material || []).forEach(function (pfad) {
      var m = daten.material[pfad]; if (!m) return;
      var a = neu("a", "kal-g-titel", m.t); a.href = m.url;
      var h = neu("h3"); h.appendChild(a); k.appendChild(h);
      if (m.art) k.appendChild(neu("p", "kal-g-art klein neben", m.art));
      if (m.lesen) { var lp = neu("p", "kal-g-art klein"), l = neu("a", "", "Nachlesen"); l.href = m.lesen; lp.appendChild(l); k.appendChild(lp); }
    });
    if (e.notiz) k.appendChild(neu("p", "kal-g-notiz", e.notiz));
    return k;
  }

  function naechste() {
    var z = $("kal-naechste"); z.textContent = "";
    if (!gruppe) return;
    for (var i = 0; i < 28; i++) {
      var d = new Date(heute); d.setDate(d.getDate() + i);
      var w = rhythmus(d);
      if (w) { z.textContent = (i === 0 ? "Heute" : i === 1 ? "Morgen" : "Nächste Stunde") + ": " + langDatum(d) + ", " + stundenText(w.stunden) + "."; return; }
    }
  }

  function ferien() {
    var z = $("kal-ferien"), h = iso(heute);
    var laufend = finde(daten.frei, function (f) { return f.art === "ferien" && f.von <= h && h <= f.bis; });
    if (laufend) {
      var e = ausIso(laufend.bis);
      do { e.setDate(e.getDate() + 1); } while (e.getDay() === 0 || e.getDay() === 6 || freiAm(e).length);
      z.textContent = laufend.name + " bis " + langDatum(ausIso(laufend.bis)) + ". Schule wieder ab " + langDatum(e) + ".";
      return;
    }
    var k = daten.frei.filter(function (f) { return f.art === "ferien" && f.von > h; }).sort(function (a, b) { return a.von < b.von ? -1 : 1; })[0];
    if (!k) { z.textContent = ""; return; }
    var tage = Math.round((ausIso(k.von) - heute) / 86400000);
    z.textContent = "Nächste Ferien: " + k.name + " ab " + langDatum(ausIso(k.von)) + " (noch " + tage + (tage === 1 ? " Tag)." : " Tage).");
  }

  function monatZeichnen() {
    $("kal-monat").textContent = MONAT[monat.getMonth()] + " " + monat.getFullYear();
    var r = $("kal-raster"); r.innerHTML = "";
    WT.forEach(function (t) { var h = neu("div", "kal-g-wt", t); h.setAttribute("role", "columnheader"); r.appendChild(h); });
    var erster = new Date(monat.getFullYear(), monat.getMonth(), 1), letzter = new Date(monat.getFullYear(), monat.getMonth() + 1, 0);
    var start = new Date(erster); start.setDate(start.getDate() - ((start.getDay() + 6) % 7));
    for (var d = new Date(start); d <= letzter; d.setDate(d.getDate() + 1)) {
      if (d.getDay() === 0 || d.getDay() === 6) continue;
      (function (tag) {
        var s = iso(tag), im = tag.getMonth() === monat.getMonth();
        var u = !!rhythmus(tag), n = eintraegeAm(s).length, fr = freiAm(tag);
        var kl = "kal-g-zelle" + (im ? "" : " anders") + (u ? " unterricht" : "") + (fr.length ? (fr.some(function (f) { return f.art === "ferien"; }) ? " ferien" : " frei") : "") + (s === iso(heute) ? " heute" : "") + (s === gewaehlt ? " gewaehlt" : "");
        var b = neu("button", kl); b.type = "button"; b.setAttribute("role", "gridcell");
        b.appendChild(neu("span", "kal-g-zahl", String(tag.getDate())));
        if (n) b.appendChild(neu("span", "kal-g-punkt", "●"));
        if (s === iso(heute)) b.appendChild(neu("span", "kal-g-heute", "heute"));
        else if (fr.length && im) b.appendChild(neu("span", "kal-g-heute kal-g-frei-text", fr.some(function (f) { return f.art === "ferien"; }) ? "Ferien" : "frei"));
        b.setAttribute("aria-label", langDatum(tag) + (u ? ", Unterricht" : "") + (fr.length ? ", " + freiText(fr) + ", kein Unterricht" : "") + (n ? ", " + n + (n === 1 ? " Eintrag" : " Einträge") : ""));
        if (s === gewaehlt) b.setAttribute("aria-pressed", "true");
        b.addEventListener("click", function () { gewaehlt = s; if (!im) monat = new Date(tag.getFullYear(), tag.getMonth(), 1); alles(); });
        r.appendChild(b);
      })(new Date(d));
    }
  }

  function tagZeichnen() {
    var d = ausIso(gewaehlt), box = $("kal-tag-inhalt"); box.innerHTML = "";
    $("kal-tag-titel").textContent = d ? langDatum(d) : "Tag wählen";
    if (!d || !gruppe) return;
    var l = eintraegeAm(gewaehlt);
    if (l.length) { l.forEach(function (e) { box.appendChild(karte(e, d)); }); return; }
    var w = rhythmus(d), fr = freiAm(d);
    if (fr.length) { box.appendChild(neu("p", "", freiText(fr) + ": kein Unterricht.")); return; }
    box.appendChild(neu("p", "", w ? "Unterricht in der " + stundenText(w.stunden) + ". Es ist noch nichts eingetragen." : "An diesem Tag hat deine Gruppe kein " + gruppe.fach + "."));
  }

  function listeZeichnen() {
    var box = $("kal-liste"); box.innerHTML = "";
    if (window.gardenReihe) window.gardenReihe(box, 4, "Einträge");
    if (!gruppe) return;
    var l = daten.eintraege.filter(function (e) { return e.gruppe === gruppe.id && ausIso(e.datum) && e.datum <= iso(heute); }).sort(function (a, b) { return a.datum < b.datum ? 1 : -1; });
    if (!l.length) { box.appendChild(neu("p", "", "Für " + gruppe.klasse + " " + gruppe.fach + " ist noch nichts eingetragen.")); return; }
    l.forEach(function (e) { box.appendChild(karte(e, ausIso(e.datum))); });
    if (window.gardenReihe) window.gardenReihe(box, 4, "Einträge");
  }

  function alles() {
    document.querySelector(".kal-g").setAttribute("data-fach", gruppe ? (gruppe.fach === "Geografie" ? "geo" : "bio") : "");
    naechste(); ferien(); monatZeichnen(); tagZeichnen(); listeZeichnen();
  }

  var sel = $("kal-gruppe");
  daten.lerngruppen.forEach(function (g) { var o = neu("option", "", g.klasse + ", " + g.fach); o.value = g.id; sel.appendChild(o); });
  var gemerkt = null;
  try { gemerkt = localStorage.getItem(GK); } catch (x) {}
  gruppe = finde(daten.lerngruppen, function (g) { return g.id === gemerkt; }) || daten.lerngruppen[0] || null;
  if (gruppe) sel.value = gruppe.id;
  sel.addEventListener("change", function () {
    gruppe = finde(daten.lerngruppen, function (g) { return g.id === sel.value; }) || gruppe;
    try { localStorage.setItem(GK, gruppe.id); } catch (x) {}
    alles();
  });
  $("kal-zurueck").addEventListener("click", function () { monat = new Date(monat.getFullYear(), monat.getMonth() - 1, 1); monatZeichnen(); });
  $("kal-weiter").addEventListener("click", function () { monat = new Date(monat.getFullYear(), monat.getMonth() + 1, 1); monatZeichnen(); });
  $("kal-heute").addEventListener("click", function () { monat = new Date(heute.getFullYear(), heute.getMonth(), 1); gewaehlt = iso(heute); alles(); });
  alles();
  });
})();
