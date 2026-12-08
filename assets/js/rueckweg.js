/* Lernportal – Rückweg aus Material und Präsentation.
   Sucht in projects.json, wohin „Zurück“ von der aktuellen Seite aus führt:
   1. Die Seite steht in den "dateien" einer Materialseite (Präsentation, Lernmodul, Übung): zurück zu dieser Materialseite.
   2. Die Seite ist selbst ein Eintrag mit Themenfeld: zurück zur Themenfeld-Seite, an die Stelle der Stunde.
   3. Die Seite liegt in einem Unterordner eines Eintrags (z. B. <stunde>/uebung/): zurück zu diesem Eintrag.
   Sonst bleibt der Weg zur Startseite. Wird von material.js und praesentation.js bei Bedarf nachgeladen.
   window.LPRueckweg(root) liefert ein Promise mit { href, kurz, lang } oder null. */
(() => {
  "use strict";
  if (window.LPRueckweg) return;

  const norm = p => {
    const s = String(p || "").trim().replace(/^\.?\//, "").split(/[?#]/)[0].replace(/index\.html?$/i, "");
    return s && !s.endsWith("/") && !/\.[a-z0-9]{2,5}$/i.test(s) ? s + "/" : s;
  };
  /* Anker wie auf der Themenfeld-Seite (app.js: reiheId, id="st-<reihe>-<nr>") */
  const reiheId = name => String(name || "reihe").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "") || "reihe";
  const sichtbar = p => p && p.sichtbar !== false && typeof p.path === "string";
  const FAECHER = ["Biologie", "Geografie"];

  function themenfeldZiel(eintrag, root, tfs) {
    if (!FAECHER.includes(eintrag.subject) || !eintrag.themenfeld) return null;
    const nr = String(eintrag.themenfeld);
    const liste = tfs && Array.isArray(tfs[eintrag.subject]) ? tfs[eintrag.subject] : [];
    const tf = liste.find(t => t && String(t.nr) === nr);
    const anker = eintrag.reihe && Number.isFinite(eintrag.folge) ? "#st-" + reiheId(eintrag.reihe) + "-" + eintrag.folge : "";
    const name = tf && (tf.kurz || tf.titel) ? String(tf.kurz || tf.titel) : "Themenfeld " + nr;
    return {
      href: root + "themenfeld/?fach=" + encodeURIComponent(eintrag.subject) + "&nr=" + encodeURIComponent(nr) + anker,
      kurz: name,
      lang: "Zurück zur Übersicht " + name
    };
  }

  window.LPRueckweg = function (root) {
    if (!window.fetch) return Promise.resolve(null);
    const basis = new URL(root, location.href).pathname;
    let eigen = decodeURIComponent(location.pathname);
    if (!eigen.startsWith(basis)) return Promise.resolve(null);
    eigen = norm(eigen.slice(basis.length));
    if (!eigen) return Promise.resolve(null);
    return Promise.all([
      fetch(root + "projects.json").then(r => (r.ok ? r.json() : [])),
      fetch(root + "themenfelder.json").then(r => (r.ok ? r.json() : {})).catch(() => ({}))
    ]).then(([projekte, tfs]) => {
      const alle = (Array.isArray(projekte) ? projekte : []).filter(sichtbar);
      /* 1. in den Dateien einer Materialseite */
      const eltern = alle.find(p => norm(p.path) !== eigen && Array.isArray(p.dateien)
        && p.dateien.some(d => d && d.sichtbar !== false && norm(d.pfad) === eigen));
      if (eltern) return { href: root + norm(eltern.path), kurz: "Zur Stunde", lang: "Zurück zur Stunde: " + String(eltern.title || "") };
      /* 2. selbst ein Eintrag */
      const selbst = alle.find(p => norm(p.path) === eigen);
      if (selbst) return themenfeldZiel(selbst, root, tfs);
      /* 3. Unterordner eines Eintrags: der längste passende Pfad */
      const ober = alle.filter(p => norm(p.path) && eigen.startsWith(norm(p.path)))
        .sort((a, b) => norm(b.path).length - norm(a.path).length)[0];
      if (ober) return { href: root + norm(ober.path), kurz: "Zur Stunde", lang: "Zurück zur Stunde: " + String(ober.title || "") };
      return null;
    }).catch(() => null);
  };
})();
