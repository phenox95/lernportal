#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Fotosynthese 2, Licht und Kohlenstoffdioxid. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

STIL = """
.f2-halle { position: relative; height: 500px; margin-top: 4px; }
.f2-halle img { position: absolute; top: 0; height: 330px; object-fit: cover; }
.f2-halle img:first-child { left: 0; width: 640px; }
.f2-halle img:nth-child(2) { left: 660px; width: 460px; }
.f2-saetze { position: absolute; left: 0; right: 0; bottom: 0; height: 154px; }
.f2-vier { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 16px 40px; }
.pr-folie[data-einfach] .f2-saetze .pr-schritt { display: none; max-width: none; margin: 0; padding: 0; border: 0; font-size: 27px; line-height: 1.35; color: #fff; }
.pr-folie[data-einfach] .f2-saetze .pr-schritt.an { display: block; }
.f2-dia { display: block; width: 100%; height: auto; }
.f2-je { margin: 0 0 14px; font-size: 28px; font-weight: 700; line-height: 1.35; }
.f2-gl { margin: 0 0 16px; padding: 10px 18px; background: var(--color-paper-2); font-size: 23px; }
.f2-satz { margin: 10px 0; font-size: 24px; line-height: 1.7; }
.f2-ab a { font-weight: 700; }
html.lp-lesen-schmal .pr-folie .f2-halle { height: auto !important; }
html.lp-lesen-schmal .pr-folie .f2-halle img { position: static !important; width: 100% !important; height: 200px !important; margin-bottom: 8px; }
html.lp-lesen-schmal .pr-folie .f2-saetze { position: static !important; }
"""
A4 = ("Hypothese: Je heller die Lampe, desto mehr Gasbläschen, weil die Pflanze mehr Lichtenergie für die Fotosynthese hat. Auch andere Hypothesen gelten, wenn sie begründet sind.",
      "Verändert: die Lichtstärke (Helligkeit der Lampe). Gezählt: die Gasbläschen pro Minute.",
      "Je mehr Licht, desto mehr Gasbläschen, zum Beispiel von 1 000 bis 16 000 Lux von 0 auf 12. Bei 200 und 1 000 Lux: keine Bläschen. Ab 24 000 Lux kaum noch mehr. Vergleiche mit deiner Hypothese: stimmt oder stimmt nicht.",
      "Bei der Fotosynthese entsteht Sauerstoff (Wortgleichung). Die Gasbläschen sind Sauerstoff. Je mehr Sauerstoff entsteht, desto mehr Fotosynthese läuft ab. Man kann die Bläschen zählen und so die Fotosyntheserate vergleichen.")
B4 = ("Hypothese: Je mehr Kohlenstoffdioxid im Wasser, desto mehr Gasbläschen, weil Kohlenstoffdioxid ein Ausgangsstoff ist. Andere Hypothesen gelten, wenn sie begründet sind.",
      "Verändert: der Kohlenstoffdioxid-Gehalt des Wassers. Gleich bleiben: die Lampe (Helligkeit) und das Stück Wasserpest.",
      "Je mehr Kohlenstoffdioxid, desto mehr Gasbläschen (0, 6, 12). Vergleiche mit deiner Hypothese: stimmt oder stimmt nicht.",
      "Kohlenstoffdioxid ist ein Ausgangsstoff und steht vor dem Pfeil. Abgekochtes Wasser enthält fast keines. Ohne Kohlenstoffdioxid läuft keine Fotosynthese ab, es entsteht kein Sauerstoff, also keine Gasbläschen.")


def aufgaben(liste, loesungen):
    return '<div class="f2-vier ub-voll" data-einzeln>' + "".join('<div>%s%s</div>' % (auftrag(n, t, s), R.kurz(l)) for (n, t, s), l in zip(liste, loesungen)) + '</div>'


