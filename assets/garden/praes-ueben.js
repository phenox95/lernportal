/* Lernportal – Übungen auf Folien der Garden-Präsentationen (tools/praes_garden.py: seite(..., ueben=True)). ES5, ohne Bibliothek.
   [data-ablegen]    Karten .ub-karte[data-w] aus .ub-vorrat auf Ziele .ub-ziel[data-ok="a|b"] ziehen oder antippen. Ziel mit data-viele nimmt mehrere Karten.
                     Knöpfe .ub-pruefen, .ub-neu, .ub-loesen (freiwillig), Rückmeldung .ub-stand
   [data-wahlfrage]  Eine Frage, mehrere Knöpfe button[data-fb], richtig ist data-richtig, Rückmeldung .ub-stand
   [data-jn]         Aussagen .ub-aussage[data-a="ja|nein"] mit zwei Knöpfen, nach dem Prüfen erscheint .ub-grund
   [data-aufdeck]    .ub-deck antippen zeigt oder versteckt die Lösung, Knöpfe .ub-alle und .ub-neu
   [data-stammbaum]  Zeichnet window.HZ_SB[Name] mit assets/js/stammbaum.js; data-fragen="ja": Genotypen antippen, .ub-pruefen und .ub-neu im selben Abschnitt [data-stammbaum-box]
   [data-treffer]    Stelle im Bild antippen. data-fragen: Liste {f: Auftrag, n: Name, z: [[x, y, Radius] in % der Bildbreite], t: Rückmeldung, b: Bild davor, d: Bild danach, m: [x, y] Marke im Bild danach}.
                     data-einmal: nur ein Versuch, am Ende Punkte. Text zum Aufdecken: .ub-dann[data-nr]. Knöpfe .ub-weiter, .ub-loesen, .ub-neu
   [data-linie="a"]  Positionslinie .ub-linie: Tippen setzt ein Kreuz. data-alt="b" zeigt die Kreuze der Linie b dazu. Knöpfe .ub-rueck, .ub-neu, .ub-alt, .ub-mittel
   [data-saeulen]    Säulen rect[data-w][data-m] antippen zeigt den Wert. Mit data-fragen (Liste {t, ok: [Nummern]}) als Rätsel, Knöpfe .ub-weiter, .ub-verlauf, .ub-neu
   [data-sammeln]    Spalten .ub-spalte mit Eingabe, .ub-plus, .ub-tipp und data-tipps (Liste): Stichpunkte der Klasse
   [data-zaehlen]    Knöpfe .ub-zahl zählen beim Tippen. data-zaehlen="kreuz|strich|zahl". Knöpfe .ub-minus (im selben Feld), .ub-rueck, .ub-neu
   [data-gleich="a"] Eingabefelder mit gleichem Namen zeigen denselben Text (Leitfrage auf zwei Folien)
   [data-haken]      Knöpfe .ub-haken zum Abhaken; data-haken="eins": nur einer ist hervorgehoben
   [data-reiter]     Knöpfe [data-r] schalten die Felder .ub-feld um
   [data-pyramide]   Bevölkerungspyramide (SVG mit rect[data-m], rect[data-f] aus geografie/klasse-8/migration/quelle/reihe.py). data-reihen: {Name: [{j: Jahr, n: Millionen, m: [21 Werte], f: [21 Werte]}]}, data-skala: Pixel je Prozent, data-mitte.
                     Regler input[type=range] geht durch die Stände, Knöpfe [data-land] wechseln das Land, .ub-film spielt ab, .py-jahr und .py-mio zeigen die Werte
   [data-rechner]    Zeilen .re-zeile mit zwei Eingaben (Geburtenrate, Sterberate): rechnet .re-wert und zeichnet .re-balken
   [data-schieber]   Zwei gleich große Bilder übereinander, .ub-oben liegt auf dem unteren Bild. Der Regler input[type=range] (0 bis 100) zeigt links das obere Bild
   [data-lupe]       Bilder img übereinander in .ub-lupe, von grob nach fein. data-o="x% y%": dorthin zoomt das Bild. Der Regler zoomt hinein und blendet zum nächsten Bild. data-texte (Liste) schreibt .ub-lupe-text
   [data-einzeln]    Von mehreren Lösungen (details) ist immer nur eine offen
   [data-liest-vor]   Knopf liest die Absätze aus .ub-lesetext derselben Folie vor (Sprachausgabe des Geräts, nichts wird gesendet)
   [data-mikro]      Mikroskop-Trainer: Bilder img[data-o="4|10|40"] im Kreis, Knöpfe button[data-o], Regler input[type=range] stellt scharf. .mk-gv Gesamtvergrößerung, .mk-fd Sichtfeld (Okular 10×, 18 mm), Hinweise in .ub-stand
   [data-folge]      Schritte .ub-schritt[data-pos] der Reihe nach antippen. Knöpfe .ub-pruefen, .ub-neu, .ub-loesen
   [data-matrix]     Tabelle mit Knöpfen .ub-mx je Zeile, .ub-summe zählt die Kreuze der Zeile
   [data-entdecker]  Punkte [data-n][data-t] antippen zeigt Name und Text in .en-name und .en-text, .en-zahl zählt. Mit Knöpfen [data-bild] und Feldern .en-bild[data-welt] zum Umschalten
   [data-kette]      Menschenkette (SVG aus tools/praes_uebung.py: kette), Knopf .ub-signal winkelt alle Arme gleichzeitig an
   [data-schalter]   Knöpfe [data-k] zeigen Teile mit data-teil=k, .ub-alle schaltet alle; .ub-film spielt das Video im Abschnitt von vorn */
