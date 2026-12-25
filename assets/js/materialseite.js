/* Lernportal – Materialseite pro Thema.
   Liest den eigenen Eintrag aus projects.json (Feld "dateien") und zeigt die Dateien in Gruppen.
   Seite im Garden-Stil, geschrieben von tools/stundenseiten.py. Quelle der Wahrheit ist projects.json, die Dateiliste steht nirgends sonst. */
(() => {
  "use strict";

  const body = document.body;
  const main = document.querySelector("main");
  const inhalt = document.getElementById("sts-inhalt");
  if (!body || !main || !inhalt) return;

  const root = /^(\.\.\/|\.\/)+$/.test(body.dataset.root || "") ? body.dataset.root : "../";

  /* Gruppen in fester Reihenfolge; die Gruppe ergibt sich aus "art" */
  const GRUPPEN = [
    { id: "allein", titel: "Allein lernen, zum Beispiel zu Hause", arten: ["Lernweg"] },
    { id: "stunde", titel: "Zur Stunde", arten: ["Präsentation"] },
    { id: "arbeitsblatt", titel: "Arbeitsblätter", arten: ["Arbeitsblatt"] },
    { id: "ueben", titel: "Üben", arten: ["Übung", "Spiel"] },
    { id: "hilfe", titel: "Hilfen", arten: ["Hilfe"] },
    { id: "weitere", titel: "Weitere Materialien", arten: [] }
  ];
  const ICONS = {
    stunde: '<path d="M2 3h20"/><path d="M21 3v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V3"/><path d="m7 21 5-5 5 5"/>',
    arbeitsblatt: '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/><path d="M8 13h8"/><path d="M8 17h5"/>',
    uebung: '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
    spiel: '<circle cx="12" cy="12" r="9.5"/><path d="m10 8 6 4-6 4z"/>',
    hilfe: '<circle cx="12" cy="12" r="9.5"/><path d="M9.2 9.2a2.9 2.9 0 0 1 5.6 1c0 1.9-2.8 2.5-2.8 4"/><path d="M12 17.5h.01"/>',
    weitere: '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/>'
  };
  const NS = "http://www.w3.org/2000/svg";

  function fold(text) {
    return String(text || "").normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().trim();
  }
  /* "Präsentation", "Praesentation" und "präsentation" gelten gleich */
  const schluessel = art => fold(art).replace(/ae/g, "a").replace(/ue/g, "u").replace(/oe/g, "o");
  function neu(tag, klasse, text) {
    const knoten = document.createElement(tag);
    if (klasse) knoten.className = klasse;
    if (text !== undefined) knoten.textContent = text;   // immer als Text, nie als HTML
    return knoten;
  }
  function symbol(name) {
    const svg = document.createElementNS(NS, "svg");
    svg.setAttribute("viewBox", "0 0 24 24");
    svg.setAttribute("width", "24"); svg.setAttribute("height", "24");
    svg.setAttribute("fill", "none"); svg.setAttribute("stroke", "currentColor");
    svg.setAttribute("stroke-width", "1.9"); svg.setAttribute("stroke-linecap", "round"); svg.setAttribute("stroke-linejoin", "round");
    svg.setAttribute("aria-hidden", "true"); svg.setAttribute("focusable", "false");
    svg.innerHTML = ICONS[name] || ICONS.weitere;       // feste, eigene Zeichenketten
    return svg;
  }

  /* nur relative Pfade (ohne "..") oder https:// zulassen; sonst null */
  function sicherer(pfad) {
    const wert = String(pfad || "").trim();
    if (!wert || /[\u0000-\u001f\\]/.test(wert)) return null;
    if (/^https:\/\//i.test(wert)) return wert;
    if (/^[a-z][a-z0-9+.\-]*:/i.test(wert) || wert.startsWith("//")) return null;
    if (/(^|\/)\.\.(\/|$)/.test(wert)) return null;
    return root + wert.replace(/^\.?\//, "");
  }
  function gruppeVon(art) {
    const a = schluessel(art);
    const hit = GRUPPEN.find(g => g.arten.some(x => schluessel(x) === a));
    return hit ? hit.id : "weitere";
  }
  function symbolVon(art) {
    const a = schluessel(art);
    return { prasentation: "stunde", arbeitsblatt: "arbeitsblatt", ubung: "uebung", lernweg: "uebung", spiel: "spiel", hilfe: "hilfe" }[a] || "weitere";
  }
  function stufeVon(wert) {
    const n = Number(wert);
    return n === 1 || n === 2 || n === 3 ? n : 0;       // ungültig: ignorieren
  }
  const typVon = pfad => {
    const ohne = pfad.split(/[?#]/)[0];
    if (/\.pdf$/i.test(ohne)) return "pdf";
    if (/\/$/.test(ohne) || /\/index\.html?$/i.test(ohne)) return "anwendung";
    return "datei";
  };

  function eigenerEintrag(projekte) {
    const basis = new URL(root, location.href).pathname;
    let eigen = decodeURIComponent(location.pathname);
    if (eigen.startsWith(basis)) eigen = eigen.slice(basis.length);
    eigen = eigen.replace(/index\.html?$/i, "");
    if (eigen && !eigen.endsWith("/")) eigen += "/";
    const norm = p => { const s = String(p || "").trim().replace(/^\.?\//, ""); return s && !s.endsWith("/") ? s + "/" : s; };
    return projekte.find(p => p && norm(p.path) === eigen) || null;
  }

  function meldung(text, mitLink) {
    inhalt.className = "rahmen sts-inhalt";
    inhalt.replaceChildren();
    const box = neu("div", "ms-meldung");
    box.appendChild(neu("p", "", text));
    if (mitLink) {
      const a = neu("a", "ms-link", "Gehe zurück zum Portal.");
      a.href = root;
      box.appendChild(a);
    }
    inhalt.appendChild(box);
  }

  /* Kopf der Seite (tools/stundenseiten.py): Weg zurück, Fach, Klasse, Reihe und Titel */
  const VORSATZ = /^.*?\bStunde\s+\d+\s*:\s*/i;
  function kopfSetzen(eintrag, themenfelder) {
    const titel = String(eintrag.title || "").trim().replace(VORSATZ, "") || "Material";
    const fach = eintrag.subject === "Biologie" || eintrag.subject === "Geografie" ? eintrag.subject : "";
    const klasse = String(eintrag.grade || "").trim();
    document.title = titel + ": Lernportal";
    main.classList.remove("fach-bio", "fach-geo");
    if (fach) main.classList.add(fach === "Biologie" ? "fach-bio" : "fach-geo");
    document.getElementById("sts-titel").textContent = titel;
    const meta = document.getElementById("sts-meta");
    meta.replaceChildren();
    const uebersicht = reiheLink(eintrag);
    if (uebersicht) {
      const liste = themenfelder && Array.isArray(themenfelder[fach]) ? themenfelder[fach] : [];
      const tf = liste.find(t => t && String(t.nr) === String(eintrag.themenfeld));
      const a = neu("a", "", "Zurück zu „" + (tf && (tf.kurz || tf.titel) || "Themenfeld " + eintrag.themenfeld) + "“");
      a.href = uebersicht;
      meta.appendChild(a);
    }
    const nr = String(eintrag.reihe || "").trim() && Number.isFinite(eintrag.folge) ? "Reihe " + eintrag.reihe + ", Nr. " + eintrag.folge : "";
    meta.appendChild(neu("span", "sts-wo", [fach, klasse, nr, String(eintrag.dauer || "").trim()].filter(Boolean).join(" · ")));
  }

  /* Große Knöpfe im Kopf: jede Präsentation der Stunde, dazu Link und QR-Code */
  function startSetzen(praesentationen) {
    const box = document.getElementById("sts-start");
    box.replaceChildren();
    praesentationen.forEach(d => {
      const pdf = typVon(d.url) === "pdf";
      const a = neu("a", "", praesentationen.length > 1 || pdf ? d.titel : "Präsentation öffnen");
      a.href = d.url;
      if (pdf) { a.target = "_blank"; a.rel = "noopener"; }
      box.appendChild(a);
    });
    const teilen = neu("button", "", "Link und QR-Code");
    teilen.type = "button";
    teilen.addEventListener("click", () => {
      const oeffnen = () => window.LPTeilen && window.LPTeilen.open({ opener: teilen });
      if (window.LPTeilen) { oeffnen(); return; }
      const s = document.createElement("script");
      s.src = root + "assets/js/teilen.js";
      s.onload = oeffnen;
      document.head.appendChild(s);
    });
    box.appendChild(teilen);
  }

  function zeile(datei) {
    const typ = typVon(datei.url);
    const li = neu("li", "ms-zeile");
    li.appendChild(neu("span", "ms-symbol"));
    li.firstChild.appendChild(symbol(symbolVon(datei.art)));

    const text = neu("div", "ms-text");
    const kopf = neu("p", "ms-titel", datei.titel);
    if (datei.stufe) {
      kopf.appendChild(document.createTextNode(" "));
      kopf.appendChild(neu("span", "ms-niveau", "●".repeat(datei.stufe) + "○".repeat(3 - datei.stufe)))
        .setAttribute("aria-hidden", "true");
      kopf.appendChild(neu("span", "lp-sr", "Niveau " + datei.stufe + " von 3"));
    }
    text.appendChild(kopf);
    text.appendChild(neu("p", "ms-art", typ === "pdf" ? "PDF" : typ === "anwendung" ? "Öffnet im Browser" : "Datei"));
    li.appendChild(text);

    const aktionen = neu("div", "ms-aktionen");
    function link(label, extra) {
      const a = neu("a", "ms-btn", label);
      a.href = datei.url;
      if (extra) extra(a);
      aktionen.appendChild(a);
      return a;
    }
    if (typ === "pdf") {
      link("Ansehen", a => { a.target = "_blank"; a.rel = "noopener"; a.setAttribute("aria-label", "Ansehen: " + datei.titel + " (öffnet in neuem Tab)"); });
      link("Herunterladen", a => { a.setAttribute("download", ""); a.setAttribute("aria-label", "Herunterladen: " + datei.titel); });
    } else if (typ === "anwendung") {
      link("Öffnen", a => a.setAttribute("aria-label", "Öffnen: " + datei.titel));
    } else {
      link("Öffnen", a => { a.target = "_blank"; a.rel = "noopener"; a.setAttribute("aria-label", "Öffnen: " + datei.titel + " (neuer Tab)"); });
    }
    li.appendChild(aktionen);
    return li;
  }

  /* Reihe: Link zur Stelle der Stunde auf der Themenfeld-Seite (Anker wie in app.js: id="st-<reihe>-<nr>") */
  const reiheId = name => String(name || "reihe").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "") || "reihe";
  function reiheLink(eintrag) {
    if (!eintrag || !eintrag.themenfeld || !(eintrag.subject === "Biologie" || eintrag.subject === "Geografie")) return "";
    const anker = eintrag.reihe && Number.isFinite(eintrag.folge) ? "#st-" + reiheId(eintrag.reihe) + "-" + eintrag.folge : "";
    return root + "themenfeld/?fach=" + encodeURIComponent(eintrag.subject) + "&nr=" + encodeURIComponent(eintrag.themenfeld) + anker;
  }

  /* Weiter und zurück in der Reihe: Nachbarn mit gleichem Fach, Themenfeld und Reihe, nach Feld "folge".
     Einträge, die schon als Datei einer anderen Seite gelten (Lernmodul einer Stunde), und Suchsel zählen nicht als eigene Stunde. */
  function reihenNav(eintrag, alle, rechts) {
    const reihe = String(eintrag.reihe || "").trim();
    if (!reihe || !Number.isFinite(eintrag.folge)) return;
    const teil = new Set();
    alle.forEach(p => { if (p && Array.isArray(p.dateien)) p.dateien.forEach(d => { if (d && normPfad(d.pfad) !== normPfad(p.path)) teil.add(normPfad(d.pfad)); }); });
    const kandidaten = alle.filter(p => p && p !== eintrag && p.sichtbar !== false && sicherer(p.path)
      && p.subject === eintrag.subject && String(p.themenfeld || "") === String(eintrag.themenfeld || "")
      && String(p.reihe || "").trim() === reihe && Number.isFinite(p.folge)
      && !teil.has(normPfad(p.path)) && !/suchsel/i.test(String(p.type || "")));
    const vor = kandidaten.filter(p => p.folge < eintrag.folge).sort((a, b) => b.folge - a.folge)[0];
    const nach = kandidaten.filter(p => p.folge > eintrag.folge).sort((a, b) => a.folge - b.folge)[0];
    const uebersicht = reiheLink(eintrag);
    if (!vor && !nach && !uebersicht) return;
    const nav = neu("nav", "ms-reihe");
    nav.setAttribute("aria-label", "Reihe " + reihe);
    const kurz = p => String(p.title || "").replace(VORSATZ, "");
    const schritt = (p, richtung) => {
      const a = neu("a", "ms-reihe-schritt ms-reihe-" + richtung);
      a.href = sicherer(p.path);
      a.appendChild(neu("span", "ms-reihe-nr", (richtung === "vor" ? "← " : "") + "Nr. " + p.folge + (richtung === "nach" ? " →" : "")));
      a.appendChild(neu("span", "ms-reihe-titel", kurz(p)));
      a.setAttribute("aria-label", (richtung === "vor" ? "Vorige Stunde, Nr. " : "Nächste Stunde, Nr. ") + p.folge + ": " + kurz(p));
      return a;
    };
    nav.appendChild(vor ? schritt(vor, "vor") : neu("span", "ms-reihe-leer"));
    if (uebersicht) {
      const a = neu("a", "ms-reihe-alle", "Alle Stunden");
      a.href = uebersicht;
      a.setAttribute("aria-label", "Alle Stunden der Reihe " + reihe);
      nav.appendChild(a);
    }
    nav.appendChild(nach ? schritt(nach, "nach") : neu("span", "ms-reihe-leer"));
    rechts.appendChild(nav);
  }

  /* Querbezüge (optional): Felder "verweise" und "bne" in projects.json, Titel der Ziele aus bne.json */
  const normPfad = p => { const v = String(p || "").trim().replace(/^\.?\//, ""); return v && !v.endsWith("/") ? v + "/" : v; };
  const bneNummern = p => Array.isArray(p && p.bne)
    ? [...new Set(p.bne.map(Number).filter(n => Number.isInteger(n) && n >= 1 && n <= 17))].sort((a, b) => a - b) : [];
  const verweisListe = p => (Array.isArray(p && p.verweise) ? p.verweise : [])
    .map(v => typeof v === "string" ? { pfad: v } : v)
    .filter(v => v && typeof v === "object" && typeof v.pfad === "string" && v.pfad.trim())
    .map(v => ({ pfad: normPfad(v.pfad), grund: typeof v.grund === "string" ? v.grund.trim() : "" }));
  function verwandte(eintrag, alle) {
    const ich = normPfad(eintrag.path), aus = new Map();
    const zufuegen = (p, grund) => {
      const k = normPfad(p && p.path);
      if (!p || p === eintrag || p.sichtbar === false || !p.title || !sicherer(p.path) || aus.has(k)) return;
      aus.set(k, { titel: String(p.title), fach: p.subject, klasse: p.grade, pfad: p.path, grund });
    };
    verweisListe(eintrag).forEach(v => zufuegen(alle.find(p => normPfad(p.path) === v.pfad), v.grund));
    alle.forEach(p => { const v = verweisListe(p).find(x => x.pfad === ich); if (v) zufuegen(p, v.grund); });
    const meine = bneNummern(eintrag);
    const fach = f => f === "Biologie" || f === "Geografie";
    if (meine.length && fach(eintrag.subject)) {
      alle.forEach(p => {
        if (p.subject === eintrag.subject || !fach(p.subject)) return;
        if (bneNummern(p).some(n => meine.includes(n))) zufuegen(p, "Gemeinsames Nachhaltigkeitsziel");
      });
    }
    return [...aus.values()];
  }
  function querbezuege(eintrag, alle, bne, rechts) {
    const ziele = Array.isArray(bne && bne.ziele) ? bne.ziele : [];
    const nrs = bneNummern(eintrag), rel = verwandte(eintrag, alle);
    if (!nrs.length && !rel.length) return;
    const abschnitt = neu("section", "ms-gruppe");
    const h = neu("h2", "ms-gruppentitel", "Verbindungen");
    h.id = "ms-querbezuege";
    abschnitt.appendChild(h);
    if (nrs.length) {
      const p = neu("p", "ms-bne");
      p.appendChild(document.createTextNode("Nachhaltigkeit (BNE): "));
      nrs.forEach((n, i) => {
        const z = ziele.find(x => x && x.nr === n);
        const a = neu("a", "ms-link", "Ziel " + n + (z && z.kurz ? " " + z.kurz : ""));
        a.href = root + "bne/?ziel=" + n;
        if (i) p.appendChild(document.createTextNode(" · "));
        p.appendChild(a);
      });
      abschnitt.appendChild(p);
    }
    if (rel.length) {
      const ul = neu("ul", "ms-liste");
      ul.setAttribute("aria-labelledby", h.id);
      rel.forEach(r => {
        const li = neu("li", "ms-zeile ms-verweis");
        const text = neu("div", "ms-text");
        const kopf = neu("p", "ms-titel");
        const a = neu("a", "ms-link", r.titel);
        a.href = sicherer(r.pfad);
        kopf.appendChild(a);
        text.appendChild(kopf);
        text.appendChild(neu("p", "ms-art", [r.fach, r.klasse, r.grund].filter(Boolean).join(" · ")));
        li.appendChild(text);
        ul.appendChild(li);
      });
      abschnitt.appendChild(ul);
    }
    rechts.appendChild(abschnitt);
  }

  /* Aktuell dazu (optional): Meldungen aus nachrichten.json, deren Feld "material" diesen Pfad enthält, höchstens 3, neueste zuerst */
  const ART = { Medienbericht: "Medienbericht", Regierung: "Sicht der Regierung", Position: "Position eines Verbands" };
  function datumLang(d) {
    return /^\d{4}-\d{2}-\d{2}$/.test(d || "") ? new Date(d + "T12:00:00").toLocaleDateString("de-DE", { day: "numeric", month: "long", year: "numeric" }) : "";
  }
  function aktuell(eintrag, meldungen, rechts) {
    const ich = normPfad(eintrag.path);
    const passend = (Array.isArray(meldungen) ? meldungen : [])
      .filter(n => n && n.sichtbar !== false && typeof n.titel === "string" && n.titel.trim()
        && typeof n.link === "string" && /^https:\/\//.test(n.link)
        && Array.isArray(n.material) && n.material.some(m => normPfad(m) === ich))
      .sort((a, b) => String(b.datum || "").localeCompare(String(a.datum || "")))
      .slice(0, 3);
    if (!passend.length) return;
    const abschnitt = neu("section", "ms-gruppe");
    const h = neu("h2", "ms-gruppentitel", "Aktuell dazu");
    h.id = "ms-aktuell";
    abschnitt.appendChild(h);
    abschnitt.appendChild(neu("p", "ms-bne", "Ausgewählte Meldungen mit kurzer Einordnung. Sie führen auf Seiten anderer Anbieter. Vergleiche verschiedene Quellen."));
    const ul = neu("ul", "ms-liste");
    ul.setAttribute("aria-labelledby", h.id);
    passend.forEach(n => {
      const li = neu("li", "ms-zeile ms-verweis");
      const text = neu("div", "ms-text");
      const kopf = neu("p", "ms-titel");
      const a = neu("a", "ms-link", n.titel.trim());
      a.href = n.link;
      a.target = "_blank";
      a.rel = "noopener noreferrer";
      a.appendChild(neu("span", "lp-sr", " (externe Seite, öffnet in neuem Tab)"));
      kopf.appendChild(a);
      text.appendChild(kopf);
      text.appendChild(neu("p", "ms-art", [n.quelle, datumLang(n.datum), ART[n.art] || ""].filter(Boolean).join(" · ")));
      if (typeof n.einordnung === "string" && n.einordnung.trim()) text.appendChild(neu("p", "ms-art", n.einordnung.trim()));
      li.appendChild(text);
      ul.appendChild(li);
    });
    abschnitt.appendChild(ul);
    const mehr = neu("p", "ms-bne");
    const alle = neu("a", "ms-link", "Alle Meldungen");
    alle.href = root + "nachrichten/";
    mehr.appendChild(alle);
    abschnitt.appendChild(mehr);
    rechts.appendChild(abschnitt);
  }

  function zeigen(eintrag, alle, bne, meldungen, themenfelder) {
    kopfSetzen(eintrag, themenfelder);
    const roh = Array.isArray(eintrag.dateien) ? eintrag.dateien : [];
    const dateien = roh.map(d => {
      if (!d || typeof d !== "object" || d.sichtbar === false) return null;
      const titel = typeof d.titel === "string" ? d.titel.trim() : "";
      const url = sicherer(d.pfad);
      if (!titel || !url) return null;
      return { titel, url, art: d.art, gruppe: gruppeVon(d.art), stufe: stufeVon(d.stufe) };
    }).filter(Boolean);

    startSetzen(dateien.filter(d => d.gruppe === "stunde"));
    /* links die Dateien, rechts Reihe, Verbindungen und Meldungen */
    const links = neu("div", "sts-links"), rechts = neu("div", "sts-rechts");
    inhalt.replaceChildren();
    if (!dateien.length) { meldung("Zu diesem Thema gibt es noch keine Dateien.", true); return; }

    GRUPPEN.forEach(g => {
      if (g.id === "stunde") return;                      // steht als Knopf im Kopf
      const inGruppe = dateien.filter(d => d.gruppe === g.id);
      if (!inGruppe.length) return;
      const abschnitt = neu("section", "ms-gruppe");
      const h = neu("h2", "ms-gruppentitel", g.titel);
      h.id = "ms-" + g.id;
      abschnitt.appendChild(h);
      const ul = neu("ul", "ms-liste");
      ul.setAttribute("aria-labelledby", h.id);
      inGruppe.forEach(d => ul.appendChild(zeile(d)));
      abschnitt.appendChild(ul);
      links.appendChild(abschnitt);
    });

    reihenNav(eintrag, Array.isArray(alle) ? alle : [], rechts);

    querbezuege(eintrag, Array.isArray(alle) ? alle : [], bne, rechts);

    aktuell(eintrag, meldungen, rechts);

    if (dateien.some(d => d.gruppe === "ueben")) {
      const hinweis = neu("aside", "lp-hilfe ms-hinweis");
      hinweis.appendChild(neu("span", "lp-label", "Hinweis"));
      hinweis.appendChild(neu("p", "", "Dein Ergebnis bleibt nur auf diesem Gerät. Es wird nirgends gespeichert oder verschickt."));
      links.appendChild(hinweis);
    }

    if (links.childNodes.length) inhalt.appendChild(links);
    if (rechts.childNodes.length) inhalt.appendChild(rechts);
    inhalt.className = "rahmen sts-inhalt" + (links.childNodes.length && rechts.childNodes.length ? " sts-zwei" : "");
  }

  Promise.all([
    fetch(root + "projects.json").then(r => { if (!r.ok) throw new Error("projects.json nicht ladbar"); return r.json(); }),
    fetch(root + "bne.json").then(r => (r.ok ? r.json() : {})).catch(() => ({})),
    fetch(root + "nachrichten.json").then(r => (r.ok ? r.json() : {})).catch(() => ({})),
    fetch(root + "themenfelder.json").then(r => (r.ok ? r.json() : {})).catch(() => ({}))
  ])
    .then(([daten, bne, nachrichten, themenfelder]) => {
      const eintrag = Array.isArray(daten) ? eigenerEintrag(daten) : null;
      if (!eintrag) { meldung("Zu dieser Seite gibt es keinen Eintrag in der Materialliste.", true); return; }
      zeigen(eintrag, daten, bne, nachrichten && Array.isArray(nachrichten.eintraege) ? nachrichten.eintraege : [], themenfelder);
    })
    .catch(() => meldung("Die Materialien konnten nicht geladen werden.", true));
})();
