#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 8, Vielfalt der Erde, Stunde 5 (Boden im Regenwald, Versuch üben). Schreibt ../praesentation/index.html
Ernten: Nicholaides, Bandy, Sanchez, Valverde (Yurimaguas, Peru): ohne Dünger und Kalk Ertrag null bei der 3. Ernte in Folge, mit Dünger und Kalk 21 Ernten.
Kalzium: Bäume 432 kg/ha (Klinge 1976), Boden 5 bis 7 kg/ha austauschbar (Jordan 1985), beide nach Vitousek und Sanford 1986, verschiedene Orte in Amazonien."""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"), os.path.dirname(os.path.abspath(__file__))]
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from boden import boden, versuch  # noqa: E402
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, titel  # noqa: E402

STIL = """.bo { display: block; width: 100%; height: auto; }
.de-paar { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 24px; max-width: 1000px; }
.pr-dunkel .de-paar, .pr-dunkel .de-ernten { max-width: 880px; }
.de-ernten { display: grid; grid-template-columns: repeat(3, 1fr); grid-gap: 14px; max-width: 1000px; margin-top: 16px; }
.de-ernten p { margin: 0; padding: 10px 14px; background: #fff; color: #14302a; font: 400 24px/1.35 Andika, sans-serif; }
.de-ernten b { display: block; }
.de-modell td { padding: 9px 12px; vertical-align: middle; }
.de-schritte { margin: 0; padding-left: 30px; font: 400 22px/1.38 Andika, sans-serif; }
.de-schritte li { margin: 0 0 7px; }
.de-skala { display: grid; grid-template-columns: repeat(4, 1fr); margin: 12px 0; border: 3px solid var(--color-accent); }
.de-skala span { padding: 8px 4px; text-align: center; font: 700 20px/1.25 Andika, sans-serif; }
.de-werte td, .de-werte th { vertical-align: middle; padding: 7px 10px; }
.de-werte .ub-schreib { min-height: 44px; }
.de-zahl { font: 400 22px/1.4 Andika, sans-serif; border: 3px solid var(--color-accent); background: #fff; padding: 10px 14px; margin: 0 0 12px; }
html.lp-lesen-schmal .pr-folie .de-paar.de-paar, html.lp-lesen-schmal .pr-folie .de-ernten.de-ernten { grid-template-columns: 1fr !important; }
"""
F = R.FOTOS
FELD = 'Ernten: <a href="https://acervo.socioambiental.org/sites/default/files/documents/10D00643.pdf">Versuchsfeld Yurimaguas, Peru</a>, Nicholaides und andere, um 1982'
KALZIUM = 'Kalzium: <a href="https://scispace.com/pdf/nutrient-cycling-in-moist-tropical-forest-48sxol78p3.pdf">Vitousek und Sanford 1986</a>, Werte von zwei Orten in Amazonien, gerundet'
SKALA = '<div class="de-skala"><span style="background:#fff">0<br>klar</span><span style="background:#c5d9f1">1<br>hell</span><span style="background:#6d9bd8">2<br>mittel</span><span style="background:#1f3f94;color:#fff">3<br>dunkel</span></div>'

FOLIEN = [
    titel(R.PHASE, "Dritte Ernte: null", "Ein Versuch mit Sand, Erde und Tinte", F.figur("gerodet", "Ein gerodetes Feld mit Baumstümpfen und Ästen. Dahinter steht hoher Regenwald.", "Neues Feld im Regenwald, Kolumbien.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, schriftlich"), "Der Weg des Wassers", '<div data-ablegen>' +
          auftrag("a", "<b>Ergänze</b> die 3 Sätze in deinem Heft.", "●○○ E") + '<p class="mi-satz">Die %s nehmen das Regenwasser auf.<br>Die Blätter geben %s ab.<br>In der Höhe entstehen %s.</p>' % (R.ziel("Wurzeln", "Lücke 1"), R.ziel("Wasserdampf", "Lücke 2"), R.ziel("Wolken", "Lücke 3")) +
          '<div class="ub-vorrat">' + "".join(R.karte(z) for z in ("Wolken", "Tiere", "Wurzeln", "Wasserdampf")) + '</div>' + R.knoepfe() + '</div><div style="height:18px"></div>' +
          auftrag("b", "<b>Nenne</b> die 4 Stockwerke des Regenwaldes von oben nach unten.", "●○○ E") + R.VORLESEN + R.kurz("b: Baumriesen, Kronendach, Unterholz, Boden.", "Lösung b zeigen"), "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "alle"), "Erst Wald, dann Feld", '<div class="de-paar"><div>%s</div><div>%s</div></div>' % (
        R.foto("wald-riese", "Blick an einem riesigen Stamm nach oben. Die Krone liegt hoch über den anderen Bäumen."), R.foto("gerodet", "Ein gerodetes Feld mit Baumstümpfen. Dahinter steht hoher Wald.").replace("<img", '<img style="aspect-ratio:4/3;object-fit:cover"')) +
        '<p class="pr-gross" style="margin:10px 0 0">Ein Versuchsfeld in Peru, ohne Dünger:</p><div class="de-ernten" style="margin-top:8px"><p><b>1. Ernte</b>Es wächst etwas.</p><p><b>2. Ernte</b>Es wächst weniger.</p><p><b>3. Ernte</b>Es wächst nichts mehr.</p></div>' + R.nachweis("wald-riese", "gerodet", FELD), "pr-dunkel ge-dicht"),

    fragenfeld(3, R.IMPULSE),

    folie("Modell", kopfzeile("Modell verstehen", 3, "alle"), "Vom Regenwald ins Glas", R.zwei(
        R.foto("roter-boden", "Ein Weg im Regenwald. Am Rand ist der Boden angeschnitten. Er ist tief hinunter orange und rot.") + '<p class="pr-tipp">Boden unter einem tropischen Wald, Seychellen. Oben liegt nur eine dünne Schicht Humus.</p>' + R.nachweis("roter-boden"),
        auftrag("→", "<b>Vermute</b>: Wofür steht jeder Stoff im Versuch? Tippt dann das Feld an.", "●○○ E") + '<div data-aufdeck><table class="pr-tab de-modell"><thead><tr><th>Im Versuch</th><th>In der Natur</th></tr></thead><tbody>' +
        "".join("<tr><td><b>%s</b></td><td>%s</td></tr>" % (a, R.deck(b)) for a, b in (("Sand", "Boden mit wenig Humus, wie im Regenwald"), ("Blumenerde", "Boden mit viel Humus"), ("Tinte", "Nährstoffe"), ("Wasser", "Regen"))) + '</tbody></table></div>'
        '<p class="pr-hilfe"><b>Humus:</b> dunkle Schicht aus alten Blättern und Pflanzenresten<br><b>Nährstoffe:</b> Stoffe, die Pflanzen zum Wachsen brauchen</p>', "560px minmax(0,1fr)"), "ge-dicht"),

    folie("Methode", kopfzeile("Methode wiederholen", 3, "alle, dann allein"), "Versuch in 3 Schritten", R.zwei(
        R.methodenkarte("versuch"), versuch() + auftrag(1, "<b>Vermute</b>: Aus welchem Filter kommt mehr Tinte heraus? Schreibe auch auf, warum.", "●○○ E"), "520px minmax(0,1fr)"), "ge-dicht"),

    folie("Versuch", kopfzeile("Erarbeitung 1, Versuch", 12, "Gruppen zu viert"), "Dreimal Regen", R.zwei(
        '<ol class="de-schritte"><li>Füllt 5 Esslöffel Sand in Filter A und 5 Esslöffel Blumenerde in Filter B.</li><li>Gebt in jeden Filter 1 Esslöffel Tintenwasser.</li><li><b>1. Regen:</b> Gießt langsam 50 ml Wasser in jeden Filter. Wartet 1 Minute.</li><li>Haltet das Glas vor weißes Papier. Vergleicht mit der Farbskala. Schreibt die Zahl auf.</li><li>Leert die Gläser. Wiederholt das für den <b>2.</b> und <b>3. Regen</b>.</li></ol>' + SKALA,
        auftrag(2, "<b>Untersucht</b>, wie viel Tinte der Regen auswäscht. <b>Protokolliert</b> 6 Werte.", "●●○ E") + '<p class="pr-hilfe"><b>Rollen:</b> Regen gießen · Zeit stoppen · Farbe vergleichen · Protokoll schreiben</p>'
        '<p class="pr-hilfe"><b>Gleich bleiben:</b> Menge, Wasser, Zeit. Nur der Boden ist anders.</p><p class="pr-hilfe"><b>Achtung:</b> Blumenerde macht das Wasser braun. Achtet nur auf das Blau.</p>', "minmax(0,1fr) 440px"), "ge-dicht"),

    folie("Auswertung", kopfzeile("Auswertung", 4, "Gruppen, dann alle"), "Wo bleibt die Tinte?", R.zwei(
        '<table class="pr-tab de-werte"><thead><tr><th>Farbe 0 bis 3</th><th>A: Sand</th><th>B: Blumenerde</th></tr></thead><tbody>' + "".join('<tr><td>%d. Regen</td><td>%s</td><td>%s</td></tr>' % (i, R.schreib("Sand, %d. Regen" % i, "Zahl", 44), R.schreib("Blumenerde, %d. Regen" % i, "Zahl", 44)) for i in (1, 2, 3)) + '</tbody></table>' + SKALA,
        auftrag(3, "<b>Werte</b> eure Zahlen <b>aus</b>: Welcher Boden hält die Tinte besser fest?", "●●○ E") + auftrag("", "<b>Überprüfe</b> deine Vermutung aus Aufgabe 1.", "●●○ E") + '<p class="pr-hilfe"><b>Satzbausteine:</b> Beim 1. Regen … · Beim 3. Regen … · Daran sehe ich, dass …</p>' +
        R.kurz("Aus dem Sand wäscht der Regen die Tinte schnell aus. Blumenerde hält einen Teil fest. Humus hält Nährstoffe also besser.", "Erklärung zeigen"), "620px minmax(0,1fr)"), "ge-dicht"),

    folie("Gegenüberstellen", kopfzeile("Erarbeitung 2, vom Versuch zum Wald", 8, "zu zweit"), "Wo sind die Nährstoffe?", R.zwei(
        R.reiter([(n, boden(k)) for n, k in (("Wald", "wald"), ("1. Ernte", "feld1"), ("2. Ernte", "feld2"), ("3. Ernte", "feld3"))]) + R.nachweis("Eigene Zeichnung, vereinfacht. Punkte sind keine Messwerte", KALZIUM),
        '<p class="de-zahl"><b>Kalzium</b> ist ein Nährstoff.<br>In den Bäumen: etwa <b>430 kg</b><br>Im Boden darunter: <b>5 bis 7 kg</b><br>Fläche: 1 Hektar, etwas größer als ein Fußballfeld</p>' +
        auftrag(4, "<b>Stelle</b> Wald und Feld <b>gegenüber</b>. Nutze die Tabelle auf dem Blatt.", "●●○ F") + auftrag(5, "<b>Begründe</b>: Warum wächst bei der 3. Ernte nichts mehr? Nutze den Versuch.", "●●○ F") +
        auftrag("+", "Fertig? <b>Nimm Stellung</b>: Hilft Dünger? Lies M3 auf dem Blatt.", "●●● G"), "600px minmax(0,1fr)"), "ge-dicht"),

    R.merksatz(4, "alle, Heft", "Im Regenwald sind die meisten Nährstoffe in den {Pflanzen}.<br>Der Boden ist {arm}. Flache {Wurzeln} nehmen Nährstoffe schnell auf.<br>Nach dem Brand liegen sie in der {Asche}. Der {Regen} spült sie aus.<br>Darum wächst nach wenigen {Ernten} fast nichts mehr.",
               ("Asche", "arm", "Ernten", "gefroren", "Pflanzen", "Regen", "Wurzeln", "Wolken")).replace('<span class="pr-nr">1</span>', '<span class="pr-nr">→</span>', 1),

    folie("Reflexion", kopfzeile("Reflexion", 3, "zu zweit, dann alle"), "Wie gut ist unser Modell?", '<div data-ablegen>' + auftrag("→", "<b>Prüft</b> das Modell: Was passt zur Natur, was ist anders? Legt die Karten ab.", "●●○ F") +
          '<div class="ub-vorrat">' + "".join(R.karte(t, w) for t, w in (("Regen spült Stoffe nach unten", "p"), ("Im Glas wachsen keine Pflanzen", "a"), ("Humus hält Stoffe fest", "p"), ("Der echte Boden ist kein reiner Sand", "a"))) + '</div><div class="de-paar" style="margin:14px 0">' +
          R.ziel("p", "Das passt", viele=True, vorn="<b>Das passt</b>", stil="display:block;min-height:150px;padding:12px") + R.ziel("a", "Das ist anders", viele=True, vorn="<b>Das ist anders</b>", stil="display:block;min-height:150px;padding:12px") + '</div>' + R.knoepfe() + '</div>' +
          auftrag("", "<b>Nenne</b> 1 Sache, die ihr beim Messen besser gemacht habt als beim Versuch mit der Lampe.", "●○○ E"), "ge-dicht"),
]

SPIEL = {"titel": "Boden im Regenwald", "geprueft": False, "paare": [
    ["Humus", "Dunkle Schicht aus alten Pflanzenresten"], ["Nährstoffe", "Stoffe, die Pflanzen zum Wachsen brauchen"], ["auswaschen", "Regen spült Stoffe tief in den Boden"], ["Brandrodung", "Wald fällen und verbrennen, um ein Feld anzulegen"],
    ["Asche", "Rest nach dem Verbrennen, enthält Nährstoffe"], ["Hektar", "Fläche von 100 m mal 100 m"], ["Modell", "Versuch im Glas, der den Boden in der Natur nachstellt", "Mo-dell"], ["Kalzium", "Ein Nährstoff. Im Wald steckt viel davon in den Bäumen.", "Kal-zi-um"]]}

if __name__ == "__main__":
    da = os.path.exists(os.path.join(R.REPO, R.ORDNER, "dritte-ernte/praesentation/index.html"))
    R.zeige("dritte-ernte", "Dritte Ernte: null (Geo 8, Vielfalt der Erde)", "Präsentation Geografie Klasse 8: Warum ist der Boden im Regenwald so arm? Versuch mit Sand, Blumenerde und Tinte.", FOLIEN, STIL, True if da else SPIEL)
