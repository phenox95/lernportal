#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 7, Risikoräume, Leben am Ätna (Landwirtschaft). Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, e, folie, fragenfeld, kopfzeile, selbst, titel  # noqa: E402

STIL = """
.ae-akro { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 10px 32px; }
.ae-akro .ub-deck { display: -webkit-flex; display: flex; -webkit-align-items: center; align-items: center; min-height: 74px; border-bottom: 2px solid var(--color-rule); font-size: 26px; text-align: left; }
.ae-akro b { width: 64px; font: 600 50px/1 var(--font-display, serif); color: var(--color-accent); }
.ae-paar { display: grid; grid-template-columns: minmax(0, 1fr) 250px; grid-gap: 16px; -webkit-align-items: center; align-items: center; padding: 8px 0; border-bottom: 2px solid var(--color-rule); font-size: 22px; line-height: 1.3; }
.ae-paar .ub-ziel { display: block; min-height: 52px; }
.ae-paar .ub-karte { width: 100%; }
.ae-namen button { min-height: 44px; margin: 0 8px 8px 0; padding: 2px 14px; border: 2px solid var(--color-ink); border-radius: 0; background: var(--color-paper); font: inherit; font-size: 20px; color: var(--color-ink); cursor: pointer; }
.ae-namen button[aria-pressed="true"] { background: var(--color-ink); color: var(--color-paper); }
.ae-vulkan text { font: 700 40px Andika, sans-serif; fill: #1d2e28; }
.ae-vulkan rect { fill: #fff; }
.ae-vulkan path { fill: none; stroke: #1d2e28; stroke-width: 5; }
.ae-vulkan circle { fill: #1d2e28; }
.ae-karte .ub-treffer { height: 480px; }
.ae-karte .ub-treffer img { height: 480px; object-fit: cover; }
.ae-puzzle { display: grid; grid-template-columns: 110px 110px; grid-gap: 8px; }
.ae-puzzle span { height: 110px; background: var(--color-ink); color: var(--color-paper); font: 600 64px/110px var(--font-display, serif); text-align: center; }
.ae-puzzle .rot { background: var(--color-accent); }
.ae-schritt { font-size: 25px !important; }
.ae-schritt small { display: block; font-size: 19px; color: var(--color-muted); }
.ae-spalten { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 36px; }
.ae-spalten h3 { margin: 0 0 8px; font-size: 27px; }
.ae-schafe { display: grid; grid-template-columns: repeat(3, 1fr); grid-gap: 10px; width: 720px; }
.ae-schafe .ub-zahl { position: relative; display: block; width: 100%; }
.ae-schafe img { display: block; width: 100%; height: 158px; object-fit: cover; }
.ae-schafe .ae-nr { position: absolute; left: 0; top: 0; width: 36px; height: 36px; background: #fff; color: var(--color-ink); font-size: 22px; font-weight: 700; line-height: 36px; text-align: center; }
.ae-schafe .ub-anz { position: absolute; right: 6px; bottom: 6px; min-width: 44px; height: 44px; box-sizing: border-box; padding: 0 8px; border-radius: 22px; background: var(--color-accent); color: #fff; font-size: 26px; font-weight: 700; line-height: 44px; text-align: center; }
.ae-schafe .ub-anz:empty { display: none; }
.ae-dicht-nw { font-size: 12px !important; line-height: 1.3 !important; }
"""

AKRO = (("V", "Vulkanausbruch, Vulkankegel"), ("U", "Unterwasservulkan"), ("L", "Lava, Lavastrom"), ("K", "Krater, Kontinentalplatte"), ("A", "Asche, Ätna"), ("N", "Naturgefahr"))
PAARE = (("Plattengrenze", "Bereich, an dem zwei Erdplatten aufeinandertreffen."), ("Tsunami", "Entsteht durch Erdbeben unter dem Meer und verursacht Flutwellen."),
         ("Krater", "Öffnung in der Erdkruste, durch die Lava austritt."), ("Erdbeben", "Wird durch die Bewegung von Erdplatten ausgelöst und führt zu Erschütterungen."))
