/* Garden-Seiten mit Live-Daten (Etappe 6 des Ausrollens, docs/garden-ausrollen.md).
   Die Seite nennt in <body data-live="…"> ihren Baustein. Dieses Skript lädt die JSON-Dateien des Portals
   (wie bisher assets/js/app.js), baut daraus die Inhalte im Garden-Stil und lädt danach das Bedienskript der Seite
   (data-danach am Skript-Tag). Nichts ist eingefroren: Neue Meldungen, Mythen und Materialien erscheinen sofort.
   Speichert nichts, sendet nichts. ES5 für alte Tafeln (keine Pfeilfunktionen, kein fetch, keine Promises). */
(function () {
  "use strict";
  var skript = document.currentScript;
  var BASIS = (skript && skript.src || "").replace(/[^\/]*$/, "");
  var ROOT = document.body.getAttribute("data-root");
  if (ROOT === null) ROOT = "../";
  var SEITE = document.body.getAttribute("data-live") || "";
  var MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"];

  function $(id) { return document.getElementById(id); }
  function e(s) {
    return String(s == null ? "" : s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;").replace(/'/g, "&#x27;");
  }
  function titel(t) { return String(t || "").split(" – ").join(": "); }
  function stundenTitel(p) {
    var t = p.title || "";
    ["Die Zelle – ", "Gesundheit – Krankheit – ", "Der Hundezuchtverein – "].forEach(function (w) {
      if (t.indexOf(w) === 0) t = t.slice(w.length);
    });
    return titel(t).replace(/^Stunde \d+: /, "");
  }
  function datum(d) {
    var t = String(d).split("-");
    return parseInt(t[2], 10) + ". " + MONATE[parseInt(t[1], 10) - 1] + " " + t[0];
  }
  function sicher(p) {
    return typeof p === "string" && /^[a-z0-9][a-z0-9\-_\/]*\/$/i.test(p) && p.indexOf("..") < 0 ? p : "";
  }
  function link(u) { return /^https:\/\//.test(u || "") ? u : "#"; }

  function holen(datei, fertig, fehler) {
    var x = new XMLHttpRequest();
    x.open("GET", ROOT + datei);
    x.onload = function () {
      if (x.status < 200 || x.status >= 300) return fehler(datei);
      var d;
      try { d = JSON.parse(x.responseText); } catch (err) { return fehler(datei); }
      fertig(d);
    };
    x.onerror = function () { fehler(datei); };
    x.send();
  }
  /* Mehrere Dateien laden, dann weiter(ergebnisse) in derselben Reihenfolge */
  function alle(dateien, weiter, fehler) {
    var erg = [], offen = dateien.length, kaputt = false;
    dateien.forEach(function (d, i) {
      holen(d, function (j) { erg[i] = j; if (--offen === 0 && !kaputt) weiter(erg); },
        function (f) { if (!kaputt) { kaputt = true; fehler(f); } });
    });
  }
  function projekteAus(j) {
    var l = Object.prototype.toString.call(j) === "[object Array]" ? j : (j && j.projects) || [];
    return l.filter(function (p) { return p && p.sichtbar !== false && sicher(p.path); });
  }
  function danach(dann) {
    var n = skript && skript.getAttribute("data-danach");
    if (!n) return;
    var s = document.createElement("script");
    s.src = BASIS + n;
    if (dann) s.onload = dann;
    document.body.appendChild(s);
  }
  function meldeFehler() {
    var m = document.querySelector("main");
    if (!m || $("live-fehler")) return;
    var p = document.createElement("p");
    p.id = "live-fehler";
    p.className = "kasten rahmen";
    p.setAttribute("role", "status");
    p.textContent = "Die Inhalte konnten gerade nicht geladen werden. Lade die Seite später noch einmal.";
    m.insertBefore(p, m.firstChild.nextSibling);
  }

  /* ---------- Nachrichten (nachrichten.json, projects.json) ---------- */
  var ARTEN = { "Medienbericht": "Bericht", "Regierung": "Regierung", "Position": "Position" };
  var KLAR = { "Medienbericht": "Ein Medium berichtet.", "Regierung": "Eine Behörde oder Regierung spricht.", "Position": "Eine Organisation vertritt eine Meinung." };

  function vorschau(x) {
    /* Hotlink aufs Bild der Quelle wie bisher, ohne Referrer. Bilder mit erkennbaren Personen nicht (Personenregel). */
    var b = x.bild || "";
    if (b.indexOf("https://") !== 0 || /merz/i.test(b)) return "";
    return '<img class="n-bild" src="' + e(b) + '" alt="" loading="lazy" decoding="async" referrerpolicy="no-referrer" onerror="this.remove()">';
  }
  function meldung(x, proj, gross) {
    var art = x.art || "Medienbericht", kurz = ARTEN[art] || art, bild = vorschau(x), h = gross ? "h2" : "h3";
    var mats = (x.material || []).map(function (pf) {
      var p = proj[pf];
      return p ? '<li><a href="' + e(ROOT + pf) + '">' + e(stundenTitel(p)) + "</a></li>" : "";
    }).join("");
    var bne = (x.bne || []).map(function (n) { return '<a href="' + e(ROOT) + 'bne/#ziel-' + e(n) + '">Ziel ' + e(n) + "</a>"; }).join("");
    var faecher = (x.faecher || []).join(", ");
    return '<article class="meldung' + (gross ? " gross" : "") + (bild ? " mit-bild" : "") + '" data-fach="' + e((x.faecher || []).join(" ")) +
      '" data-art="' + e(kurz) + '">' + bild +
      '<p class="n-meta klein"><time datetime="' + e(x.datum) + '">' + e(datum(x.datum)) + "</time><b>" + e(x.quelle) + '</b><span class="n-art">' + e(kurz) + "</span></p>" +
      "<" + h + ' class="n-titel"><a href="' + e(link(x.link)) + '" rel="noopener">' + e(titel(x.titel)) + "</a></" + h + ">" +
      '<p class="n-text">' + e(titel(x.einordnung)) + '</p><p class="n-art-erkl klein neben">' + e(KLAR[art] || "") + " Der Link öffnet die Seite der Quelle.</p>" +
      (mats ? '<div class="n-dazu"><p class="klein"><b>Dazu üben</b></p><ul>' + mats + "</ul></div>" : "") +
      '<p class="n-tags klein"><span class="fach">' + e(faecher) + "</span>" + (bne ? " " + bne : "") + "</p></article>";
  }
  function archiv(raw) {
    var ziel = $("n-archiv");
    if (!ziel) return;
    var heute = new Date().toISOString().slice(0, 10);
    var wochen = raw && raw.aktiv === true && raw.wochen && raw.wochen.length ? raw.wochen.filter(function (w) {
      return w && w.frage && w.ab && String(w.ab) <= heute;
    }).sort(function (a, b) { return a.ab < b.ab ? 1 : a.ab > b.ab ? -1 : 0; }) : [];
    ziel.innerHTML = wochen.length ? wochen.map(function (w, i) {
      var m = w.material && typeof w.material[0] === "string" ? w.material[0].split("/")[0] : "";
      var fach = m === "biologie" ? "Biologie" : m === "geografie" ? "Geografie" : "";
      var meta = [datum(w.ab), w.klasse, fach].filter(Boolean).join(" · ") + (i === 0 ? " · Aktuell" : "");
      return '<li><a href="' + e(ROOT) + "woche/?impuls=" + e(w.ab) + '"><span class="bne-m-titel">' + e(w.frage) +
        '</span><span class="klein neben"> ' + e(meta) + "</span></a></li>";
    }).join("") : '<li><p class="klein neben">Es gibt noch keine früheren Themen.</p></li>';
  }
  function nachrichten() {
    holen("impuls.json", archiv, function () { archiv(null); });
    alle(["nachrichten.json", "projects.json"], function (d) {
      var proj = {};
      projekteAus(d[1]).forEach(function (p) { proj[p.path] = p; });
      var liste = ((d[0] && d[0].eintraege) || []).slice().sort(function (a, b) { return a.datum < b.datum ? 1 : a.datum > b.datum ? -1 : 0; });
      if (liste.length) $("n-neu").innerHTML = meldung(liste[0], proj, true);
      var html = "", aktuell = null;
      liste.slice(1).forEach(function (x) {
        var m = String(x.datum).slice(0, 7);
        if (m !== aktuell) {
          if (aktuell) html += "</div>";
          aktuell = m;
          html += '<div class="n-monat"><h2 class="n-monat-kopf">' + MONATE[parseInt(m.slice(5), 10) - 1] + " " + m.slice(0, 4) + "</h2>";
        }
        html += meldung(x, proj, false);
      });
      if (aktuell) html += "</div>";
      $("n-liste").innerHTML = html;
      danach();
    }, meldeFehler);
  }

  /* ---------- Fakten-Check (mythen.json, nachrichten.json) ---------- */
  function fakten() {
    alle(["mythen.json", "nachrichten.json", "projects.json"], function (d) {
      var my = d[0] || {}, themen = {}, ths = my.themen || [];
      var fm = projekteAus(d[2]).filter(function (p) { return p.fakten === true; });
      $("f-material").innerHTML = fm.length ? '<h3 class="f-material-titel">Zum Üben im Unterricht</h3><ul class="bne-mats">' + fm.map(function (p) {
        return '<li><a href="' + e(ROOT + p.path) + '"><span class="bne-m-titel">' + e(stundenTitel(p)) + '</span><span class="klein neben"> ' +
          e([p.subject, p.grade].filter(Boolean).join(", ")) + "</span></a></li>";
      }).join("") + "</ul>" : "";
      ths.forEach(function (t) { themen[t.id] = t; });
      $("f-themen").innerHTML = '<button type="button" class="f-thema" data-t="alle" aria-pressed="true">Alle</button>' + ths.map(function (t) {
        return '<button type="button" class="f-thema" data-t="' + e(t.id) + '" aria-pressed="false">' + e(t.titel) + "</button>";
      }).join("");
      $("f-hinweise").innerHTML = ths.filter(function (t) { return t.hinweis; }).map(function (t) {
        return '<p class="klein neben f-hinweis" data-t="' + e(t.id) + '" hidden>' + e(t.hinweis) + "</p>";
      }).join("");
      $("f-karten").innerHTML = (my.mythen || []).filter(function (m) { return themen[m.thema]; }).map(function (m) {
        var q = m.quelle || {};
        return '<article class="f-karte" data-t="' + e(m.thema) + '" data-stimmt="' + (m.stimmt ? "ja" : "nein") + '">' +
          '<p class="klein neben">' + e(themen[m.thema].titel) + '</p><p class="f-aussage">„' + e(titel(m.aussage)) + "“</p>" +
          '<div class="f-tipp" role="group" aria-label="Stimmt das?"><button type="button" class="knopf" data-tipp="ja">Stimmt</button><button type="button" class="knopf" data-tipp="nein">Stimmt nicht</button></div>' +
          '<div class="f-antwort"><p class="f-urteil"><span class="f-wort">' + (m.stimmt ? "Stimmt" : "Mythos") + '</span><span class="f-richtig" aria-live="polite"></span></p><p>' + e(titel(m.fakt)) + "</p>" +
          '<p class="klein neben">Quelle: <a href="' + e(link(q.link)) + '" rel="noopener">' + e(q.name) + "</a> (externe Seite)</p></div></article>";
      }).join("");
      var nach = ((d[1] && d[1].eintraege) || []).slice().sort(function (a, b) { return a.datum < b.datum ? 1 : a.datum > b.datum ? -1 : 0; });
      $("f-wahl").innerHTML = '<option value="">Meldung wählen</option>' + nach.map(function (n, i) {
        var t = n.titel || "";
        return '<option value="' + i + '" data-link="' + e(link(n.link)) + '">' + e(n.quelle) + ": " + e(titel(t.length < 71 ? t : t.slice(0, 67) + " …")) + "</option>";
      }).join("");
      danach();
    }, meldeFehler);
  }

  /* ---------- Nachhaltigkeit (bne.json, projects.json) ----------
     Kacheln und Bildzeichen stehen fest in der Seite (17 Ziele). Live kommen Fragen, Texte und das Material dazu. */
  function bne() {
    alle(["bne.json", "projects.json"], function (d) {
      var ziele = {}, proj = projekteAus(d[1]);
      ((d[0] && d[0].ziele) || []).forEach(function (z) { ziele[z.nr] = z; });
      var kacheln = document.querySelectorAll(".bne-kachel"), i;
      for (i = 0; i < kacheln.length; i++) {
        var k = kacheln[i], nr = parseInt(k.getAttribute("href").replace("#ziel-", ""), 10), z = ziele[nr], panel = $("ziel-" + nr);
        if (!z || !panel) continue;
        var mats = proj.filter(function (p) { return (p.bne || []).indexOf(nr) >= 0 && (p.subject === "Biologie" || p.subject === "Geografie"); });
        mats.sort(function (a, b) {
          var x = a.subject + "|" + a.grade + "|" + a.title, y = b.subject + "|" + b.grade + "|" + b.title;
          return x < y ? -1 : x > y ? 1 : 0;
        });
        var nb = mats.filter(function (p) { return p.subject === "Biologie"; }).length, ng = mats.length - nb;
        k.className = "bne-kachel" + (mats.length ? "" : " leer");
        k.setAttribute("data-bio", nb);
        k.setAttribute("data-geo", ng);
        k.querySelector(".bne-k-zahl").innerHTML = nb && ng ? '<span class="bne-z-bio">' + nb + ' Bio</span><span class="bne-z-geo">' + ng + " Geo</span>"
          : (nb || ng) ? '<span class="bne-z-bio">' + (nb || ng) + " " + (nb ? "Bio" : "Geo") + "</span>" : "Noch nichts";
        var spalte = function (fach, kurz) {
          var ms = mats.filter(function (p) { return p.subject === fach; });
          if (!ms.length) return '<div class="bne-fach" data-fach="' + kurz + '"><h4>' + fach + '</h4><p class="klein neben">Noch kein Material.</p></div>';
          return '<div class="bne-fach" data-fach="' + kurz + '"><h4>' + fach + '</h4><ul class="bne-mats">' + ms.map(function (p) {
            return '<li><a href="' + e(ROOT + p.path) + '"><span class="bne-m-titel">' + e(stundenTitel(p)) + '</span><span class="klein neben">' + e(p.grade) + "</span></a></li>";
          }).join("") + "</ul></div>";
        };
        panel.innerHTML = '<p class="bne-kurz klein">Ziel ' + nr + ": " + e(z.kurz) + '</p><h3 id="hz-' + nr + '">' + e(z.frage) + "</h3><p>" + e(z.bedeutung) + "</p>" +
          '<div class="bne-faecher">' + spalte("Biologie", "bio") + spalte("Geografie", "geo") + "</div>";
      }
      danach();
    }, function () { meldeFehler(); danach(); });
  }

  /* ---------- Suchsel (projects.json und die Suchsel-Seiten selbst) ----------
     Gitter, Wortliste und Aufgabe 2 stehen nur in den Suchsel-Seiten. Sie werden hier gelesen und als #su-daten
     an suchsel.js übergeben, so wie es der Entwurf beim Bauen tat. */
  function seiteHolen(pfad, fertig) {
    var x = new XMLHttpRequest();
    x.open("GET", ROOT + pfad);
    x.onload = function () { fertig(x.status >= 200 && x.status < 300 ? new DOMParser().parseFromString(x.responseText, "text/html") : null); };
    x.onerror = function () { fertig(null); };
    x.send();
  }
  function text(el) { return el ? String(el.textContent || "").replace(/\s+/g, " ").replace(/^\s+|\s+$/g, "") : ""; }
  function suchselLesen(p, doc) {
    var g = doc && doc.querySelector("[data-gitter]"), a2 = doc && doc.getElementById("a2");
    if (!g) return null;
    while (a2 && a2.tagName !== "SECTION") a2 = a2.parentNode;
    var st = a2 && a2.querySelector("[data-stufe]"), op = text(a2 && a2.querySelector("strong.lp-op")), auf = text(a2 && a2.querySelector("p.lp-auftrag"));
    return {
      id: p.path.replace(/\/$/, "").split("/").pop().replace("suchsel-", ""),
      titel: titel(String(p.title || "").replace("Suchsel: ", "")), fach: p.subject, klasse: p.grade || "",
      reihe: p.reihe || "Suchsel", folge: p.folge == null ? null : p.folge, dauer: p.dauer || "",
      gitter: g.getAttribute("data-gitter"),
      woerter: [].map.call(doc.querySelectorAll("li[data-wort]"), function (li) { return [li.getAttribute("data-wort"), text(li)]; }),
      stufe: st ? parseInt(st.getAttribute("data-stufe"), 10) : 2, op: op,
      auftrag: auf.indexOf(op) === 0 ? auf.slice(op.length).replace(/^\s+/, "") : auf,
      hilfe: a2 ? [].map.call(a2.querySelectorAll("li"), text) : [],
      pdf: p.dateien && p.dateien[0] && p.dateien[0].pfad ? ROOT + p.dateien[0].pfad : ""
    };
  }
  function suchsel() {
    holen("projects.json", function (j) {
      var such = projekteAus(j).filter(function (p) { return p.type === "Interaktives Suchsel"; }), daten = [], offen = such.length;
      if (!offen) return meldeFehler();
      such.forEach(function (p, i) {
        seiteHolen(p.path, function (doc) {
          daten[i] = suchselLesen(p, doc);
          if (--offen === 0) suchselFertig(daten.filter(Boolean));
        });
      });
    }, meldeFehler);
  }
  function suchselFertig(daten) {
    var folge = function (d) { return d.folge == null ? 99 : d.folge; }, html = "";
    ["Biologie", "Geografie"].forEach(function (fach) {
      var fp = daten.filter(function (d) { return d.fach === fach; }).sort(function (a, b) {
        return folge(a) - folge(b) || (a.titel < b.titel ? -1 : a.titel > b.titel ? 1 : 0);
      });
      if (!fp.length) return;
      var reihen = [];
      fp.forEach(function (d) { if (reihen.indexOf(d.reihe) < 0) reihen.push(d.reihe); });
      html += '<section class="su-g-fach" data-fach="' + fach + '" aria-labelledby="h-' + fach.toLowerCase() + '"><h2 id="h-' + fach.toLowerCase() + '">' +
        fach + ", " + e(fp[0].klasse) + '</h2><div class="su-g-reihen">' + reihen.map(function (r) {
          return '<div class="su-g-reihe"><h3>' + e(r === "Suchsel" ? "Weitere Themen" : r) + '</h3><ul class="su-g-liste">' + fp.filter(function (d) { return d.reihe === r; }).map(function (d) {
            return '<li><a class="su-g-wahl" href="#s-' + e(d.id) + '" data-id="' + e(d.id) + '"><span class="su-g-titel">' + e(d.titel) + '</span><span class="su-g-meta">' +
              d.woerter.length + " Wörter" + (d.folge != null && d.reihe !== "Suchsel" ? ", Stunde " + d.folge : "") + "</span></a></li>";
          }).join("") + "</ul></div>";
        }).join("") + "</div></section>";
    });
    $("su-gruppen").innerHTML = html;
    $("su-zahl").textContent = daten.length + " Suchsel";
    var s = document.createElement("script");
    s.type = "application/json";
    s.id = "su-daten";
    s.textContent = JSON.stringify(daten);
    document.body.appendChild(s);
    danach();
  }

  /* ---------- Begriffe (projects.json, themenfelder.json und die Spielinhalte der Stunden) ----------
     Wie bisher (assets/js/begriffe.js): keine zweite Liste. Quelle sind die Blöcke <script id="lp-spiel-daten">
     mit "geprueft": true in den Seiten der Stunden. Ein Begriff aus mehreren Stunden steht einmal da, mit allen Fundstellen.
     Das Ergebnis bleibt nur für diese Sitzung im Browser (sessionStorage), damit Zurückblättern schnell geht. */
  var SYM = {"bolt": "<path fill=\"none\" stroke=\"currentColor\" stroke-linecap=\"round\" stroke-linejoin=\"round\" stroke-width=\"2\" d=\"M4 14a1 1 0 0 1-.78-1.63l9.9-10.2a.5.5 0 0 1 .86.46l-1.92 6.02A1 1 0 0 0 13 10h7a1 1 0 0 1 .78 1.63l-9.9 10.2a.5.5 0 0 1-.86-.46l1.92-6.02A1 1 0 0 0 11 14z\"/>", "cell": "<path fill=\"none\" stroke=\"currentColor\" stroke-linecap=\"round\" stroke-linejoin=\"round\" stroke-width=\"2\" d=\"M6 18h8M3 22h18m-7 0a7 7 0 1 0 0-14h-1m-4 6h2m-2-2a2 2 0 0 1-2-2V6h6v4a2 2 0 0 1-2 2Zm3-6V3a1 1 0 0 0-1-1H9a1 1 0 0 0-1 1v3\"/>", "cross": "<path fill=\"none\" stroke=\"currentColor\" stroke-linecap=\"round\" stroke-linejoin=\"round\" stroke-width=\"2\" d=\"M4 9a2 2 0 0 0-2 2v2a2 2 0 0 0 2 2h4a1 1 0 0 1 1 1v4a2 2 0 0 0 2 2h2a2 2 0 0 0 2-2v-4a1 1 0 0 1 1-1h4a2 2 0 0 0 2-2v-2a2 2 0 0 0-2-2h-4a1 1 0 0 1-1-1V4a2 2 0 0 0-2-2h-2a2 2 0 0 0-2 2v4a1 1 0 0 1-1 1z\"/>", "cycle": "<g fill=\"none\" stroke=\"currentColor\" stroke-linecap=\"round\" stroke-linejoin=\"round\" stroke-width=\"2\"><path d=\"M21 12a9 9 0 0 0-9-9a9.75 9.75 0 0 0-6.74 2.74L3 8\"/><path d=\"M3 3v5h5m-5 4a9 9 0 0 0 9 9a9.75 9.75 0 0 0 6.74-2.74L21 16\"/><path d=\"M16 16h5v5\"/></g>", "dna": "<path fill=\"none\" stroke=\"currentColor\" stroke-linecap=\"round\" stroke-linejoin=\"round\" stroke-width=\"2\" d=\"m10 16l1.5 1.5M14 8l-1.5-1.5M15 2c-1.798 1.998-2.518 3.995-2.807 5.993M16.5 10.5l1 1M17 6l-2.891-2.891M2 15c6.667-6 13.333 0 20-6m-2 0l.891.891M3.109 14.109L4 15m2.5-2.5l1 1M7 18l2.891 2.891M9 22c1.798-1.998 2.518-3.995 2.807-5.993\"/>", "drop": "<path fill=\"none\" stroke=\"currentColor\" stroke-linecap=\"round\" stroke-linejoin=\"round\" stroke-width=\"2\" d=\"M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5s-3.5-4-4-6.5c-.5 2.5-2 4.9-4 6.5S5 13 5 15a7 7 0 0 0 7 7\"/>", "exchange": "<path fill=\"none\" stroke=\"currentColor\" stroke-linecap=\"round\" stroke-linejoin=\"round\" stroke-width=\"2\" d=\"M8 3L4 7l4 4M4 7h16m-4 14l4-4l-4-4m4 4H4\"/>", "flag": "<path fill=\"none\" stroke=\"currentColor\" stroke-linecap=\"round\" stroke-linejoin=\"round\" stroke-width=\"2\" d=\"M4 22V4a1 1 0 0 1 .4-.8A6 6 0 0 1 8 2c3 0 5 2 7.333 2q2 0 3.067-.8A1 1 0 0 1 20 4v10a1 1 0 0 1-.4.8A6 6 0 0 1 16 16c-3 0-5-2-8-2a6 6 0 0 0-4 1.528\"/>", "globe": "<g fill=\"none\" stroke=\"currentColor\" stroke-linecap=\"round\" stroke-linejoin=\"round\" stroke-width=\"2\"><circle cx=\"12\" cy=\"12\" r=\"10\"/><path d=\"M12 2a14.5 14.5 0 0 0 0 20a14.5 14.5 0 0 0 0-20M2 12h20\"/></g>", "heart": "<path fill=\"none\" stroke=\"currentColor\" stroke-linecap=\"round\" stroke-linejoin=\"round\" stroke-width=\"2\" d=\"M2 9.5a5.5 5.5 0 0 1 9.591-3.676a.56.56 0 0 0 .818 0A5.49 5.49 0 0 1 22 9.5c0 2.29-1.5 4-3 5.5l-5.492 5.313a2 2 0 0 1-3 .019L5 15c-1.5-1.5-3-3.2-3-5.5\"/>", "leaf": "<g fill=\"none\" stroke=\"currentColor\" stroke-linecap=\"round\" stroke-linejoin=\"round\" stroke-width=\"2\"><path d=\"M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8c0 5.5-4.78 10-10 10\"/><path d=\"M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12\"/></g>", "mountain": "<path fill=\"none\" stroke=\"currentColor\" stroke-linecap=\"round\" stroke-linejoin=\"round\" stroke-width=\"2\" d=\"m8 3l4 8l5-5l5 15H2z\"/>", "network": "<g fill=\"none\" stroke=\"currentColor\" stroke-linecap=\"round\" stroke-linejoin=\"round\" stroke-width=\"2\"><rect width=\"6\" height=\"6\" x=\"16\" y=\"16\" rx=\"1\"/><rect width=\"6\" height=\"6\" x=\"2\" y=\"16\" rx=\"1\"/><rect width=\"6\" height=\"6\" x=\"9\" y=\"2\" rx=\"1\"/><path d=\"M5 16v-3a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v3m-7-4V8\"/></g>", "scale": "<g fill=\"none\" stroke=\"currentColor\" stroke-linecap=\"round\" stroke-linejoin=\"round\" stroke-width=\"2\"><path d=\"M12 3v18m7-13l3 8a5 5 0 0 1-6 0zV7\"/><path d=\"M3 7h1a17 17 0 0 0 8-2a17 17 0 0 0 8 2h1M5 8l3 8a5 5 0 0 1-6 0zV7m2 14h10\"/></g>", "thermo": "<path fill=\"none\" stroke=\"currentColor\" stroke-linecap=\"round\" stroke-linejoin=\"round\" stroke-width=\"2\" d=\"M14 4v10.54a4 4 0 1 1-4 0V4a2 2 0 0 1 4 0\"/>", "tree": "<g fill=\"none\" stroke=\"currentColor\" stroke-linecap=\"round\" stroke-linejoin=\"round\" stroke-width=\"2\"><path d=\"M10 10v.2A3 3 0 0 1 8.9 16H5a3 3 0 0 1-1-5.8V10a3 3 0 0 1 6 0m-3 6v6m6-3v3\"/><path d=\"M12 19h8.3a1 1 0 0 0 .7-1.7L18 14h.3a1 1 0 0 0 .7-1.7L16 9h.2a1 1 0 0 0 .8-1.7L13 3l-1.4 1.5\"/></g>"};
  var KURZ = { "Biologie": "Bio", "Geografie": "Geo" };
  function symbol(n) {
    return SYM[n] ? '<svg class="sym" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" ' +
      'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">' + SYM[n] + "</svg>" : "";
  }
  function sortkey(w) {
    return String(w).toLowerCase().replace(/ä/g, "a").replace(/ö/g, "o").replace(/ü/g, "u").replace(/ß/g, "ss").replace(/[^a-z0-9 ]/g, "");
  }
  function silbenPassen(wort, silben) {
    if (silben.indexOf("-") < 0) return false;
    var w = wort.replace(/\s*\(.*?\)/g, "").toLowerCase().replace(/[ \-]/g, ""), t = silben.toLowerCase().replace(/[ \-]/g, "");
    return w === t || (w.indexOf(t) === 0 && t.length >= 6);
  }
  /* Spielinhalte (lp-spiel-daten, nur "geprueft": true) aus vielen Seiten holen, höchstens 6 gleichzeitig.
     Ergebnis: { pfad: paare }. Bleibt eine Stunde lang in dieser Sitzung (sessionStorage), damit Zurückblättern schnell geht. */
  function spieleSammeln(pfade, fortschritt, fertig) {
    var CACHE = "garden-spiele-v1", c = null;
    try { c = JSON.parse(sessionStorage.getItem(CACHE) || "null"); } catch (err) { c = null; }
    if (c && c.zeit > Date.now() - 36e5 && pfade.every(function (q) { return c.geprueft.hasOwnProperty(q); })) return fertig(c.seiten);
    var seiten = {}, geprueft = {}, offen = pfade.length, naechste = 0;
    if (!offen) return fertig(seiten);
    function eine() {
      if (naechste >= pfade.length) return;
      var pfad = pfade[naechste++], x = new XMLHttpRequest();
      x.open("GET", ROOT + pfad);
      x.onload = function () { if (x.status >= 200 && x.status < 300) aufnehmen(pfad, x.responseText); weiter(pfad); };
      x.onerror = function () { weiter(pfad); };
      x.send();
    }
    function aufnehmen(pfad, text) {
      if (text.indexOf("lp-spiel-daten") < 0) return;
      var m = /<script[^>]*id="lp-spiel-daten"[^>]*>([\s\S]*?)<\/script>/.exec(text), d;
      if (!m) return;
      try { d = JSON.parse(m[1]); } catch (err) { return; }
      if (d && d.geprueft === true && d.paare && d.paare.length) seiten[pfad] = d.paare;
    }
    function weiter(pfad) {
      geprueft[pfad] = 1;
      offen--;
      if (fortschritt) fortschritt(pfade.length - offen, pfade.length);
      if (offen) return eine();
      try { sessionStorage.setItem(CACHE, JSON.stringify({ zeit: Date.now(), seiten: seiten, geprueft: geprueft })); } catch (err) { /* voll */ }
      fertig(seiten);
    }
    for (var i = 0; i < Math.min(6, pfade.length); i++) eine();
  }
  /* Alle Seiten, in denen Spielinhalte stehen können: Stunde, ihre Dateien und die Präsentation darunter */
  function spielPfade(proj) {
    var l = [], schon = {};
    var dazu = function (q) { if (q && sicher(q) && !schon[q]) { schon[q] = 1; l.push(q); } };
    proj.forEach(function (p) {
      dazu(p.path);
      (p.dateien || []).forEach(function (x) { if (x && x.sichtbar !== false && /\/$/.test(x.pfad || "")) dazu(x.pfad); });
    });
    return l;
  }
  function begriffe() {
    alle(["projects.json", "themenfelder.json"], function (d) {
      var proj = projekteAus(d[0]).filter(function (p) { return KURZ[p.subject]; }), felder = d[1] || {}, zahl = $("bg-treffer");
      function projektZu(pfad) {
        var best = null;
        proj.forEach(function (p) { if (pfad.indexOf(p.path) === 0 && (!best || p.path.length > best.path.length)) best = p; });
        return best;
      }
      spieleSammeln(spielPfade(proj), function (n, von) {
        if (zahl) zahl.textContent = "Begriffe werden gesammelt: " + n + " von " + von + " Seiten";
      }, function (seiten) {
        var reg = {};
        Object.keys(seiten).sort().forEach(function (pfad) {
          var p = projektZu(pfad);
          if (!p) return;
          var q = { fach: p.subject, klasse: String(p.grade || "").replace(/\D/g, ""), titel: stundenTitel(p), link: pfad, tf: p.themenfeld || "" };
          seiten[pfad].forEach(function (paar) {
            if (!paar || paar.length < 2 || !paar[0] || !paar[1]) return;
            var wort = String(paar[0]).trim(), k = sortkey(wort);
            if (!k) return;
            k += "|" + p.subject;   /* gleiches Wort in Bio und Geo kann etwas anderes bedeuten */
            var b = reg[k] || (reg[k] = { k: k, wort: wort, erkl: String(paar[1]).trim(), silben: paar[2] ? String(paar[2]).trim() : "", quellen: [] });
            if (!b.quellen.some(function (z) { return z.link === q.link; })) b.quellen.push(q);
          });
        });
        begriffeZeigen(Object.keys(reg).sort().map(function (k) { return reg[k]; }), felder);
        danach(themaAusAdresse);
      });
    }, meldeFehler);
  }
  /* Begriffe je Stunde für Do Now (Lehrkraft-Seite) und Karteikasten: window.STUNDEN_BEGRIFFE wie bisher die Datei
     assets/garden/daten/stunden-begriffe.js, aber live gesammelt. Danach startet das Bedienskript der Seite. */
  function stundenbegriffe() {
    alle(["projects.json", "themenfelder.json"], function (d) {
      var proj = projekteAus(d[0]), o = stundenOrdnen(proj, d[1] || {});
      var pfadeZu = function (p) {
        var l = (p.dateien || []).filter(function (x) { return x && x.art === "Präsentation" && sicher(x.pfad); }).map(function (x) { return x.pfad; });
        if (p.type !== "Materialseite") l.push(p.path);
        return l;
      };
      var alleP = [], schon = {};
      o.st.forEach(function (p) { pfadeZu(p).forEach(function (q) { if (!schon[q]) { schon[q] = 1; alleP.push(q); } }); });
      var hinweis = $("lk-dn") || $("kk-karte");
      spieleSammeln(alleP, function (n, von) {
        if (hinweis && !hinweis.getAttribute("data-fertig")) hinweis.innerHTML = '<p class="klein neben">Begriffe werden gesammelt: ' + n + " von " + von + " Seiten</p>";
      }, function (seiten) {
        window.STUNDEN_BEGRIFFE = o.st.map(function (p) {
          var gesehen = {}, paare = [];
          pfadeZu(p).forEach(function (q) {
            (seiten[q] || []).forEach(function (x) {
              if (!x || x.length < 2 || !x[0]) return;
              var w = String(x[0]).trim();
              if (gesehen[w.toLowerCase()]) return;
              gesehen[w.toLowerCase()] = 1;
              paare.push([w, String(x[1]).trim()]);
            });
          });
          return paare.length ? { id: o.sid(p), titel: stundenTitel(p), fach: p.subject, klasse: o.klasse(p), reihe: o.reihe(p), folge: p.folge == null ? null : p.folge, paare: paare } : null;
        }).filter(Boolean);
        if (hinweis) hinweis.setAttribute("data-fertig", "1");
        danach();
      });
    }, meldeFehler);
  }
  /* Alte Adressen begriffe/?fach=Biologie&nr=3.1 (Fachseiten, Stunden) öffnen die Ansicht „Nach Thema“ beim Themenfeld */
  function themaAusAdresse() {
    var f = /[?&]fach=([^&]+)/.exec(location.search), n = /[?&]nr=(\d+\.\d+)/.exec(location.search);
    if (!f || !n || !KURZ[decodeURIComponent(f[1])]) return;
    var z = $("t-" + KURZ[decodeURIComponent(f[1])].toLowerCase() + "-" + n[1].replace(".", "-")), k = document.querySelector('.bg-ansicht [data-ansicht="thema"]');
    if (k) k.click();
    if (z) z.scrollIntoView();
  }
  function eintragHtml(b) {
    var faecher = [], klassen = [];
    b.quellen.forEach(function (q) {
      if (faecher.indexOf(q.fach) < 0) faecher.push(q.fach);
      if (klassen.indexOf(q.klasse) < 0) klassen.push(q.klasse);
    });
    faecher.sort(); klassen.sort();
    var fund = b.quellen.map(function (q) {
      return '<li><a href="' + e(ROOT + q.link) + '">' + KURZ[q.fach] + " " + e(q.klasse) + ": " + e(q.titel) + "</a></li>";
    }).join("");
    return '<li class="bg-eintrag" data-f="' + faecher.map(function (f) { return KURZ[f].toLowerCase(); }).join(" ") + '" data-k="' + e(klassen.join(" ")) + '">' +
      '<h3 class="bg-wort"><button type="button" class="bg-wort-knopf" tabindex="-1">' + e(b.wort) + "</button>" +
      (silbenPassen(b.wort, b.silben) ? '<span class="bg-silben">' + e(b.silben) + "</span>" : "") + "</h3>" +
      '<p class="bg-erkl">' + e(b.erkl.charAt(0).toUpperCase() + b.erkl.slice(1)) + '</p><ul class="bg-fund klein">' + fund + "</ul></li>";
  }
  function begriffeZeigen(liste, felder) {
    var bu = {}, ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ".split("");
    liste.forEach(function (b) { var c = b.k.charAt(0).toUpperCase(); c = /[A-Z]/.test(c) ? c : "#"; (bu[c] = bu[c] || []).push(b); });
    $("bg-leiste-az").innerHTML = ALPHA.map(function (c) {
      return bu[c] ? '<a href="#b-' + c + '" data-bu="' + c + '">' + c + "</a>" : '<span class="leer" aria-hidden="true">' + c + "</span>";
    }).join("");
    $("bg-az").innerHTML = Object.keys(bu).sort().map(function (c) {
      return '<section class="bg-gruppe" id="b-' + c + '" aria-labelledby="h-b-' + c + '"><h2 class="bg-bu" id="h-b-' + c + '">' + c +
        '</h2><ul class="bg-liste">' + bu[c].map(eintragHtml).join("") + "</ul></section>";
    }).join("");
    var sprung = "", themen = "";
    ["Biologie", "Geografie"].forEach(function (fach) {
      (felder[fach] || []).forEach(function (t) {
        var drin = liste.filter(function (b) { return b.quellen.some(function (q) { return q.fach === fach && q.tf === t.nr; }); });
        if (!drin.length) return;
        var gid = "t-" + KURZ[fach].toLowerCase() + "-" + String(t.nr).replace(/\./g, "-");
        sprung += '<a href="#' + gid + '" data-bu="' + gid.slice(2) + '">' + symbol(t.icon) + " " + KURZ[fach] + " " + e(t.kurz) + "</a>";
        themen += '<section class="bg-gruppe bg-tgruppe" id="' + gid + '" aria-labelledby="h-' + gid + '"><div class="bg-tf-kopf">' + symbol(t.icon) +
          '<p class="bg-tf-nr klein neben">' + fach + " " + e(t.nr) + '</p><h2 class="bg-tf" id="h-' + gid + '">' + e(titel(t.titel)) + "</h2>" +
          '<p class="bg-tf-zahl klein">' + drin.length + ' Begriffe</p><div class="bg-ueben-wahl"><button type="button" class="knopf voll" data-ueben="quiz" data-gruppe="' + gid +
          '">Quiz</button><button type="button" class="knopf" data-ueben="karten" data-gruppe="' + gid + '">Karteikarten</button></div></div><ul class="bg-liste">' +
          drin.map(eintragHtml).join("") + "</ul></section>";
      });
    });
    $("bg-leiste-thema").innerHTML = sprung;
    var ub = $("bg-uebung");
    $("bg-thema").innerHTML = '<h2 class="vh">Begriffe nach Thema</h2>';
    $("bg-thema").appendChild(ub);
    $("bg-thema").insertAdjacentHTML("beforeend", themen);
    var nb = liste.filter(function (b) { return b.quellen.some(function (q) { return q.fach === "Biologie"; }); }).length;
    var ng = liste.filter(function (b) { return b.quellen.some(function (q) { return q.fach === "Geografie"; }); }).length;
    $("bg-zahlen").innerHTML = "<span><b>" + liste.length + '</b> Begriffe</span><span class="bne-z-bio">' + nb + ' Biologie</span><span class="bne-z-geo">' + ng + " Geografie</span>";
    if (location.hash) { var z = document.getElementById(location.hash.slice(1)); if (z) z.scrollIntoView(); }
  }

  /* ---------- Alle Stunden (projects.json, themenfelder.json; Begriffe beim Öffnen einer Stunde) ----------
     Eine Seite für jede Stunde, Adresse stunden/#b9-gesundheit-allergie. Übersicht und Stundenseiten entstehen aus
     projects.json. Die Begriffe der Stunde holt die Seite erst, wenn die Stunde geöffnet wird. */
  var STUNDE = ["Materialseite", "Interaktive Präsentation", "Präsentation"];
  var FACHK = { "Biologie": ["b", "bio"], "Geografie": ["g", "geo"] };
  var ART = { "Präsentation": "Präsentation", "Arbeitsblatt": "Arbeitsblatt (PDF)", "Übung": "Übung", "Lernweg": "Allein lernen", "Spiel": "Spiel", "Hilfe": "Hilfe",
    "Lernmodul": "Lernmodul", "Simulation": "Simulation", "Interaktive Übung": "Übung", "Interaktive Anwendung": "Übung", "Arbeitsblatt (Seite)": "Arbeitsblatt" };
  /* Stunden aus projects.json: welche, in welcher Reihenfolge, mit Kennung (b9-gesundheit-allergie) */
  function stundenOrdnen(proj, felder) {
    var faech = proj.filter(function (p) { return FACHK[p.subject]; });
    var st = faech.filter(function (p) { return STUNDE.indexOf(p.type) >= 0; });
    var sid = function (p) { var t = p.path.replace(/^\/+|\/+$/g, "").split("/"); return FACHK[p.subject][0] + String(t[1] || "").replace(/\D/g, "") + "-" + t.slice(2).join("-"); };
    var klasse = function (p) { return String(p.grade || "").replace(/Klasse /g, ""); };
    var tfName = function (p) { var f = (felder[p.subject] || []).filter(function (t) { return t.nr === p.themenfeld; })[0]; return f ? f.kurz : ""; };
    var reihe = function (p) { return (p.reihe || tfName(p) || "Weitere Stunden").split(" – ").join(" und "); };
    var kz = function (p) { return parseInt(String(p.grade || "").replace(/\D/g, "").slice(0, 2), 10) || 0; };
    var fol = function (p) { return p.folge == null ? 99 : p.folge; };
    var vgl = function (a, b) { return a < b ? -1 : a > b ? 1 : 0; };
    st.sort(function (a, b) { return vgl(a.subject, b.subject) || kz(a) - kz(b) || vgl(reihe(a), reihe(b)) || fol(a) - fol(b) || vgl(a.title, b.title); });
    return { faech: faech, st: st, sid: sid, klasse: klasse, tfName: tfName, reihe: reihe };
  }
  function stunden() {
    alle(["projects.json", "themenfelder.json"], function (d) {
      var proj = projekteAus(d[0]), felder = d[1] || {};
      var o = stundenOrdnen(proj, felder), faech = o.faech, st = o.st, sid = o.sid, klasse = o.klasse, tfName = o.tfName, reihe = o.reihe;
      var ziel = function (pf) {
        var q = proj.filter(function (x) { return x.path === pf; })[0];
        return q && q.type === "Interaktives Suchsel" ? ROOT + "suchsel/#s-" + pf.replace(/\/$/, "").split("/").pop().replace("suchsel-", "") : ROOT + pf;
      };
      var material = function (p) {
        var l = [];
        if (p.type !== "Materialseite") l.push(["Präsentation", p.path, "Präsentation", null]);
        (p.dateien || []).forEach(function (x) { if (x && x.pfad) l.push([x.titel || "", x.pfad, x.art || "", x.stufe]); });
        faech.forEach(function (q) {
          if (q === p || st.indexOf(q) >= 0 || q.type === "Interaktives Suchsel") return;
          if (q.reihe && q.reihe === p.reihe && q.folge === p.folge && q.grade === p.grade) l.push([String(q.title).split(" – ").pop(), q.path, q.type, null]);
        });
        return l;
      };
      var niveau = function (n) { return n === 1 || n === 2 || n === 3 ? ' <span class="lm-g-niveau" title="Niveau ' + ["Mindest", "Regel", "Erweiterung"][n - 1] + '">' + "●●●".slice(0, n) + "○○○".slice(0, 3 - n) + "</span>" : ""; };
      var reiheVon = function (p) { return st.filter(function (q) { return q.subject === p.subject && q.grade === p.grade && reihe(q) === reihe(p); }); };
      var link = function (q) { return "#" + sid(q); };
      var detail = function (p) {
        var r = reiheVon(p), i = r.indexOf(p), id = sid(p), mat = material(p);
        var praes = mat.filter(function (m) { return m[2] === "Präsentation"; });
        var infos = [];
        if (p.dauer) infos.push("Dauer: " + p.dauer);
        if (p.niveau) infos.push("Niveaustufen " + p.niveau);
        if (p.themenfeld) infos.push("Themenfeld " + p.themenfeld + " " + tfName(p));
        var weiter = (i > 0 ? '<a href="' + link(r[i - 1]) + '">Vorige Stunde: ' + e(stundenTitel(r[i - 1])) + "</a>" : "") +
          (i < r.length - 1 ? '<a href="' + link(r[i + 1]) + '">Nächste Stunde: ' + e(stundenTitel(r[i + 1])) + "</a>" : "");
        var vs = (p.verweise || []).map(function (v) { return [v, proj.filter(function (q) { return q.path === v.pfad; })[0]]; }).filter(function (x) { return x[1]; });
        return '<article class="sd-stunde" id="' + e(id) + '" data-fach="' + FACHK[p.subject][0] + '" aria-labelledby="h-' + e(id) + '">\n' +
          '<section class="titel rahmen">\n  <p class="klein neben"><a href="' + e(ROOT + FACHK[p.subject][1].replace("bio", "biologie").replace("geo", "geografie")) + '/">' + p.subject + "</a>, Klasse " + e(klasse(p)) + "," +
          (p.folge ? " Stunde " + e(p.folge) : "") + " im Thema " + e(reihe(p)) + '</p>\n  <div class="titel-text">\n    <div><h1 id="h-' + e(id) + '">' + e(stundenTitel(p)) +
          '</h1><p class="lead" style="margin-top:1.25rem">' + e(p.description || "") + '</p><p class="klein neben sd-infos">' + e(infos.join(" · ")) + "</p></div>\n" +
          (praes.length ? '    <div class="st-start"><a class="knopf voll" href="' + e(ziel(praes[0][1])) + '">Präsentation öffnen</a><p class="klein neben">Für das Board.</p></div>\n' : "") +
          '  </div>\n</section>\n<section class="abschnitt rahmen st-zwei">\n  <div><h2>Material</h2><ul class="st-material sd-material">' + mat.map(function (m) {
            return '<li><span class="sd-art">' + e(ART[m[2]] || m[2]) + '</span><a href="' + e(ziel(m[1])) + '">' + e(m[0]) + "</a>" + niveau(m[3]) +
              '<span class="klein neben">' + (/\.pdf$/.test(m[1]) ? "öffnet als PDF" : "") + "</span></li>";
          }).join("") + '</ul></div>\n  <div><h2>In diesem Thema</h2><ol class="sd-reihe">' + r.map(function (q) {
            return "<li" + (q === p ? ' class="jetzt" aria-current="page"' : "") + '><span class="sd-nr">' + (q.folge != null ? e(q.folge) : "·") + "</span>" +
              (q === p ? e(stundenTitel(q)) : '<a href="' + link(q) + '">' + e(stundenTitel(q)) + "</a>") + "</li>";
          }).join("") + '</ol><p class="sd-weiter">' + weiter + "</p></div>\n</section>\n" +
          '<div class="sd-begriffe" data-id="' + e(id) + '"></div>\n' +
          '<section class="abschnitt rahmen st-zwei">\n  ' + (vs.length ? '<div><h2 id="h-vw-' + e(id) + '">Passt dazu</h2><ul class="st-material">' + vs.map(function (x) {
            var q = x[1];
            return '<li><a href="' + e(st.indexOf(q) >= 0 ? link(q) : ziel(q.path)) + '">' + e(stundenTitel(q)) + '</a><span class="klein neben">' + e(x[0].grund || "") + "</span></li>";
          }).join("") + "</ul></div>" : "<div></div>") +
          '\n  <div><h2>Mit der Klasse teilen</h2><p class="mass">Die Klasse scannt den Code mit der Handykamera. Sie kommt dann genau auf diese Seite.</p>\n' +
          '    <div class="sd-teilen" data-teilen="' + e(id) + '"><p class="klein neben">Der Code erscheint hier, sobald die Seite geladen ist.</p></div></div>\n</section>\n' +
          '<p class="rahmen klein neben sd-zurueck"><a href="#alle">Alle Stunden</a> · <a href="' + e(ROOT + p.path) + '">Seite der Stunde</a></p>\n</article>\n';
      };
      var gruppen = [];
      st.forEach(function (p) {
        var k = [p.subject, klasse(p), reihe(p)].join("|");
        if (!gruppen.length || gruppen[gruppen.length - 1][0] !== k) gruppen.push([k, []]);
        gruppen[gruppen.length - 1][1].push(p);
      });
      var np = 0;
      $("sd-gruppen").innerHTML = gruppen.map(function (g) {
        var p0 = g[1][0];
        return '<section class="sd-gruppe" data-fach="' + FACHK[p0.subject][0] + '" data-klasse="' + e(klasse(p0).replace(/\D.*/, "")) + '"><h3><span class="sd-fach ' + FACHK[p0.subject][1] + '">' +
          p0.subject + "</span> Klasse " + e(klasse(p0)) + ": " + e(reihe(p0)) + '</h3><ol class="sd-liste">' + g[1].map(function (p) {
            var m = material(p), pr = m.some(function (x) { return x[2] === "Präsentation"; }), ab = m.filter(function (x) { return x[2] === "Arbeitsblatt"; }).length, marken = [];
            if (pr) { marken.push("Präsentation"); np++; }
            if (ab) marken.push(ab + " Arbeitsbl" + (ab === 1 ? "att" : "ätter"));
            return '<li data-praes="' + (pr ? "ja" : "nein") + '"><span class="sd-nr">' + (p.folge != null ? e(p.folge) : "·") + '</span><a href="' + link(p) + '">' +
              e(stundenTitel(p)) + '</a><span class="klein neben">' + e(marken.join(" · ")) + "</span></li>";
          }).join("") + "</ol></section>";
      }).join("");
      /* Gleich einklappen (nur am Handy wirksam), nicht erst wenn stunde.js geladen ist: sonst springt die Liste */
      if (window.gardenKlapp) window.gardenKlapp(document.querySelectorAll(".sd-gruppe"), "h3", ".sd-liste li");
      $("sd-zahlen").textContent = st.length + " Stunden, davon " + np + " mit Präsentation.";
      $("sd-details").innerHTML = st.map(detail).join("");
      var nachSid = {};
      st.forEach(function (p) { nachSid[sid(p)] = p; });
      var begriffeHolen = function () {
        var id = decodeURIComponent((location.hash || "").slice(1)), p = nachSid[id], ort = p && document.querySelector('.sd-begriffe[data-id="' + id + '"]');
        if (!ort || ort.getAttribute("data-geladen")) return;
        ort.setAttribute("data-geladen", "1");
        var pfade = (p.dateien || []).filter(function (x) { return x && x.art === "Präsentation" && sicher(x.pfad); }).map(function (x) { return x.pfad; });
        if (p.type !== "Materialseite") pfade.push(p.path);  /* eine Präsentation darunter steht immer in dateien */
        var paare = [], gesehen = {}, offen = pfade.length;
        if (!offen) return;
        pfade.forEach(function (pf, n) {
          var x = new XMLHttpRequest();
          x.open("GET", ROOT + pf);
          x.onload = function () {
            var m = x.status >= 200 && x.status < 300 && /<script[^>]*id="lp-spiel-daten"[^>]*>([\s\S]*?)<\/script>/.exec(x.responseText), dd = null;
            if (m) { try { dd = JSON.parse(m[1]); } catch (err) { dd = null; } }
            paare[n] = dd && dd.geprueft === true ? dd.paare || [] : [];
            fertig();
          };
          x.onerror = function () { paare[n] = []; fertig(); };
          x.send();
        });
        function fertig() {
          if (--offen) return;
          var bg = [];
          paare.forEach(function (l) {
            l.forEach(function (q) {
              if (!q || q.length < 2 || !q[0]) return;
              var w = String(q[0]).trim();
              if (gesehen[w.toLowerCase()]) return;
              gesehen[w.toLowerCase()] = 1;
              bg.push([w, String(q[1]).trim(), q.length > 2 && q[2] ? String(q[2]).trim() : ""]);
            });
          });
          if (!bg.length) return;
          ort.innerHTML = '<section class="abschnitt rahmen" aria-labelledby="h-bg-' + e(id) + '"><div class="abschnitt-kopf"><h2 id="h-bg-' + e(id) + '">Begriffe der Stunde</h2>' +
            '<p class="mass">' + bg.length + ' Begriffe. <a href="' + e(ROOT) + 'begriffe/">Alle Begriffe und Üben</a> · <a href="' + e(ROOT) + "werkzeuge/karteikasten/#" + e(id) +
            '">Im Karteikasten wiederholen</a></p></div><ul class="st-begriffe">' + bg.map(function (b) {
              return "<li><b>" + e(b[0]) + "</b>" + (b[2] ? '<span class="bg-silben">' + e(b[2]) + "</span>" : "") + "<span>" + e(b[1]) + "</span></li>";
            }).join("") + "</ul></section>";
          if (window.gardenKlapp) window.gardenKlapp(ort.children, ".abschnitt-kopf");
        }
      };
      window.addEventListener("hashchange", begriffeHolen);
      begriffeHolen();
      danach();
    }, meldeFehler);
  }

  /* ---------- Fachseiten Biologie und Geografie (projects.json, themenfelder.json, nachrichten.json) ----------
     Themenfelder mit Zahl, „Aktuell“ und die Materialliste des Fachs mit Filtern (material.js) entstehen live.
     Alte Adressen biologie/?klasse=Klasse%207 und Anker #tf-3-1 / #feld-bio-3-1 öffnen weiter das Passende. */
  var ARTSYM = {"book-open": "<path d=\"M12 5v16\" /> <path d=\"M20.001 19A2 2 0 0 0 22 17V5a2 2 0 0 0-1.999-2L16 3.002A5 5 0 0 0 12 5a5 5 0 0 0-4-2H4a2 2 0 0 0-2 2v12a2 2 0 0 0 1.999 2H8a5 5 0 0 1 4 2 5 5 0 0 1 4-2z\" />", "grid-3x3": "<rect width=\"18\" height=\"18\" x=\"3\" y=\"3\" rx=\"2\" /> <path d=\"M3 9h18\" /> <path d=\"M3 15h18\" /> <path d=\"M9 3v18\" /> <path d=\"M15 3v18\" />", "presentation": "<path d=\"M2 3h20\" /> <path d=\"M21 3v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V3\" /> <path d=\"m7 21 5-5 5 5\" />", "puzzle": "<path d=\"M15.39 4.39a1 1 0 0 0 1.68-.474 2.5 2.5 0 1 1 3.014 3.015 1 1 0 0 0-.474 1.68l1.683 1.682a2.414 2.414 0 0 1 0 3.414L19.61 15.39a1 1 0 0 1-1.68-.474 2.5 2.5 0 1 0-3.014 3.015 1 1 0 0 1 .474 1.68l-1.683 1.682a2.414 2.414 0 0 1-3.414 0L8.61 19.61a1 1 0 0 0-1.68.474 2.5 2.5 0 1 1-3.014-3.015 1 1 0 0 0 .474-1.68l-1.683-1.682a2.414 2.414 0 0 1 0-3.414L4.39 8.61a1 1 0 0 1 1.68.474 2.5 2.5 0 1 0 3.014-3.015 1 1 0 0 1-.474-1.68l1.683-1.682a2.414 2.414 0 0 1 3.414 0z\" />", "pencil-line": "<path d=\"M13 21h8\" /> <path d=\"m15 5 4 4\" /> <path d=\"M21.174 6.812a1 1 0 0 0-3.986-3.987L3.842 16.174a2 2 0 0 0-.5.83l-1.321 4.352a.5.5 0 0 0 .623.622l4.353-1.32a2 2 0 0 0 .83-.497z\" />", "activity": "<path d=\"M22 12h-2.48a2 2 0 0 0-1.93 1.46l-2.35 8.36a.25.25 0 0 1-.48 0L9.24 2.18a.25.25 0 0 0-.48 0l-2.35 8.36A2 2 0 0 1 4.49 12H2\" />", "printer": "<path d=\"M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2\" /> <path d=\"M6 9V3a1 1 0 0 1 1-1h10a1 1 0 0 1 1 1v6\" /> <rect x=\"6\" y=\"14\" width=\"12\" height=\"8\" rx=\"1\" />"};
  var ARTK = { "Materialseite": ["Stunde", "book-open"], "Interaktives Suchsel": ["Suchsel", "grid-3x3"], "Interaktive Präsentation": ["Präsentation", "presentation"],
    "Präsentation": ["Präsentation", "presentation"], "Lernmodul": ["Lernmodul", "puzzle"], "Interaktive Übung": ["Übung", "pencil-line"],
    "Simulation": ["Simulation", "activity"], "Arbeitsblatt": ["Arbeitsblatt", "printer"] };
  function artSymbol(n) {
    return '<svg class="sym-art" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" ' +
      'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">' + (ARTSYM[n] || "") + "</svg>";
  }
  function klasseNum(g) { var m = /\d+/.exec(g || ""); return m ? parseInt(m[0], 10) : 99; }
  function fach() {
    var main = document.querySelector("main"), F = /fach-geo/.test(main.className) ? "Geografie" : "Biologie", k = F === "Biologie" ? "bio" : "geo";
    alle(["projects.json", "themenfelder.json", "nachrichten.json"], function (d) {
      var alleP = projekteAus(d[0]), felder = (d[1] || {})[F] || [], o = stundenOrdnen(alleP, d[1] || {});
      var proj = {}, sids = {};
      alleP.forEach(function (p) { proj[p.path] = p; });
      o.st.forEach(function (p) { sids[p.path] = o.sid(p); });
      var liste = alleP.filter(function (p) { return p.subject === F; });
      var ziel = function (p) {
        if (sids[p.path]) return ROOT + "stunden/#" + sids[p.path];
        if (p.type === "Interaktives Suchsel") return ROOT + "suchsel/#s-" + p.path.replace(/\/$/, "").split("/").pop().replace("suchsel-", "");
        return ROOT + p.path;
      };
      /* Themenfelder */
      $("fach-themen").innerHTML = felder.map(function (t) {
        var n = liste.filter(function (p) { return p.themenfeld === t.nr; }).length, fid = k + "-" + t.nr;
        var kopf = '<span class="zeile-kopf">' + symbol(t.icon) + '<span><span class="zeile-titel">' + e(titel(t.titel)) + '</span><span class="zeile-text">Klasse ' + e(t.klassen) +
          '<span class="nur-handy"> · ' + (n ? n + " Material" + (n === 1 ? "" : "ien") : "noch keine Materialien") + "</span></span></span></span>";
        var info = '<span class="zeile-info">' + (n ? n + " Material" + (n === 1 ? "" : "ien") : "Noch keine Materialien") + "</span>";
        return n ? '<li><a class="zeile" href="#feld-' + k + "-" + String(t.nr).replace(".", "-") + '" data-feld="' + e(fid) + '">' + kopf + info + "</a></li>"
          : '<li><span class="zeile">' + kopf + info + "</span></li>";
      }).join("");
      /* Aktuell: die 3 neuesten Meldungen des Fachs */
      var nach = ((d[2] && d[2].eintraege) || []).filter(function (x) { return (x.faecher || []).indexOf(F) >= 0; })
        .sort(function (a, b) { return a.datum < b.datum ? 1 : a.datum > b.datum ? -1 : 0; }).slice(0, 3);
      $("fach-aktuell-liste").innerHTML = nach.length ? nach.map(function (x) { return meldung(x, proj, false); }).join("") : '<p class="klein neben">Gerade gibt es keine Meldung.</p>';
      /* Material */
      var arten = [], klassen = [];
      liste.forEach(function (p) {
        var a = (ARTK[p.type] || [p.type])[0];
        if (arten.indexOf(a) < 0) arten.push(a);
        if (klassen.indexOf(p.grade) < 0) klassen.push(p.grade);
      });
      arten.sort();
      klassen.sort(function (a, b) { return klasseNum(a) - klasseNum(b) || (a < b ? -1 : a > b ? 1 : 0); });
      var opt = function (l) { return '<option value="">Alle</option>' + l.map(function (w) { return '<option value="' + e(w) + '">' + e(w) + "</option>"; }).join(""); };
      $("f-klasse").innerHTML = opt(klassen);
      $("f-art").innerHTML = opt(arten);
      $("f-fach").innerHTML = '<option value="' + F + '">' + F + "</option>";
      var html = '<section class="mat-fach ' + k + '" data-fach="' + F + '" aria-labelledby="h-mat-' + k + '"><h3 class="vh" id="h-mat-' + k + '">' + F + "</h3>";
      felder.forEach(function (t) {
        var ein = liste.filter(function (p) { return p.themenfeld === t.nr; });
        if (!ein.length) return;
        ein.sort(function (a, b) {
          var x = [klasseNum(a.grade), a.reihe || "", a.folge || 0, a.title], y = [klasseNum(b.grade), b.reihe || "", b.folge || 0, b.title];
          for (var i = 0; i < 4; i++) if (x[i] !== y[i]) return x[i] < y[i] ? -1 : 1;
          return 0;
        });
        html += '<div class="mat-feld" id="feld-' + k + "-" + String(t.nr).replace(".", "-") + '" data-feld="' + k + "-" + e(t.nr) + '"><h3 class="mat-feld-kopf">' + symbol(t.icon) +
          '<span class="mat-feld-titel"><span class="nr">' + e(t.nr) + "</span> " + e(t.kurz) + '</span><span class="mat-zahl klein neben"></span></h3><ul class="mat-liste">' +
          ein.map(function (p) {
            var a = ARTK[p.type] || [p.type, "book-open"], name = stundenTitel(p), reihe = p.reihe ? titel(p.reihe) : "";
            return '<li data-fach="' + F + '" data-klasse="' + e(p.grade) + '" data-art="' + e(a[0]) + '" data-text="' + e((name + " " + reihe).toLowerCase()) + '"><a class="mat-zeile" href="' + e(ziel(p)) + '">' +
              '<span class="mat-titel">' + e(name) + '</span><span class="mat-meta klein">' + artSymbol(a[1]) + "<span>" + e(a[0]) + '</span><span class="mat-klasse">' +
              e(String(p.grade || "").replace("Klasse ", "Kl. ")) + "</span></span></a></li>";
          }).join("") + "</ul></div>";
      });
      $("material-liste").innerHTML = html + "</section>";
      danach(function () {
        /* Alte Anker #tf-3-1 und neue #feld-bio-3-1 wählen das Themenfeld */
        var h = /^#(?:tf|feld-(?:bio|geo))-(\d+)-(\d+)$/.exec(location.hash || "");
        var z = h && document.querySelector('.zeile[data-feld="' + k + "-" + h[1] + "." + h[2] + '"]');
        if (z) z.click();
      });
    }, meldeFehler);
  }

  /* ---------- Startseite (projects.json, themenfelder.json, impuls.json, bne.json, nachrichten.json) ----------
     Suchindex, Einstiege Biologie und Geografie, Klassenstufen, Impuls der Woche und Aktuell entstehen live.
     Danach startet start.js (Suche beim Tippen, Zuletzt geöffnet, Impuls nach Datum, Vorschau ?impuls=JJJJ-MM-TT). */
  var KURZQ = { "zdfheute": "ZDF", "tagesschau.de": "TS", "deutschlandfunk": "DLF", "umweltbundesamt (uba)": "UBA", "deutscher wetterdienst (dwd)": "DWD",
    "robert koch-institut": "RKI", "germanwatch": "GW", "deutsche umwelthilfe": "DUH" };
  var ARTN = { "Medienbericht": "Medienbericht", "Regierung": "Sicht der Regierung", "Position": "Position eines Verbands" };
  var ARTS = { "Materialseite": "Stunde", "Interaktive Präsentation": "Stunde", "Präsentation": "Präsentation", "Lernmodul": "Lernmodul",
    "Interaktives Suchsel": "Suchsel", "Interaktive Übung": "Übung", "Simulation": "Simulation", "Arbeitsblatt": "Arbeitsblatt" };
  function quelleKurz(q) {
    var k = KURZQ[String(q || "").replace(/^\s+|\s+$/g, "").toLowerCase()];
    if (k) return k;
    var w = String(q || "").replace(/\(.*?\)/g, "").split(/[\s\-–.]+/).filter(Boolean);
    return (w.length > 1 ? w.map(function (x) { return x.charAt(0); }).join("") : (w[0] || "?").slice(0, 3)).toUpperCase().slice(0, 4);
  }
  function start() {
    alle(["projects.json", "themenfelder.json", "impuls.json", "bne.json", "nachrichten.json"], function (d) {
      var alleP = projekteAus(d[0]), felder = d[1] || {}, o = stundenOrdnen(alleP, felder), sids = {}, proj = {};
      o.st.forEach(function (p) { sids[p.path] = o.sid(p); });
      alleP.forEach(function (p) { proj[p.path] = p; });
      var sicht = alleP.filter(function (p) { return FACHK[p.subject]; });
      var ziel = function (p) {
        if (sids[p.path]) return ROOT + "stunden/#" + sids[p.path];
        if (p.type === "Interaktives Suchsel") return ROOT + "suchsel/#s-" + p.path.replace(/\/$/, "").split("/").pop().replace("suchsel-", "");
        return ROOT + p.path;
      };
      /* Suchindex für start.js */
      window.START_INDEX = sicht.map(function (p) {
        return { t: stundenTitel(p), f: p.subject, k: String(p.grade || "").replace("Klasse ", "Kl. "), a: ARTS[p.type] || p.type, h: ziel(p),
          x: [p.title, p.description || "", p.reihe || "", p.subject, p.grade || ""].join(" ").toLowerCase() };
      });
      /* Einstiege Biologie und Geografie */
      var anzahl = function (f, nr) { return sicht.filter(function (p) { return p.subject === f && p.themenfeld === nr; }).length; };
      $("sx-einstiege").innerHTML = ["Biologie", "Geografie"].map(function (f) {
        var k = FACHK[f][1], tf = felder[f] || [], mat = sicht.filter(function (p) { return p.subject === f; }).length;
        var mit = tf.filter(function (t) { return anzahl(f, t.nr); }).length;
        var top = tf.slice().sort(function (a, b) { return anzahl(f, b.nr) - anzahl(f, a.nr); }).slice(0, 4).sort(function (a, b) { return a.nr < b.nr ? -1 : 1; });
        var seite = ROOT + (f === "Biologie" ? "biologie/" : "geografie/");
        return '<section class="einstieg ' + k + '" aria-labelledby="h-' + k + '">\n      <h2 id="h-' + k + '">' + f + '</h2>\n      <p class="satz"><b>' + mat + " Materialien</b> in " + mit + " von " + tf.length + " Themenfeldern.</p>\n" +
          '      <ul class="tfliste" aria-label="Themenfelder mit den meisten Materialien">' + top.map(function (t) {
            return '<li><a href="' + e(seite) + "#feld-" + k + "-" + String(t.nr).replace(".", "-") + '"><span class="nr">' + e(t.nr) + "</span>" + symbol(t.icon) + "<span>" + e(t.kurz) + "</span></a></li>";
          }).join("") + "</ul>\n" +
          '      <a class="pfeil" href="' + e(seite) + '">Alle Themenfelder in ' + f + ' <svg width="18" height="12" viewBox="0 0 18 12" aria-hidden="true" focusable="false"><path d="M0 6h16M11 1l5 5-5 5" fill="none" stroke="currentColor" stroke-width="2"/></svg></a>\n    </section>';
      }).join("\n");
      /* Klassenstufen */
      $("sx-stufen").innerHTML = ["7", "8", "9", "10"].map(function (k) {
        var ps = sicht.filter(function (p) { return (String(p.grade || "").match(/\d+/g) || []).indexOf(k) >= 0; });
        var st = ps.filter(function (p) { return STUNDE.indexOf(p.type) >= 0; }), themen = [];
        st.forEach(function (p) {
          var r = String(p.reihe || "").split(" – ").join(" und ").replace(/^Der Hundezuchtverein$/, "Genetik");
          if (r && themen.indexOf(r) < 0) themen.push(r);
        });
        return '<li><a class="sx-stufe" href="' + e(ROOT) + "alle/?klasse=" + k + '"><span class="sx-stufe-nr">' + k + '</span><span class="sx-stufe-text"><b>' + st.length + " Stunden</b>, " +
          ps.length + ' Seiten<span class="klein">' + e(themen.slice(0, 4).join(", ") + (themen.length > 4 ? " …" : "")) + "</span></span></a></li>";
      }).join("");
      /* Impuls der Woche (start.js wählt die Woche nach Datum) */
      var imp = d[2] || {}, bneZ = {};
      ((d[3] && d[3].ziele) || []).forEach(function (z) { bneZ[z.nr] = z; });
      if (imp.aktiv === true) {
        window.START_IMPULSE = (imp.wochen || []).filter(function (w) { return w && w.frage; }).sort(function (a, b) { return String(a.ab) < String(b.ab) ? -1 : 1; }).map(function (w) {
          return { ab: w.ab || "", k: w.klasse || "", q: w.frage, e: w.erklaerung || "", b: w.bild && sicher(String(w.bild).replace(/[^\/]*$/, "")) ? ROOT + w.bild : "",
            alt: w.bildAlt || "", src: w.bildQuelle || "", tf: w.tippfrage || "", ti: Array.isArray(w.tipps) ? w.tipps : [],
            m: (w.material || []).map(function (pf) { var p = proj[pf]; return p ? { t: titel(p.title), h: ziel(p) } : null; }).filter(Boolean),
            z: (w.bne || []).filter(function (n) { return bneZ[n]; }).map(function (n) { return { n: n, t: bneZ[n].kurz }; }) };
        });
      } else {
        var band = document.querySelector(".sx-impuls-band");
        if (band) band.hidden = true;
      }
      /* Aktuell: 3 neueste Meldungen */
      var nach = ((d[4] && d[4].eintraege) || []).filter(function (n) { return n.sichtbar !== false && n.titel && /^https:\/\//.test(n.link || ""); })
        .sort(function (a, b) { return a.datum < b.datum ? 1 : a.datum > b.datum ? -1 : 0; }).slice(0, 3);
      $("sx-meldungen").innerHTML = nach.map(function (n) {
        var dd = String(n.datum || ""), dat = dd.length >= 10 ? parseInt(dd.slice(8, 10), 10) + "." + parseInt(dd.slice(5, 7), 10) + "." + dd.slice(0, 4) : "";
        return '<li class="sx-meldung"><span class="sx-quelle" aria-hidden="true">' + vorschau(n).replace(' class="n-bild"', "") + e(quelleKurz(n.quelle)) + '</span><div><p class="klein neben">' +
          e([n.quelle || "", dat, ARTN[n.art] || "", "Externe Seite"].filter(Boolean).join(" · ")) + "</p>" +
          '<h3><a href="' + e(n.link) + '" rel="noopener noreferrer" target="_blank">' + e(titel(n.titel)) + '<span class="vh"> (externe Seite, öffnet in neuem Tab)</span></a></h3>' +
          (n.einordnung ? '<p class="sx-einordnung">' + e(n.einordnung) + "</p>" : "") + "</div></li>";
      }).join("");
      danach();
    }, function () { meldeFehler(); danach(); });
  }

  var BAUSTEINE = { start: start, fach: fach, nachrichten: nachrichten, fakten: fakten, bne: bne, suchsel: suchsel, begriffe: begriffe, stunden: stunden, stundenbegriffe: stundenbegriffe };
  /* Für andere Garden-Skripte (z. B. Kalender): dieselben Helfer */
  window.gardenLive = { holen: holen, alle: alle, e: e, titel: titel, stundenTitel: stundenTitel, datum: datum, projekte: projekteAus, ordnen: stundenOrdnen, root: ROOT };
  if (BAUSTEINE[SEITE]) BAUSTEINE[SEITE]();
  else danach();
})();
