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

  /* Gruppen in fester Reihenfolge; die Gruppe ergibt sich aus "art" und Pfad (gruppeVon) */
  const GRUPPEN = [
    { id: "ansehen", titel: "Ansehen und ausprobieren" },
    { id: "arbeitsblatt", titel: "Arbeitsblätter" },
    { id: "ueben", titel: "Üben" },
    { id: "allein", titel: "Allein lernen" }
  ];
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
  /* nur relative Pfade (ohne "..") oder https:// zulassen; sonst null */
  function sicherer(pfad) {
    const wert = String(pfad || "").trim();
    if (!wert || /[\u0000-\u001f\\]/.test(wert)) return null;
    if (/^https:\/\//i.test(wert)) return wert;
    if (/^[a-z][a-z0-9+.\-]*:/i.test(wert) || wert.startsWith("//")) return null;
    if (/(^|\/)\.\.(\/|$)/.test(wert)) return null;
    return root + wert.replace(/^\.?\//, "");
  }
  /* Modelle und Filme zum Ansehen, alles zum Drucken zu den Arbeitsblättern, der Rest zum Üben */
  function gruppeVon(d) {
    const a = schluessel(d.art);
    if (a === "prasentation") return "stunde";
    if (a === "lernweg") return "allein";
    if (/^(werkzeuge|filme)\//.test(d.pfad)) return "ansehen";
    return a === "arbeitsblatt" || typVon(d.pfad) !== "anwendung" ? "arbeitsblatt" : "ueben";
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
      const a = neu("a", "", "← " + (tf && (tf.kurz || tf.titel) || "Themenfeld " + eintrag.themenfeld));
      a.setAttribute("aria-label", "Zurück zu " + a.textContent.slice(2));
      a.href = uebersicht;
      meta.appendChild(a);
    }
    const nr = String(eintrag.reihe || "").trim() && eintrag.folge > 0 ? "Stunde " + eintrag.folge : "";
    meta.appendChild(neu("span", "sts-wo", [fach, klasse, nr, String(eintrag.dauer || "").trim()].filter(Boolean).join(" · ")));
  }

  /* Große Knöpfe im Kopf: jede Präsentation der Stunde, dazu Link und QR-Code */
  function startSetzen(praesentationen) {
    const box = document.getElementById("sts-start");
    box.replaceChildren();
    if (praesentationen.length > 1) box.appendChild(neu("p", "sts-start-titel", "Präsentationen"));
    praesentationen.forEach(d => {
      const pdf = typVon(d.url) === "pdf";
      const a = neu("a", "", praesentationen.length > 1 || pdf ? d.titel.replace(/^Präsentation\s+(?=Teil)/, "").replace(/\s*\(Präsentation\)$/, "") : "Präsentation öffnen");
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

  const NIVEAU = { 1: "Basis", 2: "Regel", 3: "Erweiterung" };
  const punkte = n => "●".repeat(n) + "○".repeat(3 - n);
  const ohneArt = t => t.replace(/^(Allein lernen|Arbeitsblatt|Übung|Lernmodul|Simulation|Modell|Film|Werkzeug):?\s+(?![(a-zäöü])/, "");
  function ziel(a, datei) {
    a.href = datei.url;
    if (typVon(datei.url) !== "anwendung") { a.target = "_blank"; a.rel = "noopener"; }
    return a;
  }
  /* Eine Zeile, ganz antippbar: Titel und eine kleine Angabe */
  function zeile(datei, titel, klein) {
    const li = neu("li", "ms-zeile");
    const a = ziel(neu("a", "ms-ziel"), datei);
    a.appendChild(neu("span", "ms-titel", titel));
    if (klein) a.appendChild(neu("span", "ms-art", klein));
    li.appendChild(a);
    return li;
  }
  const klammer = t => { const m = /^(.*?)\s*\(([^()]*)\)$/.exec(t); return m ? [m[1], m[2]] : [t, ""]; };

  /* Modell oder Film mit Bild aus modelle.json */
  function karte(datei, modelle) {
    const m = modelle.find(x => x && normPfad(x.pfad) === normPfad(datei.pfad));
    if (!m || !sicherer(m.bild)) return zeile(datei, ohneArt(datei.titel), "Öffnet im Browser");
    const li = neu("li", "ms-karte");
    const a = ziel(neu("a", "ms-karte-ziel"), datei);
    const bild = neu("img");
    bild.src = sicherer(m.bild); bild.alt = ""; bild.width = 480; bild.height = 270; bild.decoding = "async";
    a.appendChild(bild);
    const text = neu("span", "ms-karte-text");
    text.appendChild(neu("span", "ms-art", m.art));
    text.appendChild(neu("span", "ms-titel", ohneArt(datei.titel)));
    a.appendChild(text);
    li.appendChild(a);
    return li;
  }

  /* Fassungen desselben Blattes (Basis, Regel, …) stehen in einer Zeile, jede mit eigenem Knopf */
  function blaetter(liste, ul) {
    const nach = new Map();
    liste.forEach(d => {
      const [kern, zusatz] = klammer(d.titel);
      const fassung = /basisfassung|gekürzt|erweiter|große schrift/i.test(zusatz);
      const name = ohneArt(fassung ? kern : d.titel);
      const k = fold(name);
      if (!nach.has(k)) nach.set(k, { name, teile: [] });
      nach.get(k).teile.push({ d, zusatz: fassung ? zusatz : "" });
    });
    nach.forEach(({ name, teile }) => {
      if (teile.length === 1) {
        const d = teile[0].d, [kern, rest] = klammer(name);
        const li = zeile(d, kern, [rest.replace(/^Druck(, |$)/, ""), typVon(d.url) === "pdf" ? "PDF" : "Datei"].filter(Boolean).join(" · "));
        if (d.stufe) stufe(li.querySelector(".ms-art"), d.stufe);
        ul.appendChild(li);
        return;
      }
      const li = neu("li", "ms-zeile ms-fassungen");
      li.appendChild(neu("span", "ms-titel", name));
      const knoepfe = neu("span", "ms-knoepfe");
      teile.sort((a, b) => (a.d.stufe || 2) - (b.d.stufe || 2)).forEach(({ d, zusatz }) => {
        const wort = /gekürzt|groß/i.test(zusatz) ? "Kurz, große Schrift" : NIVEAU[d.stufe] || "Normal";
        const a = ziel(neu("a", "ms-btn", wort), d);
        if (d.stufe) a.appendChild(neu("span", "ms-niveau", punkte(d.stufe))).setAttribute("aria-hidden", "true");
        a.setAttribute("aria-label", name + ", " + wort + " (PDF, öffnet in neuem Tab)");
        knoepfe.appendChild(a);
      });
      li.appendChild(knoepfe);
      ul.appendChild(li);
    });
  }
  function stufe(wo, n) {
    wo.appendChild(neu("span", "ms-niveau", punkte(n))).setAttribute("aria-hidden", "true");
    wo.appendChild(neu("span", "lp-sr", ", Niveau " + n + " von 3"));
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
  function reihenNav(eintrag, alle, wohin) {
    const reihe = String(eintrag.reihe || "").trim();
    if (!reihe || !Number.isFinite(eintrag.folge)) return [];
    const teil = new Set();
    alle.forEach(p => { if (p && Array.isArray(p.dateien)) p.dateien.forEach(d => { if (d && normPfad(d.pfad) !== normPfad(p.path)) teil.add(normPfad(d.pfad)); }); });
    const kandidaten = alle.filter(p => p && p !== eintrag && p.sichtbar !== false && sicherer(p.path)
      && p.subject === eintrag.subject && String(p.themenfeld || "") === String(eintrag.themenfeld || "")
      && String(p.reihe || "").trim() === reihe && Number.isFinite(p.folge)
      && !teil.has(normPfad(p.path)) && !/suchsel/i.test(String(p.type || "")));
    const vor = kandidaten.filter(p => p.folge < eintrag.folge).sort((a, b) => b.folge - a.folge)[0];
    const nach = kandidaten.filter(p => p.folge > eintrag.folge).sort((a, b) => a.folge - b.folge)[0];
    const uebersicht = reiheLink(eintrag);
    if (!vor && !nach && !uebersicht) return [];
    const nav = neu("nav", "ms-reihe");
    nav.setAttribute("aria-label", "Reihe " + reihe);
    const kurz = p => String(p.title || "").replace(VORSATZ, "");
    const schritt = (p, richtung) => {
      const a = neu("a", "ms-reihe-schritt ms-reihe-" + richtung);
      a.href = sicherer(p.path);
      a.appendChild(neu("span", "ms-reihe-nr", richtung === "vor" ? "← Vorige Stunde" : "Nächste Stunde →"));
      a.appendChild(neu("span", "ms-reihe-titel", kurz(p)));
      a.setAttribute("aria-label", (richtung === "vor" ? "Vorige Stunde: " : "Nächste Stunde: ") + kurz(p));
      return a;
    };
    nav.appendChild(vor ? schritt(vor, "vor") : neu("span", "ms-reihe-leer"));
    if (uebersicht) {
      const a = neu("a", "ms-reihe-alle", "Alle Stunden zum Thema");
      a.href = uebersicht;
            nav.appendChild(a);
    }
    nav.appendChild(nach ? schritt(nach, "nach") : neu("span", "ms-reihe-leer"));
    wohin.appendChild(nav);
    return [vor, nach].filter(Boolean);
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
  function querbezuege(eintrag, alle, bne, nachbarn, rechts) {
    const ziele = Array.isArray(bne && bne.ziele) ? bne.ziele : [];
    const nrs = bneNummern(eintrag), rel = verwandte(eintrag, alle).filter(r => !nachbarn.some(p => p.path === r.pfad));
    if (!nrs.length && !rel.length) return 0;
    const abschnitt = neu("section", "ms-gruppe");
    const h = neu("h3", "ms-gruppentitel", "Verwandtes Material");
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
    return rel.length + nrs.length;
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
    if (!passend.length) return 0;
    const abschnitt = neu("section", "ms-gruppe");
    const h = neu("h3", "ms-gruppentitel", "Meldungen");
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
    return passend.length;
  }

  function zeigen(eintrag, alle, bne, meldungen, themenfelder, modelle) {
    kopfSetzen(eintrag, themenfelder);
    const projekte = Array.isArray(alle) ? alle : [];
    const roh = Array.isArray(eintrag.dateien) ? eintrag.dateien : [];
    const dateien = roh.map(d => {
      if (!d || typeof d !== "object" || d.sichtbar === false) return null;
      const titel = typeof d.titel === "string" ? d.titel.trim() : "";
      const url = sicherer(d.pfad);
      if (!titel || !url) return null;
      return { titel, url, pfad: String(d.pfad).trim(), art: d.art, gruppe: gruppeVon(d), stufe: stufeVon(d.stufe) };
    }).filter(Boolean);

    startSetzen(dateien.filter(d => d.gruppe === "stunde"));
    inhalt.replaceChildren();
    inhalt.className = "rahmen sts-inhalt";
    if (!dateien.length) { meldung("Zu diesem Thema gibt es noch keine Dateien.", true); return; }

    /* Material in Feldern nebeneinander */
    const felder = neu("div", "ms-felder");
    GRUPPEN.forEach(g => {
      const inGruppe = dateien.filter(d => d.gruppe === g.id);
      if (!inGruppe.length) return;
      const abschnitt = neu("section", "ms-feld ms-feld-" + g.id);
      const h = neu("h2", "ms-feldtitel", g.titel);
      h.id = "ms-" + g.id;
      abschnitt.appendChild(h);
      const ul = neu("ul", "ms-liste");
      ul.setAttribute("aria-labelledby", h.id);
      if (g.id === "arbeitsblatt") blaetter(inGruppe, ul);
      else inGruppe.forEach(d => {
        const [kern, rest] = klammer(ohneArt(d.titel));
        ul.appendChild(g.id === "ansehen" ? karte(d, modelle) : zeile(d, kern, rest || (schluessel(d.art) === "spiel" ? "Spiel" : (/^(Lernmodul|Simulation)/.exec(d.titel) || ["Übung"])[0])));
      });
      abschnitt.appendChild(ul);
      felder.appendChild(abschnitt);
    });
    if (felder.childNodes.length) {
      felder.classList.add("ms-felder-" + felder.childNodes.length);
      inhalt.appendChild(felder);
    }

    const nachbarn = reihenNav(eintrag, projekte, inhalt);

    /* Verwandtes und Meldungen bleiben zugeklappt */
    const mehr = neu("div", "ms-mehr-inhalt");
    const zahl = querbezuege(eintrag, projekte, bne, nachbarn, mehr) + aktuell(eintrag, meldungen, mehr);
    if (zahl) {
      const d = neu("details", "ms-mehr");
      const k = neu("summary", "", "Passt auch dazu ");
      k.appendChild(neu("span", "ms-mehr-zahl", String(zahl)));
      d.appendChild(k);
      d.appendChild(mehr);
      inhalt.appendChild(d);
    }
  }

  Promise.all([
    fetch(root + "projects.json").then(r => { if (!r.ok) throw new Error("projects.json nicht ladbar"); return r.json(); }),
    fetch(root + "bne.json").then(r => (r.ok ? r.json() : {})).catch(() => ({})),
    fetch(root + "nachrichten.json").then(r => (r.ok ? r.json() : {})).catch(() => ({})),
    fetch(root + "themenfelder.json").then(r => (r.ok ? r.json() : {})).catch(() => ({})),
    fetch(root + "modelle.json").then(r => (r.ok ? r.json() : [])).catch(() => [])
  ])
    .then(([daten, bne, nachrichten, themenfelder, modelle]) => {
      const eintrag = Array.isArray(daten) ? eigenerEintrag(daten) : null;
      if (!eintrag) { meldung("Zu dieser Seite gibt es keinen Eintrag in der Materialliste.", true); return; }
      zeigen(eintrag, daten, bne, nachrichten && Array.isArray(nachrichten.eintraege) ? nachrichten.eintraege : [], themenfelder, Array.isArray(modelle) ? modelle : []);
    })
    .catch(() => meldung("Die Materialien konnten nicht geladen werden.", true));
})();
