/* Entwurf 5 „Garden“: gemeinsames Skript (Prototyp)
   1. Lesemodus vor dem ersten Zeichnen setzen (Skript im <head>, ohne defer).
   2. Menü und Lesemodus-Feld auf- und zuklappen (Esc schließt).
   3. Fachseite: In der Maßstabsleiste die Stufe markieren, die gerade zu sehen ist.
   3b. Am Handy lange Abschnitte einklappen (gardenKlapp, CSS Abschnitt 42).
   4. bausteine.js nachladen: Vorlesen, Leselineal, Hilfen auf Abruf.
   Speichert nur im Browser (localStorage), sendet nichts. Ohne JavaScript bleibt
   jede Seite vollständig lesbar; es fehlen nur Lesemodus und Markierung. */
(function () {
  "use strict";
  /* Portal-Fassung: bausteine.js liegt neben diesem Skript (assets/garden/) */
  var BASIS = (document.currentScript && document.currentScript.src || "").replace(/garden\.js.*$/, "");
  var KEY = "garden.lesen";
  var OPTIONEN = {
    groesse: { titel: "Schriftgröße", teil: 0, werte: [["normal", "Normal"], ["gross", "Groß"], ["sehr-gross", "Sehr groß"]] },
    abstand: { titel: "Zeilenabstand", teil: 0, werte: [["normal", "Normal"], ["weit", "Weit"]] },
    textabstand: { titel: "Abstand zwischen Buchstaben", teil: 0, werte: [["normal", "Normal"], ["weit", "Weit"]] },
    schrift: { titel: "Schrift", teil: 0, werte: [["standard", "Standard"], ["andika", "Nur Andika"], ["atkinson", "Atkinson"]] },
    theme: { titel: "Darstellung", teil: 0, werte: [["papier", "Hell"], ["kontrast", "Hoher Kontrast"], ["dunkel", "Dunkel"]] },
    vorlesen: { titel: "Vorlesen", teil: 1, werte: [["aus", "Nur mit Knopf"], ["an", "Text antippen"]] },
    tempo: { titel: "Tempo beim Vorlesen", teil: 1, werte: [["langsam", "Langsam"], ["normal", "Normal"], ["schnell", "Schnell"]], start: "normal" },
    lineal: { titel: "Leselineal", teil: 1, werte: [["aus", "Aus"], ["an", "An"]] },
    ruhe: { titel: "Bewegung", teil: 1, werte: [["aus", "Normal"], ["an", "Ohne Bewegung"]] }
  };
  var TEILE = ["So sieht der Text aus", "Hilfen beim Lesen"];
  var BEOBACHTER = [];
  function start(k) { return OPTIONEN[k].start || OPTIONEN[k].werte[0][0]; }
  function laden() {
    var p = {};
    try { p = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { p = {}; }
    Object.keys(OPTIONEN).forEach(function (k) {
      var ok = OPTIONEN[k].werte.some(function (w) { return w[0] === p[k]; });
      if (!ok) p[k] = start(k);
    });
    return p;
  }
  function anwenden(p) {
    Object.keys(p).forEach(function (k) { document.documentElement.setAttribute("data-" + k, p[k]); });
  }
  var prefs = laden();
  anwenden(prefs);
  window.gardenLesen = {
    wert: function (k) { return prefs[k]; },
    beiAenderung: function (fn) { BEOBACHTER.push(fn); }
  };
  function setzen(k, v) {
    prefs[k] = v; anwenden(prefs);
    try { localStorage.setItem(KEY, JSON.stringify(prefs)); } catch (e) { /* ohne Speicher */ }
    BEOBACHTER.forEach(function (fn) { fn(k, v); });
  }
  window.gardenRuhig = function () {
    return prefs.ruhe === "an" || (window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
  };

  /* Kurze Kopfzeile (Felix 26.12.2026): sichtbar bleiben Biologie, Geografie, Modelle und Filme, Material.
     Der Rest steht unter „Mehr“. „Start“ ist der Schriftzug links. Die Links im HTML bleiben vollständig,
     dort muss nichts geändert werden. Im Menü am Handy stehen weiter alle Seiten. */
  var UNTER_MEHR = /(^|\/)(nachrichten|begriffe|kalender|bne)\/$/;
  document.documentElement.className += " js-nav";
  function kurzesMenue() {
    var nav = document.querySelector(".hauptnav");
    if (!nav) return;
    var links = Array.prototype.filter.call(nav.children, function (a) { return UNTER_MEHR.test(a.getAttribute("href") || ""); });
    if (!links.length) return;
    var huelle = document.createElement("span"), knopf = document.createElement("button"), liste = document.createElement("span");
    huelle.className = "nav-mehr";
    knopf.type = "button";
    knopf.className = "nav-mehr-knopf";
    knopf.textContent = "Mehr";
    knopf.setAttribute("aria-expanded", "false");
    knopf.setAttribute("aria-controls", "nav-mehr-liste");
    liste.className = "nav-mehr-liste";
    liste.id = "nav-mehr-liste";
    var hier = false;
    links.forEach(function (a) { if (a.getAttribute("aria-current")) hier = true; liste.appendChild(a); });
    if (!liste.querySelector('a[href$="bne/"]')) {
      var n = document.createElement("a");
      n.href = links[0].getAttribute("href").replace(/[a-z]+\/$/, "bne/");
      n.textContent = "Nachhaltigkeit";
      if (/\/bne\/(index\.html)?$/.test(location.pathname)) { n.setAttribute("aria-current", "page"); hier = true; }
      liste.appendChild(n);
    }
    if (hier) knopf.className += " ist-hier";
    function setzeOffen(auf) {
      knopf.setAttribute("aria-expanded", auf ? "true" : "false");
      huelle.className = auf ? "nav-mehr offen" : "nav-mehr";
    }
    knopf.addEventListener("click", function () { setzeOffen(knopf.getAttribute("aria-expanded") !== "true"); });
    document.addEventListener("click", function (e) { if (!huelle.contains(e.target)) setzeOffen(false); });
    huelle.addEventListener("focusout", function (e) { if (e.relatedTarget && !huelle.contains(e.relatedTarget)) setzeOffen(false); });
    document.addEventListener("keydown", function (e) {
      if ((e.key === "Escape" || e.key === "Esc") && huelle.className.indexOf("offen") > 0) { setzeOffen(false); knopf.focus(); }
    });
    huelle.appendChild(knopf);
    huelle.appendChild(liste);
    nav.appendChild(huelle);
  }

  function felder() {
    var knoepfe = document.querySelectorAll("[data-oeffnet]");
    Array.prototype.forEach.call(knoepfe, function (k) {
      var feld = document.getElementById(k.getAttribute("data-oeffnet"));
      if (!feld) return;
      k.hidden = false;
      k.setAttribute("aria-expanded", "false");
      k.setAttribute("aria-controls", feld.id);
      k.addEventListener("click", function () {
        var auf = k.getAttribute("aria-expanded") !== "true";
        Array.prototype.forEach.call(knoepfe, function (anderer) {
          if (anderer === k) return;
          anderer.setAttribute("aria-expanded", "false");
          var f = document.getElementById(anderer.getAttribute("data-oeffnet"));
          if (f) f.classList.remove("offen");
        });
        k.setAttribute("aria-expanded", auf ? "true" : "false");
        feld.classList.toggle("offen", auf);
        if (auf) { var erstes = feld.querySelector("a, input, button"); if (erstes) erstes.focus(); }
      });
    });
    document.addEventListener("keydown", function (e) {
      if (e.key !== "Escape" && e.key !== "Esc") return;
      Array.prototype.forEach.call(knoepfe, function (k) {
        if (k.getAttribute("aria-expanded") === "true") { k.click(); k.focus(); }
      });
    });
  }

  function lesemodus() {
    var ziel = document.getElementById("lesen-gruppen");
    if (!ziel) return;
    var spalten = TEILE.map(function (t, i) {
      var d = document.createElement("div");
      d.className = "lesen-teil";
      var h = document.createElement("p");
      h.className = "lesen-teil-titel";
      h.textContent = t;
      d.appendChild(h);
      ziel.appendChild(d);
      return d;
    });
    Object.keys(OPTIONEN).forEach(function (k) {
      var fs = document.createElement("fieldset");
      fs.className = "lesen-gruppe";
      fs.setAttribute("data-gruppe", k);
      var lg = document.createElement("legend");
      lg.textContent = OPTIONEN[k].titel;
      fs.appendChild(lg);
      var wahl = document.createElement("div");
      wahl.className = "wahl";
      OPTIONEN[k].werte.forEach(function (w) {
        var l = document.createElement("label");
        var i = document.createElement("input");
        i.type = "radio"; i.name = "lesen-" + k; i.value = w[0]; i.checked = prefs[k] === w[0];
        i.addEventListener("change", function () { setzen(k, w[0]); });
        var s = document.createElement("span");
        s.textContent = w[1];
        l.appendChild(i); l.appendChild(s); wahl.appendChild(l);
      });
      fs.appendChild(wahl);
      spalten[OPTIONEN[k].teil].appendChild(fs);
    });
    /* Probe: zeigt sofort, wie die Einstellung wirkt */
    var probe = document.createElement("div");
    probe.className = "lesen-probe";
    probe.innerHTML = '<p class="lesen-teil-titel">Probe</p><p class="lesen-probe-text" data-vorlesen-probe>Eine Zelle ist der kleinste Baustein des Lebens. Sie nimmt Stoffe auf und gibt Stoffe ab.</p>';
    var weg = document.createElement("button");
    weg.type = "button"; weg.className = "knopf lesen-zurueck"; weg.textContent = "Alles zurücksetzen";
    weg.addEventListener("click", function () {
      Object.keys(OPTIONEN).forEach(function (k) {
        var erst = start(k);
        setzen(k, erst);
        var r = ziel.querySelector('input[name="lesen-' + k + '"][value="' + erst + '"]');
        if (r) r.checked = true;
      });
    });
    probe.appendChild(weg);
    ziel.appendChild(probe);
  }

  /* Fachseite: aktive Stufe in der Leiste. Ältere Browser ohne
     IntersectionObserver zeigen die Leiste ohne Markierung. */
  function leiste() {
    var links = document.querySelectorAll(".leiste a[href^='#']");
    if (!links.length || !("IntersectionObserver" in window)) return;
    var zuLink = {};
    Array.prototype.forEach.call(links, function (a) { zuLink[a.getAttribute("href").slice(1)] = a; });
    function setze(id) {
      Array.prototype.forEach.call(links, function (a) {
        var an = a === zuLink[id];
        a.parentNode.classList.toggle("aktiv", an);
        if (an) a.setAttribute("aria-current", "location"); else a.removeAttribute("aria-current");
      });
    }
    var beob = new IntersectionObserver(function (eintraege) {
      eintraege.forEach(function (e) { if (e.isIntersecting) setze(e.target.id); });
    }, { rootMargin: "-35% 0px -60% 0px" });
    Object.keys(zuLink).forEach(function (id) { var el = document.getElementById(id); if (el) beob.observe(el); });
  }

  function nachladen() {
    var sc = document.createElement("script");
    sc.src = BASIS + "bausteine.js";
    document.head.appendChild(sc);
  }

  /* Seitenkopf: Fach aus dem Pfad oben ablesen (Biologie oder Geografie), für Farbmarke und Linie */
  function seitenfach() {
    var alle = document.querySelectorAll(".titel > p a[href]"), a = null;
    for (var i = 0; i < alle.length && !a; i++) if (alle[i].offsetParent !== null) a = alle[i]; /* versteckte Stunden überspringen */
    if (!a) return;
    var h = a.getAttribute("href");
    if (/biologie/.test(h)) document.documentElement.setAttribute("data-seitenfach", "bio");
    else if (/geografie/.test(h)) document.documentElement.setAttribute("data-seitenfach", "geo");
  }

  /* Zuletzt geöffnet: die letzten 8 Seiten (Adresse und Titel) bleiben nur auf diesem Gerät. Die Startseite zeigt 3. */
  window.gardenMerken = function () {
    var datei = location.pathname.split("/").pop() || "index.html";
    if (/^(index|404|impressum|datenschutz|hilfe)\.html$/.test(datei) || (datei === "stunde.html" && !location.hash)) return;
    var t = document.title.replace(/:\s*Lernportal.*$/, "").replace(/\s*\(Entwurf 5\)$/, "");
    var u = datei + location.hash, l = [];
    try { l = JSON.parse(localStorage.getItem("garden.zuletzt") || "[]") || []; } catch (x) { l = []; }
    l = [{ u: u, t: t }].concat(l.filter(function (x) { return x && x.u !== u; })).slice(0, 8);
    try { localStorage.setItem("garden.zuletzt", JSON.stringify(l)); } catch (x) { /* ohne Speicher */ }
  };

  /* Menü bleibt beim Scrollen als schmale Zeile stehen (CSS Abschnitt 37). Ein- und Ausschalten mit Abstand, damit nichts flackert. */
  function kopfzeile() {
    var h = document.documentElement, klein = false, wartet = false;
    function pruefen() {
      wartet = false;
      var y = window.pageYOffset || h.scrollTop;
      if (!klein && y > 140) { klein = true; h.classList.add("kopf-klein"); }
      else if (klein && y < 40) { klein = false; h.classList.remove("kopf-klein"); }
    }
    window.addEventListener("scroll", function () {
      if (wartet) return; wartet = true;
      (window.requestAnimationFrame || setTimeout)(pruefen);
    });
    pruefen();
  }
  /* Bildquellen kleiner setzen: in Bildunterschriften beginnt die Quelle bei „Foto:“, „Daten:“ … und kommt in span.bildquelle (CSS Abschnitt 38). */
  function bildquellen() {
    var re = /(Fotos?|Bild|Bilder|Daten|Quelle|Karte|Zeichnung|Mikrofoto|Aufnahme): |Eigener Film/;
    var caps = document.querySelectorAll("figcaption, .bildzeile");
    for (var i = 0; i < caps.length; i++) {
      var c = caps[i];
      if (c.querySelector(".bildquelle, .quelle")) continue;
      for (var n = c.firstChild; n; n = n.nextSibling) {
        if (n.nodeType !== 3) continue;
        var m = re.exec(n.nodeValue);
        if (!m) continue;
        var rest = n.splitText(m.index), span = document.createElement("span");
        span.className = "bildquelle";
        while (rest) { var weiter = rest.nextSibling; span.appendChild(rest); rest = weiter; }
        c.appendChild(span);
        break;
      }
    }
  }

  /* Einklappen am Handy (22.12., Felix: Seiten zu lang). Die Knöpfe stehen immer im Code, sichtbar und wirksam sind sie nur
     in schmalen Fenstern (CSS Abschnitt 42). Am Rechner, am Board und im Druck bleibt alles offen. */
  function klappKnopf(name) {
    var b = document.createElement("button");
    b.type = "button"; b.className = "klapp-knopf";
    b.setAttribute("aria-label", name + ": zeigen oder verbergen");
    return b;
  }
  function klappSetzen(box, auf) {
    var b = box.querySelector(".klapp-knopf");
    if (!b) return;
    box.classList.toggle("zu", !auf);
    b.setAttribute("aria-expanded", auf ? "true" : "false");
  }
  /* Zeichnungen und Regler messen ihre Breite neu, sobald sie zu sehen sind */
  function neuMessen() {
    var ev = document.createEvent("Event"); ev.initEvent("resize", false, false); window.dispatchEvent(ev);
  }
  var gardenKlapp = window.gardenKlapp = function (boxen, kopfWahl, zaehlWahl) {
    Array.prototype.forEach.call(boxen, function (box) {
      if (box.className.indexOf("klapp ") >= 0) return;
      var kopf = box.querySelector(kopfWahl);
      if (!kopf) return;
      var h = /^H\d$/.test(kopf.tagName) ? kopf : kopf.querySelector("h2, h3"), b = klappKnopf(h.textContent.replace(/\s+/g, " ").trim());
      if (zaehlWahl) {
        var z = document.createElement("span");
        z.className = "klapp-zahl klein"; z.textContent = box.querySelectorAll(zaehlWahl).length;
        h.appendChild(z);
      }
      kopf.classList.add("klapp-kopf"); h.classList.add("klapp-titel");
      h.appendChild(b);
      box.className = "klapp " + box.className;
      klappSetzen(box, false);
      b.addEventListener("click", function () {
        var auf = box.classList.contains("zu");
        klappSetzen(box, auf);
        if (auf) neuMessen();
      });
    });
  };
  gardenKlapp.oeffnen = function (box) { if (box) klappSetzen(box, true); };
  /* Bei Suche oder Filter alle Gruppen öffnen, danach wieder schließen */
  gardenKlapp.filter = function (boxen, aktiv) {
    if (!boxen.length || (!aktiv && !boxen[0].gardenGefiltert)) return;
    boxen[0].gardenGefiltert = aktiv;
    Array.prototype.forEach.call(boxen, function (b) { klappSetzen(b, aktiv); });
  };
  gardenKlapp.zahl = function (box, n) { var z = box.querySelector(".klapp-zahl"); if (z) z.textContent = n; };
  /* Ein Link auf eine Stelle in einem geschlossenen Abschnitt öffnet ihn */
  gardenKlapp.ziel = function (hash) {
    var id = "", el;
    try { id = decodeURIComponent(String(hash || "").replace(/^#/, "")); } catch (x) { return null; }
    el = id && document.getElementById(id);
    for (var k = el; k && k.classList; k = k.parentNode) if (k.classList.contains("zu")) { klappSetzen(k, true); neuMessen(); }
    return el || null;
  };
  /* Meldungen: am Handy zuerst Titel und 2 Zeilen, der Rest auf Tipp */
  window.gardenMeldungen = function (boxen) {
    Array.prototype.forEach.call(boxen, function (m) {
      var t = m.querySelector(".n-titel");
      if (!t || m.querySelector(".n-mehr")) return;
      var b = document.createElement("button");
      b.type = "button"; b.className = "n-mehr klein"; b.textContent = "Mehr";
      b.setAttribute("aria-expanded", "false");
      b.setAttribute("aria-label", "Mehr zu: " + t.textContent);
      m.classList.add("kurz");
      m.appendChild(b);
      b.addEventListener("click", function () {
        var auf = m.classList.contains("kurz");
        m.classList.toggle("kurz", !auf);
        b.textContent = auf ? "Weniger" : "Mehr";
        b.setAttribute("aria-expanded", auf ? "true" : "false");
        b.setAttribute("aria-label", (auf ? "Weniger zu: " : "Mehr zu: ") + t.textContent);
      });
    });
  };
  /* Lange Einleitungen: am Handy 2 Zeilen und „Mehr“ (CSS Abschnitt 43) */
  var gardenLang = window.gardenLang = function (texte) {
    Array.prototype.forEach.call(texte, function (p) {
      if (!p || p.textContent.length < 100 || p.classList.contains("text-lang")) return;
      var b = document.createElement("button");
      b.type = "button"; b.className = "text-mehr klein"; b.textContent = "Mehr lesen";
      b.setAttribute("aria-expanded", "false");
      p.classList.add("text-lang", "gekuerzt");
      p.parentNode.insertBefore(b, p.nextSibling);
      function setzen(auf) {
        p.classList.toggle("gekuerzt", !auf);
        b.textContent = auf ? "Weniger" : "Mehr lesen";
        b.setAttribute("aria-expanded", auf ? "true" : "false");
      }
      b.addEventListener("click", function () { setzen(p.classList.contains("gekuerzt")); });
      p.addEventListener("focusin", function () { setzen(true); });
    });
  };
  /* Lange Reihen gleicher Einträge: am Handy zuerst n, der Rest auf Tipp. Neu aufrufen, wenn sich die Liste ändert. */
  var gardenReihe = window.gardenReihe = function (liste, n, was) {
    if (!liste) return;
    var alt = liste.nextSibling;
    if (alt && alt.className === "reihe-mehr") alt.parentNode.removeChild(alt);
    liste.classList.remove("reihe-kurz");
    var k = liste.children;
    if (k.length <= n + 1) return;
    for (var i = 0; i < k.length; i++) k[i].classList.toggle("weitere", i >= n);
    liste.classList.add("reihe-kurz");
    var b = document.createElement("button");
    b.type = "button"; b.className = "reihe-mehr"; b.textContent = "Alle " + k.length + " " + was + " zeigen";
    b.addEventListener("click", function () {
      liste.classList.remove("reihe-kurz");
      b.parentNode.removeChild(b);
      var ziel = k[n].querySelector("a, button"); if (ziel) ziel.focus();
    });
    liste.parentNode.insertBefore(b, liste.nextSibling);
  };
  /* Zum Entdecken (biologie/entdecken/, geografie/entdecken/): die Schaustücke (Lineal, Mitose, Filme, Insel) beginnen am Handy geschlossen */
  function schaustuecke() {
    if (document.body.getAttribute("data-schau")) {
      var s = document.querySelectorAll("main > .reise, main > .abschnitt, main > .band > .rahmen");
      gardenKlapp(s, ".reise-kopf, .abschnitt-kopf");
    }
    /* Hilfe, Fakten-Check, Nachhaltigkeit, Für Lehrkräfte: Textblöcke beginnen am Handy als Überschriften */
    gardenKlapp(document.querySelectorAll(".hl-block, .f-gespraech > div, .f-fragen li > div, .bne-erkl > div"), "h3");
    gardenKlapp(document.querySelectorAll(".lk-seite .st-zwei > div:not(:first-child), .lk-seite [aria-labelledby='h-qr'] > div, .lk-seite [aria-labelledby='h-reg']"), ".abschnitt-kopf, h2");
    gardenLang(document.querySelectorAll(".sx-aktuell .abschnitt-kopf p, [aria-labelledby='h-dn'] .abschnitt-kopf p, [aria-labelledby='h-ziele'] .abschnitt-kopf p, [aria-labelledby='h-m'] .abschnitt-kopf p"));
    document.addEventListener("click", function (ev) {
      var a = ev.target.closest ? ev.target.closest("a[href^='#']") : null;
      if (a) gardenKlapp.ziel(a.getAttribute("href"));
    });
    window.addEventListener("hashchange", function () { gardenKlapp.ziel(location.hash); });
    if (location.hash) { var z = gardenKlapp.ziel(location.hash); if (z) z.scrollIntoView(); }
  }
  function bauen() { kurzesMenue(); seitenfach(); kopfzeile(); bildquellen(); schaustuecke(); felder(); lesemodus(); leiste(); nachladen(); window.gardenMerken(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", bauen);
  else bauen();
})();

/* Diagramme in echten Bildschirmpunkten: 1 Einheit im SVG = 1 Punkt. So bleibt die Schrift am Handy genauso groß wie am Laptop.
   gardenFlaeche(svg, hoehe) setzt den viewBox auf die sichtbare Breite, hoehe ist eine Zahl oder eine Funktion der Breite. gardenBreite(svg, fn) zeichnet neu, wenn sich die Breite ändert. */
window.gardenFlaeche = function (svg, hoehe) {
  var b = svg.clientWidth || Math.round(svg.getBoundingClientRect().width) || 640, h = Math.round(typeof hoehe === "function" ? hoehe(b) : hoehe);
  svg.setAttribute("viewBox", "0 0 " + b + " " + h);
  return { b: b, h: h };
};
window.gardenBreite = function (svg, fn) {
  var alt = svg.clientWidth;
  function neu() { if (svg.clientWidth !== alt) { alt = svg.clientWidth; fn(); } }
  window.addEventListener("resize", neu); window.addEventListener("load", neu);
};
/* Säule mit runden oberen Ecken, unten gerade */
window.gardenSaeule = function (x, y, b, h, r) { r = Math.max(0, Math.min(r == null ? 4 : r, h, b / 2)); return "M" + x + " " + (y + h) + "V" + (y + r) + "Q" + x + " " + y + " " + (x + r) + " " + y + "H" + (x + b - r) + "Q" + (x + b) + " " + y + " " + (x + b) + " " + (y + r) + "V" + (y + h) + "Z"; };