def licht():
    """Diagramm M2: Gasbläschen je Minute gegen Lichtstärke. Werte wie auf dem Arbeitsblatt"""
    w = ((200, 0), (1000, 0), (4000, 4), (8000, 8), (16000, 12), (24000, 13), (32000, 13))
    x, y = lambda v: 90 + v / 32000 * 560, lambda v: 400 - v * 26
    p = [(x(a), y(b)) for a, b in w]
    return ('<svg class="f2-dia" viewBox="0 0 700 490" role="img" aria-label="Liniendiagramm: Gasbläschen pro Minute bei steigender Lichtstärke. 200 und 1 000 Lux: 0. 4 000 Lux: 4. 8 000 Lux: 8. 16 000 Lux: 12. 24 000 und 32 000 Lux: 13."><g font-family="Andika, sans-serif" font-size="20" fill="#1b241d">'
            + "".join('<path d="M90 %d H660" stroke="#c9d0bf"/><text x="78" y="%d" text-anchor="end">%d</text>' % (y(v), y(v) + 7, v) for v in range(0, 15, 2))
            + "".join('<path d="M%d 400 v8" stroke="#1b241d"/><text x="%d" y="432" text-anchor="middle">%s</text>' % (x(v), x(v), format(v, ",").replace(",", " ")) for v in range(0, 32001, 8000))
            + '<path d="M90 30 V400 H660" fill="none" stroke="#1b241d" stroke-width="2"/><text x="375" y="470" text-anchor="middle" font-weight="700">Lichtstärke in Lux</text><text transform="translate(28 215) rotate(-90)" text-anchor="middle" font-weight="700">Gasbläschen pro Minute</text>'
            + '<path d="M%s L%.1f 400 L%.1f 400Z" fill="#F2B21B" opacity=".28"/><path d="M%s" fill="none" stroke="#1F6A19" stroke-width="5" stroke-linejoin="round"/>' % (" L".join("%.1f %.1f" % q for q in p), p[-1][0], p[0][0], " L".join("%.1f %.1f" % q for q in p))
            + "".join('<circle cx="%.1f" cy="%.1f" r="8" fill="#fff" stroke="#1F6A19" stroke-width="4"/>%s' % (a, b, '<text x="%.1f" y="%.1f" text-anchor="middle" font-weight="700" font-size="23">%d</text>' % (a, b - 18, v[1]) if v[1] else "") for (a, b), v in zip(p, w))
            + '</g></svg>')


def gas():
    """Diagramm M4: drei Schritte mit steigendem Kohlenstoffdioxid-Gehalt"""
    w = (("Schritt 1", "abgekochtes Wasser", 0), ("Schritt 2", "zur Hälfte ersetzt", 6), ("Schritt 3", "ganz CO₂-reich", 12))
    y = lambda v: 390 - v * 26  # noqa: E731
    return ('<svg class="f2-dia" viewBox="0 0 700 490" role="img" aria-label="Säulendiagramm: Gasbläschen pro Minute. Schritt 1, abgekochtes Wasser: 0. Schritt 2, zur Hälfte Kohlenstoffdioxid-reiches Wasser: 6. Schritt 3, ganz Kohlenstoffdioxid-reiches Wasser: 12."><g font-family="Andika, sans-serif" font-size="20" fill="#1b241d">'
            + "".join('<path d="M90 %d H660" stroke="#c9d0bf"/><text x="78" y="%d" text-anchor="end">%d</text>' % (y(v), y(v) + 7, v) for v in range(0, 15, 2))
            + "".join('<rect x="%d" y="%d" width="120" height="%d" fill="#1F6A19"/><text x="%d" y="%d" text-anchor="middle" font-size="30" font-weight="700">%d</text><text x="%d" y="424" text-anchor="middle" font-weight="700">%s</text><text x="%d" y="452" text-anchor="middle">%s</text>' % (125 + i * 190, y(v), v * 26, 185 + i * 190, y(v) - 12, v, 185 + i * 190, a, 185 + i * 190, b) for i, (a, b, v) in enumerate(w))
            + '<path d="M90 26 V390 H660" fill="none" stroke="#1b241d" stroke-width="2"/><text transform="translate(28 210) rotate(-90)" text-anchor="middle" font-weight="700">Gasbläschen pro Minute</text></g></svg>')


def ergebnis(name, partner, dia, satz, dazu, quelle):
    return folie(name, kopfzeile("Sicherung, " + partner, 0, "alle"), name, R.zwei(R.weiss(dia, quelle), '<div class="pr-schritt" data-s="1"><p class="f2-je">%s</p></div><div class="pr-schritt" data-s="2"><p>%s</p></div>' % (satz, dazu), "650px minmax(0,1fr)"), "ge-dicht", "data-aufbau data-einfach")


