/* Kern der Spiele: gemeinsame Hilfen, Spielliste und Auswahl für Präsentationen und Begriffe-Seite.
   Wird von assets/js/praesentation.js (Belohnungsspiel) und assets/js/begriffe.js (Üben) geladen, bevor ein Spiel startet.
   Die Spiele selbst (assets/games/<name>.js) melden sich mit window.LPSpiele.reg.<name> an.
   modus "praesentation": Am Beamer geht es nach kurzer Pause von selbst weiter, kein Vorlesen-Knopf, kein Duell und kein Erklären.
   modus "begriffe": Eigenes Tempo mit „Weiter“, Vorlesen-Knopf, ohne Zeitanzeige. */
(() => {
  "use strict";
  const LP = window.LPSpiele = window.LPSpiele || {};
  LP.reg = LP.reg || {};
  if (LP.kern) return;

  const WORT3 = /^[A-Za-zÄÖÜäöüß]{3,14}$/, WORT18 = /^[A-Za-zÄÖÜäöüß]{3,18}$/;
  const mind = (n) => (p) => p.length >= n;
  LP.ALLE = ["memory", "quiz", "zuordnen", "wortsalat", "reihum", "dreierreihe", "domino", "buchstabenraten", "stimmts", "duell", "erklaeren"];
  /* Duell (Tablet zwischen zwei Spielern) und Erklären (geheime Karte) brauchen ein Gerät in der Hand, nicht den Beamer */
  LP.NUR_BEGRIFFE = ["duell", "erklaeren"];
  LP.EIGNUNG = {
    memory: mind(4), quiz: mind(4), zuordnen: mind(4), reihum: mind(4), dreierreihe: mind(9), domino: mind(4), stimmts: mind(4), duell: mind(4), erklaeren: mind(4),
    wortsalat: (p) => p.filter((x) => WORT3.test(x.b)).length >= 3,
    buchstabenraten: (p) => p.filter((x) => WORT18.test(x.b)).length >= 3
  };

  LP.neu = (tag, klasse, text) => {
    const k = document.createElement(tag);
    if (klasse) k.className = klasse;
    if (text !== undefined) k.textContent = text;          // immer als Text, nie als HTML
    return k;
  };
  LP.knopf = (klasse, text, label) => {
    const b = LP.neu("button", klasse, text);
    b.type = "button";
    if (label) b.setAttribute("aria-label", label);
    return b;
  };

  LP.hilfeBauen = (modus) => {
    const neu = LP.neu, knopf = LP.knopf, begriffe = modus === "begriffe";
    return {
      el: neu, knopf, ohneZeit: begriffe,
      mischen(a) { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; },
      zeit(sek) { return Math.floor(sek / 60) + ":" + String(Math.floor(sek % 60)).padStart(2, "0"); },
      /* Aufgabe mit Operator vorn (fett), darunter der Inhalt, z. B. die Erklärung in Anführungszeichen */
      frage(el, auftrag, inhalt) {
        el.textContent = "";
        const a = neu("span", "lp-pr-auftrag"), i = auftrag.indexOf(" ");
        a.appendChild(neu("b", "", i > 0 ? auftrag.slice(0, i) : auftrag));
        if (i > 0) a.appendChild(document.createTextNode(auftrag.slice(i)));
        el.appendChild(a);
        if (inhalt) el.appendChild(document.createTextNode(inhalt));
      },
      /* Rückmeldung: Text plus Linien-Symbol (Haken oder Kreuz), nie nur Farbe. art: "gut", "falsch" oder leer */
      rueck(el, art, text) {
        el.textContent = text || "";
        el.classList.toggle("lp-pr-gut", art === "gut");
        el.classList.toggle("lp-pr-falsch", art === "falsch");
        if (!el.hasAttribute("role")) el.setAttribute("role", "status");
      },
      /* Begriffe-Seite: erst nach „Weiter“ (eigenes Tempo, in Ruhe lesen). Präsentation: nach kurzer Pause von selbst (die Lehrkraft liest vor) */
      weiter(feld, los, ms) {
        if (!begriffe) { setTimeout(los, ms || 1600); return; }
        const b = knopf("lp-pr-klein lp-pr-weiter", "Weiter");
        b.addEventListener("click", () => { b.remove(); los(); });
        feld.appendChild(b); b.focus();
        if (b.scrollIntoView) b.scrollIntoView({ block: "nearest" });
      },
      /* Vorlesen-Knopf für ein Textelement (liest den jeweils aktuellen Text). Nur auf der Begriffe-Seite und nur mit lokaler deutscher Stimme, sonst null. */
      vorlesen(el) {
        const synth = window.speechSynthesis;
        if (!begriffe || !synth || typeof SpeechSynthesisUtterance === "undefined") return null;
        const stimme = () => (synth.getVoices() || []).filter((v) => /^de(-|_|$)/i.test(v.lang) && v.localService)[0] || null;
        const b = knopf("lp-pr-klein lp-pr-vorl", "Vorlesen");
        b.setAttribute("aria-pressed", "false");
        b.hidden = !stimme();
        if (b.hidden && synth.addEventListener) synth.addEventListener("voiceschanged", () => { b.hidden = !stimme(); });
        b.addEventListener("click", () => {
          if (synth.speaking) { synth.cancel(); b.setAttribute("aria-pressed", "false"); return; }
          const v = stimme(); if (!v) return;
          const u = new SpeechSynthesisUtterance(el.textContent);
          u.voice = v; u.lang = v.lang; u.rate = 0.9;
          u.onend = u.onerror = () => b.setAttribute("aria-pressed", "false");
          b.setAttribute("aria-pressed", "true"); synth.speak(u);
        });
        el.parentNode.insertBefore(b, el);
        return b;
      },
      /* Mehrspieler: Auswahl der Anzahl (Teams oder Spieler), dann los(n) */
      anzahl(feld, text, werte, los) {
        const box = neu("div", "lp-pr-spielwahl"), reihe = neu("div", "lp-pr-buchstaben");
        box.appendChild(neu("p", "lp-pr-spieltext", text));
        werte.forEach((w) => { const b = knopf("lp-pr-karte", String(w), w + " auswählen"); b.addEventListener("click", () => { box.remove(); los(w); }); reihe.appendChild(b); });
        box.appendChild(reihe); feld.appendChild(box);
      },
      /* Punktetafel für n Teams (bei n = 1 nur „Punkte“) */
      tafel(feld, n, name) {
        name = name || "Team";
        const el = neu("div", "lp-pr-tafel"), z = [], p = [];
        for (let i = 0; i < n; i++) { p.push(0); const s = neu("span", "lp-pr-team", ""); z.push(s); el.appendChild(s); }
        const zeige = () => z.forEach((s, i) => { s.textContent = (n === 1 ? "Punkte: " + p[i] : name + " " + (i + 1) + ": " + p[i]) + (s.classList.contains("dran") ? " (ist dran)" : ""); });
        zeige(); feld.appendChild(el);
        return {
          punkte: p,
          dran(i) { z.forEach((s, j) => { s.classList.toggle("dran", j === i); if (j === i) s.setAttribute("aria-current", "true"); else s.removeAttribute("aria-current"); }); zeige(); },
          punkt(i) { p[i]++; zeige(); },
          sieger() {
            const m = Math.max.apply(null, p), w = p.map((x, i) => (x === m ? i : -1)).filter((i) => i >= 0);
            return n === 1 ? p[0] + " Punkte" : (w.length > 1 ? "Unentschieden" : name + " " + (w[0] + 1) + " gewinnt") + " (" + p.join(" : ") + ")";
          }
        };
      }
    };
  };

  /* Spiel laden (Datei assets/games/<name>.js), basis = Ordner assets/games/ mit Schrägstrich am Ende */
  LP.laden = (basis, name) => new Promise((ok, nein) => {
    if (LP.reg[name]) return ok(LP.reg[name]);
    const sk = document.createElement("script");
    sk.src = basis + name + ".js";
    sk.onload = () => (LP.reg[name] ? ok(LP.reg[name]) : nein(new Error("leer")));
    sk.onerror = () => nein(new Error("fehlt"));
    document.head.appendChild(sk);
  });

  /* Zufälliges passendes Spiel, nicht dasselbe wie zuletzt. erlaubt: Liste aus dem Datenblock (oder leer = alle), modus wie oben. */
  LP.freie = (paare, erlaubt, modus) =>
    LP.ALLE.filter((n) => (!erlaubt || erlaubt.indexOf(n) >= 0) && (modus === "begriffe" || LP.NUR_BEGRIFFE.indexOf(n) < 0) && LP.EIGNUNG[n](paare));
  let letztes = "";
  LP.waehle = (frei) => {
    const wahl = frei.filter((n) => n !== letztes), pool = wahl.length ? wahl : frei;
    const name = pool[Math.floor(Math.random() * pool.length)] || "";
    if (name) letztes = name;
    return name;
  };
  LP.kern = true;
})();
