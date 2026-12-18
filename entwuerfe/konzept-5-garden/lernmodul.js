/* Lernmodul im Garden-Stil: Teile antippen, Zuordnen, Reihenfolge, Ja/Nein-Tabelle, Schreibfelder merken.
   Alles mit Tippen statt Ziehen (Boards, Tablets). Eingaben bleiben im Gerät (localStorage). */
(function () {
  var seite = document.querySelector("[data-modul]");
  if (!seite) return;
  var SPEICHER = "garden-lernmodul-" + seite.getAttribute("data-modul");
  var daten = {};
  try { daten = JSON.parse(localStorage.getItem(SPEICHER) || "{}"); } catch (x) { daten = {}; }
  function sichern() { try { localStorage.setItem(SPEICHER, JSON.stringify(daten)); } catch (x) {} }
  function alle(w, s) { return Array.prototype.slice.call((w || document).querySelectorAll(s)); }
  function mischen(a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function meldung(el, ok, text) { el.textContent = text; el.className = "lm-g-rm " + (ok ? "richtig" : "falsch"); }

  // Schreibfelder merken
  alle(seite, "textarea[data-merken]").forEach(function (t) {
    if (daten[t.id]) t.value = daten[t.id];
    t.addEventListener("input", function () { daten[t.id] = t.value; sichern(); });
  });

  // M1: Teile entdecken
  alle(seite, "[data-entdecken]").forEach(function (box) {
    var info = box.querySelector(".lm-g-info"), zaehler = box.querySelector(".lm-g-zaehler");
    var knoepfe = alle(box, ".lm-g-teilknopf"), gesehen = {};
    var texte = {};
    alle(box, ".lm-g-daten li").forEach(function (li) { texte[li.getAttribute("data-teil")] = li; });
    var gesamt = knoepfe.length;
    function zaehlen() { var n = Object.keys(gesehen).length; zaehler.textContent = n + " von " + gesamt + " Teilen entdeckt" + (n === gesamt ? ". Alle gefunden!" : "."); }
    function zeige(teil) {
      var li = texte[teil]; if (!li) return;
      gesehen[teil] = 1;
      info.innerHTML = "";
      var h = document.createElement("h3"); h.textContent = li.getAttribute("data-name");
      var s = document.createElement("p"); s.className = "silben"; s.textContent = li.getAttribute("data-silben");
      var p = document.createElement("p"); p.textContent = li.textContent;
      info.appendChild(h); info.appendChild(s); info.appendChild(p);
      knoepfe.forEach(function (k) { var an = k.getAttribute("data-teil") === teil; k.setAttribute("aria-pressed", an ? "true" : "false"); if (gesehen[k.getAttribute("data-teil")]) k.className = "lm-g-teilknopf gesehen"; });
      alle(box, ".lm-g-teil").forEach(function (g) { g.setAttribute("class", "lm-g-teil" + (g.getAttribute("data-teil") === teil ? " an" : "")); });
      zaehlen();
    }
    knoepfe.forEach(function (k) { k.addEventListener("click", function () { zeige(k.getAttribute("data-teil")); }); });
    alle(box, ".lm-g-teil").forEach(function (g) { g.addEventListener("click", function () { zeige(g.getAttribute("data-teil")); }); });
    zaehlen();
  });

  // Zuordnen: Karte antippen, dann Feld
  alle(seite, "[data-zuordnen]").forEach(function (box) {
    var vorrat = box.querySelector(".lm-g-vorrat"), karten = alle(box, ".lm-g-karte"), felder = alle(box, ".lm-g-feld"), rm = box.querySelector(".lm-g-rm"), gewaehlt = null;
    function wahl(k) { gewaehlt = gewaehlt === k ? null : k; karten.forEach(function (x) { x.setAttribute("aria-pressed", x === gewaehlt ? "true" : "false"); }); }
    function leeren(f) {
      var ist = f.getAttribute("data-ist");
      if (ist) karten.forEach(function (k) { if (k.getAttribute("data-ziel") === ist) k.disabled = false; });
      f.removeAttribute("data-ist"); f.querySelector(".lm-g-inhalt").textContent = "";
      var c = f.querySelector(".lm-g-check"); c.textContent = ""; c.className = "lm-g-check";
    }
    karten.forEach(function (k) { k.addEventListener("click", function () { wahl(k); }); });
    felder.forEach(function (f) {
      f.querySelector(".lm-g-ziel").addEventListener("click", function () {
        leeren(f);
        if (!gewaehlt) return;
        f.setAttribute("data-ist", gewaehlt.getAttribute("data-ziel"));
        f.querySelector(".lm-g-inhalt").textContent = gewaehlt.textContent;
        gewaehlt.disabled = true; wahl(gewaehlt);
        rm.textContent = ""; rm.className = "lm-g-rm";
      });
    });
    box.querySelector("[data-pruefen]").addEventListener("click", function () {
      var ok = 0, voll = 0;
      felder.forEach(function (f) {
        var ist = f.getAttribute("data-ist"), c = f.querySelector(".lm-g-check");
        if (!ist) { c.textContent = ""; c.className = "lm-g-check"; return; }
        voll++;
        var r = ist === f.getAttribute("data-feld"); if (r) ok++;
        c.textContent = r ? "✓ richtig" : "✗ nochmal"; c.className = "lm-g-check " + (r ? "richtig" : "falsch");
      });
      meldung(rm, ok === felder.length, ok + " von " + felder.length + " richtig." + (voll < felder.length ? " Fülle noch alle Felder." : ""));
    });
    box.querySelector("[data-neu]").addEventListener("click", function () {
      felder.forEach(leeren); gewaehlt = null;
      mischen(karten.slice()).forEach(function (k) { k.setAttribute("aria-pressed", "false"); vorrat.appendChild(k); });
      rm.textContent = ""; rm.className = "lm-g-rm";
    });
    mischen(karten.slice()).forEach(function (k) { vorrat.appendChild(k); });
  });

  // Reihenfolge: nacheinander antippen
  alle(seite, "[data-reihe]").forEach(function (box) {
    var vorrat = box.querySelector(".lm-g-vorrat"), karten = alle(box, ".lm-g-vorrat .lm-g-karte"), kette = box.querySelector(".lm-g-kette"), rm = box.querySelector(".lm-g-rm");
    karten.forEach(function (k) {
      k.addEventListener("click", function () {
        var li = document.createElement("li"), b = document.createElement("button");
        b.type = "button"; b.textContent = k.textContent; b.setAttribute("data-pos", k.getAttribute("data-pos"));
        b.setAttribute("aria-label", k.textContent + ", antippen nimmt es heraus");
        b.addEventListener("click", function () { k.disabled = false; li.parentNode.removeChild(li); rm.textContent = ""; });
        li.appendChild(b); kette.appendChild(li); k.disabled = true; rm.textContent = ""; rm.className = "lm-g-rm";
      });
    });
    box.querySelector("[data-pruefen]").addEventListener("click", function () {
      var ist = alle(kette, "button").map(function (b) { return b.getAttribute("data-pos"); });
      if (ist.length < karten.length) { meldung(rm, false, "Ordne noch alle " + karten.length + " Teile."); return; }
      var r = ist.join() === karten.map(function (k, i) { return String(i + 1); }).join();
      meldung(rm, r, r ? "✓ Richtig. So läuft das Signal durch die Nervenzelle." : "✗ Noch nicht. Wo nimmt die Zelle das Signal auf?");
    });
    box.querySelector("[data-neu]").addEventListener("click", function () {
      kette.innerHTML = ""; karten.forEach(function (k) { k.disabled = false; });
      mischen(karten.slice()).forEach(function (k) { vorrat.appendChild(k); });
      rm.textContent = ""; rm.className = "lm-g-rm";
    });
    mischen(karten.slice()).forEach(function (k) { vorrat.appendChild(k); });
  });

  // Ja/Nein-Tabelle: Tippen wechselt ? zu ja zu nein
  alle(seite, "[data-jn]").forEach(function (box) {
    var zellen = alle(box, ".lm-g-jn"), rm = box.querySelector(".lm-g-rm");
    zellen.forEach(function (z) {
      var basis = z.getAttribute("aria-label").replace(/: .*$/, "");
      z.addEventListener("click", function () {
        var w = z.textContent === "ja" ? "nein" : "ja";
        z.textContent = w; z.className = "lm-g-jn"; z.setAttribute("aria-label", basis + ": " + w);
        rm.textContent = ""; rm.className = "lm-g-rm";
      });
    });
    box.querySelector("[data-pruefen]").addEventListener("click", function () {
      var ok = 0, offen = 0;
      zellen.forEach(function (z) {
        var w = z.textContent, basis = z.getAttribute("aria-label").replace(/: .*$/, "");
        if (w !== "ja" && w !== "nein") { offen++; z.className = "lm-g-jn"; return; }
        var r = w === z.getAttribute("data-ok"); if (r) ok++;
        z.className = "lm-g-jn " + (r ? "richtig" : "falsch");
        z.setAttribute("aria-label", basis + ": " + w + (r ? ", richtig" : ", noch nicht richtig"));
      });
      meldung(rm, ok === zellen.length, ok + " von " + zellen.length + " richtig." + (offen ? " " + offen + " Felder sind noch offen." : " Gestrichelte Felder prüfst du noch einmal mit M1 und M3."));
    });
  });
})();
