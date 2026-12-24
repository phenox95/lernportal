#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, die Nadel im Winter. Schreibt ../praesentation/index.html
Mikroskopbild der Nadel: Foto der Lehrkraft."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

STIL = """
.na-paar { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 20px; }
.na-paar .ze-foto img { height: 480px; object-fit: cover; }
.na-tab { display: grid; grid-template-columns: 170px repeat(2, minmax(0, 1fr)); grid-gap: 6px; }
.na-tab > p { margin: 0; font-size: 19px; font-weight: 700; line-height: 1.2; -webkit-align-self: center; align-self: center; }
.na-tab .ub-ziel { min-height: 52px; margin: 0; background: #fff; }
.na-tab .ub-ziel .ub-karte { width: 100%; min-height: 46px; margin: 0; padding: 3px 8px; font-size: 18px; }
.na-tab .na-kopf img { display: block; width: 100%; height: 92px; object-fit: cover; }
.na-pool .ub-karte { min-height: 42px; margin: 0 6px 6px 0; padding: 4px 12px; font-size: 18px; }
.pr-folie .na-m3 { font-size: 24px; line-height: 1.4; }
.na-merk { max-width: 1080px; padding: 26px 32px; background: var(--color-paper-2); font-size: 32px; line-height: 1.45; }
.na-fest { display: grid; grid-template-columns: 400px minmax(0, 1fr); grid-gap: 48px; }
.na-fest .ze-foto img { height: 500px; object-fit: cover; }
.na-schnee { position: absolute; left: 0; top: 0; width: 1280px; height: 720px; pointer-events: none; }
html.lp-lesen-schmal .pr-folie .na-schnee { display: none; }
html.lp-lesen-schmal .pr-folie .na-paar .ze-foto img, html.lp-lesen-schmal .pr-folie .na-fest .ze-foto img { height: 230px !important; }
html.lp-lesen-schmal .pr-folie .na-tab.na-tab { grid-template-columns: 104px repeat(2, minmax(0, 1fr)) !important; grid-gap: 4px !important; }
html.lp-lesen-schmal .pr-folie .na-tab .na-kopf img { height: 110px !important; }
html.lp-lesen-schmal .pr-folie .na-tab > p { font-size: 13px; }
html.lp-lesen-schmal .pr-folie .na-tab .ub-ziel .ub-karte { padding: 2px 4px; font-size: 13px; }
"""


def nummer(x, y, tx, ty, n):
    return '<path d="M%d %d L%d %d" stroke="#fff" stroke-width="12"/><path d="M%d %d L%d %d" stroke="#111" stroke-width="5"/><circle cx="%d" cy="%d" r="9" fill="#111" stroke="#fff" stroke-width="4"/><circle cx="%d" cy="%d" r="46" fill="#fff" stroke="#111" stroke-width="7"/><text x="%d" y="%d" font-size="58" text-anchor="middle" fill="#111" font-family="Andika, sans-serif">%d</text>' % ((x, y, tx, ty) * 2 + (x, y, tx, ty, tx, ty + 20, n))


NADEL = '<svg viewBox="0 0 900 904" role="img" aria-label="Mikroskopbild: Querschnitt durch eine Nadel mit den Nummern 1 bis 4"><image href="mikro-nadel.webp" width="900" height="904"/>' + nummer(465, 192, 650, 100, 1) + nummer(205, 585, 170, 790, 2) + nummer(76, 428, 110, 230, 3) + nummer(458, 468, 650, 790, 4) + '</svg>'
SCHNEE = '<canvas class="na-schnee" width="1280" height="720" aria-hidden="true"></canvas>'
ZEILEN = (("Form", "breit, flach, große Fläche", "schmal, klein, wenig Fläche"), ("Schutz vor Wasserverlust", "dünne Cuticula", "dicke Cuticula und Harz"), ("Spaltöffnungen", "an der Unterseite", "tief in Gruben"), ("Im Winter", "wird abgeworfen", "bleibt grün, wenig Fotosynthese"), ("Im Frühling", "muss neue Blätter bauen", "kann sofort weitermachen"))

