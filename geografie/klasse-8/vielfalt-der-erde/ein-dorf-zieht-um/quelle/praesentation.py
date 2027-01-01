#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 8, Vielfalt der Erde, Stunde 3 (Newtok, Wirkungsgefüge einführen). Schreibt ../praesentation/index.html
Satellitenbilder: Landsat 7 vom 21.08.2002 und Sentinel-2 vom 13.06.2026, gleicher Ausschnitt 3,6 x 2,4 km. Uferlinie daraus gemessen: am Dorf 300 bis 360 m Rückgang.
Einwohner: US-Zensus (2000: 321, 2010: 354). Umzug und Ursachen: U.S. Climate Resilience Toolkit, Alaska Public Media (10.06.2025)."""
import os
import sys

sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"), os.path.dirname(os.path.abspath(__file__))]
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from gefuege import KARTEN, PFEILE, gefuege  # noqa: E402
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, titel  # noqa: E402

STIL = """.wg { display: block; width: 100%; height: auto; }
.wg-an .wg-pfeil { opacity: 0; transition: opacity .35s; }
.wg-an .wg-pfeil.an { opacity: 1; }
.wg-an .wg-pfeil.neu path { stroke: #c0392b; }
.wg-an .wg-pfeil.neu polygon { fill: #c0392b; }
.wg-satz { min-height: 180px; margin: 0 0 12px; font: 700 26px/1.35 Andika, sans-serif; }
.nt-schieber { max-width: 800px; }
.nt-bei { display: grid; grid-template-columns: 1fr; grid-gap: 12px; }
.nt-bei p { margin: 0; font: 400 25px/1.4 Andika, sans-serif; color: var(--color-tinte-ink); }
.nt-bei b { display: block; font-size: 40px; color: var(--color-sonne); }
.nt-kette { display: flex; flex-wrap: wrap; align-items: center; margin: 14px 0; font: 700 22px/1.3 Andika, sans-serif; }
.nt-kette span { border: 3px solid var(--color-accent); background: #fff; padding: 10px 14px; margin: 4px 0; }
.nt-kette i { font-style: normal; font-size: 30px; padding: 0 8px; }
.nt-karten { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-gap: 12px; margin: 0 0 16px; }
.nt-karten div { border: 3px solid var(--color-accent); background: #fff; padding: 10px 14px 12px; min-height: 104px; font: 700 23px/1.3 Andika, sans-serif; }
.nt-karten small { display: block; font-size: 17px; color: var(--color-accent); }
html.lp-lesen-schmal .pr-folie .nt-karten.nt-karten { grid-template-columns: 1fr 1fr !important; }
"""
F = R.FOTOS
SAT26 = 'Enthält veränderte <a href="https://registry.opendata.aws/sentinel-2-l2a-cogs/">Copernicus Sentinel-2-Daten</a>, 13. Juni 2026. Rote Linie: Ufer am 21. August 2002, eigene Messung'
SAT = 'Satellitenbilder: <a href="https://www.usgs.gov/landsat-missions/landsat-7">Landsat 7, USGS und NASA</a>, 21. August 2002, gemeinfrei · enthält veränderte <a href="https://registry.opendata.aws/sentinel-2-l2a-cogs/">Copernicus Sentinel-2-Daten</a>, 13. Juni 2026. Farben angepasst'


def permafrostbild(sw=False, bild="../../bilder/permafrost.webp"):
    """Foto einer Abbruchkante mit drei Beschriftungen"""
    s = ['<svg class="wg" viewBox="0 0 1000 667" role="img" aria-label="Abbruchkante in Alaska. Oben Gras, darunter eine dünne braune Schicht Erde, darunter eine dicke Schicht Eis und gefrorener Boden." font-family="Andika, sans-serif" font-size="%d" font-weight="700"><image href="%s" width="1000" height="667"%s/>' % (31, bild, ' style="filter:grayscale(1)"' if sw else "")]
    for x, y, w, t, zx, zy in ((20, 24, 350, "Gras und Moose", 300, 150), (20, 82, 350, "Taut jeden Sommer auf", 330, 188), (540, 560, 420, "Permafrost: Eis und Boden", 440, 250)):
        s.append('<path d="M%d %dL%d %d" stroke="#fff" stroke-width="9"/><path d="M%d %dL%d %d" stroke="#111" stroke-width="4"/><circle cx="%d" cy="%d" r="8" fill="#111" stroke="#fff" stroke-width="3"/>' % ((x + w * .5, y + 24, zx, zy) * 2 + (zx, zy)))
        s.append('<rect x="%d" y="%d" width="%d" height="48" fill="#fff" stroke="#111" stroke-width="3"/><text x="%d" y="%d" fill="#111">%s</text>' % (x, y, w + 20, x + 12, y + 35, t))
    return "".join(s) + "</svg>"


SKRIPT = """<script>
/* Wirkungsgefüge: Jeder Tipp zeigt den nächsten Pfeil und liest ihn als Satz */
(function () {
  var w = document.getElementById("wg-an"); if (!w) return;
  var saetze = %s, n = 0, p = w.querySelectorAll(".wg-pfeil"), t = document.getElementById("wg-satz"), i;
  function zeige() {
    for (i = 0; i < p.length; i++) p[i].setAttribute("class", "wg-pfeil" + (i < n ? " an" : "") + (i === n - 1 ? " neu" : ""));
    t.textContent = n ? saetze[n - 1] : "Welcher Pfeil kommt zuerst?";
    document.getElementById("wg-weiter").disabled = n >= p.length;
  }
  document.getElementById("wg-weiter").addEventListener("click", function () { if (n < p.length) n++; zeige(); });
  document.getElementById("wg-zurueck").addEventListener("click", function () { if (n) n--; zeige(); });
  zeige();
})();
</script>
""" % str([p[2] for p in PFEILE]).replace("'", '"')

FOLIEN = [
    titel(R.PHASE, "Ein Dorf zieht um", "Newtok in Alaska", F.figur("titel-newtok", "Weites Grasland ohne Bäume, dahinter ein Fluss. Zwei Menschen gehen in der Ferne.", "Tundra bei Newtok, 1974.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, schriftlich"), "Licht und Winkel", '<div data-ablegen>' +
          auftrag("a", "<b>Ergänze</b> die 2 Sätze in deinem Heft.", "●○○ E") + '<p class="mi-satz">Je flacher das Licht kommt, desto %s ist die Fläche.<br>Darum ist es an den Polen %s als am Äquator.</p>' % (R.ziel("größer", "Lücke 1"), R.ziel("kälter", "Lücke 2")) +
          '<div class="ub-vorrat">' + "".join(R.karte(z) for z in ("kälter", "kleiner", "größer", "wärmer")) + '</div>' + R.knoepfe() + '</div><div style="height:22px"></div>' +
          auftrag("b", "<b>Skizziere</b> den Lichtfleck bei 90° und bei 30°.", "●●○ E") + R.VORLESEN + R.kurz("b: Bei 90° ist der Fleck rund. Bei 30° ist er lang und oval, etwa doppelt so lang.", "Lösung b zeigen"), "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "alle"), "Newtok, Alaska", R.zwei(
        '<div class="nt-schieber">' + R.schieber(F.img("newtok-2002", "Satellitenbild 2002: Zwischen dem Dorf und dem breiten Fluss liegt viel Land."), F.img("newtok-2026", "Satellitenbild 2026: Der breite Fluss reicht fast bis an die Häuser und die Landebahn."), "2002", "2026", "Regler: Newtok 2002 und 2026 vergleichen") + '</div>',
        '<div class="nt-bei"><p><b>2002</b>Hier leben über 300 Menschen.</p><p><b>2026</b>Hier wohnt niemand mehr.</p><p>Weiße Punkte: Häuser<br>Heller Strich: Landebahn<br>Bild: 3,6 km breit</p></div>', "minmax(0,800px) minmax(0,1fr)") + R.nachweis(SAT), "pr-dunkel ge-dicht"),

    fragenfeld(3, R.IMPULSE),

    folie("Permafrost", kopfzeile("Boden kennenlernen", 3, "alle"), "Boden mit Eis", R.zwei(
        permafrostbild() + R.nachweis("permafrost"),
        R.weltkarte([("N", 60.94, -164.6)], w=1000, schrift=34, linien=False, alt="Weltkarte. N zeigt Newtok im Westen von Alaska.") + '<div class="ge-text" style="margin-top:14px"><h3>Permafrost</h3><p>Dieser Boden ist das ganze Jahr gefroren. Das Eis hält ihn fest wie Beton.</p></div>' +
        auftrag("→", "<b>Vermute</b>: Was passiert mit diesem Boden, wenn das Eis taut?", "●○○ E"), "690px minmax(0,1fr)"), "ge-dicht"),

    folie("Methode", kopfzeile("Methode kennenlernen", 3, "alle"), "Wirkungsgefüge in 3 Schritten", R.zwei(
        R.methodenkarte("gefuege"), '<div class="ge-text"><h3>Beispiel</h3><div class="nt-kette"><span>Es regnet.</span><i>→</i><span>Die Straße ist nass.</span><i>→</i><span>Das Rad rutscht.</span></div>'
        '<p>„<b>Weil</b> es regnet, ist die Straße nass.“<br>„<b>Weil</b> die Straße nass ist, rutscht das Rad.“</p></div>' + auftrag("→", "<b>Prüfe</b>: Passt der Satz auch, wenn du den Pfeil umdrehst?", "●○○ E") +
        '<p class="pr-hilfe"><b>Geofaktoren</b> sind Teile eines Raumes: Klima, Boden, Wasser, Relief, Pflanzen, Tiere, Mensch. Sie wirken aufeinander.</p>', "560px minmax(0,1fr)"), "ge-dicht"),

    folie("Lesen", kopfzeile("Erarbeitung 1", 8, "allein, dann zu zweit"), "Was verändert sich in Newtok?", R.zwei(
        R.foto("ufer-taut", "Ein Hang aus grauem Schlamm. Oben hängt noch eine Schicht Gras über der Kante.") + R.nachweis("ufer-taut", "Ort: Herschel-Insel, Kanada. Dort taut der Boden wie in Newtok."),
        auftrag(1, "<b>Lies</b> M1. <b>Arbeite heraus</b>, was sich in Newtok verändert. Trage es in die Tabelle ein.", "●●○ E") +
        '<p class="pr-hilfe"><b>So liest du:</b><br>1. Lies 1 Absatz.<br>2. Schreibe U neben die Ursache und F neben die Folge.<br>3. Vergleiche mit deiner Partnerin oder deinem Partner. Dann kommt der nächste Absatz.</p>'
        '<p class="pr-hilfe"><b>Vorlesen</b> ist erlaubt: Eine Person liest, die andere zeigt mit.</p>', "600px minmax(0,1fr)"), "ge-dicht"),

    folie("Legen", kopfzeile("Erarbeitung 2", 10, "Gruppen zu viert"), "Legt das Wirkungsgefüge", '<div class="nt-karten">' + "".join('<div><small>%s</small>%s</div>' % (g, " ".join(t)) for g, t in ((KARTEN[i][0], KARTEN[i][1]) for i in (7, 4, 1, 5, 0, 6, 3, 2))) + '</div>' + R.zwei(
        auftrag(2, "<b>Stellt</b> die Zusammenhänge als Wirkungsgefüge <b>dar</b>. Legt die Karten auf ein großes Blatt. Zeichnet Pfeile.", "●●○ F") + auftrag(3, "<b>Erläutere</b> 2 Pfeile schriftlich auf deinem Arbeitsblatt.", "●●○ F"),
        '<p class="pr-hilfe" style="margin-top:0"><b>Regeln:</b> Alle 8 Karten kommen vor. Von einer Karte können 2 Pfeile ausgehen. Lest jeden Pfeil laut als Satz mit „Weil“.</p>' + auftrag("+", "Fertig? <b>Erweitert</b> euer Gefüge mit den Zusatzkarten.", "●●● G"), "minmax(0,1fr) 520px"), "ge-dicht"),

    folie("Auflösung", kopfzeile("Vergleich", 5, "alle"), "Ein mögliches Wirkungsgefüge", R.zwei('<div class="wg-an" id="wg-an">' + gefuege(name="Wirkungsgefüge mit 8 Karten. Der Knopf zeigt die Pfeile nacheinander.") + '</div>', '<p class="wg-satz" id="wg-satz" aria-live="polite"></p>'
          '<div class="ub-knoepfe"><button type="button" class="knopf voll" id="wg-weiter">Nächster Pfeil</button><button type="button" class="knopf" id="wg-zurueck">Zurück</button></div>' + auftrag("→", "<b>Vergleicht</b> mit eurem Gefüge: Welcher Pfeil fehlt? Welcher ist anders?", "●●○ F") + '<p class="pr-tipp">Andere Lösungen sind möglich, wenn jeder Satz stimmt.</p>', "minmax(0,1fr) 330px"), "ge-dicht"),

    R.merksatz(4, "alle, Heft", "Klima, Boden, Wasser, Relief und Mensch wirken {aufeinander}.<br>In Newtok wird es {wärmer}. Darum taut der {Permafrost}, und der Boden wird weich.<br>Weil das {Meereis} fehlt, treffen hohe Wellen das Ufer. Das {Ufer} bricht ab.<br>Eine Veränderung löst also {viele} andere aus.",
               ("Permafrost", "viele", "Äquator", "aufeinander", "Ufer", "wärmer", "keine", "Meereis")).replace('<span class="pr-nr">1</span>', '<span class="pr-nr">→</span>', 1),

    folie("Reflexion", kopfzeile("Reflexion", 2, "allein, dann reihum"), "Mein stärkster Pfeil", R.zwei(
        R.foto("newtok-ufer", "Satellitenbild von 2026. Eine rote Linie im Fluss zeigt, wo das Ufer 2002 war.") + '<p class="pr-tipp"><b>Rote Linie:</b> Hier war das Ufer 2002. Am Dorf sind etwa 340 m Land weg.</p>' + R.nachweis(SAT26, 'Umzug: <a href="https://alaskapublic.org/news/environment/2025-06-10/although-everyone-has-moved-newtoks-relocation-is-far-from-over">Alaska Public Media, Juni 2025</a>'),
        auftrag("→", "<b>Wähle</b> den Pfeil <b>aus</b>, der für das Dorf am wichtigsten ist. <b>Nenne</b> ihn in 1 Satz mit „Weil“.", "●●○ F") + '<p class="pr-hilfe"><b>Blitzlicht:</b> Jede Person sagt 1 Satz. Niemand kommentiert.</p>'
        '<div class="ge-text"><h3>Und die Menschen?</h3><p>Seit Herbst 2024 leben alle in Mertarvik, etwa 14 km entfernt auf einem Hügel. Es fehlen Häuser: In einem Haus wohnen 15 Menschen.</p></div>', "600px minmax(0,1fr)"), "ge-dicht"),
]

SPIEL = {"titel": "Permafrost und Geofaktoren", "geprueft": False, "paare": [
    ["Permafrost", "Boden, der das ganze Jahr gefroren ist"], ["Geofaktor", "Teil eines Raumes, zum Beispiel Klima oder Boden"], ["Wirkungsgefüge", "Karten und Pfeile zeigen Ursachen und Folgen"], ["Relief", "Form der Erdoberfläche"],
    ["Meereis", "Gefrorenes Wasser auf dem Meer"], ["Tundra", "Kalte Landschaft ohne Bäume, mit Gras und Moosen"], ["Ursache", "Grund für eine Veränderung, hier beginnt der Pfeil", "Ur-sa-che"], ["Folge", "Das passiert wegen der Ursache, hier zeigt die Pfeilspitze hin.", "Fol-ge"]]}

if __name__ == "__main__":
    da = os.path.exists(os.path.join(R.REPO, R.ORDNER, "ein-dorf-zieht-um/praesentation/index.html"))
    R.zeige("ein-dorf-zieht-um", "Ein Dorf zieht um (Geo 8, Vielfalt der Erde)", "Präsentation Geografie Klasse 8: Warum verliert ein Dorf in Alaska seinen Boden? Permafrost, Geofaktoren und Wirkungsgefüge am Beispiel Newtok.", FOLIEN, STIL, True if da else SPIEL, SKRIPT)
