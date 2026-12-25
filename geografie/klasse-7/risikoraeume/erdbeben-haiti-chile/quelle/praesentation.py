#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 7, Risikoräume, Erdbeben Stunde 6 „Haiti und Chile 2010“. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, fragenfeld, kopfzeile, selbst, titel  # noqa: E402

STIL = """
.hc-foto { height: 250px; overflow: hidden; }
.hc-foto img { display: block; width: 100%; height: 250px; object-fit: cover; }
.hc-felder { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 24px; }
.hc-felder h3 { margin: 0 0 6px; font-size: 24px; }
.hc-felder .ub-ziel { display: block; min-height: 172px; padding: 8px; }
.hc-felder .ub-ziel .ub-karte { display: block; width: 100%; margin: 0 0 6px; }
.hc-ordnen .ub-karte { min-height: 42px; padding: 4px 12px; font-size: 18px; }
.hc-satz { margin: 0 0 20px; font-size: 32px; line-height: 1.7; color: var(--color-ink); }
"""
KARTEN = (("h", "Das Beben lag nur etwa 25 km von der Hauptstadt entfernt."), ("c", "Strenge Bauvorschriften für erdbebensichere Häuser."), ("h", "Viele Häuser waren ohne Erdbebenschutz gebaut."), ("c", "Regelmäßige Übungen und Notfallpläne."),
          ("c", "Mehr Geld für Rettung und Wiederaufbau."), ("h", "Wenig Geld für Rettung und Krankenhäuser."), ("h", "Haiti ist eines der ärmsten Länder der Welt."), ("c", "Starke Beben sind häufig, das Land hat daraus gelernt."))


def beben(s, foto, alt, ort, staerke, tote, quelle):
    return ('<div class="pr-schritt" data-s="%d"><div class="hc-foto">%s</div><div class="ri-meldung"><p class="ri-ort">%s</p><p class="ri-zahl">Stärke %s</p><p>%s</p><small>%s</small></div></div>' % (s, R.FOTOS.img(foto, alt), ort, staerke, tote, quelle))