FOLIEN = [
    titel(R.PHASE, "Grün im Winter", "Nadel und Laubblatt", R.FOTOS.figur("fichtennadeln", "Grüne Nadeln an einem Zweig, ganz nah", "Junge Nadeln, ganz nah.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Fotosynthese: Was hineingeht, was entsteht", auftrag(1, "<b>Nenne</b> die Ausgangsstoffe und die Produkte der Fotosynthese.", "●○○ D") + '<p class="pr-hilfe"><b>Wortspeicher:</b> Was-ser · Koh-len-stoff-di-oxid · Trau-ben-zu-cker · Sau-er-stoff · Licht</p>' + R.kurz("Ausgangsstoffe: <b>Wasser</b>, <b>Kohlenstoffdioxid</b> und <b>Licht</b>. Produkte: <b>Traubenzucker</b> und <b>Sauerstoff</b>.", "Vorschlag zeigen"), "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "alle"), "Zwei Wälder im Winter", '<div class="na-paar">' + R.foto("laubwald-winter", "Laubwald im Winter: kahle Bäume ohne Blätter im Nebel") + R.foto("fichten-winter", "Fichten im Schnee: Die Zweige tragen dichte grüne Nadeln") + '</div>' + R.nachweis("laubwald-winter", "fichten-winter") + SCHNEE, "ge-dicht pr-dunkel"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Was wollt ihr herausfinden?", "Welche Frage stellt sich euch?"]),

    folie("M1 und M2", kopfzeile("Erarbeitung, M1 und M2", 5, "zu zweit, Arbeitsblatt"), "Die Nadel genau ansehen", R.zwei(R.weiss(NADEL, "M1 Mikroskopbild, Foto: Lehrkraft"), R.lesetext(("Die Fichte ist ein Nadelbaum. Ihre Nadeln sind 1 bis 2 cm lang und schmal. Die Nadel ist ein Blatt mit besonderem Bau. Sie hat <b>Chloroplasten</b>. Darin ist der grüne Farbstoff. Deshalb bleibt die Nadel grün.", "Außen liegt eine dicke Schutzschicht (<b>Cuticula</b>). Darunter liegt das Gewebe mit den Chloroplasten. Die <b>Spaltöffnungen</b> sitzen tief in kleinen Gruben. So verliert die Nadel kaum Wasser. Harz aus den <b>Harzkanälen</b> schützt vor Pilzen."), "M2") +
          '<div style="height:14px"></div>' + auftrag(1, "<b>Beschrifte</b> M1 (Aufgabe 1). <b>Lies</b> M2 und <b>markiere</b> Schlüsselwörter.", "●○○ D – ●●○ E") + R.kurz("<b>1</b> Schutzschicht · <b>2</b> Gewebe mit Chloroplasten · <b>3</b> Harzkanal · <b>4</b> Leitbündel", "Beschriftung zeigen"), "480px minmax(0,1fr)"), "ge-dicht"),

    folie("M3", kopfzeile("Erarbeitung, M3", 7, "zu zweit, Arbeitsblatt"), "Die Fichte im Winter", R.lesetext(("Im Winter ist der Boden gefroren. Die Wurzeln nehmen kaum Wasser auf. Ein Laubbaum (Buche) hat breite, dünne Blätter. Sie haben eine dünne Cuticula, die Spaltöffnungen liegen an der Unterseite. Die Blätter würden viel Wasser verlieren und erfrieren. Deshalb wirft er sie im Herbst ab. Im Frühling bildet er neue Blätter.",
          "Die Fichte braucht das nicht. Ihre Nadeln verlieren kaum Wasser. Im Zellsaft ist viel Zucker gelöst. Das schützt die Zellen vor Frost.", "Das Grün ist ein <b>Vorteil</b>: An hellen, milden Tagen macht die Fichte sofort etwas Fotosynthese. Im Frühling muss sie keine neuen Blätter bauen. Das spart viel Zucker. Eine Nadel lebt 5 bis 7 Jahre."), "M3").replace("ze-text", "ze-text na-m3", 1) + '<div style="height:18px"></div>' + auftrag(2, "<b>Lies</b> M3. <b>Vergleiche</b> dann Nadel und Laubblatt in der Tabelle (Aufgabe 2).", "●●○ E"), "ge-dicht"),

    folie("Schreiben", kopfzeile("Erarbeitung, Schreiben", 7, "allein, eigenes Blatt"), "Warum bleibt die Fichte grün?", R.zwei(R.FRAGE + auftrag(3, "<b>Erkläre</b>, warum die Fichte im Winter grün bleibt und warum das für sie kein Nachteil ist.", "●●○ E") + '<p class="pr-hilfe"><b>Satzbausteine:</b> Die Nadel hat … · Deshalb … · Das ist ein Vorteil, weil …</p>', R.foto("fichtennadeln", "Grüne Nadeln an einem Zweig, ganz nah") + R.nachweis("fichtennadeln"), "minmax(0,1fr) 440px"), "ge-dicht"),

    folie("Tabelle", kopfzeile("Sicherung, Tabelle am Board", 5, "alle, zwei Kinder am Board"), "Buche und Fichte im Vergleich", '<div data-ablegen>' + auftrag("S1", "<b>Ordne</b> die Karten den Feldern <b>zu</b>. Die Klasse <b>prüft</b> jede Zuordnung.", "●●○ E") + R.zwei('<div class="na-tab"><p></p><div class="na-kopf">' + R.FOTOS.img("buchenblaetter", "Welke Blätter der Buche an kahlen Zweigen") + '<p style="margin:2px 0 0;font-size:19px;font-weight:700">Laubblatt (Buche)</p></div><div class="na-kopf">' + R.FOTOS.img("fichtennadeln", "Grüne Nadeln") + '<p style="margin:2px 0 0;font-size:19px;font-weight:700">Nadel (Fichte)</p></div>' +
          "".join('<p>%s</p>%s%s' % (z, R.ziel(a, z + ", Laubblatt"), R.ziel(b, z + ", Nadel")) for z, a, b in ZEILEN) + '</div>' + R.knoepfe(), '<div class="na-pool">' + R.vorrat("schmal, klein, wenig Fläche", "tief in Gruben", "wird abgeworfen", "breit, flach, große Fläche", "kann sofort weitermachen", "an der Unterseite", "bleibt grün, wenig Fotosynthese", "dünne Cuticula", "muss neue Blätter bauen", "dicke Cuticula und Harz") + '</div>', "790px minmax(0,1fr)") + '</div>' + R.nachweis("buchenblaetter", "fichtennadeln"), "ge-dicht"),

    folie("Merksatz", kopfzeile("Sicherung, Merksatz", 2, "alle"), "Unser Merksatz", R.FRAGE + '<p class="na-merk">Nadeln sind Blätter mit Schutz: Sie verlieren kaum Wasser und halten Frost aus. Deshalb bleibt die Fichte im Winter grün. Das ist ein Vorteil: Im Frühling kann sie sofort weitermachen.</p>', "ge-dicht"),

    folie("Exit-Ticket", kopfzeile("Reflexion", 5, "allein"), "Exit-Ticket", R.FRAGE + auftrag("E", "<b>Beantworte</b> unsere Frage in 2 Sätzen.", "●●○ E") + '<div style="height:26px"></div><p class="pr-tipp" style="margin:0 0 10px">Tippe an, wie sicher du dich fühlst. Das ist nur für dich.</p>' + R.selbst(["Ich kann Bau und Aufgabe der Nadel <b>erklären</b>."]), "ge-dicht"),

    folie("Zusatz", kopfzeile("Vertiefung", 0, "für Schnelle oder in den Ferien"), "Zusatz", '<div class="na-fest"><div>' + R.foto("weihnachtsbaum", "Geschmückter Weihnachtsbaum mit Lichtern in einem Wohnzimmer") + R.nachweis("weihnachtsbaum") + '</div><div>' + auftrag(4, "<b>Erkläre</b>, warum ein Weihnachtsbaum im Wohnzimmer nach 2 Wochen Nadeln verliert.", "●●○ E") + '<div style="height:16px"></div>' + auftrag(5, "<b>Beurteile</b>: „Immergrün heißt: Der Baum verliert nie Nadeln.“ <b>Begründe</b> mit M3.", "●●● F") + '<p style="margin-top:36px;font-size:28px">Frohe Weihnachten und schöne Ferien.</p></div></div>' + SCHNEE, "ge-dicht pr-dunkel"),
]
SKRIPT = """<script>
(function () {
  /* Leichter Schneefall, nur auf der gezeigten Folie */
  if (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  [].forEach.call(document.querySelectorAll(".na-schnee"), function (c) {
    var x = c.getContext("2d"), folie = c.parentNode, F = [], alt = 0;
    for (var i = 0; i < 90; i++) { var z = Math.random(); F.push({ x: Math.random() * 1280, y: Math.random() * 720, z: z, r: 1 + z * 2.4, v: 16 + z * 50, p: Math.random() * 6.3 }); }
    function schritt(t) {
      var dt = Math.min(.05, (t - alt) / 1000 || 0); alt = t;
      if (/ an\\b/.test(folie.className)) {
        x.clearRect(0, 0, 1280, 720); x.fillStyle = "#fff";
        F.forEach(function (f) { f.y += f.v * dt; f.x += Math.sin(t / 900 + f.p) * 9 * f.z * dt; if (f.y > 728) { f.y = -8; f.x = Math.random() * 1280; } x.globalAlpha = .35 + f.z * .45; x.beginPath(); x.arc(f.x, f.y, f.r, 0, 6.283); x.fill(); });
      }
      requestAnimationFrame(schritt);
    }
    requestAnimationFrame(schritt);
  });
})();
</script>
"""

R.zeige("weihnachtsbaum-nadel", "Nadel und Laubblatt: Grün im Winter (Bio 7)", "Präsentation Biologie Klasse 7: Warum die Fichte im Winter grün bleibt und die Buche ihre Blätter abwirft.", FOLIEN, STIL, SKRIPT)
