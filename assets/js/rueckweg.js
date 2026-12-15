/* Lernportal – Rückweg aus Material und Präsentation.
   Sucht in projects.json, wohin „Zurück“ von der aktuellen Seite aus führt:
   1. Die Seite steht in den "dateien" einer Materialseite (Präsentation, Lernmodul, Übung): zurück zu dieser Materialseite.
   2. Die Seite ist selbst ein Eintrag mit Themenfeld: zurück zur Themenfeld-Seite, an die Stelle der Stunde.
   3. Die Seite liegt in einem Unterordner eines Eintrags (z. B. <stunde>/uebung/): zurück zu diesem Eintrag.
   Sonst bleibt der Weg zur Startseite. Wird von material.js und praesentation.js bei Bedarf nachgeladen.
   window.LPRueckweg(root) liefert ein Promise mit { href, kurz, lang } oder null.
   window.LPReihe(root) liefert für einen eigenen Eintrag mit "reihe" und "folge" (z. B. eine eigenständige Präsentation)
   ein Promise mit { vor, nach } (je { href, nr, titel } oder null), sonst null. Regeln wie in materialseite.js (reihenNav):
   gleiches Fach, Themenfeld und Reihe; Dateien einer anderen Seite und Suchsel zählen nicht als eigene Stunde. */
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

  /* eigener Pfad relativ zur Portalwurzel und die beiden Listen, einmal geladen */
  let cache = null;
  function laden(root) {
    if (!window.fetch) return Promise.resolve(null);
    const basis = new URL(root, location.href).pathname;
    let eigen = decodeURIComponent(location.pathname);
    if (!eigen.startsWith(basis)) return Promise.resolve(null);
    eigen = norm(eigen.slice(basis.length));
    if (!eigen) return Promise.resolve(null);
    if (!cache) cache = Promise.all([
      fetch(root + "projects.json").then(r => (r.ok ? r.json() : [])),
      fetch(root + "themenfelder.json").then(r => (r.ok ? r.json() : {})).catch(() => ({}))
    ]).then(([projekte, tfs]) => ({ alle: (Array.isArray(projekte) ? projekte : []).filter(sichtbar), tfs }));
    return cache.then(d => ({ eigen, alle: d.alle, tfs: d.tfs }));
  }

  window.LPReihe = function (root) {
    return laden(root).then(d => {
      if (!d) return null;
      const { eigen, alle } = d;
      const selbst = alle.find(p => norm(p.path) === eigen);
      const reihe = selbst && String(selbst.reihe || "").trim();
      if (!reihe || !Number.isFinite(selbst.folge)) return null;
      const teil = new Set();
      alle.forEach(p => { if (Array.isArray(p.dateien)) p.dateien.forEach(x => { if (x && norm(x.pfad) !== norm(p.path)) teil.add(norm(x.pfad)); }); });
      if (teil.has(eigen)) return null;                    // gehört zu einer Materialseite, die zeigt die Reihe selbst
      const kandidaten = alle.filter(p => p !== selbst && p.subject === selbst.subject
        && String(p.themenfeld || "") === String(selbst.themenfeld || "")
        && String(p.reihe || "").trim() === reihe && Number.isFinite(p.folge)
        && !teil.has(norm(p.path)) && !/suchsel/i.test(String(p.type || "")) && !/^[a-z]+:|^\/\//i.test(p.path));
      const VORSATZ = /^.*?\bStunde\s+\d+\s*:\s*/i;
      const ziel = p => p ? { href: root + norm(p.path), nr: p.folge, titel: String(p.title || "").replace(VORSATZ, "") } : null;
      const vor = kandidaten.filter(p => p.folge < selbst.folge).sort((a, b) => b.folge - a.folge)[0];
      const nach = kandidaten.filter(p => p.folge > selbst.folge).sort((a, b) => a.folge - b.folge)[0];
      return vor || nach ? { vor: ziel(vor), nach: ziel(nach) } : null;
    }).catch(() => null);
  };

  window.LPRueckweg = function (root) {
    return laden(root).then(d => {
      if (!d) return null;
      const { eigen, alle, tfs } = d;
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
