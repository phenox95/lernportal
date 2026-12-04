/* Lernportal – Suchsel zum Spielen (Stil in assets/css/suchsel.css).
   Läuft auf Vorlagenseiten (body.lp-seite, nach material.css). Es wird nichts gespeichert oder gesendet.

   <div data-suchsel data-gitter="ZEILE|ZEILE|…">
     <ul class="ss-woerter">
       <li data-wort="MIKROSKOP">Mi-kro-skop</li>
     </ul>
   </div>

   data-gitter: alle Zeilen des Gitters in Großbuchstaben, durch | getrennt (Ä, Ö, Ü bleiben, ß steht als SS).
   data-wort: das Wort in Großbuchstaben ohne Silbenstriche. Der Text im li zeigt die Silben.
   Die Wörter stehen waagerecht (von links nach rechts) oder senkrecht (von oben nach unten). Zählt auch rückwärts.

   Bedienung:
     Ziehen:      Finger oder Maus von der ersten zur letzten Buchstaben-Taste ziehen.
     Antippen:    erst den ersten, dann den letzten Buchstaben antippen.
     Tastatur:    Pfeiltasten bewegen, Enter oder Leertaste setzt Start und Ende, Escape bricht ab.
   Gefundene Wörter werden im Gitter gefüllt und in der Liste mit ✓ abgehakt (Zeichen und Text, nie nur Farbe).
   „Tipp“ markiert den ersten Buchstaben eines noch offenen Wortes. Eine Lösung gibt es nicht. */
