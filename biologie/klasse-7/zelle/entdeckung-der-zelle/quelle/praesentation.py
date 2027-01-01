#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Entdeckung der Zelle. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

STIL = """
.ez-zeit { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-gap: 18px; padding-top: 10px; border-top: 5px solid var(--color-ink); }
.ez-zeit img { display: block; width: 100%; height: 76px; object-fit: cover; }
.ez-zeit h3 { margin: 0 0 6px; font: 700 28px/1.1 Andika, sans-serif; }
.ez-zeit p { margin: 8px 0 0; font-size: 19px; line-height: 1.32; }
.ez-zeit .ub-ziel { display: block; min-height: 50px; margin-top: 8px; }
.ez-zuordnung { display: grid; grid-template-columns: 220px minmax(0, 1fr); grid-gap: 10px 20px; -webkit-align-items: center; align-items: center; margin-bottom: 14px; }
.ez-zuordnung p { margin: 0; font-size: 23px; }
.ez-spalten { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 24px; }
"""
BEGRIFFE = (("Einzeller", "Lebewesen, das nur aus einer einzigen Zelle besteht"), ("Mikroskop", "Gerät, das kleine Dinge vergrößert sichtbar macht"), ("Zelltheorie", "die Idee: Alle Lebewesen bestehen aus Zellen"), ("Zelle", "kleinster Baustein eines Lebewesens"))
ZEIT = (("1665", "Hooke", R.FOTOS.img("kork-hooke", "Zeichnung von Kork unter dem Mikroskop, viele kleine Kammern"), "Er untersucht Korkrinde mit einem %s-fach vergrößernden Mikroskop. Er nennt die kastenförmigen Strukturen „cells“ („Zellen“)." % R.luecke("Vergrößerung", 50)),
        ("ab 1674", "Leeuwenhoek", R.FOTOS.img("pantoffeltier", "Pantoffeltierchen unter dem Mikroskop"), "Er baut ein Mikroskop mit 200-facher Vergrößerung. Er entdeckt winzige Lebewesen im Wassertropfen: Einzeller."),
        ("1838", "Schleiden", R.FOTOS.img("wasserpest", "Zellen der Wasserpest mit grünen Chloroplasten"), "Er findet heraus: Pflanzen bestehen aus Zellen."),
        ("1839", "Schwann", bild("../../bilder/modell-tierzelle.webp", 900, 900, "Eine Tierzelle im Elektronenmikroskop"), "Er findet heraus: Auch Tiere bestehen aus Zellen. Beide begründen die Zelltheorie."))

