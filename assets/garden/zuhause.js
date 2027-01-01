/* „Zu Hause lernen“ (zuhause/): zwei Einstiege, „Ich war krank“ (#krank) und „Ich übe für den Test“ (#test).
   Baut aus projects.json einen Plan. Lädt nach live.js und nutzt window.gardenLive.
   Auswahl und Haken bleiben in diesem Browser (localStorage „garden.zuhause“) und werden nie gesendet. ES5 für alte Tafeln. */
(function () {
  "use strict";
  var L = window.gardenLive, ziel = document.getElementById("zh-wahl"), KEY = "garden.zuhause";
  if (!L || !ziel) return;
  var e = L.e, plan = document.getElementById("zh-plan"), ansage = document.getElementById("zh-ansage"), loesch = document.getElementById("zh-loeschen");
  var ALLES = [], ST = [], O = null;
  var S = {};
  try { S = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (x) { S = {}; }
  ["weg", "v", "h", "q", "s"].forEach(function (k) { if (!S[k] || typeof S[k] !== "object") S[k] = {}; });
  function merken() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (x) { /* ohne Speicher geht alles, nur ohne Merken */ } }
  function modus() { return location.hash === "#test" ? "test" : location.hash === "#krank" ? "krank" : ""; }

  /* ---------- Stunden und ihr Material ---------- */
  function istCheck(p) { return /^Lerncheck/.test(p.title); }
  function klassen(p) { return (String(p.grade || "").match(/\d+/g) || []); }
  function passt(p) { return p.subject === S.f && klassen(p).indexOf(String(S.k)) >= 0; }
  function themen() {
    var l = [];
    ST.forEach(function (p) {
      if (!passt(p)) return;
      var r = O.reihe(p), t = l.filter(function (x) { return x.name === r; })[0];
      if (!t) l.push(t = { name: r, st: [], feld: p.themenfeld });
      t.st.push(p);
    });
    return l.filter(function (t) { return t.st.some(function (p) { return !istCheck(p); }); });
  }
  function thema() { return themen().filter(function (t) { return t.name === S.t; })[0] || null; }
  function seite(p) { return p.path; }
  /* „Erdbeben: Stunde 4: Alarm für Tokio“ wird unter dem Thema Erdbeben zu „Alarm für Tokio“ */
  function name(p) { return L.stundenTitel(p).replace(/^[^:]+: Stunde \d+: /, ""); }
  /* Alles, was zu einer Stunde gehört, nach Art. Nur Webseiten: Blätter stehen auf der Stundenseite. */
  function material(p) {
    var m = { weg: [], praes: [], ueb: [], blatt: false };
    function dazu(t, pf, art) {
      if (art === "Arbeitsblatt") { m.blatt = true; return; }
      if (!/^[a-z0-9][a-z0-9\/_-]*\/$/i.test(pf || "")) return;
      (art === "Lernweg" ? m.weg : art === "Präsentation" ? m.praes : art === "Hilfe" ? [] : m.ueb).push({ t: L.titel(t), u: pf });
    }
    if (p.type !== "Materialseite") dazu("Präsentation zur Stunde", p.path, "Präsentation");
    (p.dateien || []).forEach(function (d) { if (d && d.sichtbar !== false) dazu(d.titel, d.pfad, d.art); });
    ALLES.forEach(function (q) {
      if (q === p || ST.indexOf(q) >= 0 || q.type === "Interaktives Suchsel" || !q.reihe || q.reihe !== p.reihe || q.grade !== p.grade || q.folge == null || q.folge !== p.folge) return;
      if (!m.ueb.some(function (x) { return x.u === q.path; })) dazu(L.stundenTitel(q), q.path, "Übung");
    });
    return m;
  }
  function a(u, t) { return '<a href="' + e(L.root + u) + '">' + e(t) + "</a>"; }
  function kasten(p) { return p.begriffe && material(p).praes.length ? a("werkzeuge/karteikasten/#" + O.sid(p), "Begriffe im Karteikasten") : ""; }

  /* ---------- Bausteine der Auswahl ---------- */
  function knopf(art, wert, text, an, klasse) {
    return '<button type="button" class="zh-k' + (klasse ? " " + klasse : "") + '" data-art="' + art + '" data-wert="' + e(wert) + '" aria-pressed="' + (an ? "true" : "false") + '">' + e(text) + "</button>";
  }
  function gruppe(titel, inhalt, klasse) { return '<div class="zh-frage" role="group" aria-label="' + e(titel) + '"><h2>' + e(titel) + '</h2><div class="zh-reihe' + (klasse ? " " + klasse : "") + '">' + inhalt + "</div></div>"; }
  var WANN = [["1", "Morgen"], ["2", "In 2 oder 3 Tagen"], ["4", "In 4 Tagen oder später"]];
  var SICHER = [["0", "unsicher"], ["1", "geht so"], ["2", "sicher"]];

  function auswahl() {
    var m = modus(), h = "";
    document.querySelectorAll && Array.prototype.forEach.call(document.querySelectorAll("[data-modus]"), function (x) {
      if (x.getAttribute("data-modus") === m) x.setAttribute("aria-current", "true"); else x.removeAttribute("aria-current");
    });
    if (!m) { ziel.innerHTML = ""; return; }
    h += '<div class="zh-paar">' + gruppe("Deine Klasse", ["7", "8", "9", "10"].map(function (k) { return knopf("k", k, k, String(S.k) === k); }).join("")) +
      gruppe("Dein Fach", ["Biologie", "Geografie"].map(function (f) { return knopf("f", f, f, S.f === f); }).join("")) + "</div>";
    if (S.k && S.f) {
      var th = themen();
      h += th.length ? gruppe("Dein Thema", th.map(function (t) { return knopf("t", t.name, t.name, S.t === t.name); }).join(""))
        : '<p class="al-hinweis">Für ' + e(S.f) + " in Klasse " + e(S.k) + ' gibt es hier noch keine Stunden. Schau unter <a href="' + e(L.root) + 'alle/">Material</a> nach.</p>';
    }
    var t = thema();
    if (t && m === "krank") h += gruppe("Welche Stunden hast du verpasst?", t.st.map(function (p) { return knopf("v", O.sid(p), name(p), S.v[O.sid(p)], "zh-lang"); }).join(""), "zh-spalte");
    if (t && m === "test") {
      h += gruppe("Wann ist der Test?", WANN.map(function (w) { return knopf("w", w[0], w[1], S.w === w[0]); }).join(""));
      if (S.w) h += '<div class="zh-frage"><h2>Wie sicher bist du?</h2><p class="al-text">Erkläre zu jeder Stunde laut, was du noch weißt. Wähle dann ehrlich. Nur du siehst das.</p><ul class="zh-sicher">' + lernbar(t).map(function (p) {
        var id = O.sid(p);
        return '<li role="group" aria-label="' + e(name(p)) + '"><span>' + e(name(p)) + "</span><div>" + SICHER.map(function (s) { return knopf("s", id + "|" + s[0], s[1], S.s[id] === s[0]); }).join("") + "</div></li>";
      }).join("") + "</ul></div>";
    }
    ziel.innerHTML = h;
  }
  function lernbar(t) { return t.st.filter(function (p) { return !istCheck(p) && !/^LEK /.test(p.title); }); }

  /* ---------- Pläne ---------- */
  function schritt(id, html) {
    return '<li><label><input type="checkbox" data-haken="' + e(id) + '"' + (S.h[id] ? " checked" : "") + "><span>" + html + "</span></label></li>";
  }
  function krankPlan(t) {
    var l = t.st.filter(function (p) { return S.v[O.sid(p)]; });
    if (!l.length) return "";
    return '<h2 id="zh-h-plan" tabindex="-1">Das holst du nach</h2><p class="al-text">' + (l.length > 2 ? "Mach nicht alles auf einmal. Eine Stunde pro Tag reicht." : "Du brauchst nicht alles perfekt zu können. Fang oben an.") + "</p>" +
      l.map(function (p) {
        var id = O.sid(p), m = material(p), s = [];
        if (m.weg.length) s.push(schritt(id + "|w", "<b>Lerne allein:</b> " + a(m.weg[0].u, m.weg[0].t.replace(/^Allein lernen: /, "")) + ". Damit schaffst du das Wichtigste."));
        if (m.praes.length) s.push(schritt(id + "|p", (m.weg.length ? "<b>Schau nach</b>, was dir noch fehlt: " : "<b>Sieh dir</b> die Folien <b>an</b>: ") + a(m.praes[0].u, m.praes[0].t) + ". Gruppenaufgaben lässt du aus."));
        if (kasten(p)) s.push(schritt(id + "|b", "<b>Lerne</b> die Wörter: " + kasten(p)));
        if (m.ueb.length) s.push(schritt(id + "|u", "<b>Übe:</b> " + a(m.ueb[0].u, m.ueb[0].t)));
        if (p.type === "Materialseite") s.push(schritt(id + "|a", (m.blatt ? "<b>Hole</b> dir das Arbeitsblatt: " : "<b>Öffne</b> alles zur Stunde: ") + a(seite(p), "Seite der Stunde")));
        return '<section class="zh-stunde"><h3>' + e(name(p)) + '</h3><ul class="zh-liste">' + s.join("") + "</ul></section>";
      }).join("") +
      '<div class="zh-stunde"><h3><label for="zh-frage">Deine Frage für den Unterricht</label></h3><p class="al-text">Was hast du noch nicht verstanden? Schreibe es auf und frage in der nächsten Stunde.</p><textarea class="lm-g-schreib" id="zh-frage" rows="3">' + e(S.q[t.name + S.k] || "") + "</textarea></div>";
  }
  /* Eine Stunde im Testplan: erst selbst erklären, dann das Material, das am meisten übt */
  function testZeile(p, tag) {
    var m = material(p), id = "t" + tag + "|" + O.sid(p), l = [];
    if (m.weg.length) l.push(a(m.weg[0].u, m.weg[0].t));
    else if (m.ueb.length) l.push(a(m.ueb[0].u, m.ueb[0].t));
    if (kasten(p)) l.push(kasten(p));
    if (!l.length || (!m.weg.length && !m.ueb.length && m.praes.length)) l.push(a(m.praes.length ? m.praes[0].u : seite(p), m.praes.length ? "Folien ansehen" : "Seite der Stunde"));
    return schritt(id, "<b>" + e(name(p)) + "</b><br>" + l.join(" <span aria-hidden=\"true\">·</span> "));
  }
  function testPlan(t) {
    if (!S.w) return "";
    var alle = lernbar(t), offen = alle.filter(function (p) { return S.s[O.sid(p)] === "0"; }).concat(alle.filter(function (p) { return S.s[O.sid(p)] === "1"; }));
    var gewaehlt = alle.filter(function (p) { return S.s[O.sid(p)]; }).length;
    if (!gewaehlt) return "";
    var tage = S.w === "1" ? ["Heute"] : S.w === "2" ? ["Heute", "Morgen"] : ["Heute", "Morgen", "In 3 Tagen"], je = [], rest = [];
    if (S.w === "1") { rest = offen.slice(3); je = [offen.slice(0, 3)]; }
    else { je = tage.map(function () { return []; }); offen.forEach(function (p, i) { je[Math.floor(i * tage.length / offen.length)].push(p); }); }
    var checks = ST.filter(function (p) { return passt(p) && istCheck(p) && p.themenfeld === t.feld; });
    var h = '<h2 id="zh-h-plan" tabindex="-1">Dein Plan bis zum Test</h2>' +
      (gewaehlt < alle.length ? '<p class="al-text">Du hast ' + gewaehlt + " von " + alle.length + " Stunden eingeschätzt. Der Plan wächst mit.</p>" : "") +
      '<p class="al-text"><b>So übst du:</b> Erkläre das Thema der Stunde laut, ohne nachzusehen. Öffne dann das Material und prüfe dich.</p>';
    tage.forEach(function (n, i) {
      if (!je[i].length) return;
      h += '<section class="zh-stunde"><h3>' + n + '</h3><ul class="zh-liste">' + je[i].map(function (p) { return testZeile(p, i); }).join("") + "</ul></section>";
    });
    if (rest.length) h += '<p class="al-text">Für einen Abend reichen drei Stunden aus der Liste. Wenn du noch Kraft hast: ' + rest.map(function (p) { return e(name(p)); }).join(" / ") + "</p>";
    h += '<section class="zh-stunde"><h3>' + (S.w === "1" ? "Heute, ganz am Ende" : "Am Tag vor dem Test") + '</h3><ul class="zh-liste">' +
      schritt("t9|laut|" + t.name + S.k, "<b>Erkläre</b> alle Themen aus der Liste oben noch einmal laut, auch die sicheren.") +
      checks.map(function (p) { var m = material(p); return m.ueb.length ? schritt("t9|" + O.sid(p), "<b>Teste dich:</b> " + a(m.ueb[0].u, name(p))) : ""; }).join("") +
      schritt("t9|schlaf|" + t.name + S.k, "<b>Packe</b> deine Tasche und geh pünktlich schlafen. Im Schlaf merkt sich dein Gehirn, was du geübt hast.") + "</ul></section>";
    return h;
  }
  function planen() {
    var t = thema(), m = modus(), h = t ? (m === "krank" ? krankPlan(t) : m === "test" ? testPlan(t) : "") : "";
    plan.innerHTML = h; plan.hidden = !h;
    loesch.hidden = !(S.k || S.f);
  }

  /* ---------- Bedienung ---------- */
  function neu(art, wert) {
    auswahl(); planen();
    var z = Array.prototype.filter.call(ziel.querySelectorAll("button"), function (b) { return b.getAttribute("data-art") === art && b.getAttribute("data-wert") === wert; })[0];
    if (z) z.focus();
  }
  ziel.addEventListener("click", function (ev) {
    var b = ev.target; while (b && b !== ziel && b.nodeName !== "BUTTON") b = b.parentNode;
    if (!b || b === ziel) return;
    var art = b.getAttribute("data-art"), w = b.getAttribute("data-wert"), vorher = !plan.hidden;
    if (art === "v") { if (S.v[w]) delete S.v[w]; else S.v[w] = 1; }
    else if (art === "s") { var x = w.split("|"); S.s[x[0]] = x[1]; }
    else { if ((art === "k" || art === "f") && S[art] !== w) S.t = ""; S[art] = w; }
    merken(); neu(art, w);
    if (!vorher && !plan.hidden) ansage.textContent = "Dein Plan steht unter der Auswahl.";
  });
  plan.addEventListener("change", function (ev) {
    var id = ev.target.getAttribute("data-haken"); if (!id) return;
    if (ev.target.checked) S.h[id] = 1; else delete S.h[id];
    merken();
  });
  plan.addEventListener("input", function (ev) { if (ev.target.id === "zh-frage") { S.q[S.t + S.k] = ev.target.value; merken(); } });
  loesch.addEventListener("click", function () {
    if (!loesch.getAttribute("data-sicher")) { loesch.setAttribute("data-sicher", "1"); loesch.textContent = "Wirklich löschen?"; return; }
    try { localStorage.removeItem(KEY); } catch (x) { /* nichts zu tun */ }
    location.reload();
  });
  window.addEventListener("hashchange", function () { auswahl(); planen(); });

  L.alle(["projects.json", "themenfelder.json"], function (d) {
    O = L.ordnen(L.projekte(d[0]), d[1] || {}); ST = O.st; ALLES = O.faech;
    auswahl(); planen();
  }, function () { ziel.innerHTML = '<p class="al-hinweis">Die Stunden konnten nicht geladen werden. Lade die Seite neu.</p>'; });
})();