# Name: Schildmitte x, y, Linie zum Punkt x, y (Bild 1440 × 900)
TEILE = {"Magma": (930, 780, 660, 700), "Magmakammer": (250, 800, 505, 700), "Druck": (1010, 660, 640, 615), "Schlot": (240, 470, 588, 470), "Krater": (300, 170, 590, 296), "Asche": (880, 90, 640, 130), "Lava": (900, 250, 700, 340)}
CHANCEN = ["fruchtbare Böden aus Vulkanasche und Lava (M1, M3)", "Asche enthält viele Nährstoffe (M3)", "Boden speichert Wasser, auch in den trockenen Monaten (M3)", "Anbau von Wein, Zitrusfrüchten, Oliven und Obst (M4)",
           "Sizilien: 70 % der Zitrusfrüchte Italiens (M2)", "Arbeit in der Lebensmittelindustrie: Wein, Olivenöl (M2)", "Lava fließt meist langsam aus den Flanken (M1)"]
RISIKEN = ["Lavaströme zerstören Felder und Häuser (M4, M6)", "Ascheregen bedeckt Felder und Pflanzen (M7)", "Erdbeben (M7)", "Evakuierungen: Menschen müssen ihre Höfe verlassen (M7)",
           "Schutzwälle halten Lava nur kurze Zeit auf (M6)", "Ausbrüche werden explosiver und gefährlicher (M1)"]
SCHAFE = ("Ein Lamm schaut dich neugierig an.", "Ein dunkles Schaf mit weit offenen Augen.", "Ein Lamm schaut hinter einem Kasten hervor.", "Zwei Lämmer stehen neben einem umgefallenen Eimer.", "Ein Schaf mit Hörnern zeigt die Zähne.",
          "Ein schwarzes Schaf steht allein, die weißen stehen weit weg.", "Zwei Schafe lehnen die Köpfe aneinander.", "Eine ganze Herde schaut in die Kamera.", "Ein Lamm liegt müde im Gras.")