FOLIEN = [
    titel(R.PHASE, "Entdeckung der Zelle", "Ein Blick, den vorher niemand hatte", R.FOTOS.figur("mikroskop-hooke", "Alte Zeichnung eines Mikroskops mit Öllampe und Glaskugel", "Mikroskop, gezeichnet 1665.", "pr-titel-foto")).replace("Foto: Robert", "Zeichnung: Robert").replace("<h1>", '<h1 style="font-size:84px">'),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, schriftlich"), "Kennzeichen des Lebendigen", auftrag(1, "<b>Nenne</b> die Kennzeichen des Lebendigen. Schreibe sie in dein Heft.", "●○○ D") + R.VORLESEN + R.kurz("Stoffwechsel · Wachstum · Bewegung · Reizbarkeit · Fortpflanzung", "Lösung zeigen")),

    folie("Impuls", kopfzeile("Impuls", 0, "alle"), "Schau genau hin", R.zwei(R.lupe(((R.FOTOS.img("kork", "Ein Flaschenkorken auf einem Holztisch"), "49% 48%"), (R.FOTOS.img("kork-hooke", "Dünne Scheibe Kork unter dem Mikroskop, gezeichnet 1665: viele kleine Kammern"), "70% 50%")), ("Ein Korken mit bloßem Auge", "Kork unter dem Mikroskop"), "Regler: vergrößern", "height:425px"),
          auftrag(1, "<b>Beschreibe</b>: Ich sehe …", "●○○ D") + auftrag(2, "<b>Vermute</b>: Ich denke …", "●●○ D–E") + auftrag(3, "<b>Formuliere</b>: Ich frage mich …", "●●○ E") + '<p class="pr-tipp">Ziehe den Regler langsam nach rechts. Was verändert sich?</p>', "680px minmax(0,1fr)") + R.nachweis("kork", R.FOTOS.nachweis("kork-hooke").replace("Foto:", "Zeichnung:")), "ge-dicht pr-dunkel"),

    fragenfeld(0, ["Was seht ihr?", "Was denkt ihr dazu?", "Was wollt ihr herausfinden?", "Welche Frage stellt sich euch?"]),

    folie("Fachbegriffe", kopfzeile("Erarbeitung, Fachbegriffe", 0, "zu zweit"), "Was bedeuten die Wörter?", '<div data-ablegen>' + auftrag(1, "<b>Ordne</b> die Fachbegriffe den passenden Erklärungen zu.", "●○○ D") + '<div class="ez-zuordnung ub-voll">' + "".join(R.ziel(b, "Feld: " + t) + "<p>%s</p>" % t for b, t in BEGRIFFE) + '</div><div class="ub-vorrat">' + "".join(R.karte(w) for w in ("Zelle", "Mikroskop", "Einzeller", "Zelltheorie")) + '</div>' + R.knoepfe(True) + '</div>', "ge-dicht"),

    folie("Zeitleiste", kopfzeile("Erarbeitung, Zeitleiste", 0, "allein, Arbeitsblatt"), "Wer hat die Zelle entdeckt?", '<div data-ablegen>' + auftrag(2, "<b>Ordne</b> die Forscher den Jahren zu. <b>Entnimm</b> dem Text M1, wie stark Hookes Mikroskop vergrößerte. <b>Trage</b> es ein.", "●●○ E") +
          '<div class="ez-zeit ub-raster-2">' + "".join("<div><h3>%s</h3>%s%s<p>%s</p></div>" % (j, b, R.ziel(n, "Forscher " + j), t) for j, n, b, t in ZEIT) + '</div><div class="ub-vorrat">' + "".join(R.karte(w) for w in ("Schwann", "Hooke", "Schleiden", "Leeuwenhoek")) + '</div>' + R.knoepfe(True) + '</div>' +
          R.nachweis(R.FOTOS.nachweis("kork-hooke").replace("Foto:", "Zeichnung:"), "pantoffeltier", "wasserpest", R.TIERZELLE), "ge-dicht"),

    folie("Zellvergleich", kopfzeile("Erarbeitung, Zellvergleich", 0, "zu zweit, Arbeitsblatt"), "Pflanzenzellen und Tierzellen", R.zwei(auftrag(3, "<b>Vergleiche</b> mit M1 Pflanzenzellen und Tierzellen: Was ist ähnlich, was unterscheidet sich?", "●●○ E") + '<div class="ez-spalten ub-raster-2"><div><p class="pr-tipp"><b>Gemeinsamkeiten</b></p>%s</div><div><p class="pr-tipp"><b>Unterschiede</b></p>%s</div></div>' % (R.schreib("Gemeinsamkeiten", "hier eintippen", 150), R.schreib("Unterschiede", "hier eintippen", 150)) +
          '<div style="height:16px"></div>' + auftrag(4, "<b>Begründe</b>, warum Schleiden und Schwann die Zelle als „Grundbaustein aller Lebewesen“ bezeichneten.", "●●○ E–F"),
          R.foto("wasserpest", "Zellen der Wasserpest: Kästchen mit Zellwänden und vielen grünen Chloroplasten", "Pflanzenzellen (Wasserpest)", "width:270px;margin-bottom:12px") + R.frei(bild("../../bilder/modell-tierzelle.webp", 900, 900, "Eine Tierzelle im Elektronenmikroskop: unregelmäßige Form ohne Zellwand"), "Tierzelle", "width:180px") , "minmax(0,1fr) 300px") + R.nachweis("wasserpest", R.TIERZELLE), "ge-dicht"),

    R.merksatz(4, "allein, dann am Board", "Die Zelle ist der {Grundbaustein} aller Lebewesen. Entdeckt wurde sie erst mit dem {Mikroskop}, zuerst von {Hooke}. {Schleiden} und {Schwann} stellten später die Zelltheorie auf.", ("Mikroskop", "Schwann", "Fernrohr", "Grundbaustein", "Hooke", "Mendel", "Schleiden"), vorn=R.FRAGE, niveau="●○○ D").replace('data-ok="Schleiden"', 'data-ok="Schleiden|Schwann"').replace('data-ok="Schwann"', 'data-ok="Schwann|Schleiden"'),

    R.ich_kann(2, ("Ich kann <b>nennen</b>, wer die Zelle entdeckt hat und womit.", "Ich kann die Begriffe Zelle, Mikroskop, Einzeller und Zelltheorie <b>erklären</b>.", "Ich kann <b>begründen</b>, warum die Zelle „Grundbaustein aller Lebewesen“ heißt.")),
]

R.zeige("entdeckung-der-zelle", "Entdeckung der Zelle (Bio 7)", "Präsentation Biologie Klasse 7: Wie die Zelle entdeckt wurde, von Hooke bis zur Zelltheorie.", FOLIEN, STIL)
