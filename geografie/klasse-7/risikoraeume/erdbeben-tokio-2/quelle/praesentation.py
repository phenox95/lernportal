#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Geo 7, Risikoräume, Erdbeben Stunde 5 „Die Erdbebenkonferenz“. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, folie, kopfzeile, selbst, titel  # noqa: E402

STIL = """
.to-liste { margin: 0; padding: 0 0 0 34px; font-size: 25px; line-height: 1.4; }
.to-liste li { margin: 0 0 8px; }
.to-runden { display: -webkit-flex; display: flex; margin: 24px 0 0; padding: 0; list-style: none; }
.to-runden li { -webkit-flex: 1; flex: 1; margin-right: 16px; padding: 16px 20px; border-top: 5px solid var(--color-accent); background: var(--color-paper-2); font-size: 23px; line-height: 1.3; }
.to-runden b { display: block; font: 600 28px/1.2 var(--font-display, serif); color: var(--color-ink); }
.to-haken { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 0 36px; margin: 12px 0 22px; }
.to-felder { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 24px; }
.to-felder h3 { margin: 0 0 8px; font-size: 26px; }
.to-felder .ub-ziel { display: block; min-height: 190px; padding: 10px; }
.to-felder .ub-ziel .ub-karte { margin: 0 8px 8px 0; }
"""
ROLLEN = ("Geologen", "Seismologen", "Bauingenieure", "Stadtverwaltung", "Caritas International", "Bürgerinitiative")
MASSNAHMEN = ("Frühwarnsystem", "Evakuierung", "Erdbebensichere Häuser", "Notunterkünfte", "Notfallpläne und Übungen", "Hilfe beim Umzug", "Medizinische Hilfe")
liste = lambda punkte: '<ol class="to-liste">%s</ol>' % "".join("<li>%s</li>" % p for p in punkte)