(function () {
  "use strict";
  function alle(s, r) { return [].slice.call((r || document).querySelectorAll(s)); }
  function kl(el, name, an) { if (an) el.classList.add(name); else el.classList.remove(name); }
  function stand(root, text, gut) { var s = root.querySelector(".ub-stand"); if (!s) return; s.textContent = text; s.className = "ub-stand" + (text ? (gut ? " richtig" : " falsch") : ""); }
  function knopf(root, name, f) { alle(name, root).forEach(function (b) { b.addEventListener("click", f); }); }
  function ueber(el, name, grenze) { while (el && el !== grenze) { if (el.classList && el.classList.contains(name)) return el; el = el.parentNode; } return null; }
  function tf(el, w) { el.style.webkitTransform = w; el.style.transform = w; }

  alle("[data-ablegen]").forEach(function (root) {
    var vorrat = root.querySelector(".ub-vorrat"), karten = alle(".ub-karte", root), ziele = alle(".ub-ziel", root), wahl = null, gezogen = false;
    function weg() { ziele.forEach(function (z) { kl(z, "richtig", false); kl(z, "falsch", false); }); karten.forEach(function (k) { kl(k, "richtig", false); kl(k, "falsch", false); }); stand(root, ""); }
    function waehle(k) { wahl = wahl === k ? null : k; karten.forEach(function (x) { x.setAttribute("aria-pressed", x === wahl ? "true" : "false"); }); }
    function lege(k, z) {
      if (!z.hasAttribute("data-viele")) alle(".ub-karte", z).forEach(function (a) { if (a !== k) vorrat.appendChild(a); });
      z.appendChild(k); if (wahl) waehle(wahl); weg();
    }
    function heim(k) { vorrat.appendChild(k); if (wahl) waehle(wahl); weg(); }
    function passt(z, k) { return z.getAttribute("data-ok").split("|").indexOf(k.getAttribute("data-w")) >= 0; }
    karten.forEach(function (k) {
      var x, y, id = null, weit = false, faktor = 1;
      k.setAttribute("aria-pressed", "false");
      k.addEventListener("touchstart", function (e) { e.stopPropagation(); });
      if (window.PointerEvent) {
        k.addEventListener("pointerdown", function (e) { id = e.pointerId; x = e.clientX; y = e.clientY; weit = gezogen = false; faktor = k.getBoundingClientRect().width / k.offsetWidth || 1; try { k.setPointerCapture(id); } catch (f) {} });
        k.addEventListener("pointermove", function (e) {
          if (id !== e.pointerId) return;
          var dx = e.clientX - x, dy = e.clientY - y;
          if (Math.abs(dx) + Math.abs(dy) > 10) weit = true;
          if (weit) { tf(k, "translate(" + dx / faktor + "px," + dy / faktor + "px)"); kl(k, "zieht", true); }
        });
        k.addEventListener("pointerup", function (e) {
          if (id !== e.pointerId) return;
          id = null; tf(k, ""); kl(k, "zieht", false); if (!weit) return;
          gezogen = true; k.style.pointerEvents = "none";
          var z = ueber(document.elementFromPoint(e.clientX, e.clientY), "ub-ziel", root); k.style.pointerEvents = "";
          if (z && root.contains(z)) lege(k, z); else heim(k);
          setTimeout(function () { gezogen = false; }, 60);
        });
        k.addEventListener("pointercancel", function () { id = null; tf(k, ""); kl(k, "zieht", false); });
      }
      k.addEventListener("click", function (e) {
        e.stopPropagation(); if (gezogen) { gezogen = false; return; }
        var z = ueber(k.parentNode, "ub-ziel", root);
        if (wahl && wahl !== k && z) { lege(wahl, z); return; }
        if (z) { heim(k); return; }
        waehle(k);
      });
    });
    ziele.forEach(function (z) {
      z.addEventListener("click", function () { if (wahl) lege(wahl, z); });
      z.addEventListener("keydown", function (e) { if ((e.key === "Enter" || e.key === " ") && e.target === z) { e.preventDefault(); e.stopPropagation(); if (wahl) lege(wahl, z); } });
    });
    function pruefen() {
      var ok = 0, gesamt = 0;
      ziele.forEach(function (z) {
        var hier = alle(".ub-karte", z);
        if (z.hasAttribute("data-viele")) { hier.forEach(function (k) { var r = passt(z, k); kl(k, "richtig", r); kl(k, "falsch", !r); if (r) ok++; }); return; }
        var r = hier.length === 1 && passt(z, hier[0]); gesamt++; if (r) ok++; kl(z, "richtig", r); kl(z, "falsch", !r);
      });
      if (!gesamt) gesamt = karten.length;
      stand(root, ok === gesamt ? "Alles richtig." : ok + " von " + gesamt + " richtig.", ok === gesamt);
    }
    knopf(root, ".ub-pruefen", pruefen);
    knopf(root, ".ub-neu", function () { karten.forEach(function (k) { vorrat.appendChild(k); }); if (wahl) waehle(wahl); weg(); });
    knopf(root, ".ub-loesen", function () {
      karten.forEach(function (k) { vorrat.appendChild(k); });
      ziele.forEach(function (z) { karten.some(function (k) { if (k.parentNode !== vorrat || !passt(z, k)) return false; z.appendChild(k); return !z.hasAttribute("data-viele"); }); });
      pruefen();
    });
  });

  alle("[data-wahlfrage]").forEach(function (root) {
    var k = alle("button", root);
    k.forEach(function (b) {
      b.setAttribute("aria-pressed", "false");
      b.addEventListener("click", function () {
        k.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
        var r = b.hasAttribute("data-richtig"), t = b.getAttribute("data-fb") || "";
        stand(root, r ? ("Richtig. " + t) : (t || "Noch nicht."), r);
      });
    });
  });

  alle("[data-jn]").forEach(function (root) {
    var z = alle(".ub-aussage", root);
    function setze(a, w) { alle("button", a).forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-w") === w ? "true" : "false"); }); a.setAttribute("data-ist", w || ""); }
    function weg() { z.forEach(function (a) { kl(a, "richtig", false); kl(a, "falsch", false); }); stand(root, ""); }
    function pruefen() { var ok = 0; z.forEach(function (a) { var r = a.getAttribute("data-ist") === a.getAttribute("data-a"); kl(a, "richtig", r); kl(a, "falsch", !r); if (r) ok++; }); stand(root, ok === z.length ? "Alles richtig." : ok + " von " + z.length + " richtig.", ok === z.length); }
    z.forEach(function (a) { alle("button", a).forEach(function (b) { b.addEventListener("click", function () { setze(a, b.getAttribute("data-w")); weg(); }); }); });
    knopf(root, ".ub-pruefen", pruefen);
    knopf(root, ".ub-neu", function () { z.forEach(function (a) { setze(a, ""); }); weg(); });
    knopf(root, ".ub-loesen", function () { z.forEach(function (a) { setze(a, a.getAttribute("data-a")); }); pruefen(); });
  });

  alle("[data-aufdeck]").forEach(function (root) {
    var d = alle(".ub-deck", root);
    function auf(e, an) { kl(e, "offen", an); e.setAttribute("aria-expanded", an ? "true" : "false"); }
    d.forEach(function (e) { e.addEventListener("click", function () { auf(e, !e.classList.contains("offen")); }); });
    knopf(root, ".ub-alle", function () { d.forEach(function (e) { auf(e, true); }); });
    knopf(root, ".ub-neu", function () { d.forEach(function (e) { auf(e, false); }); });
  });

  function liste(el, name) { try { return JSON.parse(el.getAttribute(name) || "[]"); } catch (f) { return []; } }
  function neuesEl(tag, klasse, text) { var e = document.createElement(tag); e.className = klasse; if (text) e.textContent = text; return e; }
  function raus(e) { if (e.parentNode) e.parentNode.removeChild(e); }
  function taste(el, f) { el.addEventListener("keydown", function (e) { if ((e.key === "Enter" || e.key === " ") && e.target === el) { e.preventDefault(); e.stopPropagation(); f(e); } }); }
  function anteil(e, el) { var r = el.getBoundingClientRect(); return [(e.clientX - r.left) / r.width * 100, (e.clientY - r.top) / r.height * 100, r.height / r.width]; }

  alle("[data-treffer]").forEach(function (root) {
    var F = liste(root, "data-fragen"), einmal = root.hasAttribute("data-einmal"), feld = root.querySelector(".ub-treffer"), bilder = alle("img", feld), auftrag = root.querySelector(".ub-frage"), wb = root.querySelector(".ub-weiter"), i = 0, ok = 0, zu = false;
    function weg() { alle(".ub-ort", feld).forEach(raus); }
    function ort(x, y, k, text) { var m = neuesEl("span", "ub-ort " + k); m.style.left = x + "%"; m.style.top = y + "%"; if (text) m.appendChild(neuesEl("b", x > 68 ? "links" : "", text)); feld.appendChild(m); }
    function bild(n) { if (n === undefined) return; bilder.forEach(function (b, k) { kl(b, "an", k === n); }); }
    function zeige() {
      weg(); zu = false; stand(root, "");
      if (i >= F.length) { auftrag.innerHTML = "Fertig."; zu = true; if (einmal) stand(root, ok + " von " + F.length + " richtig.", ok === F.length); if (wb) wb.disabled = true; return; }
      auftrag.innerHTML = (F.length > 1 ? "<span class=\"ub-von\">" + (i + 1) + " von " + F.length + "</span> " : "") + F[i].f; bild(F[i].b); if (wb) wb.disabled = einmal;
    }
    function dann() { zu = true; bild(F[i].d); if (F[i].m) { weg(); ort(F[i].m[0], F[i].m[1], "richtig", F[i].n); } alle(".ub-dann", root).forEach(function (e) { if (+e.getAttribute("data-nr") === i) kl(e, "offen", true); }); if (wb) wb.disabled = i === F.length - 1 && !einmal; }
    feld.addEventListener("click", function (e) {
      if (zu || i >= F.length) return;
      var p = anteil(e, feld), t = F[i], gut = t.z.some(function (z) { return Math.sqrt(Math.pow(p[0] - z[0], 2) + Math.pow((p[1] - z[1]) * p[2], 2)) <= z[2]; });
      weg();
      if (gut) { ok++; ort(p[0], p[1], "richtig", t.n); stand(root, t.t || "Richtig.", true); dann(); }
      else if (einmal) { ort(p[0], p[1], "falsch"); ort(t.z[0][0], t.z[0][1], "richtig", t.n); stand(root, "Nicht richtig. Gesucht war: " + t.n + ".", false); dann(); }
      else { ort(p[0], p[1], "falsch"); stand(root, "Noch nicht. Versuche es noch einmal.", false); }
    });
    knopf(root, ".ub-weiter", function () { i++; zeige(); });
    knopf(root, ".ub-neu", function () { i = 0; ok = 0; alle(".ub-dann", root).forEach(function (e) { kl(e, "offen", false); }); zeige(); });
    knopf(root, ".ub-loesen", function () {
      if (einmal) { weg(); F.forEach(function (t) { ort(t.z[0][0], t.z[0][1], "richtig", t.n); }); return; }
      if (i >= F.length || zu) return;
      weg(); ort(F[i].z[0][0], F[i].z[0][1], "richtig", F[i].n); stand(root, F[i].t || "", true); dann();
    });
    zeige();
  });

  (function () {
    var L = {}, alt = true, mittel = false, K = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4 L20 20 M20 4 L4 20"/></svg>', W = alle("[data-linie]");
    if (!W.length) return;
    W.forEach(function (w) { L[w.getAttribute("data-linie")] = []; });
    function mal() {
      W.forEach(function (w) {
        var n = w.getAttribute("data-linie"), a = w.getAttribute("data-alt"), l = w.querySelector(".ub-linie"), z = w.querySelector(".ub-wieviel");
        alle(".ub-kreuz, .ub-schnitt", l).forEach(raus);
        function kreuz(x, k) { var e = neuesEl("span", "ub-kreuz" + k); e.innerHTML = K; e.style.left = x + "%"; l.appendChild(e); }
        function durch(M, k, text) { if (!M.length) return; var e = neuesEl("span", "ub-schnitt" + k, text); e.style.left = M.reduce(function (s, v) { return s + v; }, 0) / M.length + "%"; l.appendChild(e); }
        if (a && alt) L[a].forEach(function (x) { kreuz(x, " alt"); });
        L[n].forEach(function (x) { kreuz(x, ""); });
        if (a && mittel) { durch(L[a], " alt", "Mitte vorher"); durch(L[n], "", "Mitte jetzt"); }
        if (z) z.textContent = L[n].length + (L[n].length === 1 ? " Kreuz" : " Kreuze");
      });
    }
    W.forEach(function (w) {
      var n = w.getAttribute("data-linie");
      w.querySelector(".ub-linie").addEventListener("click", function (e) { L[n].push(Math.max(3, Math.min(97, anteil(e, this)[0]))); mal(); });
      knopf(w, ".ub-rueck", function () { L[n].pop(); mal(); });
      knopf(w, ".ub-neu", function () { L[n] = []; mal(); });
      knopf(w, ".ub-alt", function () { alt = !alt; this.setAttribute("aria-pressed", alt ? "true" : "false"); mal(); });
      knopf(w, ".ub-mittel", function () { mittel = !mittel; this.setAttribute("aria-pressed", mittel ? "true" : "false"); mal(); });
    });
    mal();
  })();

  alle("[data-saeulen]").forEach(function (root) {
    var svg = root.querySelector("svg"), S = alle("rect[data-w]", svg), F = liste(root, "data-fragen"), auftrag = root.querySelector(".ub-frage"), i = 0, zu = false, NS = "http://www.w3.org/2000/svg";
    function text(x, y, t, k) { var e = document.createElementNS(NS, "text"); e.setAttribute("x", x); e.setAttribute("y", y); e.setAttribute("text-anchor", "middle"); e.setAttribute("class", k); e.textContent = t; svg.appendChild(e); return e; }
    function mitte(b) { return +b.getAttribute("x") + b.getAttribute("width") / 2; }
    function wert(b, um) { var n = S.indexOf(b), da = svg.querySelector('.sa-wert[data-n="' + n + '"]'); if (da) { if (um) raus(da); return; } text(mitte(b), b.getAttribute("y") - 7, b.getAttribute("data-w"), "sa-wert").setAttribute("data-n", n); }
    function frage() { zu = false; auftrag.innerHTML = F[i].t; stand(root, ""); S.forEach(function (b) { b.classList.remove("gut"); b.classList.remove("schlecht"); }); alle(".sa-wert", svg).forEach(raus); }
    function tipp(b) {
      if (!F.length) { wert(b, true); return; }
      if (zu) return;
      var n = S.indexOf(b), gut = F[i].ok.indexOf(n) >= 0; wert(b);
      b.classList.add(gut ? "gut" : "schlecht"); if (gut) zu = true;
      stand(root, gut ? "Richtig: " + b.getAttribute("data-m") + ", " + b.getAttribute("data-w") + " mm." : b.getAttribute("data-m") + ": " + b.getAttribute("data-w") + " mm. Versuche es noch einmal.", gut);
    }
    S.forEach(function (b) {
      b.setAttribute("tabindex", "0"); b.setAttribute("role", "button"); b.setAttribute("aria-label", b.getAttribute("data-m") + ", Säule antippen");
      b.addEventListener("click", function (e) { e.stopPropagation(); tipp(b); }); taste(b, function () { tipp(b); });
    });
    function ohne() { alle(".sa-kurve, .sa-wort", svg).forEach(raus); }
    knopf(root, ".ub-weiter", function () { i = (i + 1) % F.length; frage(); });
    knopf(root, ".ub-neu", function () { i = 0; ohne(); if (F.length) frage(); else alle(".sa-wert", svg).forEach(raus); });
    knopf(root, ".ub-verlauf", function () {
      ohne(); var p = document.createElementNS(NS, "path"), n;
      p.setAttribute("d", S.map(function (b, k) { return (k ? "L" : "M") + mitte(b) + " " + b.getAttribute("y"); }).join(" ")); p.setAttribute("class", "sa-kurve"); svg.appendChild(p);
      n = Math.ceil(p.getTotalLength()); p.style.strokeDasharray = n; p.style.strokeDashoffset = n; p.getBoundingClientRect(); p.style.strokeDashoffset = 0;
      liste(root, "data-worte").forEach(function (w, k) { var e = text(w[1], w[2], w[0], "sa-wort"); e.style.webkitAnimationDelay = e.style.animationDelay = .5 + k * .6 + "s"; });
    });
    if (F.length) frage();
  });

  alle("[data-sammeln] .ub-spalte").forEach(function (sp) {
    var ein = sp.querySelector("input"), kasten = sp.querySelector(".ub-punkte"), T = liste(sp, "data-tipps"), n = 0;
    function punkt(text, k) { var e = neuesEl("p", "ub-punkt" + k), x; e.appendChild(neuesEl("span", "", text)); x = neuesEl("button", "", "×"); x.type = "button"; x.setAttribute("aria-label", "Stichpunkt entfernen"); x.addEventListener("click", function () { raus(e); }); e.appendChild(x); kasten.appendChild(e); kasten.scrollTop = kasten.scrollHeight; }
    function plus() { var t = ein.value.replace(/^\s+|\s+$/g, ""); if (t) { punkt(t, ""); ein.value = ""; } }
    ein.addEventListener("keydown", function (e) { e.stopPropagation(); if (e.key === "Enter") plus(); });
    knopf(sp, ".ub-plus", plus);
    knopf(sp, ".ub-tipp", function () { if (n < T.length) punkt(T[n++], " tipp"); if (n >= T.length) this.disabled = true; });
  });

/* Abbildung aus dem Schulbuch: Schließen-Knopf, Esc und Folienwechsel schließen */
  function buchZu(d) { d.open = false; d.querySelector("summary").focus(); }
  alle(".ub-buch").forEach(function (d) {
    d.querySelector(".ub-buch-zu").addEventListener("click", function () { buchZu(d); });
    d.addEventListener("toggle", function () { if (d.open) d.querySelector(".ub-buch-zu").focus(); });
  });
  document.addEventListener("keydown", function (e) {
    var d = document.querySelector(".ub-buch[open]"); if (!d) return;
    if (e.key === "Escape") { e.preventDefault(); e.stopImmediatePropagation(); buchZu(d); }
    else if (e.target && e.target.tagName === "INPUT") return;
    else if (/^(Arrow|Page)/.test(e.key)) d.open = false;
  }, true);

  alle("[data-zaehlen]").forEach(function (root) {
    var art = root.getAttribute("data-zaehlen"), Z = alle(".ub-zahl", root), N = Z.map(function () { return 0; }), folge = [];
    function mal(k) {
      var a = Z[k].querySelector(".ub-anz"), n = N[k], j, h = "";
      if (art === "zahl") { a.textContent = n || ""; }
      else { for (j = 1; j <= n; j++) h += art === "kreuz" ? "<i>×</i>" : (j % 5 ? "<i></i>" : '<i class="quer"></i>') + (j % 5 ? "" : "<s></s>"); a.innerHTML = h; }
      Z[k].setAttribute("data-n", n); var s = Z[k].parentNode.querySelector(".ub-summe"); if (s) s.textContent = n;
    }
    Z.forEach(function (b, k) {
      b.addEventListener("click", function () { N[k]++; folge.push(k); mal(k); });
      var m = b.parentNode.querySelector(".ub-minus"); if (m) m.addEventListener("click", function () { if (N[k]) { N[k]--; mal(k); } });
      mal(k);
    });
    knopf(root, ".ub-rueck", function () { var k = folge.pop(); if (k !== undefined && N[k]) { N[k]--; mal(k); } });
    knopf(root, ".ub-neu", function () { folge = []; Z.forEach(function (b, k) { N[k] = 0; mal(k); }); });
  });

  alle("[data-haken]").forEach(function (root) {
    var eins = root.getAttribute("data-haken") === "eins", K = alle(".ub-haken", root);
    K.forEach(function (b) { b.setAttribute("aria-pressed", "false"); b.addEventListener("click", function () { var an = b.getAttribute("aria-pressed") !== "true"; if (eins) K.forEach(function (x) { x.setAttribute("aria-pressed", "false"); }); b.setAttribute("aria-pressed", an ? "true" : "false"); }); });
  });

  alle("[data-gleich]").forEach(function (a) {
    a.addEventListener("input", function () { alle('[data-gleich="' + a.getAttribute("data-gleich") + '"]').forEach(function (b) { if (b !== a) b.textContent = a.textContent; }); });
  });

  alle("[data-reiter]").forEach(function (root) {
    var K = alle("[data-r]", root), P = alle(".ub-feld", root);
    function auf(n) { K.forEach(function (b, k) { b.setAttribute("aria-selected", k === n ? "true" : "false"); }); P.forEach(function (p, k) { kl(p, "an", k === n); }); }
    K.forEach(function (b, k) { b.addEventListener("click", function () { auf(k); }); }); auf(0);
  });

  alle("[data-pyramide]").forEach(function (root) {
    var R = JSON.parse(root.getAttribute("data-reihen")), mitte = +root.getAttribute("data-mitte"), skala = +root.getAttribute("data-skala"), land, uhr = 0,
      regler = root.querySelector("input[type=range]"), L = alle("[data-land]", root), M = alle("rect[data-m]", root), F = alle("rect[data-f]", root), jahr = root.querySelector(".py-jahr"), mio = root.querySelector(".py-mio");
    for (land in R) break;
    function mal() {
      var S = R[land], t = regler.value / regler.max * (S.length - 1), i = Math.min(Math.floor(t), S.length - 2), r = t - i, a = S[i], b = S[i + 1], j;
      function w(x, y) { return x + (y - x) * r; }
      M.forEach(function (e, k) { var v = w(a.m[k], b.m[k]) * skala; e.setAttribute("width", v.toFixed(1)); e.setAttribute("x", (mitte - v).toFixed(1)); });
      F.forEach(function (e, k) { e.setAttribute("width", (w(a.f[k], b.f[k]) * skala).toFixed(1)); });
      if (jahr) { j = Math.round(w(a.j, b.j)); jahr.textContent = j + (j > 2023 ? " (Vorausberechnung)" : ""); }
      if (mio) mio.textContent = Math.round(w(a.n, b.n)).toString().replace(/(\d)(?=\d{3}$)/, "$1.") + " Mio. Menschen";
    }
    function halt() { clearInterval(uhr); uhr = 0; }
    regler.addEventListener("touchstart", function (e) { e.stopPropagation(); });
    regler.addEventListener("input", function () { halt(); mal(); });
    L.forEach(function (b) { b.addEventListener("click", function () { land = b.getAttribute("data-land"); L.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); }); mal(); }); });
    knopf(root, ".ub-film", function () {
      if (uhr) { halt(); return; }
      if (+regler.value >= +regler.max) regler.value = 0;
      uhr = setInterval(function () { regler.value = +regler.value + 1; mal(); if (+regler.value >= +regler.max) halt(); }, 6000 / regler.max);
    });
    mal();
  });

  alle("[data-rechner]").forEach(function (root) {
    function zahl(f) { return f.value.replace(/\s/g, "").replace(",", "."); }
    alle(".re-zeile", root).forEach(function (z) {
      var E = alle("input", z), wert = z.querySelector(".re-wert"), bal = z.querySelector(".re-balken i");
      function rechne() {
        var a = zahl(E[0]), b = zahl(E[1]), d = a - b, gut = a !== "" && b !== "" && isFinite(d);
        wert.textContent = gut ? (d > 0 ? "+" : d < 0 ? "−" : "") + Math.abs(d).toFixed(1).replace(".", ",") + " ‰" : "–";
        bal.style.width = gut ? Math.min(50, Math.abs(d) * 2.2) + "%" : 0;
        bal.style.left = gut && d < 0 ? 50 - Math.min(50, -d * 2.2) + "%" : "50%";
        kl(bal, "minus", gut && d < 0);
      }
      E.forEach(function (f) { f.addEventListener("input", rechne); });
    });
  });

  alle("[data-schieber]").forEach(function (root) {
    var regler = root.querySelector("input[type=range]"), oben = root.querySelector(".ub-oben"), bild = oben.querySelector("img"), kante = root.querySelector(".ub-kante");
    function mal() { oben.style.width = kante.style.left = regler.value + "%"; bild.style.width = 10000 / Math.max(1, regler.value) + "%"; oben.style.visibility = +regler.value ? "visible" : "hidden"; }
    regler.addEventListener("touchstart", function (e) { e.stopPropagation(); });
    regler.addEventListener("input", mal);
    mal();
  });

  alle("[data-lupe]").forEach(function (root) {
    var B = alle(".ub-lupe img", root), regler = root.querySelector("input[type=range]"), text = root.querySelector(".ub-lupe-text"), T = JSON.parse(root.getAttribute("data-texte") || "[]");
    B.forEach(function (b) { var o = b.getAttribute("data-o") || "50% 50%"; b.style.webkitTransformOrigin = o; b.style.transformOrigin = o; });
    function mal() {
      var t = regler.value / regler.max * (B.length - 1), i = Math.min(Math.floor(t), B.length - 2), f = t - i, da = Math.max(0, Math.min(1, (f - .55) / .35));
      B.forEach(function (b, k) {
        b.style.opacity = k === i ? 1 : k === i + 1 ? da : 0;
        tf(b, "scale(" + (k === i ? 1 + 5 * f * f : k === i + 1 ? .7 + .3 * f : 1) + ")");
      });
      if (text) text.textContent = T[Math.round(t)] || "";
    }
    regler.addEventListener("touchstart", function (e) { e.stopPropagation(); });
    regler.addEventListener("input", mal);
    mal();
  });

  alle("[data-mikro]").forEach(function (root) {
    var B = alle("img[data-o]", root), K = alle("button[data-o]", root), regler = root.querySelector("input[type=range]"), gv = root.querySelector(".mk-gv"), fd = root.querySelector(".mk-fd"), obj = "4", ziel = 0, scharf = {};
    function abstand() {
      var d = Math.abs(+regler.value - ziel), w = d <= 4 ? "none" : "blur(" + Math.min(16, d / 4).toFixed(1) + "px)";
      B.forEach(function (b) { b.style.webkitFilter = w; b.style.filter = w; }); return d;
    }
    function melde() {
      if (abstand() <= 4) { scharf[obj] = true; stand(root, "Das Bild ist scharf.", true); }
      else { stand(root, "Drehe am Feintrieb, bis das Bild scharf ist.", true); root.querySelector(".ub-stand").className = "ub-stand"; }
    }
    function waehle(o) {
      var zuFrueh = o === "40" && !scharf["4"], mm = 18 / +o;
      obj = o; ziel = 30 + Math.round(Math.random() * 50); if (Math.abs(+regler.value - ziel) < 12) ziel = ziel > 55 ? ziel - 25 : ziel + 25;
      K.forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-o") === o ? "true" : "false"); });
      B.forEach(function (b) { kl(b, "an", b.getAttribute("data-o") === o); });
      gv.textContent = (+o * 10) + "-fach"; fd.textContent = mm.toFixed(mm >= 1 ? 1 : 2).replace(".", ",") + " mm";
      if (zuFrueh) { abstand(); stand(root, "Tipp: Beginne immer mit dem kleinsten Objektiv (4×). Suche dort das Objekt und stelle scharf.", false); } else melde();
    }
    K.forEach(function (b) { b.addEventListener("click", function () { waehle(b.getAttribute("data-o")); }); });
    regler.addEventListener("touchstart", function (e) { e.stopPropagation(); });
    regler.addEventListener("input", melde);
    waehle("4");
  });

  alle("[data-folge]").forEach(function (root) {
    var S = alle(".ub-schritt", root), folge = [];
    function mal() { S.forEach(function (b) { var n = folge.indexOf(b); b.querySelector(".ub-platz").textContent = n < 0 ? "" : n + 1; b.setAttribute("aria-pressed", n < 0 ? "false" : "true"); kl(b, "richtig", false); kl(b, "falsch", false); }); stand(root, ""); }
    S.forEach(function (b) { b.addEventListener("click", function () { var n = folge.indexOf(b); if (n < 0) folge.push(b); else folge.splice(n, 1); mal(); }); });
    knopf(root, ".ub-neu", function () { folge = []; mal(); });
    knopf(root, ".ub-loesen", function () { folge = S.slice().sort(function (a, b) { return a.getAttribute("data-pos") - b.getAttribute("data-pos"); }); mal(); });
    knopf(root, ".ub-pruefen", function () {
      if (folge.length < S.length) { stand(root, "Tippe zuerst alle " + S.length + " an.", false); return; }
      var gut = 0; folge.forEach(function (b, i) { var ok = +b.getAttribute("data-pos") === i + 1; if (ok) gut++; kl(b, "richtig", ok); kl(b, "falsch", !ok); });
      stand(root, gut === S.length ? "Alles richtig." : gut + " von " + S.length + " stehen richtig. Tippe eine falsche Zahl an, um sie zu löschen.", gut === S.length);
    });
    mal();
  });

  alle("[data-matrix]").forEach(function (root) {
    alle("tbody tr", root).forEach(function (z) {
      var K = alle(".ub-mx", z), summe = z.querySelector(".ub-summe");
      function mal() { summe.textContent = K.filter(function (b) { return b.getAttribute("aria-pressed") === "true"; }).length; }
      K.forEach(function (b) { b.addEventListener("click", function () { b.setAttribute("aria-pressed", b.getAttribute("aria-pressed") === "true" ? "false" : "true"); mal(); }); });
      root.addEventListener("ub-neu", function () { K.forEach(function (b) { b.setAttribute("aria-pressed", "false"); }); mal(); });
      mal();
    });
    knopf(root, ".ub-neu", function () { var e = document.createEvent("Event"); e.initEvent("ub-neu", false, false); root.dispatchEvent(e); });
  });

  alle("[data-entdecker]").forEach(function (root) {
    var name = root.querySelector(".en-name"), text = root.querySelector(".en-text"), zahl = root.querySelector(".en-zahl"), F = alle(".en-bild", root), K = alle("[data-bild]", root), auftakt = [name.textContent, text.textContent];
    function zeige(f) {
      F.forEach(function (x) { kl(x, "an", x === f); }); K.forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-bild") === f.getAttribute("data-welt") ? "true" : "false"); });
      name.textContent = auftakt[0]; text.textContent = auftakt[1]; alle("[data-n]", f).forEach(function (p) { kl(p, "an", false); }); zaehle(f);
    }
    function zaehle(f) { var P = alle("[data-n]", f); zahl.textContent = P.filter(function (p) { return p.classList.contains("gesehen"); }).length + " von " + P.length + " entdeckt"; }
    F.forEach(function (f) {
      var P = alle("[data-n]", f);
      function tipp(p) { P.forEach(function (x) { kl(x, "an", x === p); }); kl(p, "gesehen", true); name.textContent = p.getAttribute("data-n"); text.textContent = p.getAttribute("data-t"); zaehle(f); }
      P.forEach(function (p) { p.addEventListener("click", function () { tipp(p); }); p.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); e.stopPropagation(); tipp(p); } }); });
    });
    K.forEach(function (b) { b.addEventListener("click", function () { F.forEach(function (f) { if (f.getAttribute("data-welt") === b.getAttribute("data-bild")) zeige(f); }); }); });
    zeige(F[0]);
  });

  alle("[data-kette]").forEach(function (root) {
    var P = alle(".ke-person", root), knopfS = root.querySelector(".ub-signal"), mass = root.querySelector(".ke-mass"), t = 0, ziel = 0, laeuft = false, MITTE = 600;
    function mal() {
      var halb = 26 + 104 - 46 * t, n = P.length, x0;
      P.forEach(function (p, i) {
        var x = MITTE + (i - (n - 1) / 2) * 2 * halb, hx = halb, hy = 26 * (1 - t) - 6 * t, a = 54, dx = hx - 26, dy = hy, d = Math.sqrt(dx * dx + dy * dy), h = Math.sqrt(Math.max(0, a * a - d * d / 4)), ex = 26 + dx / 2 - dy / d * h, ey = dy / 2 + dx / d * h, w = "M26 0L" + ex.toFixed(1) + " " + ey.toFixed(1) + "L" + hx.toFixed(1) + " " + hy.toFixed(1);
        p.setAttribute("transform", "translate(" + x.toFixed(1) + " 170)");
        alle("path.ke-arm", p).forEach(function (q) { q.setAttribute("d", w); }); alle("circle.ke-hand", p).forEach(function (q) { q.setAttribute("cx", hx.toFixed(1)); q.setAttribute("cy", hy.toFixed(1)); });
        if (!i) x0 = x - halb;
      });
      mass.setAttribute("d", "M" + x0.toFixed(1) + " 440H" + (2 * MITTE - x0).toFixed(1) + "M" + x0.toFixed(1) + " 424v32M" + (2 * MITTE - x0).toFixed(1) + " 424v32");
    }
    function los() { t += (ziel - t) * .12; if (Math.abs(ziel - t) < .004) { t = ziel; laeuft = false; } mal(); if (laeuft) requestAnimationFrame(los); }
    knopfS.addEventListener("click", function () { ziel = ziel ? 0 : 1; knopfS.textContent = ziel ? "Arme wieder strecken" : "Signal: Arme anwinkeln!"; if (!laeuft) { laeuft = true; requestAnimationFrame(los); } });
    mal();
  });

  alle("[data-schalter]").forEach(function (root) {
    var K = alle("[data-k]", root), v = root.querySelector("video");
    function setze(b, an) { b.setAttribute("aria-pressed", an ? "true" : "false"); alle('[data-teil="' + b.getAttribute("data-k") + '"]', root).forEach(function (t) { kl(t, "an", an); }); }
    K.forEach(function (b) { b.setAttribute("aria-pressed", "false"); b.addEventListener("click", function () { setze(b, b.getAttribute("aria-pressed") !== "true"); }); });
    knopf(root, ".ub-alle", function () { var an = K.some(function (b) { return b.getAttribute("aria-pressed") !== "true"; }); K.forEach(function (b) { setze(b, an); }); });
    knopf(root, ".ub-film", function () { if (v) { try { v.currentTime = 0; } catch (f) {} var p = v.play(); if (p && p["catch"]) p["catch"](function () {}); } });
  });

  if (window.LPStammbaum && window.HZ_SB) alle("[data-stammbaum]").forEach(function (h) {
    var s = window.LPStammbaum.render(h, window.HZ_SB[h.getAttribute("data-stammbaum")], { ask: h.getAttribute("data-fragen") === "ja" }), box = ueber(h, "ub-stammbox", document);
    alle('[tabindex="0"]', h).forEach(function (g) { g.addEventListener("keydown", function (e) { if (e.key === " " || e.key === "Enter") e.stopPropagation(); }); });
    if (!box) return;
    knopf(box, ".ub-sb-pruefen", function () { var r = s.check(); stand(box.querySelector(".ub-sb"), r.ok === r.total ? "Alles richtig." : r.ok + " von " + r.total + " richtig. Prüfe die gestrichelten Symbole.", r.ok === r.total); });
    knopf(box, ".ub-sb-neu", function () { s.reset(); stand(box.querySelector(".ub-sb"), ""); });
  });

  alle("[data-einzeln]").forEach(function (root) {
    var D = alle("details", root);
    D.forEach(function (d) { d.addEventListener("toggle", function () { if (d.open) D.forEach(function (x) { if (x !== d) x.open = false; }); }); });
  });

  alle("[data-liest-vor]").forEach(function (b) {
    var name = b.textContent, folie = ueber(b, "pr-folie");
    if (!("speechSynthesis" in window)) { b.hidden = true; return; }
    b.addEventListener("click", function () {
      if (speechSynthesis.speaking) { speechSynthesis.cancel(); b.textContent = name; return; }
      var u = new SpeechSynthesisUtterance(alle(".ub-lesetext p", folie).map(function (p) { return p.textContent; }).join(" "));
      u.lang = "de-DE"; u.rate = 0.9; u.onend = function () { b.textContent = name; };
      speechSynthesis.speak(u); b.textContent = "Vorlesen stoppen";
    });
  });
})();