def vulkan():
    s = '<svg class="ae-vulkan" viewBox="0 0 1440 900" aria-hidden="true">'
    for n, (x, y, zx, zy) in TEILE.items():
        b = len(n) * 24 + 44
        s += '<g data-teil="%s"><path d="M%d %dL%d %d"/><circle cx="%d" cy="%d" r="9"/><rect x="%d" y="%d" width="%d" height="64"/><text x="%d" y="%d" text-anchor="middle">%s</text>' % (n, x, y, zx, zy, zx, zy, x - b // 2, y - 32, b, x, y + 14, n)
        if n == "Druck":
            s += '<path d="M640 680V560M612 592L640 558L668 592" style="stroke:#fff;stroke-width:12"/>'
        s += '</g>'
    return s + '</svg>'


def europa(lon, lat, r):
    x, y = R.lage("europa", lon, lat)
    return [x, round((y - 2.49) / .9502, 1), r]  # Karte in der Höhe auf das Format der Sizilienkarte beschnitten


def linie(name, alt=False):
    knopf = lambda k, t, p="": '<button type="button" class="knopf %s"%s>%s</button>' % (k, p, t)
    return ('<div data-linie="%s"%s><p class="ub-enden"><span>Risiko</span><span>Chance</span></p><div class="ub-linie" role="button" tabindex="0" aria-label="Positionslinie von Risiko bis Chance"></div><div class="ub-knoepfe">' % (name, ' data-alt="runde1"' if alt else "")
            + (knopf("ub-alt", "1. Runde ein/aus", ' aria-pressed="true"') + knopf("ub-mittel", "Vergleich", ' aria-pressed="false"') if alt else "") + knopf("ub-rueck", "Rückgängig") + knopf("ub-neu", "Kreuze löschen") + '<span class="ub-wieviel"></span></div></div>')


ITALIEN = [europa(8.6, 45.2, 2.6), europa(11.2, 45.4, 3), europa(11.5, 43.2, 2.6), europa(13.6, 42, 2.6), europa(16, 40.7, 2.8), europa(16.4, 39, 1.9), europa(14.1, 37.6, 2.8), europa(9.1, 40.1, 2.2), europa(12.7, 43, 2.6), europa(14.8, 41.2, 2.4), europa(11.5, 46.4, 1.7), europa(18, 40.3, 1.2)]
FOLIEN = [
    titel(R.PHASE, "Leben am Ätna", "Landwirtschaft an einem aktiven Vulkan", R.FOTOS.figur("aetna-catania", "Blick über die Dächer von Catania. Im Hintergrund steht der Ätna.", "", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein"), "Erinnerst du dich?", R.reiter((
        ("A · VULKAN", auftrag(1, "<b>Nenne</b> zu jedem Buchstaben von VULKAN einen Fachbegriff oder ein Beispiel aus dem Vulkanismus. Schreibe auf dein Mini-Whiteboard.", "●○○ D") +
         '<div data-aufdeck><div class="ae-akro">' + "".join('<button type="button" class="ub-deck" aria-label="Beispiel zu %s zeigen"><b>%s</b><span class="ub-darunter">%s</span></button>' % (b, b, t) for b, t in AKRO) + '</div><div class="ub-knoepfe"><button type="button" class="knopf ub-alle">Beispiele zeigen</button></div></div>'),
        ("B · Begriffe zuordnen", auftrag(1, "<b>Ordne</b> die Begriffe den Erklärungen zu. Ziehe die Karte oder tippe sie an.", "●○○ D") +
         '<div data-ablegen><div class="ub-vorrat">' + "".join(R.karte(b) for b in ("Krater", "Plattengrenze", "Erdbeben", "Tsunami")) + '</div>' + "".join('<div class="ae-paar"><span>%s</span>%s</div>' % (t, R.ziel(b, "Platz für den Begriff")) for b, t in (PAARE[2], PAARE[0], PAARE[1], PAARE[3])) + R.knoepfe(True) + '</div>'),
        ("C · Vulkanausbruch", '<div data-schalter>' + R.zwei(
            auftrag(1, "<b>Beschreibe</b> in höchstens 2 Sätzen, was bei einem Vulkanausbruch passiert. Nutze mindestens 3 Fachbegriffe.", "●●○ E") +
            '<p class="ae-namen">' + "".join('<button type="button" data-k="%s">%s</button>' % (n, n) for n in ("Magma", "Magmakammer", "Druck", "Schlot", "Krater", "Asche", "Lava")) + '</p>'
            '<div class="ub-knoepfe"><button type="button" class="knopf voll ub-film">Ausbruch zeigen</button><button type="button" class="knopf ub-alle">Alle Begriffe</button></div>' +
            R.kurz("In der <b>Magmakammer</b> steigt der <b>Druck</b>. Das <b>Magma</b> steigt durch den <b>Schlot</b> nach oben und tritt am <b>Krater</b> als <b>Lava</b> und <b>Asche</b> aus.", "Mustersatz"),
            '<div class="ri-bild"><video src="%svulkan/aetna.mp4" poster="%svulkan/aetna-start.webp" width="1440" height="900" muted playsinline preload="metadata" aria-label="Schnitt durch den Ätna. Magma steigt durch den Schlot, oben treten Asche und Lava aus."></video>%s</div>' % (R.GARDEN, R.GARDEN, vulkan()) +
            R.nachweis("Bild: eigene Rechnung, stark vereinfacht. Höhen: " + R.TERRAIN), "440px minmax(0,1fr)") + '</div>'))), "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 3, "alle"), "Was fällt euch auf?",
          '<div class="pr-halb"><div class="pr-schritt" data-s="1"><h3>Foto A</h3>' + R.foto("aetna-haus", "Ein Haus steckt bis zum Dach in erstarrter Lava. Nur das Dach ragt heraus.") + '</div>'
          '<div class="pr-schritt" data-s="2"><h3>Foto B</h3>' + R.foto("aetna-trauben", "Weinreben mit vielen reifen Trauben am Hang des Ätna.", "max-height:398px;overflow:hidden") + '</div></div>'
          '<p class="pr-gross pr-schritt" data-s="3" style="margin:14px 0 0">Was passt für euch nicht zusammen?</p>' + R.nachweis("aetna-haus", "aetna-trauben"), "pr-dunkel ge-dicht", "data-aufbau data-einfach"),

    fragenfeld(4, ["Was fällt euch auf?", "Was passt für euch nicht zusammen?", "Was wollt ihr herausfinden?", "Welche Frage stellt sich euch?"]),

    folie("Karte", kopfzeile("Erarbeitung", 3, "alle"), "Wo liegt der Ätna?",
          '<div class="ae-karte">' + R.treffer([R.kartenbild("europa", "Reliefkarte von Europa mit Staatsgrenzen, ohne Namen"), R.kartenbild("sizilien", "Reliefkarte von Sizilien, ohne Namen")], [
              dict(f="<b>Lokalisiere</b> auf der Karte: Wo liegt Italien? <span class=\"pr-niveau\">●○○ D–E</span>", n="Italien", z=ITALIEN[4:5] + ITALIEN[:4] + ITALIEN[5:], t="Richtig: Das ist Italien. Weiter nach Sizilien.", b=0),
              dict(f="<b>Lokalisiere</b> auf der Karte von Sizilien den Ätna. <span class=\"pr-niveau\">●○○ D–E</span>", n="Ätna", z=[[75.5, 41.2, 5.6]], t="Genau: Hier liegt der Ätna, der größte aktive Vulkan Europas.", b=1)], weiter="Weiter: Sizilien", breit=709, dazu=R.nachweis(R.RELIEF)) + '</div>', "ge-dicht"),

    folie("Spontanurteil", kopfzeile("Erarbeitung, Spontanurteil", 3, "alle"), "Chance oder Risiko?", R.FRAGE +
          auftrag(1, "<b>Beurteile</b> spontan: Würdest du am Ätna Landwirtschaft betreiben? Setze ein Kreuz.", "●●○ E") + linie("runde1")),

    folie("Partnerpuzzle", kopfzeile("Erarbeitung", 4, "alle"), "Partnerpuzzle",
          R.zwei('<p style="margin:0 0 10px;font-size:26px"><b>Du bist A oder B.</b></p><div class="ae-puzzle" aria-hidden="true"><span>A</span><span class="rot">B</span><span class="rot">B</span><span>A</span></div>'
                 '<p style="margin:14px 0 0;font-size:22px">A + A: <b>Chancen</b><br>M1 bis M4<br>B + B: <b>Risiken</b><br>M4 bis M7</p>',
                 '<div data-haken="eins">' + "".join('<button type="button" class="ub-haken ae-schritt"><small>%d · %s</small>%s <span class="pr-niveau">%s</span></button>' % (i + 1, w, t, n) for i, (w, t, n) in enumerate((
                     ("Allein, dann mit deinem Partner (A + A oder B + B)", "<b>Analysiere</b> dein Material. Notiere Chancen (A) oder Risiken (B) in Stichpunkten in deiner Spalte der Tabelle.", "●●○ E"),
                     ("In der Vierergruppe", "<b>Vergleicht</b> eure Ergebnisse. Ergänzt die zweite Spalte der Tabelle.", "●●○ E"),
                     ("Allein", "<b>Beurteile:</b> Chance oder Risiko? Setze dein Kreuz auf der Positionslinie und begründe es mit 2 Argumenten aus der Tabelle.", "●●● F")))) + '</div>', "250px minmax(0,1fr)")),

    folie("Arbeitsphase", kopfzeile("Erarbeitung", 15, "allein, zu zweit, Gruppe"), "Arbeitsphase",
          '<p class="pr-gross"><b>Bearbeite</b> jetzt das Arbeitsblatt.</p>' + R.zwei('<div data-haken="eins">' + "".join('<button type="button" class="ub-haken ae-schritt"><b>%s</b><small>%s</small></button>' % x for x in (
              ("Allein", "Lies das Material und markiere Schlüsselwörter. Notiere Stichpunkte."),
              ("Mit deinem Partner", "Tauscht euch über eure Stichpunkte aus. Notiert Punkte, die euch noch fehlen."),
              ("In der Vierergruppe", "Stellt eure Ergebnisse vor und diskutiert. Ergänzt, was fehlt."))) + '</div><p class="pr-tipp">Du darfst dir das Material vorlesen lassen.</p>',
              R.foto("aetna-weinberg", "Ein Weinberg auf Sizilien, dahinter ein Berg.") + R.nachweis("aetna-weinberg"), "minmax(0,1fr) 400px")),

    folie("Sicherung", kopfzeile("Sicherung", 10, "alle"), "Chancen und Risiken", R.FRAGE + '<div class="ae-spalten" data-sammeln>' + "".join(
        '<div class="ub-spalte" data-tipps="%s"><h3>%s</h3><div class="ub-punkte"></div><p class="ub-eingabe"><input type="text" aria-label="Stichpunkt zu %s" placeholder="Stichpunkt eintippen"><button type="button" class="ub-plus" aria-label="%s hinzufügen">+</button></p><button type="button" class="knopf ub-tipp">Lösungsvorschlag</button></div>'
        % (R.daten(t), h, n, n1) for h, n, n1, t in (("Chancen und Potenziale", "Chancen", "Chance", CHANCEN), ("Risiken und Gefahren", "Risiken", "Risiko", RISIKEN))) + '</div>', "ge-dicht"),

    folie("Urteil", kopfzeile("Transfer, Urteil", 10, "alle"), "Begründetes Urteil", R.FRAGE +
          auftrag(1, "<b>Beurteile</b> jetzt mit deinen Ergebnissen: Chance oder Risiko? Setze ein neues Kreuz.", "●●● F") + linie("runde2", True) +
          '<p class="pr-hilfe"><b>Satzbausteine:</b> Ich sehe die Landwirtschaft am Ätna eher als Chance / Risiko, weil … · Das wichtigste Argument ist … · Zwar …, aber …</p>', "ge-dicht"),

    folie("Selbsteinschätzung", kopfzeile("Reflexion", 2, "allein"), "Ich kann …", '<p class="pr-tipp">Tippe an, wie sicher du dich fühlst. Das ist nur für dich.</p>' + selbst((
        "Ich kann die Lage des Ätna auf der Karte <b>beschreiben</b>.", "Ich kann Chancen und Risiken der Landwirtschaft am Ätna <b>nennen</b>.", "Ich kann <b>beurteilen</b>, ob Landwirtschaft am Ätna eher Chance oder Risiko ist."))),

    folie("Feedback", kopfzeile("Reflexion", 5, "alle"), "Welches Schaf bist du?", '<div data-zaehlen="zahl">' + R.zwei(
        '<div class="ae-schafe ub-raster-3">' + "".join('<div><button type="button" class="ub-zahl" aria-label="Bild %d wählen">%s<span class="ae-nr">%d</span><span class="ub-anz"></span></button></div>' % (i + 1, R.FOTOS.img("schaf-%d" % (i + 1), t), i + 1) for i, t in enumerate(SCHAFE)) + '</div>',
        auftrag("→", "<b>Ordne</b> dich einem Bild zu und <b>begründe</b> deine Entscheidung.", "●○○ D") + '<div class="ub-knoepfe"><button type="button" class="knopf ub-rueck">Rückgängig</button><button type="button" class="knopf ub-neu">Zähler leeren</button></div>' +
        '<p class="pr-nachweis ge-fest ae-dicht-nw">%s</p>' % ("Fotos (Ausschnitte, CC BY 2.0, Flickr): " + ", ".join('%d <a href="%s" rel="noopener">%s</a>' % (i, R.FOTOS.daten["schaf-%d" % i]["seite"], e(R.FOTOS.daten["schaf-%d" % i]["urheber"])) for i in range(1, 10))), "720px minmax(0,1fr)") + '</div>', "ge-dicht"),

    folie("Ausblick", kopfzeile("Ausblick", 0, "alle"), "Urlaub am Ätna?",
          R.zwei('<p class="pr-gross">Würdet ihr Urlaub am Ätna machen?</p><p class="pr-gross pr-sonne">In der nächsten Stunde <b>beurteilt</b> ihr den Tourismus am Ätna.</p>',
                 R.foto("aetna-nacht", "Der Ätna bricht nachts aus. Glühende Lava leuchtet am Gipfel.") + R.nachweis("aetna-nacht"), "minmax(0,1fr) 560px"), "pr-dunkel"),
]

R.zeige("aetna-landwirtschaft", "Leben am Ätna: Landwirtschaft (Geo 7)", "Präsentation Geografie Klasse 7: Den Ätna auf der Karte finden und beurteilen, ob Landwirtschaft am Vulkan eher Chance oder Risiko ist.", FOLIEN, STIL)
