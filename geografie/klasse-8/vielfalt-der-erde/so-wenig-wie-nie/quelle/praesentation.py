#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 8, Vielfalt der Erde, Stunde 6 (Rodung in Amazonien, Wirkungsgefüge üben, beurteilen). Schreibt ../praesentation/index.html
Satellitenbilder: Landsat 5 vom 24.06.1984 und Sentinel-2 vom 28.07.2026, gleicher Ausschnitt 72 x 48 km bei Ariquemes (9,82° Süd, 63,25° West).
Abholzung: INPE (PRODES), August 2025 bis Juli 2026: 3.335 km², 42 % weniger als im Jahr davor, nach Mongabay, Oktober 2026. Weide in Rondônia: MapBiomas, 1985: 7 %, 2024: 37 %.
Regen: Leite-Filho u. a. 2021 (weniger Regen erst ab großen Rodungsflächen)."""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"), os.path.dirname(os.path.abspath(__file__))]
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, titel  # noqa: E402
from rodung import KARTEN, KREIS, LEER, PFEILE, gefuege, hundert  # noqa: E402

STIL = """.wg { display: block; width: 100%; height: auto; }
.wg-an .wg-pfeil { opacity: 0; transition: opacity .35s; }
.wg-an .wg-pfeil.an { opacity: 1; }
.wg-an .wg-pfeil.neu path + path, .wg-an .wg-pfeil.kreis path + path { stroke: #c0392b; }
.wg-an .wg-pfeil.neu polygon, .wg-an .wg-pfeil.kreis polygon { fill: #c0392b; }
.wg-satz { min-height: 175px; margin: 0 0 12px; font: 700 25px/1.35 Andika, sans-serif; }
.wg-schnitt .wg-pfeil { cursor: pointer; }
.wg-schnitt .wg-pfeil.ab path + path { stroke: #b9b3a3; stroke-dasharray: 10 14; }
.wg-schnitt .wg-pfeil.ab polygon { fill: #b9b3a3; }
.sw-schieber { max-width: 730px; }
.sw-bei p { margin: 0 0 14px; font: 400 24px/1.4 Andika, sans-serif; }
.sw-meldung { background: #fff; color: #14302a; padding: 14px 18px; }
.pr-dunkel .sw-meldung p { color: #14302a; margin: 0; }
.sw-meldung b { display: block; font-size: 30px; line-height: 1.25; margin-bottom: 8px; }
.sw-hundert { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 22px; max-width: 480px; }
.sw-hundert p { margin: 6px 0 0; font: 400 21px/1.3 Andika, sans-serif; }
.sw-karten { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-gap: 12px; margin: 0 0 16px; }
.sw-karten div { border: 3px solid var(--color-accent); background: #fff; padding: 10px 14px 12px; min-height: 100px; font: 700 23px/1.3 Andika, sans-serif; }
.sw-karten small { display: block; font-size: 17px; color: var(--color-accent); }
.sw-fakten { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 12px; margin: 0 0 14px; }
.sw-fakten div { border: 3px solid var(--color-accent); background: #fff; padding: 10px 16px; font: 400 21px/1.35 Andika, sans-serif; }
.sw-fakten b { display: block; font-size: 23px; color: var(--color-accent); }
.sw-paar { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 24px; max-width: 1000px; margin: 14px 0; }
html.lp-lesen-schmal .pr-folie .sw-karten.sw-karten, html.lp-lesen-schmal .pr-folie .sw-hundert.sw-hundert { grid-template-columns: 1fr 1fr !important; }
html.lp-lesen-schmal .pr-folie .sw-fakten.sw-fakten, html.lp-lesen-schmal .pr-folie .sw-paar.sw-paar { grid-template-columns: 1fr !important; }
"""
F = R.FOTOS
SAT = 'Satellitenbilder: <a href="https://www.usgs.gov/landsat-missions/landsat-5">Landsat 5, USGS und NASA</a>, 24. Juni 1984, gemeinfrei · enthält veränderte <a href="https://registry.opendata.aws/sentinel-2-l2a-cogs/">Copernicus Sentinel-2-Daten</a>, 28. Juli 2026. Farben angepasst'
INPE = 'Zahlen: INPE, nach <a href="https://news.mongabay.com/short-article/2026/10/amazon-deforestation-falls-42-to-a-record-low/">Mongabay, Oktober 2026</a>'
WAHL = 'Wahl: <a href="https://www.euronews.com/2026/10/26/lula-wins-brazil-election-after-cutting-amazon-deforestation-to-record-low">Euronews, 26. Oktober 2026</a>'
WEIDE = 'Weide in Rondônia: <a href="https://brasil.mapbiomas.org/en/2025/09/15/amazonia-perdeu-quase-50-milhoes-de-hectares-de-florestas-nos-ultimos-40-anos/">MapBiomas 2025</a>'
SCHIEBER = '<div class="sw-schieber">' + R.schieber(F.img("rondonia-1984", "Satellitenbild 1984: Fast alles ist dunkelgrüner Wald. Helle Straßen ziehen sich wie Gräten durch den Wald."), F.img("rondonia-2026", "Satellitenbild 2026: Fast überall sind helle Felder und Weiden. Vom Wald sind nur kleine Stücke übrig."), "1984", "2026", "Regler: Rondônia 1984 und 2026 vergleichen") + "</div>"

SKRIPT = """<script>
/* Wirkungsgefüge: Jeder Tipp zeigt den nächsten Pfeil und liest ihn als Satz. Danach lässt sich der Kreis zeigen. */
(function () {
  var w = document.getElementById("wg-an"); if (!w) return;
  var saetze = %s, kreis = %s, n = 0, rund = false, p = w.querySelectorAll(".wg-pfeil"), t = document.getElementById("wg-satz"), k = document.getElementById("wg-kreis"), i;
  function zeige() {
    for (i = 0; i < p.length; i++) p[i].setAttribute("class", "wg-pfeil" + (i < n ? " an" : "") + (!rund && i === n - 1 ? " neu" : "") + (rund && kreis.indexOf(i) >= 0 ? " kreis" : ""));
    t.textContent = rund ? "Roden, auswaschen, schlechtes Gras, wieder roden: Der Kreis verstärkt sich selbst." : n ? saetze[n - 1] : "Welcher Pfeil kommt zuerst?";
    document.getElementById("wg-weiter").disabled = n >= p.length;
    k.disabled = n < p.length;
  }
  document.getElementById("wg-weiter").addEventListener("click", function () { if (n < p.length) n++; rund = false; zeige(); });
  document.getElementById("wg-zurueck").addEventListener("click", function () { if (rund) rund = false; else if (n) n--; zeige(); });
  k.addEventListener("click", function () { rund = !rund; zeige(); });
  zeige();
})();
/* Reflexion: Pfeil antippen und durchschneiden */
(function () {
  var w = document.getElementById("wg-schnitt"); if (!w) return;
  var p = w.querySelectorAll(".wg-pfeil"), i;
  function schneide(e) { this.setAttribute("class", this.getAttribute("class").indexOf(" ab") > 0 ? "wg-pfeil" : "wg-pfeil ab"); e.stopPropagation(); }
  for (i = 0; i < p.length; i++) p[i].addEventListener("click", schneide);
})();
</script>
""" % (str([p[2] for p in PFEILE]).replace("'", '"'), list(KREIS))


def feld(k, t):
    return R.ziel(k, t, viele=True, vorn="<b>%s</b>" % t, stil="display:block;min-height:130px;padding:12px")


FOLIEN = [
    titel(R.PHASE, "So wenig wie nie", "Eine Meldung aus Brasilien", F.figur("waldrand", "Luftbild: Vorne dichter grüner Wald, dahinter ein riesiges braunes Feld bis zum Horizont.", "Waldrand im Bundesstaat Maranhão, Brasilien, 2016.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, schriftlich"), "Boden im Regenwald", '<div data-ablegen>' + auftrag("a", "<b>Entscheide</b>: richtig oder falsch? Schreibe r oder f in dein Heft.", "●○○ E") +
          '<div class="ub-vorrat">' + "".join(R.karte(t, w) for t, w in (("1: Die meisten Nährstoffe sind in den Pflanzen", "r"), ("2: Der Boden hat viel Humus", "f"), ("3: Regen wäscht Nährstoffe aus", "r"), ("4: Die 3. Ernte ist die beste", "f"))) + '</div><div class="sw-paar">' + feld("r", "Richtig") + feld("f", "Falsch") + '</div>' + R.knoepfe() + '</div><div style="height:12px"></div>' +
          auftrag("b", "<b>Berichtige</b> die 2 falschen Sätze in deinem Heft.", "●●○ E") + R.VORLESEN + R.kurz("b: Der Boden hat wenig Humus. Bei der 3. Ernte wächst fast nichts mehr.", "Lösung b zeigen"), "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "alle"), "Rondônia, Brasilien", R.zwei(SCHIEBER,
        '<div class="sw-bei"><div class="sw-meldung"><p><b>„Abholzung so niedrig wie nie“</b>Von August 2025 bis Juli 2026 wurden im Amazonasgebiet in Brasilien 3.335 km² Wald gerodet. Das sind 42 % weniger als im Jahr davor.</p></div><p style="margin-top:18px">Dunkelgrün: Wald<br>Bild: 72 km breit</p></div>', "minmax(0,730px) minmax(0,1fr)") + R.nachweis(SAT, INPE), "pr-dunkel ge-dicht"),

    fragenfeld(3, R.IMPULSE),

    folie("Analysieren", kopfzeile("Erarbeitung 1", 5, "zu zweit"), "Was ist hier passiert?", R.zwei(SCHIEBER + R.nachweis(SAT, "rinder", WEIDE),
        R.zwei('<div class="sw-hundert"><div>%s<p><b>1985</b><br>7 von 100 Kästchen</p></div><div>%s<p><b>2024</b><br>37 von 100 Kästchen</p></div></div>' % (hundert(7, name="1985: 7 von 100 Kästchen sind Weide"), hundert(37, name="2024: 37 von 100 Kästchen sind Weide")),
               R.foto("rinder", "Eine Herde weißer Rinder steht dicht zusammen."), "320px minmax(0,1fr)") + '<p class="pr-tipp"><b>Bundesstaat Rondônia:</b> braun = Weide für Rinder, grün = Wald und andere Flächen</p>' +
        auftrag(1, "<b>Analysiere</b> die Bilder und die Kästchen:<br>a) <b>Beschreibe</b> das Muster der Rodung 1984.<br>b) <b>Nenne</b> die wichtigste Veränderung bis 2026.<br>c) <b>Erkläre</b>, wofür die Fläche genutzt wird.", "●●○ F") +
        '<p class="pr-hilfe"><b>Satzbausteine:</b> 1984 liegen die Rodungen an … · 2026 ist … · Viele Flächen sind heute …</p>', "560px minmax(0,1fr)"), "ge-dicht"),

    folie("Methode", kopfzeile("Methode wiederholen", 2, "alle"), "Wirkungsgefüge in 3 Schritten", R.zwei(
        R.methodenkarte("gefuege"), '<div class="ge-text"><h3>Neu: Ein Kreis</h3><p>Manchmal führt ein Pfeil zurück zum Anfang. Dann wird der Vorgang immer stärker.</p>'
        '<p>Beispiel: Ich bin müde. → Ich bewege mich wenig. → Ich schlafe schlecht. → Ich bin noch müder.</p></div>' + auftrag("→", "<b>Nenne</b> die Regel für die Pfeile: Was steht am Anfang, was an der Spitze?", "●○○ E") + R.kurz("Der Pfeil beginnt bei der Ursache. Die Spitze zeigt auf die Folge.", "Lösung zeigen"), "560px minmax(0,1fr)"), "ge-dicht"),

    folie("Legen", kopfzeile("Erarbeitung 2", 11, "Gruppen zu viert"), "Was löst die Rodung aus?", '<div class="sw-karten">' + "".join('<div><small>%s</small>%s</div>' % (KARTEN[i][0], "?" if i == LEER else " ".join(KARTEN[i][1])) for i in (4, 0, 7, 5, 2, 6, 3, 1)) + '</div>' + R.zwei(
        auftrag(2, "<b>Lest</b> M2. <b>Findet</b> die Karte mit dem Fragezeichen.", "●●○ E") + auftrag("", "<b>Stellt</b> die Zusammenhänge als Wirkungsgefüge <b>dar</b>. Legt die Karten und zeichnet Pfeile.", "●●○ F") + auftrag(3, "<b>Erläutere</b> den Kreis in eurem Gefüge auf dem Arbeitsblatt.", "●●○ F"),
        '<p class="pr-hilfe" style="margin-top:0"><b>So lest ihr:</b> Eine Person liest 1 Absatz vor. Alle nehmen die passenden Karten.</p><p class="pr-hilfe"><b>Tipp:</b> Von einer Karte gehen 3 Pfeile aus. 1 Pfeil führt zurück.</p>' + auftrag("+", "Fertig? <b>Erweitert</b> das Gefüge mit den Zusatzkarten.", "●●● G"), "minmax(0,1fr) 520px"), "ge-dicht"),

    folie("Auflösung", kopfzeile("Vergleich", 5, "alle"), "Ein mögliches Wirkungsgefüge", R.zwei('<div class="wg-an" id="wg-an">' + gefuege(name="Wirkungsgefüge mit 8 Karten. Der Knopf zeigt die Pfeile nacheinander.") + '</div>', '<p class="wg-satz" id="wg-satz" aria-live="polite"></p>'
          '<div class="ub-knoepfe"><button type="button" class="knopf voll" id="wg-weiter">Nächster Pfeil</button><button type="button" class="knopf" id="wg-zurueck">Zurück</button><button type="button" class="knopf" id="wg-kreis">Kreis zeigen</button></div>' + auftrag("→", "<b>Vergleicht</b> mit eurem Gefüge: Welcher Pfeil fehlt? Wo ist der Kreis?", "●●○ F") + '<p class="pr-tipp">Andere Lösungen sind möglich, wenn jeder Satz stimmt.</p>', "minmax(0,1fr) 320px"), "ge-dicht"),

    folie("Beurteilen", kopfzeile("Erarbeitung 3, Vier Ecken", 8, "allein, dann in den Ecken"), "„Der Regenwald ist gerettet.“", '<div class="sw-fakten"><div><b>Menge</b>3.335 km² Wald in 1 Jahr sind weg. Das ist fast 4-mal so groß wie Berlin.</div><div><b>Trend</b>42 % weniger als im Jahr davor. Das ist der kleinste gemessene Wert.</div>'
          '<div><b>Schon verloren</b>Etwa 15 % des Waldes im Amazonasgebiet. Ab 20 bis 25 % könnte der Regen stark abnehmen, warnen Forschende.</div><div><b>Zukunft</b>Seit 2023 kontrolliert der Staat mehr. Der Präsident wurde im Oktober 2026 wiedergewählt. In trockenen Jahren brennt aber mehr Wald.</div></div>' + R.zwei(
        auftrag(4, "<b>Beurteile</b> die Aussage. Nutze mindestens 2 Kriterien aus M3. Schreibe 3 Minuten allein.", "●●● G") + auftrag("", "<b>Nimm Stellung</b>: Gehe in deine Ecke. Vergleicht dort eure Gründe. 1 Person berichtet.", "●●○ F"),
        '<p class="pr-hilfe" style="margin-top:0"><b>Die 4 Ecken:</b><br>stimmt · stimmt eher · stimmt eher nicht · stimmt nicht</p><p class="pr-hilfe"><b>Satzbausteine:</b> Dafür spricht … · Dagegen spricht … · Am wichtigsten finde ich …, weil …</p>', "minmax(0,1fr) 500px") + R.nachweis(INPE, WAHL), "ge-dicht"),

    R.merksatz(4, "alle, Heft", "Regenwald wird oft gerodet, damit {Rinder} dort weiden können.<br>Ohne Wald wäscht der Regen den {Boden} aus. Weniger Wasser {verdunstet}.<br>Das Gras wächst schlecht. Dann wird {neuer} Wald gerodet: ein {Kreis}.<br>2026 wurde {weniger} gerodet als früher. Der verlorene Wald ist aber noch weg.",
               ("Boden", "gefriert", "Kreis", "mehr", "neuer", "Rinder", "verdunstet", "weniger")).replace('<span class="pr-nr">1</span>', '<span class="pr-nr">→</span>', 1),

    folie("Reflexion", kopfzeile("Reflexion", 2, "zu zweit, dann alle"), "Schneidet einen Pfeil durch", R.zwei('<div class="wg-schnitt" id="wg-schnitt">' + gefuege(name="Wirkungsgefüge mit 8 Karten und 9 Pfeilen. Ein Tipp auf einen Pfeil schneidet ihn durch.") + '</div>',
        auftrag("→", "<b>Wählt</b> den Pfeil <b>aus</b>, den ihr durchschneiden würdet, um den Wald zu schützen. <b>Begründet</b> in 1 Satz.", "●●○ F") + '<p class="pr-hilfe"><b>Am Board:</b> Tippt auf einen Pfeil. Er wird getrennt. Noch ein Tipp verbindet ihn wieder.</p>'
        '<p class="pr-hilfe"><b>Satzbaustein:</b> Wenn dieser Pfeil fehlt, dann …</p>', "minmax(0,1fr) 340px"), "ge-dicht"),
]

SPIEL = {"titel": "Rodung im Regenwald", "geprueft": False, "paare": [
    ["roden", "Wald fällen oder verbrennen, um die Fläche zu nutzen"], ["Weide", "Fläche mit Gras, auf der Tiere fressen"], ["Wirkungsgefüge", "Karten und Pfeile zeigen Ursachen und Folgen"], ["verdunsten", "Wasser wird zu unsichtbarem Wasserdampf"],
    ["Lebensraum", "Ort, an dem eine Tierart oder Pflanzenart lebt"], ["Kriterium", "Merkmal, nach dem du etwas beurteilst"], ["Satellitenbild", "Bild der Erde, aufgenommen aus dem Weltraum", "Sa-tel-li-ten-bild"], ["Kreis", "Ein Pfeil führt zurück zum Anfang. Der Vorgang wird immer stärker.", "Kreis"]]}

if __name__ == "__main__":
    da = os.path.exists(os.path.join(R.REPO, R.ORDNER, "so-wenig-wie-nie/praesentation/index.html"))
    R.zeige("so-wenig-wie-nie", "So wenig wie nie (Geo 8, Vielfalt der Erde)", "Präsentation Geografie Klasse 8: Was löst die Rodung im Regenwald aus, und ist der Wald jetzt gerettet? Wirkungsgefüge und Urteil am Beispiel Rondônia.", FOLIEN, STIL, True if da else SPIEL, SKRIPT)
