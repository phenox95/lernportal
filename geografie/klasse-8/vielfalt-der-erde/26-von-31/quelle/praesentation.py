#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 8, Vielfalt der Erde, Stunde 4 (Regenwald, Geo-Detektive üben). Schreibt ../praesentation/index.html
Stockwerke: Infoblatt Regenwald der PH St. Gallen. Wasser aus dem Wald: Science Panel for the Amazon 2021, Kapitel 7 (24 bis 35 % des Regens)."""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"), os.path.dirname(os.path.abspath(__file__))]
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
import wald as W  # noqa: E402
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, titel  # noqa: E402

STIL = """.wg { display: block; width: 100%; height: auto; }
.rw-zwei { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 34px; max-width: 1160px; }
.rw-akte { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); grid-gap: 18px; -webkit-align-items: start; align-items: start; }
.rw-akte .pr-tab td, .rw-akte .pr-tab th { padding: 7px 10px; font-size: 21px; }
.rw-spur { margin: 12px 0 0; border: 3px solid var(--color-accent); background: #fff; padding: 10px 14px; font: 400 21px/1.38 Andika, sans-serif; }
.rw-spur b:first-child { display: block; color: var(--color-accent); }
.rw-liste { display: grid; grid-template-columns: 1fr; grid-gap: 8px; margin: 10px 0; }
.rw-liste .ub-ziel { display: -webkit-flex; display: flex; -webkit-align-items: center; align-items: center; min-height: 56px; padding: 4px 10px; font-size: 22px; }
.rw-liste .ub-ziel .ub-karte { margin: 0 0 0 10px; padding: 4px 14px; min-height: 44px; }
.rw-saetze { margin: 0; padding: 0; list-style: none; }
.rw-saetze li { border: 3px solid var(--color-accent); background: #fff; margin: 0 0 9px; padding: 8px 14px; font: 700 22px/1.3 Andika, sans-serif; }
.rw-an .kr { opacity: 0; transition: opacity .4s; }
.rw-an .kr.an { opacity: 1; }
.rw-satz { min-height: 150px; margin: 0 0 12px; font: 700 27px/1.35 Andika, sans-serif; }
html.lp-lesen-schmal .pr-folie .rw-zwei.rw-zwei, html.lp-lesen-schmal .pr-folie .rw-akte.rw-akte { grid-template-columns: 1fr !important; }
"""
F = R.FOTOS
METAR = 'Regentage: Wettermeldungen der Flughäfen, <a href="https://www.ncei.noaa.gov/products/land-based-station/integrated-surface-database">NOAA Global Hourly</a>, eigene Auswertung'
STOCK = 'Werte: <a href="https://blogs.phsg.ch/rdz-heute-fuer-morgen/files/2023/02/Regenwald-Informationen.pdf">PH St. Gallen, Infoblatt Regenwald</a>, gerundet'
AMAZONAS = 'Anteil am Regen: <a href="https://www.theamazonwewant.org/">Science Panel for the Amazon</a>, 2021, Kapitel 7'
# Akte: (Foto, Bildtext, Ort des Fotos, Werte Höhe/Licht/Temperatur/Luft, Spur)
AKTEN = {
    "A": ("wald-riese", "Blick an einem riesigen hellen Stamm nach oben. Die Krone liegt hoch über den anderen Bäumen.", "Baumriesen", ("bis 65 m", "volle Sonne", "über 35 °C", "windig, oft trocken"), "An 1 heißen Tag kann ein großer Baum etwa 1.000 Liter Wasser abgeben. Es kommt als unsichtbarer <b>Wasserdampf</b> aus den Blättern."),
    "B": ("wald-dach", "Blick über viele dichte Baumkronen. Vom Boden ist nichts zu sehen.", "Kronendach", ("25 bis 45 m", "viel Sonne", "30 bis 35 °C", "warm und feucht"), "Die Sonne heizt das Kronendach auf. Warme, feuchte Luft steigt nach oben. In der Höhe ist es kühl: Aus Wasserdampf werden Tropfen. So entsteht eine <b>Wolke</b>."),
    "C": ("wald-unterholz", "Viele dünne Stämme und grüne Blätter im Schatten.", "Unterholz", ("bis 20 m", "wenig Licht", "25 bis 30 °C", "77 bis 88 % Feuchte"), "Regen trifft zuerst die hohen Kronen. Dann tropft er von Blatt zu Blatt nach unten. Viele Blätter haben eine lange Spitze. Dort läuft das Wasser schnell ab."),
    "D": ("wald-boden", "Der Fuß eines riesigen Baumes. Breite Wurzeln stehen wie Bretter am Stamm.", "Boden", ("0 m", "nur 1 % des Lichts", "20 bis 25 °C", "sehr feucht, kein Wind"), "Die meisten <b>Wurzeln</b> liegen flach unter der Oberfläche. Sie nehmen das Regenwasser schnell auf. Der Stamm leitet es nach oben zu den Blättern."),
}
WERTE = ("Höhe", "Licht", "Temperatur am Tag", "Luft")


def akte(k):
    bild, alt, name, werte, spur = AKTEN[k]
    return '<div class="rw-akte"><div>%s</div><div><table class="pr-tab"><thead><tr><th colspan="2">Akte %s: %s</th></tr></thead><tbody>%s</tbody></table></div></div><p class="rw-spur"><b>Spur zum Regen</b>%s</p>' % (
        R.foto(bild, alt), k, name, "".join("<tr><td>%s</td><td><b>%s</b></td></tr>" % p for p in zip(WERTE, werte)), spur)


SKRIPT = """<script>
/* Weg des Wassers: Jeder Tipp zeigt den nächsten Schritt im Bild */
(function () {
  var w = document.getElementById("rw-an"); if (!w) return;
  var saetze = %s, n = 0, p = w.querySelectorAll(".kr"), t = document.getElementById("rw-satz"), i;
  function zeige() {
    for (i = 0; i < p.length; i++) p[i].setAttribute("class", "kr" + (i < n ? " an" : ""));
    t.textContent = n ? n + ". " + saetze[n - 1] : "Welche Spur kommt zuerst?";
    document.getElementById("rw-weiter").disabled = n >= p.length;
  }
  document.getElementById("rw-weiter").addEventListener("click", function () { if (n < p.length) n++; zeige(); });
  document.getElementById("rw-zurueck").addEventListener("click", function () { if (n) n--; zeige(); });
  zeige();
})();
</script>
""" % str(list(W.KREIS)).replace("'", '"')

FOLIEN = [
    titel(R.PHASE, "26 von 31 Tagen", "Ein neuer Fall für die Geo-Detektive", F.figur("titel-regenwald", "Wald bis zum Horizont. Darüber stehen große weiße Wolken und werfen Schatten.", "Regenwald bei Manaus, Brasilien.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, schriftlich"), "Ein Dorf verliert Land", '<div data-ablegen>' + R.zwei(
        auftrag("a", "<b>Ordne</b> die 4 Karten zu einer Kette. Schreibe sie in dein Heft.", "●○○ E") + '<div class="ub-vorrat">' + "".join(R.karte(z) for z in ("Das Ufer bricht ab", "Es wird wärmer", "Der Boden wird weich", "Der Permafrost taut")) + '</div>' +
        auftrag("b", "<b>Erkläre</b> das Wort „Permafrost“ in 1 Satz.", "●●○ E") + R.VORLESEN + R.kurz("b: Permafrost ist Boden, der das ganze Jahr gefroren ist.", "Lösung b zeigen"),
        '<div class="rw-liste">' + "".join(R.ziel(z, "Karte %d" % (i + 1), vorn="<b>%d</b>" % (i + 1)) for i, z in enumerate(("Es wird wärmer", "Der Permafrost taut", "Der Boden wird weich", "Das Ufer bricht ab"))) + '</div>' + R.knoepfe(), "560px minmax(0,1fr)") + '</div>', "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "alle"), "Blau heißt: An diesem Tag fiel Regen", '<div class="rw-zwei"><div>' + W.kalender("Manaus, März 2025", W.MANAUS_MAERZ, 5, name="Kalender von Manaus im März 2025. An 26 Tagen fiel Regen.") + '</div><div>' +
          W.kalender("Berlin, März 2025", W.BERLIN_MAERZ, 5, name="Kalender von Berlin im März 2025. An 11 Tagen fiel Regen.") + '</div></div>' + R.nachweis(METAR), "pr-dunkel ge-dicht"),

    fragenfeld(3, R.IMPULSE),

    folie("Stockwerke", kopfzeile("Tatort ansehen", 4, "alle"), "Der Wald hat Stockwerke", '<div data-ablegen>' + R.zwei(
        W.schnitt() + '<p class="pr-nachweis ge-fest">Eigene Zeichnung im Maßstab, Wurzeln vergrößert</p>',
        auftrag(1, "<b>Gliedere</b> den Wald in 4 Stockwerke. Lege die Namen an die Zahlen.", "●○○ E") + '<div class="ub-vorrat">' + "".join(R.karte(z) for z in ("Boden", "Kronendach", "Baumriesen", "Unterholz")) + '</div><div class="rw-liste">' +
        "".join(R.ziel(n, "Stockwerk %d" % (i + 1), vorn="<b>%d</b>" % (i + 1)) for i, (n, _) in enumerate(W.STOCKWERKE)) + '</div>' + R.knoepfe(), "690px minmax(0,1fr)") + '</div>', "ge-dicht"),

    folie("Methode", kopfzeile("Methode wiederholen", 2, "alle"), "So arbeiten Geo-Detektive", R.zwei(
        R.methodenkarte("detektive"), '<div class="ge-text"><h3>Euer Fall</h3><p>Der Wald steht in Manaus in Brasilien, fast am Äquator. Jede Person untersucht 1 Stockwerk. In jeder Akte steckt 1 Spur zum Regen.</p></div>' +
        auftrag("→", "<b>Wiederhole</b> die 3 Schritte mit eigenen Worten. Du kennst sie aus der Stunde „Ort ohne Namen“.", "●○○ E") + R.weltkarte([("M", -3.1, -60)], w=1000, schrift=34, linien=False, alt="Weltkarte. M zeigt Manaus in Südamerika, fast am Äquator."), "560px minmax(0,1fr)"), "ge-dicht"),

    folie("Akten", kopfzeile("Spuren sammeln und tauschen", 10, "Gruppen zu viert"), "Vier Akten, vier Stockwerke", R.zwei(
        auftrag(2, "<b>Untersuche</b> deine Akte. Trage Werte und Spur in deine Zeile ein. (4 Minuten)", "●●○ E") + auftrag("", "<b>Berichte</b> deiner Gruppe. Die anderen ergänzen die Tabelle. (4 Minuten)", "●●○ E") +
        auftrag(3, "<b>Vergleicht</b> die Stockwerke von oben nach unten. (2 Minuten)", "●●○ F") + '<p class="pr-hilfe"><b>Satzbaustein:</b> Je weiter unten, desto …</p><p class="pr-hilfe"><b>Vorlesen</b> ist erlaubt: Lest euch die Spur gegenseitig vor.</p>',
        R.reiter([("Akte " + k, akte(k)) for k in "ABCD"]) + R.nachweis("wald-riese", "wald-dach", "wald-unterholz", "wald-boden", STOCK), "400px minmax(0,1fr)"), "ge-dicht"),

    folie("Fall lösen", kopfzeile("Fall lösen", 7, "Gruppen zu viert"), "Verbindet die Spuren", R.zwei(
        '<ul class="rw-saetze">' + "".join("<li>%s</li>" % W.KREIS[i] for i in (3, 1, 4, 0, 2)) + '</ul><p class="pr-tipp">Die Sätze stehen in falscher Reihenfolge.</p>',
        auftrag(4, "<b>Ordnet</b> die 5 Sätze zu einem Kreislauf. Startet mit dem Regen. Tragt sie in das Bild auf dem Arbeitsblatt ein.", "●●○ E") + auftrag(5, "<b>Erläutert</b> den Weg des Wassers. Schreibt 3 bis 4 Sätze. Nutzt mindestens 2 Spuren aus den Akten.", "●●○ F") +
        '<p class="pr-hilfe"><b>Satzbausteine:</b> Zuerst … · Danach … · Dadurch … · Das sieht man in Akte …</p>' + auftrag("+", "Fertig? <b>Untersucht</b> das Satellitenbild M3 auf dem Arbeitsblatt.", "●●● G"), "540px minmax(0,1fr)"), "ge-dicht"),

    folie("Auflösung", kopfzeile("Auflösung", 4, "alle"), "Der Weg des Wassers", R.zwei('<div class="rw-an" id="rw-an">' + W.kreislauf() + '</div>' + R.nachweis("Eigene Zeichnung im Maßstab, Wurzeln vergrößert", AMAZONAS), '<p class="rw-satz" id="rw-satz" aria-live="polite"></p>'
          '<div class="ub-knoepfe"><button type="button" class="knopf voll" id="rw-weiter">Nächster Schritt</button><button type="button" class="knopf" id="rw-zurueck">Zurück</button></div>' + auftrag("→", "<b>Vergleicht</b> mit eurem Kreislauf.", "●●○ E") + '<p class="pr-tipp"><b>Gut zu wissen:</b> Etwa ein Viertel bis ein Drittel des Regens kommt aus dem Wald. Der Rest kommt mit dem Wind vom Meer.</p>', "690px minmax(0,1fr)"), "ge-dicht"),

    R.merksatz(4, "alle, Heft", "Der Regenwald hat 4 {Stockwerke}. Oben ist es hell und {heiß}, unten dunkel und {feucht}.<br>Die {Wurzeln} nehmen das Regenwasser auf. Die Blätter geben es als {Wasserdampf} ab.<br>Daraus entstehen {Wolken}, und es regnet wieder.<br>Ein {Teil} des Regens kommt also aus dem Wald selbst.",
               ("Wasserdampf", "heiß", "Eis", "Stockwerke", "Teil", "feucht", "trocken", "Wolken", "Wurzeln")).replace('<span class="pr-nr">1</span>', '<span class="pr-nr">→</span>', 1),

    folie("Prüfen", kopfzeile("Transfer", 4, "zu zweit"), "„Im Regenwald regnet es jeden Tag.“", '<div class="rw-zwei"><div>' + W.kalender("Manaus, März 2025", W.MANAUS_MAERZ, 5, name="Kalender von Manaus im März 2025. An 26 Tagen fiel Regen.") + '</div><div>' +
          W.kalender("Manaus, Juli 2025", W.MANAUS_JULI, 1, name="Kalender von Manaus im Juli 2025. An 10 Tagen fiel Regen.") + '</div></div>' + R.nachweis(METAR) + '<div style="height:10px"></div>' +
          auftrag(6, "<b>Prüft</b> die Aussage mit beiden Kalendern. <b>Formuliert</b> sie so um, dass sie stimmt.", "●●○ F"), "ge-dicht"),

    folie("Reflexion", kopfzeile("Reflexion", 2, "allein, dann reihum"), "Und ohne Wald?", R.zwei(
        R.foto("wald-wolken", "Satellitenbild. Über dem Wald stehen viele kleine Wolken. Über den breiten Flüssen ist der Himmel frei.") + '<p class="pr-tipp">Amazonasgebiet am Nachmittag. Weiß: Wolken. Braune Bänder: Flüsse.</p>' + R.nachweis("wald-wolken"),
        auftrag("→", "<b>Stelle</b> eine Vermutung <b>auf</b>: Was passiert mit dem Regen, wenn viele Bäume fehlen?", "●●○ F") + '<p class="pr-hilfe"><b>Satzbaustein:</b> Wenn viele Bäume fehlen, dann …, weil …</p>'
        '<div class="ge-text"><h3>Meine Arbeit als Geo-Detektiv</h3><p>Zeige mit den Fingern: 1 = Das übe ich noch. 3 = Das kann ich gut.</p><p>Ich kann eine Spur aus meiner Akte erklären.<br>Ich kann mehrere Spuren verbinden.</p></div>', "620px minmax(0,1fr)"), "ge-dicht"),
]

SPIEL = {"titel": "Regenwald und Wasser", "geprueft": False, "paare": [
    ["Kronendach", "Dichte Schicht aus Baumkronen in 25 bis 45 m Höhe"], ["Baumriese", "Baum, der über das Kronendach ragt"], ["Unterholz", "Kleine Bäume und Sträucher im Schatten"], ["Wasserdampf", "Wasser als unsichtbares Gas in der Luft"],
    ["Wasserkreislauf", "Wasser fällt als Regen, verdunstet und wird wieder zu Wolken"], ["Trockenzeit", "Monate mit wenig Regen"], ["Stockwerke", "Die 4 Schichten im Regenwald, vom Boden bis zu den Baumriesen", "Stock-wer-ke"], ["Wurzeln", "Sie liegen flach im Boden und nehmen das Regenwasser auf.", "Wur-zeln"]]}

if __name__ == "__main__":
    da = os.path.exists(os.path.join(R.REPO, R.ORDNER, "26-von-31/praesentation/index.html"))
    R.zeige("26-von-31", "26 von 31 Tagen (Geo 8, Vielfalt der Erde)", "Präsentation Geografie Klasse 8: Stockwerke des Regenwaldes und der Weg des Wassers. Geo-Detektive untersuchen vier Akten zu Manaus.", FOLIEN, STIL, True if da else SPIEL, SKRIPT)
