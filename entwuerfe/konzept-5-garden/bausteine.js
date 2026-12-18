/* Entwurf 5 „Garden“: Bausteine für alle Seiten (Prototyp, ES5 für alte Tafel-Browser)
   garden.js lädt diese Datei nach. Drei Bausteine:
   1. Vorlesen mit Mitlesen. Jede Aufgabe bekommt einen Knopf „Vorlesen“, dazu jedes Element
      mit data-vorlesen. Im Lesemodus kann man „Text antippen“ wählen: Dann liest ein Tipp auf
      einen Absatz diesen Absatz vor. Das gesprochene Wort wird markiert.
      Datenschutz: Es werden nur deutsche Stimmen genutzt, die auf dem Gerät liegen
      (voice.localService). Gibt es keine, bleiben die Knöpfe weg und der Lesemodus sagt das.
   2. Leselineal: Ein heller Streifen folgt dem Finger oder der Maus, der Rest wird abgedunkelt.
   3. Hilfen auf Abruf: <div data-hilfen><p data-name="Hinweis">…</p><p data-name="Satzanfang">…</p></div>
      Die Hilfen werden nacheinander aufgedeckt. Ohne JavaScript sind alle sichtbar.
   Es wird nichts gesendet und nichts gezählt. Gemerkt wird nur der Lesemodus (garden.js). */