FOLIEN = [
    titel(R.PHASE, "Die Erdbeben\xadkonferenz", "Erdbeben, Stunde 5", R.FOTOS.figur("tokio-meer", "Blick über Tokio: Häuser bis zum Horizont.", "", "pr-titel-foto")).replace("<h1>", '<h1 style="font-size:84px">'),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, schriftlich"), "Eure Rolle", "".join(
        auftrag(n, t + R.luecke(f, b), v) for n, t, f, b, v in (("a", "<b>Nenne</b> deine Rolle.<br>", "Rolle", 560, "●○○ D"), ("b", "<b>Nenne</b> deine Forderung.<br>", "Forderung", 860, "●○○ D"), ("c", "<b>Nenne</b> ein Argument für deine Forderung.<br>", "Argument", 860, "●●○ E"))) + R.VORLESEN),

    folie("Aufbau", kopfzeile("Erarbeitung, Konferenz", 2, "alle"), "Die Konferenz beginnt", '<div class="pr-halb"><div class="ge-text"><h3>Raum einrichten</h3>' +
          liste(("Stuhlkreis bilden.", "Namensschilder aufstellen.", "Spielende sitzen in der Mitte.", "Beobachter sitzen dahinter.")) + '</div><div><h3 style="margin:0 0 8px;font-size:26px">Der Gouverneur lädt ein</h3><p class="pr-gross">Wie schützen wir Tokio vor dem nächsten starken Beben?</p></div></div>'
          '<ol class="to-runden">' + "".join("<li><b>%s</b>%s</li>" % x for x in (("Runde 1 · Statements", "8 Min."), ("Runde 2 · Diskussion", "9 Min."), ("Runde 3 · Priorisieren", "5 Min."))) + '</ol>'),

    folie("Runde 1", kopfzeile("Erarbeitung, Rollenspiel", 8, "Rollenspiel"), "Runde 1: Statements",
          auftrag("→", "<b>Hake</b> ab, wenn die Rolle gesprochen hat. Jede Rolle hat höchstens 1 Minute.", "●○○ D") + '<div class="to-haken" data-haken>' +
          "".join('<button type="button" class="ub-haken">%d &nbsp;%s</button>' % (i + 1, r) for i, r in enumerate(ROLLEN)) + '</div>' +
          '<p class="pr-hilfe"><b>Beobachter:</b> <b>Kreuze</b> auf dem Bogen die Kriterien 1 bis 3 an und <b>notiere</b> Stichpunkte. ●●○ E</p>'),

    folie("Runde 2", kopfzeile("Erarbeitung, Rollenspiel", 9, "Rollenspiel"), "Runde 2: Diskussion", R.zwei(
        '<h3 style="margin:0 0 8px;font-size:26px">Frage des Gouverneurs</h3><p class="pr-gross">Was soll zuerst passieren, und wer bezahlt es?</p><div class="ge-text"><h3>Gesprächsregeln</h3>' +
        liste(("Wir lassen andere ausreden.", "Wir nennen einen Grund.", "Wir gehen auf das Argument der anderen ein.")) + '</div>',
        R.foto("tokio-meer", "Blick über Tokio: dicht stehende Häuser bis zum Horizont.") + R.nachweis("tokio-meer"), "minmax(0,1fr) 500px")),

    folie("Runde 3", kopfzeile("Erarbeitung, Rollenspiel", 5, "Rollenspiel"), "Runde 3: Priorisieren", '<div class="ge-text"><h3>So geht es</h3>' +
          liste(("Die Maßnahmenkarten hängen an der Tafel.", "Alle (auch die Beobachter) kleben 3 Punkte.", "Die drei Karten mit den meisten Punkten gewinnen.")) + '</div><p class="pr-tipp">Mehrere Punkte auf dieselbe Karte sind erlaubt.</p>'),

    folie("Entrollen", kopfzeile("Sicherung, Entrollen", 2, "alle"), "Wieder du selbst", '<p style="margin:0 0 10px;font-size:26px">Alle Spielenden sagen:</p><p class="pr-gross pr-sonne" style="font-size:52px">Ich bin wieder …</p><p class="pr-gross">Name nennen, Rolle ablegen, Namensschild umdrehen.</p>', "pr-dunkel"),

    folie("Auswertung", kopfzeile("Sicherung, Auswertung", 6, "alle"), "Was haben wir gesehen?",
          auftrag("a", "<b>Berichte</b> als Beobachterin oder Beobachter: Welche Rolle hast du beobachtet?", "●○○ D–E") + auftrag("b", "<b>Nenne</b> das überzeugendste Argument, das du gehört hast.", "●●○ E") +
          auftrag("c", "<b>Beschreibe</b>, welche Gruppe nachgegeben hat und wobei.", "●●○ E") + '<p class="pr-hilfe"><b>Spielende:</b> Wie war es, in der Rolle zu sprechen? Was fiel schwer?</p>'),

    folie("Tafelbild", kopfzeile("Sicherung, Tafelbild", 4, "alle"), "Beben und Schaden", '<div data-ablegen>' +
          auftrag(1, "<b>Ordne</b> jede Maßnahme dem passenden Feld zu und <b>begründe</b> deine Entscheidung.", "●●○ E") + '<div class="ub-vorrat">' + "".join(R.karte(m) for m in MASSNAHMEN) + '</div>'
          '<div class="to-felder"><div><h3>Das Beben verhindern</h3>' + R.ziel("-", "Feld: Das Beben verhindern", viele=True) + '</div><div><h3>Den Schaden verringern</h3>' + R.ziel("|".join(MASSNAHMEN), "Feld: Den Schaden verringern", viele=True) + '</div></div>'
          '<div class="ub-knoepfe"><button type="button" class="knopf ub-neu">Zurücksetzen</button><span class="pr-tipp" style="margin:0">Ziehe die Karte oder tippe sie an, dann das Feld.</span></div></div>', "ge-dicht"),

    folie("Hefteintrag", kopfzeile("Transfer", 4, "allein"), "Hefteintrag", auftrag("a", "<b>Erkläre</b>, warum man Erdbeben nicht verhindern kann.", "●●○ E") + auftrag("b", "<b>Nenne</b> zwei Maßnahmen, die den Schaden verringern.", "●○○ D") +
          auftrag("+", "<b>Fertig?</b> <b>Beurteile</b>, welche Maßnahme für Tokio am wichtigsten ist. Nutze die Kriterien Wirkung, Kosten und Zeit.", "●●● F") +
          '<p class="pr-hilfe"><b>Satzbausteine:</b> Ein Erdbeben entsteht, weil … · Deshalb können wir nur … · Zum Beispiel hilft …</p>'),

    folie("Selbsteinschätzung", kopfzeile("Reflexion", 2, "allein"), "Ich kann …", '<p class="pr-tipp">Tippe an, wie sicher du dich fühlst. Das ist nur für dich.</p>' + selbst((
        "Ich kann <b>erklären</b>, warum man Erdbeben nicht verhindern kann.", "Ich kann zwei Maßnahmen <b>nennen</b>, die den Schaden verringern.", "Ich kann das Argument einer anderen Rolle <b>wiedergeben</b>."))),

    folie("Exit-Ticket", kopfzeile("Reflexion", 2, "allein"), "Exit-Ticket", auftrag("→", "<b>Vervollständige</b> den Satz:", "●○○ D") + '<p class="pr-satz" style="margin-bottom:14px">Nach der Konferenz denke ich über Tokio …</p>' + R.schreib("Exit-Ticket", "Hier schreiben", 130)),
]

R.zeige("erdbeben-tokio-2", "Die Erdbebenkonferenz (Geo 7)", "Präsentation Geografie Klasse 7: Rollenspiel Erdbebenkonferenz in Tokio, Maßnahmen ordnen und beurteilen.", FOLIEN, STIL)
