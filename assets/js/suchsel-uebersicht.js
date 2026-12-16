/* Lernportal – Übersicht aller Suchsel (suchsel/).
   Liest projects.json, nimmt alle Einträge mit type „Interaktives Suchsel“, ordnet nach Fach, Klasse und Reihe.
   Es werden keine Lösungen gezeigt und nichts gespeichert. */
(function () {
  "use strict";
  var root = document.body.dataset.root || "";
  var liste = document.getElementById("su-liste"), zahl = document.getElementById("su-zahl");
  var jahr = document.getElementById("year"); if (jahr) jahr.textContent = new Date().getFullYear();
  var daten = [], fach = "";

  function el(tag, txt, cls) { var e = document.createElement(tag); if (txt != null) e.textContent = txt; if (cls) e.className = cls; return e; }
  function nach(a, b) { return (a.folge == null ? 99 : a.folge) - (b.folge == null ? 99 : b.folge) || a.title.localeCompare(b.title, "de"); }

  function zeigen() {
    var sel = daten.filter(function (p) { return !fach || p.subject === fach; });
    zahl.textContent = sel.length + " Suchsel";
    liste.textContent = "";
    ["Biologie", "Geografie"].forEach(function (f) {
      var fp = sel.filter(function (p) { return p.subject === f; });
      if (!fp.length) return;
      var g = el("section", null, "su-gruppe");
      g.appendChild(el("h2", f));
      var reihen = [];
      fp.forEach(function (p) { var r = p.reihe || "Weitere"; if (reihen.indexOf(r) < 0) reihen.push(r); });
      reihen.forEach(function (r) {
        var rp = fp.filter(function (p) { return (p.reihe || "Weitere") === r; }).sort(nach);
        g.appendChild(el("h3", (r === "Suchsel" ? "Weitere Themen" : r) + (rp[0].grade ? " · " + rp[0].grade : "")));
        var ul = el("ul", null, "su-liste");
        rp.forEach(function (p) {
          var li = el("li");
          var a = el("a", p.title.replace(/^Suchsel:\s*/, ""), "su-titel"); a.href = root + p.path;
          li.appendChild(a);
          var m = el("span", null, "su-meta");
          if (p.folge != null && p.reihe && p.reihe !== "Suchsel") m.appendChild(el("span", "Stunde " + p.folge));
          if (p.dauer) m.appendChild(el("span", p.dauer));
          var pdf = (p.dateien || [])[0];
          if (pdf) { var d = el("a", "PDF zum Ausdrucken"); d.href = root + pdf.pfad; d.target = "_blank"; d.rel = "noopener"; m.appendChild(d); }
          li.appendChild(m); ul.appendChild(li);
        });
        g.appendChild(ul);
      });
      liste.appendChild(g);
    });
    if (!sel.length) liste.appendChild(el("p", "Keine Suchsel gefunden."));
  }

  [].forEach.call(document.querySelectorAll(".su-knopf"), function (b) {
    b.addEventListener("click", function () {
      fach = b.getAttribute("data-fach");
      [].forEach.call(document.querySelectorAll(".su-knopf"), function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      zeigen();
    });
  });

  fetch(root + "projects.json").then(function (r) { return r.json(); }).then(function (j) {
    daten = (Array.isArray(j) ? j : j.projects || []).filter(function (p) { return p.type === "Interaktives Suchsel" && p.sichtbar !== false; });
    zeigen();
  }).catch(function () { liste.textContent = ""; liste.appendChild(el("p", "Die Suchsel konnten nicht geladen werden. Versuche es später noch einmal.")); });
})();