(function () {
  "use strict";
  var L = window.gardenLesen || { wert: function () { return null; }, beiAenderung: function () {} };
  var TEMPO = { langsam: 0.75, normal: 0.95, schnell: 1.2 };
  var LAUT = '<svg class="gv-symbol" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M11 4.702a.705.705 0 0 0-1.203-.498L6.413 7.587A1.4 1.4 0 0 1 5.416 8H3a1 1 0 0 0-1 1v6a1 1 0 0 0 1 1h2.416a1.4 1.4 0 0 1 .997.413l3.383 3.384A.705.705 0 0 0 11 19.298z"/><path d="M16 9a5 5 0 0 1 0 6"/><path d="M19.364 18.364a9 9 0 0 0 0-12.728"/></svg>';

  function $$(sel, wurzel) { return Array.prototype.slice.call((wurzel || document).querySelectorAll(sel)); }
  function naechstes(el, sel) {
    while (el && el.nodeType === 1) {
      var m = el.matches || el.msMatchesSelector || el.webkitMatchesSelector;
      if (m && m.call(el, sel)) return el;
      el = el.parentNode;
    }
    return null;
  }

  /* ---------- 1. Vorlesen ---------- */
  var synth = window.speechSynthesis;
  var kannSprechen = !!(synth && typeof window.SpeechSynthesisUtterance !== "undefined");
  var stimme = null;
  var aktiv = null; /* { wurzel, woerter, starts, teile, pause } */
  var leiste = null;

  function stimmeSuchen() {
    if (!kannSprechen) return false;
    var v = synth.getVoices() || [], i, gefunden = null;
    for (i = 0; i < v.length; i++) {
      if (/^de([-_]|$)/i.test(v[i].lang) && v[i].localService) { gefunden = v[i]; break; }
    }
    stimme = gefunden;
    document.documentElement.setAttribute("data-stimme", stimme ? "ja" : "nein");
    return !!stimme;
  }

  var AUS = ".lm-g-niveau,.gv-knopf,.gv-leiste,script,style,button,textarea,select,input,.vh,[aria-hidden=true],[hidden],.gh-leiste";

  function einpacken(wurzel) {
    var woerter = [], teile = [];
    var w = document.createTreeWalker(wurzel, NodeFilter.SHOW_TEXT, null, false), n, knoten = [];
    while ((n = w.nextNode())) {
      if (!/\S/.test(n.nodeValue)) continue;
      if (naechstes(n.parentNode, AUS)) continue;
      if (naechstes(n.parentNode, "svg") && !naechstes(n.parentNode, "text")) continue;
      knoten.push(n);
    }
    knoten.forEach(function (t) {
      if (naechstes(t.parentNode, "svg")) { /* Text in Zeichnungen: nicht einpacken, nur mitlesen */
        woerter.push({ text: t.nodeValue.replace(/\s+/g, " ").trim(), el: null });
        return;
      }
      var stuecke = t.nodeValue.split(/(\s+)/), neu = [];
      stuecke.forEach(function (s) {
        if (!s) return;
        if (/^\s+$/.test(s)) { neu.push(document.createTextNode(s)); return; }
        var sp = document.createElement("span");
        sp.className = "gv-w"; sp.textContent = s;
        neu.push(sp); woerter.push({ text: s, el: sp });
      });
      var p = t.parentNode;
      neu.forEach(function (x) { p.insertBefore(x, t); });
      p.removeChild(t);
      teile.push({ orig: t, neu: neu });
    });
    return { woerter: woerter, teile: teile };
  }

  function auspacken(a) {
    a.teile.forEach(function (t) {
      var erst = t.neu[0];
      if (!erst || !erst.parentNode) return;
      erst.parentNode.insertBefore(t.orig, erst);
      t.neu.forEach(function (x) { if (x.parentNode) x.parentNode.removeChild(x); });
    });
  }

  function markieren(i) {
    if (!aktiv) return;
    if (aktiv.jetzt) aktiv.jetzt.className = "gv-w";
    var w = aktiv.woerter[i];
    aktiv.jetzt = w && w.el ? w.el : null;
    if (aktiv.jetzt) aktiv.jetzt.className = "gv-w gv-jetzt";
  }

  function stopp() {
    if (kannSprechen) synth.cancel();
    if (aktiv) {
      aktiv.wurzel.classList.remove("gv-liest");
      if (aktiv.knopf) aktiv.knopf.setAttribute("aria-pressed", "false");
      auspacken(aktiv);
    }
    aktiv = null;
    zeigeLeiste(false);
  }

  function lesen(wurzel, knopf) {
    if (aktiv && aktiv.wurzel === wurzel) { stopp(); return; }
    stopp();
    if (!stimme && !stimmeSuchen()) return;
    var a = einpacken(wurzel);
    if (!a.woerter.length) { auspacken(a); return; }
    var text = "", starts = [];
    a.woerter.forEach(function (w) { starts.push(text.length); text += w.text + " "; });
    a.wurzel = wurzel; a.starts = starts; a.knopf = knopf || null; a.pause = false;
    aktiv = a;
    wurzel.classList.add("gv-liest");
    if (knopf) knopf.setAttribute("aria-pressed", "true");
    var u = new window.SpeechSynthesisUtterance(text);
    u.lang = "de-DE"; u.voice = stimme; u.rate = TEMPO[L.wert("tempo")] || TEMPO.normal;
    u.onboundary = function (e) {
      if (!aktiv || aktiv !== a) return;
      if (e.name && e.name !== "word") return;
      var i = 0;
      while (i + 1 < starts.length && starts[i + 1] <= e.charIndex) i++;
      markieren(i);
    };
    u.onend = function () { if (aktiv === a) stopp(); };
    u.onerror = u.onend;
    markieren(0);
    zeigeLeiste(true);
    synth.speak(u);
  }

  function zeigeLeiste(an) {
    if (!leiste) {
      leiste = document.createElement("div");
      leiste.className = "gv-leiste";
      leiste.setAttribute("role", "region");
      leiste.setAttribute("aria-label", "Vorlesen");
      leiste.innerHTML = '<span class="gv-leiste-text">' + LAUT + ' Liest vor</span>' +
        '<button type="button" class="knopf" data-gv="pause">Pause</button>' +
        '<button type="button" class="knopf" data-gv="stopp">Stopp</button>';
      leiste.addEventListener("click", function (e) {
        var k = naechstes(e.target, "[data-gv]");
        if (!k || !aktiv) return;
        if (k.getAttribute("data-gv") === "stopp") { stopp(); return; }
        if (aktiv.pause) { synth.resume(); aktiv.pause = false; k.textContent = "Pause"; }
        else { synth.pause(); aktiv.pause = true; k.textContent = "Weiter"; }
      });
      document.body.appendChild(leiste);
    }
    leiste.classList.toggle("offen", an);
    var p = leiste.querySelector('[data-gv="pause"]');
    if (p) p.textContent = "Pause";
  }

  function knopf(ziel, wurzel, wort) {
    var k = document.createElement("button");
    k.type = "button";
    k.className = "gv-knopf";
    k.setAttribute("aria-pressed", "false");
    k.innerHTML = LAUT + "<span>" + (wort || "Vorlesen") + "</span>";
    k.addEventListener("click", function () { lesen(wurzel, k); });
    ziel.appendChild(k);
    return k;
  }

  function knoepfeSetzen() {
    $$(".lm-g-aufgabe").forEach(function (a) {
      if (a.__gv) return; a.__gv = true;
      var kopf = a.querySelector(".lm-g-kopf");
      if (kopf) knopf(kopf, a);
    });
    $$("body [data-vorlesen]").forEach(function (el) {
      if (el.__gv) return; el.__gv = true;
      var halter = document.createElement("p");
      halter.className = "gv-halter";
      el.parentNode.insertBefore(halter, el);
      knopf(halter, el, el.getAttribute("data-vorlesen") || "Vorlesen");
    });
    $$("[data-vorlesen-probe]").forEach(function (el) {
      if (el.__gv) return; el.__gv = true;
      var halter = document.createElement("p");
      halter.className = "gv-halter";
      el.parentNode.insertBefore(halter, el.nextSibling);
      knopf(halter, el, "Probe vorlesen");
    });
  }

  var ANTIPPEN = "p,li,h1,h2,h3,h4,figcaption,td,th,dd,dt,blockquote";
  function antippen(e) {
    if (L.wert("vorlesen") !== "an" || !stimme) return;
    var t = e.target;
    if (naechstes(t, "a,button,input,textarea,select,label,summary,svg,video,[data-oeffnet],.gv-leiste,[contenteditable]")) return;
    if (!naechstes(t, "main")) return;
    var block = naechstes(t, ANTIPPEN);
    if (block) lesen(block);
  }

  function hinweisOhneStimme() {
    var fs = document.querySelector('.lesen-gruppe[data-gruppe="vorlesen"]');
    if (!fs || fs.querySelector(".gv-ohne")) return;
    var p = document.createElement("p");
    p.className = "gv-ohne klein";
    p.textContent = "Auf diesem Gerät gibt es keine deutsche Stimme. Bitte jemanden aus deiner Klasse, dir vorzulesen.";
    fs.appendChild(p);
  }

  function vorlesenStart() {
    if (!kannSprechen) { document.documentElement.setAttribute("data-stimme", "nein"); hinweisOhneStimme(); return; }
    stimmeSuchen();
    knoepfeSetzen();
    if (!stimme) hinweisOhneStimme();
    if (synth.addEventListener) synth.addEventListener("voiceschanged", function () {
      stimmeSuchen();
      var h = document.querySelector(".gv-ohne");
      if (stimme && h) h.parentNode.removeChild(h);
    });
    document.addEventListener("click", antippen);
    document.addEventListener("keydown", function (e) { if ((e.key === "Escape" || e.key === "Esc") && aktiv) stopp(); });
    window.addEventListener("pagehide", stopp);
  }

  /* ---------- 2. Leselineal ---------- */
  var lineal = null, linealY = 0, linealWartet = false;
  function linealBauen() {
    lineal = document.createElement("div");
    lineal.className = "gl-lineal";
    lineal.setAttribute("aria-hidden", "true");
    lineal.innerHTML = '<div class="gl-oben"></div><div class="gl-fenster"></div><div class="gl-unten"></div>';
    document.body.appendChild(lineal);
    linealY = Math.round(window.innerHeight * 0.4);
    linealSetzen();
    function folgen(e) {
      if (L.wert("lineal") !== "an") return;
      var y = e.touches ? e.touches[0].clientY : e.clientY;
      if (typeof y !== "number") return;
      linealY = y;
      if (linealWartet) return;
      linealWartet = true;
      (window.requestAnimationFrame || function (f) { setTimeout(f, 16); })(function () { linealWartet = false; linealSetzen(); });
    }
    document.addEventListener("mousemove", folgen);
    document.addEventListener("touchstart", folgen, { passive: true });
    document.addEventListener("touchmove", folgen, { passive: true });
  }
  function linealSetzen() {
    if (!lineal) return;
    var zeile = parseFloat(window.getComputedStyle(document.body).lineHeight) || 28;
    var h = Math.round(zeile * 1.6);
    var oben = Math.max(0, linealY - h / 2);
    var t = "translateY(" + Math.round(oben) + "px)";
    var f = lineal.children[1];
    f.style.height = h + "px";
    f.style.webkitTransform = t; f.style.transform = t;
    var to = "translateY(" + Math.round(oben - window.innerHeight) + "px)";
    lineal.children[0].style.webkitTransform = to; lineal.children[0].style.transform = to;
    var tu = "translateY(" + Math.round(oben + h) + "px)";
    lineal.children[2].style.webkitTransform = tu; lineal.children[2].style.transform = tu;
  }
  function linealStart() {
    if (L.wert("lineal") === "an") { if (!lineal) linealBauen(); linealSetzen(); }
  }

  /* ---------- 3. Hilfen auf Abruf ---------- */
  function hilfen() {
    $$("[data-hilfen]").forEach(function (el) {
      if (el.__gh) return; el.__gh = true;
      var stufen = Array.prototype.slice.call(el.children);
      if (!stufen.length) return;
      el.classList.add("gh-bereit");
      var leisteH = document.createElement("div");
      leisteH.className = "gh-leiste";
      var k = document.createElement("button");
      k.type = "button";
      k.className = "knopf gh-knopf";
      var z = 0;
      function beschriften() {
        var name = stufen[z].getAttribute("data-name") || "Hilfe";
        k.textContent = (z === 0 ? "Hilfe zeigen: " : "Nächste Hilfe: ") + name;
      }
      stufen.forEach(function (s, i) {
        s.classList.add("gh-stufe");
        s.hidden = true;
        var name = s.getAttribute("data-name");
        if (name && !s.querySelector(".gh-name")) {
          var b = document.createElement("b");
          b.className = "gh-name"; b.textContent = name + ": ";
          s.insertBefore(b, s.firstChild);
        }
      });
      beschriften();
      k.addEventListener("click", function () {
        var s = stufen[z];
        s.hidden = false;
        s.classList.add("gh-neu");
        s.setAttribute("tabindex", "-1");
        s.focus();
        z++;
        if (z >= stufen.length) { leisteH.removeChild(k); var p = document.createElement("span"); p.className = "gh-fertig klein"; p.textContent = "Alle Hilfen sind offen."; leisteH.appendChild(p); }
        else beschriften();
      });
      var titel = document.createElement("span");
      titel.className = "gh-titel";
      titel.textContent = "Hilfen";
      leisteH.appendChild(titel);
      leisteH.appendChild(k);
      el.insertBefore(leisteH, el.firstChild);
    });
  }

  function start() {
    hilfen();
    vorlesenStart();
    linealStart();
    L.beiAenderung(function (k, v) {
      if (k === "lineal") linealStart();
      if (k === "vorlesen" && v === "aus" && aktiv && !aktiv.knopf) stopp();
    });
    window.gardenBausteine = { lesen: lesen, stopp: stopp, hilfen: hilfen };
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
