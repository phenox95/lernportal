/* Begriffe in Familiensprachen (werkzeuge/begriffe-sprachen/). Daten: daten/begriffe-sprachen.json und je Sprache eine Datei in
   daten/begriffe-sprachen/, gebaut mit tools/begriffe-sprachen/bauen.py. Adresse mit Vorauswahl: ?sprache=tr&thema=B3.1 */
(function () {
  "use strict";
  var ROOT = document.body.getAttribute("data-root") || "", SCHLUESSEL = "garden-begriffe-sprachen", KEIN = "Hier fehlt ein Wort";
  var D = null, worte = {}, stimmen = [], alles = false;
  function $(id) { return document.getElementById(id); }
  function el(tag, klasse, text) { var e = document.createElement(tag); if (klasse) e.className = klasse; if (text) e.textContent = text; return e; }
  function lesen() { try { return JSON.parse(localStorage.getItem(SCHLUESSEL)) || {}; } catch (e) { return {}; } }
  function speichern(fn) { var s = lesen(); fn(s); try { localStorage.setItem(SCHLUESSEL, JSON.stringify(s)); } catch (e) { /* privater Modus: nichts merken */ } }
  function einfach(t) { t = (t || "").toLowerCase(); return t.normalize ? t.normalize("NFD").replace(/[̀-ͯ]/g, "") : t; }
  function laden(pfad, fn) {
    var x = new XMLHttpRequest(); x.open("GET", ROOT + pfad);
    x.onload = function () { var d; try { d = JSON.parse(x.responseText); } catch (e) { return fehler(); } if (x.status < 400) fn(d); else fehler(); };
    x.onerror = fehler; x.send();
  }
  function fehler() { $("sp-stimme").textContent = "Die Wörter konnten nicht geladen werden. Prüfe das Internet und lade die Seite neu."; }

  /* Vorlesen nur mit Stimmen, die auf dem Gerät liegen: So gehen keine Texte ins Internet. */
  var STIMME = { hr: ["hr"], sr: ["sr"], zh: ["zh-cn", "zh_cn", "zh-hans", "cmn"], ku: ["kmr", "ku"] };
  function stimme(code) {
    var k = STIMME[code] || [code];
    for (var i = 0; i < stimmen.length; i++) for (var j = 0; j < k.length; j++) if (stimmen[i].localService && stimmen[i].lang.toLowerCase().indexOf(k[j]) === 0) return stimmen[i];
    return null;
  }
  function vorlesen(text, code) {
    var v = stimme(code); if (!v) return;
    speechSynthesis.cancel(); var u = new SpeechSynthesisUtterance(text); u.voice = v; u.lang = v.lang; u.rate = 0.9; speechSynthesis.speak(u);
  }
  function sprache(code) { for (var i = 0; i < D.sprachen.length; i++) if (D.sprachen[i].code === code) return D.sprachen[i]; return null; }
  function knopf(text, name, fn) { var b = el("button", "knopf", text); b.type = "button"; b.setAttribute("aria-label", name); b.addEventListener("click", fn); return b; }

  function eigenesFeld(b, s, wert) {
    var h = el("div", "sp-eigen"), id = "sp-e-" + b.nr, l = el("label", "", "Mein Wort"), i = el("input");
    l.htmlFor = i.id = id; i.type = "text"; i.lang = s.code; i.autocomplete = "off"; i.dir = s.rtl ? "rtl" : "ltr"; i.value = wert;
    i.addEventListener("input", function () {
      speichern(function (m) { m.eigen = m.eigen || {}; m.eigen[s.code] = m.eigen[s.code] || {}; if (i.value.trim()) m.eigen[s.code][b.de] = i.value; else delete m.eigen[s.code][b.de]; });
    });
    h.appendChild(l); h.appendChild(i); return h;
  }

  function karte(b, s, eigen) {
    var li = el("li", "sp-karte"), paar = el("div", "sp-paar"), links = el("div"), rechts = el("div"), tun = el("div", "sp-tun"), stand = null;
    var de = el("h3", "sp-de"); if (b.art) { de.appendChild(el("small", "", b.art)); de.appendChild(document.createTextNode(" ")); }
    de.appendChild(document.createTextNode(b.art ? b.de : b.de.toLowerCase()));
    links.appendChild(de); links.appendChild(el("p", "sp-erkl", b.erkl)); paar.appendChild(links);
    if (stimme("de")) tun.appendChild(knopf("Deutsch hören", b.de + " auf Deutsch vorlesen", function () { vorlesen((b.art ? b.art + " " : "") + b.de, "de"); }));
    if (s) {
      var w = worte[s.code][b.de]; stand = el("p", "sp-stand");
      if (w) {
        var f = el("p", "sp-fremd", w[0]); f.lang = s.code; if (s.rtl) f.dir = "rtl"; rechts.appendChild(f);
        if (w[1] === 1) { var a = el("a", "", "Quelle"); a.href = "https://www.wikidata.org/wiki/" + b.q; a.rel = "noopener"; a.setAttribute("aria-label", "Quelle zu " + b.de + " bei Wikidata"); stand.appendChild(a); }
        else stand.appendChild(el(w[1] === 2 ? "span" : "b", "", w[1] === 2 ? "Geprüft" : "Ohne Quelle"));
        if (stimme(s.code)) tun.appendChild(knopf(s.de.replace(/ \(.*/, "") + " hören", b.de + " auf " + s.de + " vorlesen", function () { vorlesen(w[0], s.code); }));
      } else rechts.appendChild(el("p", "sp-fehlt", KEIN));
      if (eigen[b.de]) rechts.appendChild(eigenesFeld(b, s, eigen[b.de]));
      else { var k = knopf("Mein Wort", "Mein Wort für " + b.de + " aufschreiben", function () { var feld = eigenesFeld(b, s, ""); rechts.appendChild(feld); tun.removeChild(k); feld.querySelector("input").focus(); }); tun.appendChild(k); }
      paar.appendChild(rechts);
    }
    li.appendChild(paar); if (stand && stand.firstChild) tun.appendChild(stand); if (tun.firstChild) li.appendChild(tun); return li;
  }

  function zeichnen() {
    var code = $("sp-sprache").value, s = sprache(code), liste = $("sp-liste"), thema = $("sp-thema").value, q = einfach($("sp-suche").value.trim());
    if (s && !worte[code]) return laden("daten/begriffe-sprachen/" + code + ".json", function (d) { worte[code] = d; zeichnen(); });
    $("sp-auswahl").hidden = !!s || !!q; $("sp-hinweis").hidden = !s; $("sp-oben").hidden = !s && !q;
    liste.innerHTML = ""; $("sp-mehr").hidden = true; $("sp-stimme").textContent = "";
    if (!s && !q) return;
    var eigen = s ? (lesen().eigen || {})[code] || {} : {}, treffer = D.begriffe.filter(function (b) {
      if (!q) return !thema || b.tf === thema;                     /* die Suche geht immer über alle Themen */
      return einfach(b.de).indexOf(q) >= 0 || (s && worte[code][b.de] && einfach(worte[code][b.de][0]).indexOf(q) >= 0) || einfach(eigen[b.de]).indexOf(q) >= 0;
    });
    var teil = document.createDocumentFragment(); treffer.forEach(function (b) { teil.appendChild(karte(b, s, eigen)); }); liste.appendChild(teil);
    var luecke = s ? treffer.filter(function (b) { return !worte[code][b.de]; }).length : 0;
    var name = q ? "Suche" : $("sp-thema").options[$("sp-thema").selectedIndex].text;
    $("sp-treffer").textContent = name + ": " + (treffer.length === 1 ? "1 Wort" : treffer.length + " Wörter") + (luecke ? ", " + (luecke === 1 ? "1 Übersetzung fehlt" : luecke + " Übersetzungen fehlen") : "") + (q && !treffer.length ? ". Prüfe die Schreibung oder suche ein kürzeres Wort." : "");
    liste.className = "sp-liste" + (alles ? "" : " kurz"); $("sp-mehr").hidden = alles || treffer.length < 9; $("sp-mehr").textContent = "Alle " + treffer.length + " Wörter zeigen";
    if (s) {
      $("sp-zahl").textContent = s.de + ": " + s.belegt + " von " + D.begriffe.length + " Wörtern haben eine Quelle" + (s.offen ? ", " + s.offen + " sind Vorschläge ohne Quelle." : ".");
      if (!stimme(code)) $("sp-stimme").textContent = "Dieses Gerät hat keine Stimme für " + s.de + ". Deshalb fehlt dort der Knopf zum Hören.";
    }
  }

  function wechsel() { alles = false; var c = $("sp-sprache").value; speichern(function (m) { m.sprache = c; m.thema = $("sp-thema").value; }); zeichnen(); }

  laden("daten/begriffe-sprachen.json", function (d) {
    D = d; D.begriffe.forEach(function (b, i) { b.nr = i; });
    var wahl = $("sp-sprache"), m = lesen(), zeit;
    D.sprachen.forEach(function (s) {
      var o = el("option", "", s.de + (s.eigen === s.de ? "" : " · " + s.eigen)); o.value = s.code; wahl.appendChild(o);
      var li = el("li"), b = el("button"), name = el("b", "", s.eigen); b.type = "button"; name.lang = s.code; b.appendChild(name); b.appendChild(el("span", "", s.de)); li.appendChild(b);
      b.addEventListener("click", function () { wahl.value = s.code; wechsel(); wahl.focus(); }); $("sp-knoepfe").appendChild(li);
    });
    function wunsch(name) { var t = new RegExp("[?&]" + name + "=([A-Za-z0-9.]+)").exec(location.search); return t ? t[1] : ""; }
    wahl.value = sprache(wunsch("sprache")) ? wunsch("sprache") : sprache(m.sprache) ? m.sprache : "";
    $("sp-thema").value = wunsch("thema") || (m.thema === undefined ? "B3.1" : m.thema); if ($("sp-thema").selectedIndex < 0) $("sp-thema").value = "B3.1";
    $("sp-leiste").hidden = false;
    wahl.addEventListener("change", wechsel); $("sp-thema").addEventListener("change", function () { $("sp-suche").value = ""; wechsel(); });
    $("sp-suche").addEventListener("input", function () { clearTimeout(zeit); zeit = setTimeout(function () { alles = false; zeichnen(); }, 150); });
    $("sp-mehr").addEventListener("click", function () { alles = true; zeichnen(); var n = $("sp-liste").children[8]; if (n) { n.tabIndex = -1; n.focus(); } });
    $("sp-druck").addEventListener("click", function () { window.print(); });
    if (window.speechSynthesis) {
      stimmen = speechSynthesis.getVoices() || [];
      /* Stimmen kommen oft später: neu zeichnen, aber nicht, während jemand schreibt */
      speechSynthesis.onvoiceschanged = function () { var vorher = stimmen.length; stimmen = speechSynthesis.getVoices() || []; if (stimmen.length !== vorher && !/^sp-e-/.test((document.activeElement || {}).id || "")) zeichnen(); };
    }
    zeichnen();
  });
})();