(function () {
  "use strict";

  function el(tag, txt, cls) { var e = document.createElement(tag); if (txt != null) e.textContent = txt; if (cls) e.className = cls; return e; }
  function knopf(txt, cls) { var b = el("button", txt, cls); b.type = "button"; return b; }
  function umgekehrt(s) { return s.split("").reverse().join(""); }

  function baustein(root) {
    var zeilen = String(root.getAttribute("data-gitter") || "").split("|").map(function (z) { return z.trim(); }).filter(Boolean);
    var liste = root.querySelector(".ss-woerter");
    if (!zeilen.length || !liste) return;
    var N = zeilen.length, M = zeilen[0].length;
    if (zeilen.some(function (z) { return z.length !== M; })) return;

    var woerter = [].map.call(liste.children, function (li, k) {
      var text = li.textContent.replace(/-/g, "").trim();
      return { id: k, li: li, wort: String(li.getAttribute("data-wort") || "").toUpperCase(), text: text, zellen: null };
    }).filter(function (w) { return w.wort; });
    var gefunden = 0, anker = null, tipp = null, ziehen = null, fokus = [0, 0];
    root.classList.add("ss");

    /* Liste: Kästchen, Silben, verstecktes Klartext-Wort (Vorlesen, Screenreader) */
    woerter.forEach(function (w) {
      var silben = w.li.textContent.trim();
      w.li.textContent = "";
      w.box = el("span", null, "ss-box"); w.box.setAttribute("aria-hidden", "true");
      var sicht = el("span", silben, "ss-silben"); sicht.setAttribute("aria-hidden", "true");
      w.sr = el("span", w.text + ", noch offen", "lp-sr");
      w.li.appendChild(w.box); w.li.appendChild(sicht); w.li.appendChild(w.sr);
    });

    /* Anzeige: Zähler, Hinweis, Gitter, Knöpfe, Rückmeldung */
    var kopf = el("div", null, "ss-kopf");
    var zaehler = el("p", null, "ss-zaehler");
    var balken = el("progress", null, "ss-balken"); balken.max = woerter.length; balken.value = 0;
    balken.setAttribute("aria-hidden", "true");
    kopf.appendChild(zaehler); kopf.appendChild(balken);
    var hinweis = el("p", "Ziehe mit dem Finger oder der Maus über die Buchstaben eines Wortes. Oder tippe zuerst den ersten und dann den letzten Buchstaben an. Mit der Tastatur: Pfeiltasten, Enter für Start und Ende.", "ss-hinweis");
    var gitter = el("div", null, "ss-gitter");
    gitter.setAttribute("role", "grid");
    gitter.setAttribute("aria-label", "Buchstabengitter mit " + N + " Zeilen und " + M + " Spalten");
    gitter.style.setProperty("--ss-spalten", M);
    var zellen = [];
    for (var r = 0; r < N; r++) {
      var zeile = el("div", null, "ss-zeile"); zeile.setAttribute("role", "row");
      zellen[r] = [];
      for (var c = 0; c < M; c++) {
        var b = knopf(zeilen[r].charAt(c), "ss-zelle");
        b.setAttribute("role", "gridcell");
        b.setAttribute("data-r", r); b.setAttribute("data-c", c);
        b.setAttribute("aria-label", zeilen[r].charAt(c) + ", Zeile " + (r + 1) + ", Spalte " + (c + 1));
        b.tabIndex = (r === 0 && c === 0) ? 0 : -1;
        zeile.appendChild(b); zellen[r][c] = b;
      }
      gitter.appendChild(zeile);
    }
    var leiste = el("div", null, "lm-leiste");
    var tippKn = knopf("Tipp", "lm-knopf zweit"), neuKn = knopf("Neu beginnen", "lm-knopf zweit");
    leiste.appendChild(tippKn); leiste.appendChild(neuKn);
    var rm = el("p", null, "lm-rm ss-rm"); rm.setAttribute("aria-live", "polite");

    root.insertBefore(kopf, liste);
    root.appendChild(hinweis); root.appendChild(gitter); root.appendChild(leiste); root.appendChild(rm);

    function zaehlerText() {
      zaehler.textContent = gefunden + " von " + woerter.length + " Wörtern gefunden";
      balken.value = gefunden;
    }
    function meldung(txt, art) { rm.textContent = txt; rm.className = "lm-rm ss-rm" + (art ? " " + art : ""); }

    /* Gerade Linie von a nach b: die Richtung mit dem größeren Abstand gewinnt (waagerecht oder senkrecht) */
    function linie(a, b) {
      var dr = b[0] - a[0], dc = b[1] - a[1], out = [], k;
      if (Math.abs(dr) >= Math.abs(dc)) {
        var s = dr < 0 ? -1 : 1;
        for (k = 0; k <= Math.abs(dr); k++) out.push([a[0] + s * k, a[1]]);
      } else {
        var t = dc < 0 ? -1 : 1;
        for (k = 0; k <= Math.abs(dc); k++) out.push([a[0], a[1] + t * k]);
      }
      return out;
    }
    function buchstaben(l) { return l.map(function (p) { return zeilen[p[0]].charAt(p[1]); }).join(""); }

    function loescheVorschau() {
      for (var i = 0; i < N; i++) for (var j = 0; j < M; j++) zellen[i][j].classList.remove("ss-wahl", "ss-anker");
    }
    function vorschau(a, b) {
      loescheVorschau();
      if (!a) return;
      zellen[a[0]][a[1]].classList.add("ss-anker");
      if (b) linie(a, b).forEach(function (p) { zellen[p[0]][p[1]].classList.add("ss-wahl"); });
    }
    function loescheTipp() {
      if (tipp) { zellen[tipp[0]][tipp[1]].classList.remove("ss-tipp"); tipp = null; }
    }

    function markiere(w, l) {
      w.zellen = l;
      var stil = w.id % 2 ? "ss-ok2" : "ss-ok1";
      l.forEach(function (p) {
        var z = zellen[p[0]][p[1]];
        z.classList.remove("ss-ok1", "ss-ok2"); z.classList.add(stil);
        if (!/gefunden/.test(z.getAttribute("aria-label"))) z.setAttribute("aria-label", z.getAttribute("aria-label") + ", gefunden");
      });
      w.li.classList.add("gefunden");
      w.box.textContent = "✓";
      w.sr.textContent = w.text + ", gefunden";
    }

    function pruefe(a, b) {
      loescheVorschau(); anker = null; loescheTipp();
      var l = linie(a, b);
      if (l.length < 2) { meldung("Ein Wort hat mehr als einen Buchstaben. Ziehe bis zum letzten Buchstaben des Wortes.", ""); return; }
      var s = buchstaben(l), r = umgekehrt(s), treffer = null;
      woerter.forEach(function (w) { if (!treffer && (w.wort === s || w.wort === r)) treffer = w; });
      if (!treffer) { meldung("✗ Das ist kein Wort aus der Liste. Versuche es noch einmal.", "falsch"); return; }
      if (treffer.zellen) { meldung("Das Wort „" + treffer.text + "“ hast du schon gefunden.", ""); return; }
      markiere(treffer, l); gefunden++; zaehlerText();
      if (gefunden === woerter.length) {
        root.classList.add("ss-fertig");
        meldung("✓ Geschafft! Du hast alle " + woerter.length + " Wörter gefunden.", "ok");
      } else {
        meldung("✓ Gefunden: " + treffer.text + ". Noch " + (woerter.length - gefunden) + " offen.", "ok");
      }
    }

    function zelleAus(e) {
      var t = document.elementFromPoint(e.clientX, e.clientY);
      t = t && t.closest ? t.closest(".ss-zelle") : null;
      return t && gitter.contains(t) ? [+t.getAttribute("data-r"), +t.getAttribute("data-c")] : null;
    }
    function setzeFokus(p, wirklich) {
      zellen[fokus[0]][fokus[1]].tabIndex = -1;
      fokus = p; zellen[p[0]][p[1]].tabIndex = 0;
      if (wirklich) zellen[p[0]][p[1]].focus();
    }

    /* Zeiger: ziehen oder antippen */
    gitter.addEventListener("pointerdown", function (e) {
      if (e.button != null && e.button > 0) return;
      var p = zelleAus(e);
      if (!p) return;
      loescheTipp();
      ziehen = { start: p, ende: p, bewegt: false };
      if (!anker) vorschau(p, null);
      document.addEventListener("pointermove", bewegt);
      document.addEventListener("pointerup", los);
      document.addEventListener("pointercancel", abbruch);
    });
    function bewegt(e) {
      if (!ziehen) return;
      var p = zelleAus(e);
      if (!p) return;
      if (p[0] !== ziehen.ende[0] || p[1] !== ziehen.ende[1]) {
        ziehen.ende = p;
        if (p[0] !== ziehen.start[0] || p[1] !== ziehen.start[1]) { ziehen.bewegt = true; anker = null; vorschau(ziehen.start, p); }
      }
    }
    function ende() {
      document.removeEventListener("pointermove", bewegt);
      document.removeEventListener("pointerup", los);
      document.removeEventListener("pointercancel", abbruch);
    }
    function los(e) {
      var z = ziehen; ende(); ziehen = null;
      if (!z) return;
      var p = zelleAus(e) || z.ende;
      setzeFokus(z.start, false);
      if (z.bewegt && (p[0] !== z.start[0] || p[1] !== z.start[1])) { pruefe(z.start, p); return; }
      /* Antippen: erster Tipp setzt den Start, zweiter den Endpunkt */
      if (!anker) {
        anker = z.start; vorschau(anker, null);
        meldung("Start gesetzt: Zeile " + (anker[0] + 1) + ", Spalte " + (anker[1] + 1) + ". Tippe jetzt den letzten Buchstaben an.", "");
      } else if (anker[0] === z.start[0] && anker[1] === z.start[1]) {
        anker = null; vorschau(null); meldung("Start aufgehoben.", "");
      } else {
        pruefe(anker, z.start);
      }
    }
    function abbruch() { ende(); ziehen = null; if (!anker) vorschau(null); }

    /* Tastatur: Klick ohne Zeiger (detail 0) setzt Start und Ende, Pfeile bewegen */
    gitter.addEventListener("click", function (e) {
      if (e.detail !== 0) return;
      var t = e.target.closest ? e.target.closest(".ss-zelle") : null;
      if (!t) return;
      var p = [+t.getAttribute("data-r"), +t.getAttribute("data-c")];
      loescheTipp();
      if (!anker) {
        anker = p; vorschau(anker, null);
        meldung("Start gesetzt: Zeile " + (p[0] + 1) + ", Spalte " + (p[1] + 1) + ". Gehe zum letzten Buchstaben und drücke Enter.", "");
      } else if (anker[0] === p[0] && anker[1] === p[1]) {
        anker = null; vorschau(null); meldung("Start aufgehoben.", "");
      } else {
        pruefe(anker, p);
      }
    });
    gitter.addEventListener("keydown", function (e) {
      var t = e.target.closest ? e.target.closest(".ss-zelle") : null;
      if (!t) return;
      var r = +t.getAttribute("data-r"), c = +t.getAttribute("data-c"), p = null;
      if (e.key === "ArrowRight") p = [r, Math.min(M - 1, c + 1)];
      else if (e.key === "ArrowLeft") p = [r, Math.max(0, c - 1)];
      else if (e.key === "ArrowDown") p = [Math.min(N - 1, r + 1), c];
      else if (e.key === "ArrowUp") p = [Math.max(0, r - 1), c];
      else if (e.key === "Home") p = [r, 0];
      else if (e.key === "End") p = [r, M - 1];
      else if (e.key === "Escape" && anker) { anker = null; vorschau(null); meldung("Start aufgehoben.", ""); return; }
      if (!p) return;
      e.preventDefault();
      setzeFokus(p, true);
      if (anker) vorschau(anker, p);
    });
    gitter.addEventListener("focusin", function (e) {
      var t = e.target.closest ? e.target.closest(".ss-zelle") : null;
      if (t && (+t.getAttribute("data-r") !== fokus[0] || +t.getAttribute("data-c") !== fokus[1])) setzeFokus([+t.getAttribute("data-r"), +t.getAttribute("data-c")], false);
    });

    /* Tipp: erster Buchstabe eines offenen Wortes, dazu Länge und Richtung */
    function suche(wort) {
      for (var r = 0; r < N; r++) for (var c = 0; c < M; c++) {
        if (c + wort.length <= M && zeilen[r].substr(c, wort.length) === wort) return { p: [r, c], richtung: "waagerecht" };
        if (r + wort.length <= N) {
          var s = ""; for (var k = 0; k < wort.length; k++) s += zeilen[r + k].charAt(c);
          if (s === wort) return { p: [r, c], richtung: "senkrecht" };
        }
      }
      return null;
    }
    tippKn.addEventListener("click", function () {
      loescheTipp(); anker = null; loescheVorschau();
      var offen = woerter.filter(function (w) { return !w.zellen && suche(w.wort); });
      if (!offen.length) { meldung(gefunden === woerter.length ? "Du hast schon alle Wörter gefunden." : "Für die übrigen Wörter gibt es keinen Tipp.", ""); return; }
      var w = offen[Math.floor(Math.random() * offen.length)], s = suche(w.wort);
      tipp = s.p; zellen[s.p[0]][s.p[1]].classList.add("ss-tipp");
      meldung("Tipp: Ein Wort mit " + w.wort.length + " Buchstaben beginnt beim markierten Buchstaben in Zeile " + (s.p[0] + 1) + ", Spalte " + (s.p[1] + 1) + ". Es steht " + s.richtung + ".", "");
    });
    neuKn.addEventListener("click", function () {
      loescheTipp(); anker = null; loescheVorschau(); gefunden = 0;
      root.classList.remove("ss-fertig");
      for (var i = 0; i < N; i++) for (var j = 0; j < M; j++) {
        var z = zellen[i][j]; z.classList.remove("ss-ok1", "ss-ok2");
        z.setAttribute("aria-label", z.getAttribute("aria-label").replace(/, gefunden$/, ""));
      }
      woerter.forEach(function (w) { w.zellen = null; w.li.classList.remove("gefunden"); w.box.textContent = ""; w.sr.textContent = w.text + ", noch offen"; });
      zaehlerText(); meldung("Alles zurückgesetzt. Viel Erfolg!", "");
    });

    zaehlerText();
  }

  function start() { [].forEach.call(document.querySelectorAll("[data-suchsel]"), baustein); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