FOLIEN = [
    titel(R.PHASE, "Haiti und Chile 2010", "Erdbeben, Stunde 6", R.FOTOS.figur("haiti-hang", "Häuser und Hütten dicht an einem Hang in Port-au-Prince. Viele sind beschädigt.", "Port-au-Prince, Haiti.", "pr-titel-foto")).replace("<h1>", '<h1 style="font-size:84px">'),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, schriftlich"), "Rückblick auf die Konferenz", auftrag("a", "<b>Nenne</b> eine Maßnahme der Konferenz, die für Tokio besonders wichtig ist.", "●○○ D") +
          auftrag("b", "<b>Begründe</b>, warum du diese Maßnahme gewählt hast.", "●●○ E") + R.schreib("Antwort", "Antwort", 130) + R.VORLESEN),

    folie("Impuls", kopfzeile("Impuls", 3, "alle"), "Zwei Beben im Jahr 2010", '<div class="pr-halb">' +
          beben(1, "haiti-haus", "Ein eingestürztes Betongebäude in Haiti.", "12. Januar 2010 · Haiti", "7,0", "Tote: etwa 220 000 (Schätzungen schwanken).", "Quellen: USGS (Stärke), Berichte und Schätzungen 2010") +
          beben(2, "chile-hochhaus", "Ein Hochhaus in Chile nach dem Beben. Es steht noch.", "27. Februar 2010 · Chile", "8,8", "Tote: etwa 500.", "Quellen: USGS (Stärke), Berichte 2010 (Zahlen gerundet)") + '</div>' + R.nachweis("haiti-haus", "Hochhaus in Temuco, Chile. " + R.FOTOS.nachweis("chile-hochhaus")), "pr-dunkel ge-dicht", "data-aufbau data-einfach"),

    fragenfeld(4, R.IMPULSE),

    folie("Ursachen", kopfzeile("Erarbeitung 1", 10, "zu zweit"), "Was erklärt den Unterschied?", '<div data-ablegen class="hc-ordnen">' + auftrag(1, "<b>Ordne</b> die acht Karten dem passenden Feld zu. Ziehe die Karte oder tippe sie an.", "●○○ D–E") +
          '<div class="ub-vorrat">' + "".join(R.karte(t, w) for w, t in KARTEN) + '</div><div class="hc-felder"><div><h3>Das erhöhte den Schaden in Haiti</h3>' + R.ziel("h", "Feld Haiti", viele=True) +
          '</div><div><h3>Das verringerte den Schaden in Chile</h3>' + R.ziel("c", "Feld Chile", viele=True) + '</div></div>' + R.knoepfe() + '</div>', "ge-dicht"),

    folie("Erklären", kopfzeile("Erarbeitung 2", 8, "zu zweit"), "Warum so viele Tote?", R.zwei(auftrag("a", "<b>Nenne</b> drei Gründe aus den Karten, warum der Schaden in Haiti so groß war.", "●●○ E") +
          auftrag("b", "<b>Erkläre</b>, warum ein schwächeres Beben mehr Menschen töten kann als ein stärkeres.", "●●● F") + auftrag("+", "<b>Fertig?</b> <b>Beurteile</b>, welche Maßnahme aus der Konferenz Haiti am meisten helfen würde.", "●●● F") +
          '<p class="pr-hilfe"><b>Satzbausteine:</b> Der Schaden war groß, weil … · Deshalb waren viele Häuser … · Chile war besser vorbereitet, denn …</p>',
          R.foto("haiti-zelte", "Viele Zelte aus Tüchern und Planen in Port-au-Prince. Dort leben Menschen nach dem Beben.") + '<p class="pr-tipp">Notunterkünfte in Port-au-Prince, Haiti, Januar 2010</p>' + R.nachweis("haiti-zelte"), "minmax(0,1fr) 430px"), "ge-dicht"),

    folie("Merksatz", kopfzeile("Sicherung", 5, "allein, dann alle"), "Merksatz", auftrag("→", "<b>Ergänze</b> den Satz:", "●●○ E") +
          '<p class="hc-satz">Wie groß der Schaden bei einem Erdbeben ist, hängt nicht nur von der %s des Bebens ab, sondern auch von der %s der Häuser, der %s der Menschen und dem %s für Hilfe.</p>' % tuple(R.luecke("Lücke %d" % i, b) for i, b in ((1, 170), (2, 190), (3, 230), (4, 150))) +
          R.kurz("Wie groß der Schaden bei einem Erdbeben ist, hängt nicht nur von der <b>Stärke</b> des Bebens ab, sondern auch von der <b>Bauweise</b> der Häuser, der <b>Vorbereitung</b> der Menschen und dem <b>Geld</b> für Hilfe.", "Merksatz zeigen")),

    folie("Transfer", kopfzeile("Transfer, Abschluss Tokio", 8, "allein, dann alle"), "Wie gut ist Tokio vorbereitet?", R.zwei(auftrag("a", "<b>Nenne</b> für Tokio je ein Beispiel zu Bauweise, Vorbereitung und Geld. Nutze die Ergebnisse der Konferenz.", "●●○ E") +
          auftrag("b", "<b>Beurteile</b>, ob Tokio eher wie Chile oder eher wie Haiti vorbereitet ist. <b>Begründe</b> dein Urteil.", "●●● F") + R.schreib("Antwort", "Antwort", 130) + '<div style="height:14px"></div>' +
          auftrag("+", "<b>Fertig?</b> <b>Entwickle</b> einen Vorschlag, was Tokio noch verbessern sollte.", "●●● G"),
          R.foto("tokio-tag", "Tokio am Tag: Hochhäuser und Wohnhäuser bis zum Horizont.") + R.nachweis("tokio-tag"), "minmax(0,1fr) 420px"), "ge-dicht"),

    folie("Selbsteinschätzung", kopfzeile("Reflexion, Abschluss", 4, "allein"), "Was kann ich jetzt?", selbst(("Ich kann <b>erklären</b>, warum ein schwächeres Beben mehr Schaden anrichten kann.", "Ich kann <b>nennen</b>, was den Schaden bei einem Erdbeben verringert.", "Ich kann <b>beurteilen</b>, wie gut ein Ort auf Erdbeben vorbereitet ist.")) +
          '<div style="height:18px"></div>' + auftrag("→", "<b>Schreibe</b> einen Satz: Nach dieser Reihe denke ich über Erdbeben …", "●○○ D") + R.schreib("Exit-Ticket", "Hier schreiben", 90), "ge-dicht"),
]

R.zeige("erdbeben-haiti-chile", "Haiti und Chile 2010 (Geo 7)", "Präsentation Geografie Klasse 7: Zwei Erdbeben vergleichen und erklären, wovon der Schaden abhängt.", FOLIEN, STIL)