FOLIEN = [
    titel(R.PHASE, "Was braucht die Pflanze?", "Fotosynthese, Teil 2", R.FOTOS.figur("tomaten", "Rote und grüne Tomaten an einer Pflanze im Gewächshaus", "Tomaten im Gewächshaus.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, schriftlich"), "Die Wortgleichung", '<div data-ablegen>' + auftrag(1, "<b>Ergänze</b> die Wortgleichung der Fotosynthese.", "●○○ D–E") + R.gleichung(("{Kohlenstoffdioxid|Wasser}", "+", "{Wasser|Kohlenstoffdioxid}", "→", "{Traubenzucker}", "+", "Sauerstoff")) + R.gleichung(("mit", "{Lichtenergie}")) +
          R.vorrat("Lichtenergie", "Wasser", "Chloroplast", "Traubenzucker", "Kohlenstoffdioxid") + R.knoepfe(True) + '</div><div style="height:16px"></div>' + auftrag(2, "<b>Nenne</b> den Ort in der Pflanzenzelle, an dem die Fotosynthese abläuft.", "●○○ D–E") + R.kurz("<b>Chloroplast.</b> Über dem Pfeil steht die Lichtenergie: mit Lichtenergie, im Chloroplast."), "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 0, "alle, Arbeitsblatt Seite 1"), "Tomaten im Dezember", '<div class="f2-halle">%s%s<div class="f2-saetze">%s</div></div><p class="pr-tipp" style="margin:10px 0 0">Notiere, was dir auffällt oder was dich überrascht.</p>' % (
        R.FOTOS.img("tomaten", "Tomaten an der Pflanze im Gewächshaus"), R.FOTOS.img("pflanzenlampen", "Pflanzen unter starken pinken Lampen in einem Raum ohne Tageslicht"),
        "".join('<p class="pr-schritt" data-s="%d">%s</p>' % (i + 1, s) for i, s in enumerate(("Dezember. Draußen ist es kalt und dunkel.", "In der Halle wachsen Tomaten.", "Über den Pflanzen hängen starke Lampen.", "Durch Rohre strömt ein Gas in die Halle.")))) + R.nachweis("tomaten", "pflanzenlampen"), "ge-dicht pr-dunkel", "data-aufbau data-einfach"),

    fragenfeld(0, ["Was fällt euch auf?", "Was überrascht euch?", "Was wollt ihr herausfinden?", "Welche Frage stellt sich euch?"]),

    folie("Ablauf", kopfzeile("Erarbeitung", 13, "zu zweit"), "So arbeitet ihr", R.zwei('<div class="f2-ab"><p class="pr-hilfe"><b>Partner A:</b> Licht<br><a href="../arbeitsblatt-a.pdf" target="_blank" rel="noopener">Arbeitsblatt A öffnen</a></p><p class="pr-hilfe" style="margin-top:14px"><b>Partner B:</b> Kohlenstoffdioxid<br><a href="../arbeitsblatt-b.pdf" target="_blank" rel="noopener">Arbeitsblatt B öffnen</a></p></div>',
          R.haken(("Hypothese aufstellen", "Material lesen und auswerten", "Ergebnis dem Partner erklären", "Merksatz und Exit-Ticket")) + '<p class="pr-tipp" style="margin-top:14px">Du darfst dir das Material vorlesen lassen.</p>', "minmax(0,1fr) minmax(0,1fr)"), "ge-dicht"),

    folie("Aufgaben A und B", kopfzeile("Erarbeitung", 0, "Arbeitsblatt A und B"), "Eure Aufgaben", R.reiter((
        ("Partner A: Licht", '<p class="pr-tipp" style="margin:0 0 8px">Hypothese zuerst, dann M1 lesen. Zusatz (●●●): ZA1 und ZA2 auf dem Arbeitsblatt.</p>' + aufgaben((
            ("A1", "<b>Stelle</b> eine Hypothese <b>auf</b>: Wie verändert sich die Zahl der Gasbläschen, wenn die Lampe heller leuchtet?", "●●○ E"), ("A2", "Lies M1. <b>Nenne</b> danach: Was verändert die Forscherin? Was zählt sie?", "●○○ D–E"),
            ("A3", "<b>Beschreibe</b> mit M2 den Zusammenhang zwischen Lichtstärke und Gasbläschen. Nutze „Je …, desto …“.", "●●○ E"), ("A4", "<b>Erkläre</b> mit der Wortgleichung, warum die Gasbläschen ein Maß für die Fotosynthese sind.", "●●○ E")), A4)),
        ("Partner B: Kohlenstoffdioxid", '<p class="pr-tipp" style="margin:0 0 8px">Decke M4 ab, bis du B1 geschrieben hast. Zusatz (●●●): ZB1 auf dem Arbeitsblatt.</p>' + aufgaben((
            ("B1", "<b>Stelle</b> eine Hypothese <b>auf</b>: Wie verändert sich die Zahl der Gasbläschen von Schritt 1 zu Schritt 3?", "●●○ E"), ("B2", "Lies M3. <b>Nenne</b> danach: Was verändert die Forscherin? Was bleibt gleich?", "●○○ D–E"),
            ("B3", "<b>Beschreibe</b> mit M4 den Zusammenhang zwischen Kohlenstoffdioxid und Gasbläschen. Nutze „Je …, desto …“.", "●●○ E"), ("B4", "<b>Erkläre</b> mit der Wortgleichung, warum im abgekochten Wasser keine Gasbläschen entstehen.", "●●○ E")), B4)))), "ge-dicht"),

    folie("Versuchsaufbauten", kopfzeile("Erarbeitung, Hilfe zu M1 und M3", 0, ""), "Die beiden Versuche", R.zwei(R.weiss(bild("bilder/aufbau-licht.webp", 700, 365, "Versuch zum Licht: Lampe, Hitzefilter und Becherglas mit Wasserpest. Der Abstand zur Lampe wird verändert."), "Versuchsaufbau nach Schulbuch S. 31, eigene Darstellung") + '<p><b>M1</b> Versuch zum Licht (Partner A)</p>',
          R.weiss(bild("bilder/aufbau-co2.webp", 800, 385, "Versuch zum Kohlenstoffdioxid: drei Bechergläser mit Wasserpest unter einer Lampe. Das Wasser enthält immer mehr Kohlenstoffdioxid."), "Versuchsaufbau nach Schulbuch S. 31, eigene Darstellung") + '<p><b>M3</b> Versuch zum Kohlenstoffdioxid (Partner B)</p>', "minmax(0,1fr) minmax(0,1fr)"), "ge-dicht"),

    ergebnis("Ergebnis: Licht", "Partner A", licht(), "Je mehr Licht, desto mehr Gasbläschen.", "Ab etwa 16 000 Lux gibt es kaum noch mehr: Ein anderer Faktor begrenzt, zum Beispiel Kohlenstoffdioxid.", "Messwerte nach Schulbuch S. 31"),
    ergebnis("Ergebnis: Kohlenstoffdioxid", "Partner B", gas(), "Je mehr Kohlenstoffdioxid, desto mehr Gasbläschen.", "Ohne Kohlenstoffdioxid: keine Fotosynthese, kein Sauerstoff, keine Bläschen.", "Beispielwerte für den Unterricht, keine echten Messwerte"),

    folie("Austausch", kopfzeile("Sicherung", 3, "zu zweit, Arbeitsblatt Seite 6"), "Tauscht euch aus", '<p class="pr-tipp" style="margin:0 0 10px">Je 3 Minuten. Partner A erklärt zuerst, dann Partner B.</p>' + auftrag(1, "<b>Ergänzt</b> gemeinsam die Sätze.", "●●○ E") +
          '<p class="f2-satz"><b>Partner A:</b> Je mehr %s, desto mehr %s.</p><p class="f2-satz"><b>Partner B:</b> Je mehr %s, desto mehr %s.</p><p class="f2-satz">Für die Fotosynthese braucht die Pflanze %s, %s und Wasser.</p>' % tuple(R.luecke("Lücke %d" % (i + 1), b) for i, b in enumerate((200, 200, 260, 200, 200, 260))) +
          R.kurz("Je mehr Licht, desto mehr Gasbläschen (Fotosynthese). Je mehr Kohlenstoffdioxid, desto mehr Gasbläschen (Fotosynthese). Die Pflanze braucht Licht, Kohlenstoffdioxid und Wasser.") + '<div style="height:12px"></div>' + auftrag(2, "<b>Erkläre</b> den Namen „Fotosynthese“ mit den Wortteilen: phos = Licht, synthesis = Aufbau.", "●●○ E") + R.kurz("Foto = Licht, Synthese = Aufbau. Die Pflanze baut mithilfe von Licht Stoffe auf (Traubenzucker)."), "ge-dicht"),

    R.merksatz(0, "alle", "Die Fotosyntheserate sagt, wie viel Fotosynthese in einer Minute abläuft. Sie ist hoch, wenn genug {Licht|Kohlenstoffdioxid} und genug {Kohlenstoffdioxid|Licht} da sind. Ohne {Licht|Kohlenstoffdioxid} oder ohne {Kohlenstoffdioxid|Licht} läuft keine Fotosynthese ab.", ("Licht", "Kohlenstoffdioxid", "Licht", "Kohlenstoffdioxid"), titel_="Tafelbild und Merksatz", vorn=R.FRAGE + '<p class="f2-gl"><b>Kohlenstoffdioxid + Wasser → Traubenzucker + Sauerstoff</b><br>mit Lichtenergie, im Chloroplast</p>', aufgabe="<b>Ergänze</b> den Merksatz.", niveau="●○○ D–E"),

    folie("Exit-Ticket", kopfzeile("Reflexion", 5, "allein"), "Exit-Ticket", R.FRAGE + auftrag(4, "<b>Erkläre</b> mit der Wortgleichung, warum die Gärtnerei im Winter Lampen und Kohlenstoffdioxid einsetzt.", "●●○ E") + '<p class="pr-hilfe"><b>Tipp:</b> Die Lampen liefern … Das Gas ist … Beides wird für … gebraucht.</p>' +
          R.kurz("Die Lampen liefern Licht. Das Gas ist Kohlenstoffdioxid. Beides braucht die Pflanze für die Fotosynthese (Wortgleichung). Im Winter ist wenig Licht da und die Halle hat wenig Kohlenstoffdioxid. So entsteht mehr Traubenzucker, die Pflanzen wachsen schneller und bilden mehr Tomaten."), "ge-dicht"),

    folie("Zusatz", kopfzeile("Vertiefung", 0, "für Schnelle"), "Zusatz für Schnelle", auftrag("Z1", "<b>Beurteile</b>, ob die Gärtnerei nur die Lampen verstärken sollte, wenn zu wenig Kohlenstoffdioxid vorhanden ist. Nutze M2.", "●●● F") +
          R.kurz("Das bringt wenig. Wenn Kohlenstoffdioxid fehlt, kann die Pflanze das zusätzliche Licht nicht nutzen. Das zeigt M2: Ab etwa 16 000 Lux steigt die Rate kaum noch, wenn ein anderer Faktor begrenzt.") + '<div style="height:16px"></div>' + auftrag("Z2", "<b>Plane</b> einen Versuch, der prüft, ob die Temperatur die Fotosynthese beeinflusst. Nenne, was gleich bleiben muss.", "●●● F") +
          R.kurz("Wasserpest in mehreren Bechergläsern mit unterschiedlicher Wassertemperatur, zum Beispiel kalt, lauwarm, warm. Gleich bleiben: Lampe, Stängel, Kohlenstoffdioxid-Gehalt. Gemessen werden die Gasbläschen pro Minute."), "ge-dicht"),

    R.ich_kann(2, ["Ich kann die Wortgleichung der Fotosynthese <b>angeben</b>.", "Ich kann den Zusammenhang zwischen Licht oder Kohlenstoffdioxid und Gasbläschen mit „Je …, desto …“ <b>beschreiben</b>.", "Ich kann <b>erklären</b>, warum Gasbläschen ein Maß für die Fotosynthese sind.", "Ich kann <b>begründen</b>, warum eine Gärtnerei im Winter Lampen und Kohlenstoffdioxid einsetzt."]),
]

R.zeige("fotosynthese-2", "Fotosynthese 2: Was braucht die Pflanze? (Bio 7)", "Präsentation Biologie Klasse 7: Wie Licht und Kohlenstoffdioxid die Fotosynthese der Wasserpest beeinflussen.", FOLIEN, STIL)
