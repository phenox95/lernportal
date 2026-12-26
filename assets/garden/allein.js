/* Seiten „Allein lernen“: Lernweg in vier Schritten für zu Hause. Aufbau und Bausteine: docs/allein-lernen.md.
   Fachinhalte stehen nur im HTML. Der Stand bleibt in diesem Browser (localStorage „garden.allein“) und wird nie gesendet.
   ES5 für alte Tafeln. Ohne JavaScript sind alle Schritte untereinander lesbar. */
(function () {
  "use strict";
  var KEY = "garden.allein";
  function $$(s, w) { return Array.prototype.slice.call((w || document).querySelectorAll(s)); }
  function neu(t, k, x) { var e = document.createElement(t); if (k) e.className = k; if (x != null) e.textContent = x; return e; }
  function knopf(x, k, f) { var b = neu("button", k || "knopf", x); b.type = "button"; b.addEventListener("click", f); return b; }
  function laden() { try { return JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { return {}; } }
  function sichern(a) { try { localStorage.setItem(KEY, JSON.stringify(a)); } catch (e) { /* ohne Speicher geht alles, nur ohne Merken */ } }
  function mischen(a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function zahl(t) { t = String(t).replace(/\s/g, ""); if (/^[-−–]?[1-9]\d{0,2}(\.\d{3})+(,\d+)?$/.test(t)) t = t.replace(/\./g, ""); t = t.replace(",", ".").replace(/^[−–]/, "-"); return /^-?\d*\.?\d+$/.test(t) ? parseFloat(t) : NaN; }
  function komma(n, st) { return n.toFixed(st).replace(".", ","); }

  /* ---------- Startseite: „Hier weitermachen“ ---------- */
  var halter = document.getElementById("al-offen");
  if (halter) {
    var alle = laden(), l = [];
    for (var id0 in alle) if (alle.hasOwnProperty(id0) && alle[id0] && alle[id0].u && !alle[id0].ende) l.push(alle[id0]);
    l.sort(function (a, b) { return (b.z || 0) - (a.z || 0); });
    l.slice(0, 3).forEach(function (x) {
      var li = neu("li"), a = neu("a", "", x.t);
      if (!/^[a-z0-9][a-z0-9\/-]*$/.test(x.u)) return;
      a.href = x.u; li.appendChild(a);
      li.appendChild(document.createTextNode(" (Schritt " + (x.s + 1) + " von " + x.n + ")"));
      halter.querySelector("ul").appendChild(li);
    });
    halter.hidden = !halter.querySelector("li");
  }

  var haupt = document.querySelector("[data-allein]");
  if (!haupt) return;
  document.documentElement.className += " js al-seite";
  var id = haupt.getAttribute("data-allein"), schritte = $$(".al-schritt", haupt);
  var st = laden()[id] || {};
  st.t = haupt.getAttribute("data-titel"); st.u = haupt.getAttribute("data-pfad"); st.n = schritte.length;
  st.s = Math.min(Math.max(0, st.s | 0), schritte.length - 1); st.f = st.f || {}; st.w = st.w || {};
  var begonnen = !!st.z;
  function merken() { st.z = new Date().getTime(); var a = laden(); a[id] = st; sichern(a); }

  /* ---------- Schritte ---------- */
  var wege = haupt.querySelector(".al-wege"), wk = schritte.map(function (s, i) {
    var li = neu("li"), b = knopf("", " ", function () { zeigen(i, true); });
    li.appendChild(b); wege.appendChild(li); return b;
  });
  function malen() {
    wk.forEach(function (b, i) {
      b.innerHTML = "";
      if (st.f[i]) { var h = neu("span", "al-haken", "✓ "); h.setAttribute("aria-hidden", "true"); b.appendChild(h); }
      b.appendChild(document.createTextNode(schritte[i].getAttribute("data-name")));
      if (st.f[i]) b.appendChild(neu("span", "vh", " (erledigt)"));
      b.className = st.f[i] ? "fertig" : "";
      if (i === st.s) b.setAttribute("aria-current", "step"); else b.removeAttribute("aria-current");
    });
  }
  function fertig(el) {
    var i = schritte.indexOf(el);
    if (i >= 0 && !st.f[i]) { st.f[i] = 1; malen(); }
    merken();
  }
  function zeigen(i, springen) {
    if (window.gardenBausteine && window.speechSynthesis && speechSynthesis.speaking) window.gardenBausteine.stopp();
    st.s = i;
    schritte.forEach(function (s, j) { s.classList[i === j ? "add" : "remove"]("an"); });
    malen();
    if (springen) {
      merken();
      var h = schritte[i].querySelector("h2"); h.setAttribute("tabindex", "-1");
      try { h.focus({ preventScroll: true }); } catch (e) { h.focus(); }
      window.scrollTo(0, schritte[i].getBoundingClientRect().top + window.pageYOffset - wege.parentNode.parentNode.offsetHeight);
    }
  }
  schritte.forEach(function (s, i) {
    var p = neu("div", "al-weiter");
    if (i < schritte.length - 1) p.appendChild(knopf("Weiter: " + schritte[i + 1].getAttribute("data-name"), "knopf voll", function () {
      if (!s.hasAttribute("data-erst")) fertig(s);
      zeigen(i + 1, true);
    }));
    if (i) p.appendChild(knopf("Zurück", "knopf", function () { zeigen(i - 1, true); }));
    s.appendChild(p);
  });
  function rm(w) {
    var p = w.querySelector(".al-rm"); if (!p) { p = neu("p", "al-rm"); w.appendChild(p); }
    p.setAttribute("aria-live", "polite");
    return function (t, art) { p.textContent = t; p.className = "al-rm" + (art ? " " + art : ""); };
  }
  /* Übungsschritt ist erledigt, wenn alle Aufgaben darin gelöst sind */
  function geloest(el) {
    el.setAttribute("data-geloest", "");
    st.w["g-" + el.id] = 1;
    var s = el; while (s && !/\bal-schritt\b/.test(s.className)) s = s.parentNode;
    if (s && !$$("[data-aufgabe]", s).some(function (x) { return !x.hasAttribute("data-geloest"); })) fertig(s); else merken();
  }

  /* ---------- Vermutung: jede Wahl ist in Ordnung, wird später wieder gezeigt ---------- */
  $$("[data-vermutung]", haupt).forEach(function (w) {
    var b = $$(".al-wahl button", w), sag = rm(w); /* ohne die Vorlesen-Knöpfe */
    function an(i) { b.forEach(function (x, j) { x.setAttribute("aria-pressed", i === j ? "true" : "false"); }); echo(); }
    b.forEach(function (x, i) { x.type = "button"; x.addEventListener("click", function () { st.w.vermutung = i; an(i); sag("Gemerkt. Am Ende prüfst du deine Vermutung.", "gut"); merken(); }); });
    function echo() { $$("[data-echo]", haupt).forEach(function (e) { var i = st.w.vermutung; e.hidden = i == null || !b[i]; if (!e.hidden) e.querySelector("span").textContent = "„" + b[i].textContent + "“"; }); }
    if (st.w.vermutung != null) an(st.w.vermutung); else echo();
  });

  /* ---------- Schein-Wette: Der Schein fällt nach echter Zeit, s = ½ · g · t² ---------- */
  $$("[data-schein]", haupt).forEach(function (w) {
    var g = w.querySelector(".al-schein"), k = w.querySelector(".al-spiel-knopf"), sag = rm(w);
    var CM = 52.5, WEG = 6.35, T = Math.sqrt(2 * WEG / 981), zustand = 0, uhr, t0, bild, versuche = 0;
    function lage(cm) { g.setAttribute("transform", "translate(0 " + (cm * CM).toFixed(1) + ")"); }
    function jetzt() { return window.performance && performance.now ? performance.now() : new Date().getTime(); }
    function fallen() {
      zustand = 2; t0 = jetzt();
      (function lauf() {
        var t = (jetzt() - t0) / 1000; lage(Math.min(30, 0.5 * 981 * t * t));
        if (t < 0.25) bild = requestAnimationFrame(lauf);
      })();
      uhr = setTimeout(function () { ende(null); }, 2000);
    }
    function ende(t) {
      clearTimeout(uhr); zustand = 0; versuche++;
      k.className = "al-spiel-knopf"; k.textContent = "Noch einmal";
      if (t == null) sag("Der Schein ist schon unten. Tippe, sobald er fällt.", "nochmal");
      else if (t < 0.1) { cancelAnimationFrame(bild); lage(0.5 * 981 * t * t); sag("Gefangen nach " + komma(t, 2) + " Sekunden! So schnell reagiert kein Mensch. Du hast gut geraten. Schaffst du es noch einmal?", "gut"); }
      else if (t < T) { cancelAnimationFrame(bild); lage(0.5 * 981 * t * t); sag("Gefangen nach " + komma(t, 2) + " Sekunden! Das schafft man fast nur mit Raten. Schaffst du es noch einmal?", "gut"); }
      else sag("Vorbei! Der Schein war nach " + komma(T, 2) + " Sekunden durch. Du hast nach " + komma(t, 2) + " Sekunden getippt.", "nochmal");
      if (versuche >= 2) { var n = haupt.querySelector("[data-nach-wette]"); if (n) n.hidden = false; }
    }
    function los(e) {
      if (e && e.type !== "click" && e.preventDefault) e.preventDefault();
      if (zustand === 0) { lage(0); sag("Schau auf den Schein …"); zustand = 1; k.className = "al-spiel-knopf wartet"; k.textContent = "Tippe, sobald er fällt!"; uhr = setTimeout(fallen, 1300 + Math.random() * 2600); }
      else if (zustand === 1) { clearTimeout(uhr); zustand = 0; k.className = "al-spiel-knopf"; k.textContent = "Noch einmal"; sag("Zu früh. Der Schein ist noch gar nicht gefallen.", "nochmal"); }
      else ende((jetzt() - t0) / 1000);
    }
    if (window.PointerEvent) { k.addEventListener("pointerdown", los); k.addEventListener("click", function (e) { if (e.detail === 0) los(e); }); }
    else k.addEventListener("click", los);
    var nw = haupt.querySelector("[data-nach-wette]"); if (nw && st.w.vermutung == null) nw.hidden = true;
  });

  /* ---------- Schätzen: erst festlegen, dann auflösen. Mit Knöpfen oder mit Schieber (0 bis 100) ---------- */
  $$("[data-schaetzen]", haupt).forEach(function (w) {
    var auf = w.querySelector(".al-aufloesung"), sag = rm(w), regler = w.querySelector("input[type=range]"), nach = haupt.querySelector("[data-nach-wette]"), key = "s-" + w.id;
    function loesen() { auf.hidden = false; if (nach) nach.hidden = false; }
    auf.hidden = true; if (nach) nach.hidden = true;
    if (!regler) {
      var bs = $$(".al-wahl button", w), wahl = function (i) {
        bs.forEach(function (x, j) { x.setAttribute("aria-pressed", i === j ? "true" : "false"); });
        sag(bs[i].getAttribute("data-warum"), bs[i].hasAttribute("data-ok") ? "gut" : "nochmal"); loesen();
      };
      bs.forEach(function (b, i) { b.type = "button"; b.addEventListener("click", function () { if (st.w[key] == null) st.w[key] = i; wahl(i); merken(); }); });
      if (st.w[key] != null && bs[st.w[key]]) wahl(st.w[key]);
      return;
    }
    var feld = w.querySelector(".al-hundert"), aus = w.querySelector("output"), soll = parseInt(regler.getAttribute("data-soll"), 10), p = neu("p", "al-knoepfe"), n, z = [];
    for (n = 0; n < 100; n++) { z.push(neu("i")); feld.appendChild(z[n]); }
    function malen3(offen) {
      var x = parseInt(regler.value, 10); aus.textContent = x;
      z.forEach(function (e, i) { e.className = offen ? (i < soll ? "voll" : i < x ? "zuviel" : "") : i < x ? "voll" : ""; });
    }
    function zeig() {
      var x = parseInt(regler.value, 10), d = Math.abs(x - soll);
      regler.disabled = true; k.hidden = true; malen3(true); loesen();
      sag((d <= 5 ? "Sehr nah dran! " : d <= 15 ? "Nicht schlecht. " : "Überrascht? ") + "Du hast " + x + " geschätzt. " + (regler.getAttribute("data-richtig") || "Richtig sind etwa " + soll + "."), d <= 15 ? "gut" : "nochmal");
    }
    var k = knopf("Schätzung festlegen", "knopf voll", function () { st.w[key] = parseInt(regler.value, 10); zeig(); merken(); });
    p.appendChild(k); w.insertBefore(p, auf);
    regler.addEventListener("input", function () { malen3(false); });
    if (st.w[key] != null) { regler.value = st.w[key]; zeig(); } else malen3(false);
  });

  /* ---------- Einstiege und Übungen, die sich abwechseln (Dezember 2026) ----------
     Mit data-einstieg gehört der Baustein zum Rätsel: Danach erscheint data-nach-wette, nichts wird bewertet. */
  function einstieg(w) {
    var nach = w.hasAttribute("data-einstieg") && haupt.querySelector("[data-nach-wette]"), key = "e-" + w.id;
    if (nach && !st.w[key]) nach.hidden = true;
    return { war: !!st.w[key], fertig: function () { if (nach) { nach.hidden = false; st.w[key] = 1; merken(); } else geloest(w); } };
  }

  /* Bild antippen: Punkte mit data-ziel auf dem Bild, Suchaufträge in .al-suche. Jeder falsche Punkt erklärt sich selbst (data-text). */
  $$("[data-tippbild]", haupt).forEach(function (w) {
    var punkte = $$(".al-punkt", w), fragen = $$(".al-suche > li", w), sag = rm(w), e = einstieg(w), i = 0, ruhe = "";
    punkte.forEach(function (p, n) {
      p.type = "button"; p.textContent = n + 1; p.setAttribute("aria-label", "Punkt " + (n + 1));
      p.addEventListener("click", function () {
        if (i >= fragen.length) return;
        var f = fragen[i];
        if (p.getAttribute("data-ziel") !== f.getAttribute("data-ziel")) { sag(p.getAttribute("data-text"), "nochmal"); return; }
        p.className = "al-punkt gut"; p.disabled = true; f.className = "gut"; i++;
        f.appendChild(neu("b", "", " Punkt " + (n + 1)));
        ruhe = f.getAttribute("data-gut") || "Richtig.";
        zeig();
      });
    });
    function zeig() {
      fragen.forEach(function (f, n) { f.hidden = n > i; });
      if (i < fragen.length) { sag(ruhe, ruhe && "gut"); return; }
      sag(ruhe + " " + (w.getAttribute("data-gut") || ""), "gut"); e.fertig();
    }
    if (e.war && w.hasAttribute("data-einstieg")) {
      fragen.forEach(function (f) { punkte.forEach(function (p) { if (p.getAttribute("data-ziel") === f.getAttribute("data-ziel")) p.click(); }); });
    } else zeig();
  });

  /* Vorhersagen: zu jedem Ding eine von zwei Antworten (data-wahl="weg|noch da"), dann auflösen */
  $$("[data-vorhersage]", haupt).forEach(function (w) {
    var li = $$(".al-dinge > li", w), namen = w.getAttribute("data-wahl").split("|"), sag = rm(w), e = einstieg(w), los = w.hasAttribute("data-einstieg"), p = neu("p", "al-knoepfe");
    li.forEach(function (x) {
      var d = neu("div", "al-zweier"); x.__b = namen.map(function (n, j) {
        var b = knopf(n, " ", function () { x.__w = j; x.__b.forEach(function (y, k) { y.setAttribute("aria-pressed", k === j ? "true" : "false"); }); sag(""); });
        b.setAttribute("aria-pressed", "false"); b.setAttribute("aria-label", x.querySelector("b").textContent + ": " + n); d.appendChild(b); return b;
      });
      x.appendChild(d);
    });
    var k = knopf(w.getAttribute("data-knopf") || "Auflösen", "knopf voll", function () {
      if (li.some(function (x) { return x.__w == null; })) { sag("Lege dich zuerst bei allen fest.", "nochmal"); return; }
      aufloesen();
    });
    p.appendChild(k); w.insertBefore(p, w.querySelector(".al-rm"));
    function aufloesen() {
      var gut = 0;
      li.forEach(function (x) {
        var soll = parseInt(x.getAttribute("data-soll"), 10), ok = x.__w === soll;
        if (ok) gut++;
        if (!ok && !los) { x.__b[x.__w].setAttribute("aria-pressed", "false"); x.__w = null; }
        if (ok || los) {
          x.setAttribute("data-offen", ""); x.__b.forEach(function (b, j) { b.disabled = true; b.className = j === soll ? "gut" : ""; });
        }
        var t = x.querySelector(".al-warum"); if (!t) { t = neu("span", "al-warum"); x.appendChild(t); }
        t.textContent = ok || los ? x.getAttribute("data-warum") : x.getAttribute("data-tipp");
      });
      if (los) { k.hidden = true; sag(w.getAttribute("data-gut"), "gut"); e.fertig(); return; }
      if (gut === li.length) { k.hidden = true; sag(w.getAttribute("data-gut"), "gut"); e.fertig(); }
      else sag(gut + " von " + li.length + " stimmen. Lies die Tipps und entscheide dort neu.", "nochmal");
    }
    if (los && e.war) { li.forEach(function (x) { x.__w = parseInt(x.getAttribute("data-soll"), 10); x.__b[x.__w].setAttribute("aria-pressed", "true"); }); aufloesen(); }
  });

  /* Fehlertext: falsche Sätze antippen. Mit data-treffer="Zucker gefunden." werden gesuchte Wörter gesammelt. data-falsch ist der berichtigte Satz, data-warum gehört zu richtigen Sätzen. */
  $$("[data-fehlertext]", haupt).forEach(function (w) {
    var wort = w.getAttribute("data-treffer"), s = $$(".al-satz", w), falsch = s.filter(function (x) { return x.hasAttribute("data-falsch"); }), sag = rm(w), da = 0;
    s.forEach(function (x) {
      x.type = "button";
      x.addEventListener("click", function () {
        if (!x.hasAttribute("data-falsch")) { sag((wort ? "" : "Dieser Satz stimmt. ") + (x.getAttribute("data-warum") || ""), "nochmal"); return; }
        var alt = x.textContent, d = neu(wort ? "span" : "del", "", alt); x.textContent = ""; x.appendChild(d); x.appendChild(document.createTextNode(wort ? ": " : " ")); x.appendChild(neu("ins", "", x.getAttribute("data-falsch")));
        x.className = "al-satz gut"; x.disabled = true; da++;
        if (da < falsch.length) sag((wort || "Fehler gefunden.") + " " + da + " von " + falsch.length + ".", "gut");
        else { sag("Alle " + da + (wort ? " gefunden. " : " Fehler gefunden. ") + (w.getAttribute("data-gut") || ""), "gut"); geloest(w); }
      });
    });
  });

  /* Stoppuhr für kleine Versuche zu Hause: data-stoppuhr = Sekunden, data-phasen = [[ab Sekunde, "Ansage"], …] */
  $$("[data-stoppuhr]", haupt).forEach(function (w) {
    var ges = parseInt(w.getAttribute("data-stoppuhr"), 10), ph = JSON.parse(w.getAttribute("data-phasen")), e = einstieg(w), z = w.querySelector(".al-uhr"), sag = rm(w), takt, t0;
    function stand(r) { z.textContent = r; }
    function ende(t) { clearInterval(takt); takt = null; stand(0); k.textContent = "Noch einmal"; o.hidden = true; sag(t, "gut"); e.fertig(); }
    var k = knopf("Uhr starten", "knopf voll", function () {
      if (takt) { clearInterval(takt); takt = null; stand(ges); k.textContent = "Uhr starten"; sag(""); return; }
      t0 = new Date().getTime(); k.textContent = "Abbrechen"; tick(); takt = setInterval(tick, 250);
    }), o = knopf(w.getAttribute("data-ohne"), "knopf", function () { ende(w.getAttribute("data-ohne-text")); }), p = neu("p", "al-knoepfe"), zuletzt;
    function tick() {
      var s = Math.floor((new Date().getTime() - t0) / 1000), a = "";
      if (s >= ges) { zuletzt = ""; ende(w.getAttribute("data-gut")); return; }
      ph.forEach(function (x) { if (s >= x[0]) a = x[1]; });
      stand(ges - s); if (a !== zuletzt) { zuletzt = a; sag(a); }
    }
    p.appendChild(k); p.appendChild(o); w.insertBefore(p, w.querySelector(".al-rm")); stand(ges);
    if (e.war) { o.hidden = true; }
  });

  /* Bildregler: Bilder einer Bewegung in .al-film, der Regler blättert. data-von und data-bis sind die gesuchten Bilder (ab 0). */
  $$("[data-bildregler]", haupt).forEach(function (w) {
    var b = $$(".al-film img", w), r = w.querySelector("input[type=range]"), sag = rm(w), e = einstieg(w), p = neu("p", "al-knoepfe"),
      von = parseInt(w.getAttribute("data-von"), 10), bis = parseInt(w.getAttribute("data-bis"), 10);
    function zeig() { var i = parseInt(r.value, 10); b.forEach(function (x, j) { x.style.visibility = i === j ? "visible" : "hidden"; }); }
    function gut() { k.hidden = true; sag(w.getAttribute("data-gut"), "gut"); e.fertig(); }
    var k = knopf(w.getAttribute("data-knopf"), "knopf voll", function () {
      var i = parseInt(r.value, 10);
      if (i < von || i > bis) sag(w.getAttribute("data-tipp"), "nochmal"); else gut();
    });
    p.appendChild(k); w.insertBefore(p, w.querySelector(".al-rm"));
    r.max = b.length - 1;
    r.addEventListener("input", function () { zeig(); if (!k.hidden) sag(""); });
    if (w.hasAttribute("data-einstieg") && e.war) { r.value = von; gut(); }
    zeig();
  });

  /* Falten: Ein Band liegt in einem Kasten von 10 cm mal 3 cm. Mehr Falten, mehr Band. Nur zum Ausprobieren. */
  $$("[data-falten]", haupt).forEach(function (w) {
    var r = w.querySelector("input[type=range]"), band = w.querySelector(".al-band"), aus = w.querySelector("output");
    function zeig() {
      var n = parseInt(r.value, 10), i, x, s = 1000 / Math.max(n, 1), u = s / 4, d = "M0 300", l = 10;
      if (!n) d += "H1000";
      else {
        /* Jede Falte: gerade hoch, Bogen, gerade herunter, zur nächsten Falte */
        for (i = 0; i < n; i++) { x = i * s; d += "H" + (x + u) + "V" + u + "A" + u + " " + u + " 0 0 1 " + (x + 3 * u) + " " + u + "V300H" + (x + s); }
        l = n * (2 * (300 - u) + Math.PI * u + 2 * u) / 100;
      }
      band.setAttribute("d", d);
      aus.textContent = n + (n === 1 ? " Falte: " : " Falten: ") + Math.round(l) + " cm Band auf 10 cm";
    }
    r.addEventListener("input", zeig); zeig();
  });

  /* Enthüllen: Ein Knopf zeigt, was danach passiert ist */
  $$("[data-enthuellen]", haupt).forEach(function (w) {
    var n = w.querySelector(".al-danach"), e = einstieg(w), k = knopf(w.getAttribute("data-knopf"), "knopf voll", function () { n.hidden = false; k.parentNode.hidden = true; e.fertig(); }), p = neu("p", "al-knoepfe");
    p.appendChild(k); n.hidden = true; w.insertBefore(p, w.querySelector(".al-vorhernach").nextSibling);
    if (e.war) { n.hidden = false; p.hidden = true; }
  });

  /* ---------- Stationen ansehen ---------- */
  $$("[data-stationen]", haupt).forEach(function (w) {
    var li = $$(".al-stationen > li", w), p = neu("div", "al-punkte"), i = 0, ges = {};
    p.setAttribute("role", "group"); p.setAttribute("aria-label", "Stationen");
    var b = li.map(function (x, n) { var y = knopf(String(n + 1), " ", function () { zeig(n); }); y.setAttribute("aria-label", "Station " + (n + 1) + ": " + x.querySelector("h3").textContent); p.appendChild(y); return y; });
    w.insertBefore(p, w.firstChild);
    var leiste = neu("p", "al-knoepfe"), vor = knopf("Nächste Station", "knopf voll", function () { zeig(i + 1); }), zur = knopf("Station zurück", "knopf", function () { zeig(i - 1); });
    leiste.appendChild(vor); leiste.appendChild(zur); w.appendChild(leiste);
    function zeig(n) {
      i = n; ges[n] = 1;
      li.forEach(function (x, j) { x.className = j === n ? "an" : ""; });
      b.forEach(function (x, j) { x.className = ges[j] ? "gesehen" : ""; if (j === n) x.setAttribute("aria-current", "true"); else x.removeAttribute("aria-current"); });
      vor.disabled = n === li.length - 1; zur.disabled = n === 0;
    }
    zeig(0);
  });

  /* ---------- Kette legen ---------- */
  $$("[data-kette]", haupt).forEach(function (w) {
    var vorrat = w.querySelector(".al-vorrat"), karten = $$(".al-karte", vorrat), sag = rm(w), liegt = [], ol = neu("ol", "al-kette");
    ol.setAttribute("aria-label", "Deine Kette");
    vorrat.parentNode.insertBefore(ol, vorrat.nextSibling);
    var leiste = neu("p", "al-knoepfe"); leiste.appendChild(knopf("Prüfen", "knopf voll", pruefen)); leiste.appendChild(knopf("Neu beginnen", "knopf", function () { liegt = []; mischen(karten).forEach(function (k) { vorrat.appendChild(k); }); sag(""); malen2(); }));
    w.insertBefore(leiste, w.querySelector(".al-rm"));
    karten.forEach(function (k, i) { k.type = "button"; k.__pos = i; k.addEventListener("click", function () { liegt.push(k); sag(""); malen2(); }); });
    function malen2(marken) {
      ol.innerHTML = "";
      karten.forEach(function (k) { k.hidden = liegt.indexOf(k) >= 0; });
      for (var n = 0; n < karten.length; n++) (function (n) {
        var li = neu("li"), k = liegt[n];
        if (k) {
          var b = knopf("", "al-karte" + (marken ? (n < marken.gut ? " gut" : n === marken.gut ? " nochmal" : "") : ""), function () { liegt.splice(n, 1); sag(""); malen2(); });
          b.innerHTML = k.innerHTML; b.setAttribute("title", "Antippen nimmt die Karte zurück"); li.appendChild(b);
        } else li.appendChild(neu("span", "al-frei", n === liegt.length ? "Tippe oben die nächste Karte an" : "frei"));
        ol.appendChild(li);
      })(n);
    }
    function pruefen() {
      /* Zwei gleiche Karten (zweimal „Nerv“) unterscheiden sich im Satz, darum zählt die genaue Position */
      for (var n = 0; n < liegt.length && liegt[n].__pos === n; n++);
      if (n === karten.length) { malen2({ gut: n }); sag(w.getAttribute("data-gut") || "Alles richtig. Du hast den ganzen Weg gelegt.", "gut"); geloest(w); return; }
      malen2({ gut: n });
      var richtig = karten.filter(function (k) { return k.__pos === n; })[0];
      sag((n ? "Bis Platz " + n + " stimmt es. " : "") + richtig.getAttribute("data-frage"), "nochmal");
    }
    mischen(karten).forEach(function (k) { vorrat.appendChild(k); });
    malen2();
  });

  /* ---------- Freie Antwort mit Vergleich ---------- */
  $$("[data-vergleich]", haupt).forEach(function (w) {
    var t = w.querySelector("textarea"), m = w.querySelector(".al-muster"), sag = rm(w), n = t.id;
    t.value = st.w[n] || ""; m.hidden = true;
    t.addEventListener("input", function () { st.w[n] = t.value; merken(); });
    var k = knopf("Mit einer Antwort vergleichen", "knopf voll", function () {
      if (t.value.replace(/\s/g, "").length < 15) { sag("Schreibe zuerst einen eigenen Satz. Er muss nicht perfekt sein.", "nochmal"); t.focus(); return; }
      m.hidden = false; k.hidden = true; sag("Hake ab, was in deinem Text steht. Ergänze, was fehlt.");
    }), p = neu("p", "al-knoepfe");
    p.appendChild(k); w.insertBefore(p, m);
    $$("input", m).forEach(function (c, i, a) { c.addEventListener("change", function () {
      if (a.every(function (x) { return x.checked; })) { sag("Alles drin. Stark erklärt.", "gut"); geloest(w); }
    }); });
  });

  /* ---------- Zahl eingeben, mit Hinweis zum Fehler ---------- */
  $$("[data-zahl]", haupt).forEach(function (w) {
    var felder = $$("input[data-soll]", w), sag = rm(w), p = neu("p", "al-knoepfe");
    p.appendChild(knopf("Prüfen", "knopf voll", function () {
      for (var i = 0; i < felder.length; i++) {
        var f = felder[i], x = zahl(f.value), soll = parseFloat(f.getAttribute("data-soll")), tol = parseFloat(f.getAttribute("data-tol") || "0.05"), name = f.getAttribute("data-teil");
        if (isNaN(x)) { sag("Teil " + name + ": Trage eine Zahl ein.", "nochmal"); f.focus(); return; }
        if (Math.abs(x - soll) > tol) {
          var hinweis = "Teil " + name + " stimmt noch nicht. " + f.getAttribute("data-sonst");
          JSON.parse(f.getAttribute("data-fehler") || "[]").forEach(function (z) { if (Math.abs(x - z[0]) <= z[1]) hinweis = "Teil " + name + ": " + z[2]; });
          sag(hinweis, "nochmal"); f.focus(); return;
        }
      }
      sag(w.getAttribute("data-gut"), "gut"); geloest(w);
    }));
    w.insertBefore(p, w.querySelector(".al-rm"));
  });

  /* ---------- Selbsttest: jede falsche Antwort bekommt ihre eigene Erklärung ---------- */
  $$("[data-test]", haupt).forEach(function (w) {
    var fragen = $$(".al-frage", w), ablauf, i, gut, erg = neu("div"), schritt = w;
    while (!/\bal-schritt\b/.test(schritt.className)) schritt = schritt.parentNode;
    var stand = neu("p", "al-stand"); w.insertBefore(stand, w.firstChild); w.appendChild(erg);
    var nach = haupt.querySelector("[data-nach-test]"); if (nach && !st.f[schritte.indexOf(schritt)]) nach.hidden = true;
    fragen.forEach(function (f) {
      var ul = f.querySelector(".al-wahl"), bs = $$("button", ul), sag = rm(f), w1 = knopf("Weiter", "knopf voll", function () { i++; zeig(); });
      w1.hidden = true; f.appendChild(w1); f.__weiter = w1; f.__sag = sag; f.__b = bs;
      bs.forEach(function (b) { b.type = "button"; b.addEventListener("click", function () {
        var ok = b.hasAttribute("data-ok");
        bs.forEach(function (x) { x.disabled = true; if (x.hasAttribute("data-ok")) x.className = "gut"; });
        if (!ok) b.className = "nochmal"; else gut.push(f);
        sag((ok ? "Richtig. " : "Noch nicht. ") + b.getAttribute("data-warum"), ok ? "gut" : "nochmal");
        w1.textContent = i < ablauf.length - 1 ? "Nächste Frage" : "Ergebnis zeigen"; w1.hidden = false; w1.focus();
      }); });
    });
    function start(l) { ablauf = l; i = 0; gut = []; erg.innerHTML = ""; fragen.forEach(function (f) {
      f.__sag(""); f.__weiter.hidden = true; f.__b.forEach(function (b) { b.disabled = false; b.className = ""; });
      var ul = f.querySelector(".al-wahl"); mischen($$("li", ul)).forEach(function (x) { ul.appendChild(x); }); }); zeig(); }
    function zeig() {
      fragen.forEach(function (f) { f.hidden = f !== ablauf[i]; });
      stand.textContent = i < ablauf.length ? "Frage " + (i + 1) + " von " + ablauf.length : "";
      if (i >= ablauf.length) ergebnis();
    }
    function liste(titel, l) { var d = neu("div"); d.appendChild(neu("h3", "", titel)); var ul = neu("ul"); l.forEach(function (f) { ul.appendChild(neu("li", "", f.getAttribute("data-kann"))); }); d.appendChild(ul); return d; }
    function ergebnis() {
      gut.forEach(function (f) { st.w["t-" + fragen.indexOf(f)] = 1; });
      ablauf.forEach(function (f) { if (gut.indexOf(f) < 0) delete st.w["t-" + fragen.indexOf(f)]; });
      var kann = fragen.filter(function (f) { return st.w["t-" + fragen.indexOf(f)]; }), offen = fragen.filter(function (f) { return kann.indexOf(f) < 0; });
      erg.innerHTML = ""; var d = neu("div", "al-listen");
      if (kann.length) d.appendChild(liste("Das kannst du schon", kann));
      if (offen.length) d.appendChild(liste("Das schaust du dir noch einmal an", offen));
      erg.appendChild(d);
      var p = neu("p", "al-knoepfe al-hinweis");
      if (offen.length) { p.appendChild(knopf(offen.length === 1 ? "Diese Frage noch einmal" : "Diese " + offen.length + " Fragen noch einmal", "knopf voll", function () { start(offen); })); p.appendChild(knopf("Stationen noch einmal ansehen", "knopf", function () { zeigen(1, true); })); }
      else p.appendChild(knopf("Test wiederholen", "knopf", function () { start(fragen); }));
      erg.appendChild(p);
      if (nach) nach.hidden = false;
      if (!offen.length) st.ende = 1;
      fertig(schritt);
    }
    if (st.f[schritte.indexOf(schritt)]) { ablauf = []; i = 0; gut = []; fragen.forEach(function (f) { f.hidden = true; }); ergebnis(); } else start(fragen);
  });

  /* ---------- Messwerte zu Hause: cm in Sekunden ---------- */
  $$("[data-messen]", haupt).forEach(function (w) {
    $$("input", w).forEach(function (f) {
      var aus = f.parentNode.parentNode.querySelector("output");
      function r() { var c = zahl(f.value); aus.textContent = c > 0 && c <= 40 ? komma(Math.sqrt(2 * c / 981), 2) + " s" : f.value ? "1 bis 40 cm" : "–"; }
      f.value = st.w[f.id] || ""; r();
      f.addEventListener("input", function () { st.w[f.id] = f.value; r(); merken(); });
    });
  });

  /* ---------- Eigene Beobachtungen zu Hause: nur merken ---------- */
  $$("[data-notizen]", haupt).forEach(function (w) {
    $$("input, select", w).forEach(function (f) {
      if (st.w[f.id]) f.value = st.w[f.id];
      function behalten() { st.w[f.id] = f.value; merken(); }
      f.addEventListener("input", behalten); f.addEventListener("change", behalten);
    });
  });

  $$("[data-loeschen]", haupt).forEach(function (b) {
    var sicher = false; b.hidden = false;
    b.addEventListener("click", function () {
      if (!sicher) { sicher = true; b.textContent = "Wirklich löschen?"; return; }
      var a = laden(); delete a[id]; sichern(a); location.reload();
    });
  });
  $$("[data-aufgabe]", haupt).forEach(function (a) { if (st.w["g-" + a.id]) a.setAttribute("data-geloest", ""); });

  if (st.f[st.s] && st.s < schritte.length - 1 && !st.f[st.s + 1]) st.s++;
  zeigen(st.s, false);
  var wm = haupt.querySelector("[data-willkommen]");
  if (wm && begonnen) { wm.hidden = false; wm.textContent = st.ende ? "Du hast diesen Lernweg schon geschafft. Du kannst alles noch einmal machen." : "Schön, dass du wieder da bist. Du machst bei Schritt " + (st.s + 1) + " weiter."; }
})();
