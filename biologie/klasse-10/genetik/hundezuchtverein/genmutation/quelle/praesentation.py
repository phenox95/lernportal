#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 10, Genetik, Hundezuchtverein Stunde 8 „Genmutationen und ihre Folgen“. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, fragenfeld, loesung, titel, folie  # noqa: E402

STIL = """
.pr-titelfolie h1 { font-size: 66px; }
.gm-paar { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 24px; }
.gm-paar img { display: block; width: 100%; height: 310px; object-fit: cover; }
.gm-paar p { margin: 8px 0 0; font-size: 23px; }
.gm-gross b { font-size: 52px; line-height: 1; color: var(--color-tinte-kopf); }
.gm-dna { border-collapse: separate; border-spacing: 6px 4px; margin: 0 0 4px -6px; }
.gm-dna th { font-size: 18px; font-weight: 400; color: var(--color-muted); text-align: left; padding-right: 4px; white-space: nowrap; }
.gm-dna thead th { text-align: center; }
.gm-dna td { padding: 0; }
.gm-dna .ub-deck { display: block; width: 89px; padding: 6px 0; border: 2px solid var(--color-rule-2); background: var(--color-druck-papier); }
.gm-dna .ub-deck.offen { border-color: var(--color-accent); }
.gm-dna .ub-deck b { display: block; font-size: 27px; line-height: 1.2; letter-spacing: .06em; color: var(--color-ink); }
.gm-dna .ub-deck .ub-darunter { display: block; font-size: 19px; line-height: 1.3; color: var(--color-accent); font-weight: 700; }
.gm-code { border-collapse: collapse; font-size: 20px; }
.gm-code th, .gm-code td { padding: 3px 20px 3px 10px; border-bottom: 2px solid var(--color-rule); text-align: left; }
.gm-film { display: block; width: 100%; height: auto; background: var(--color-paper-2); }
.gm-satz { width: 100%; border-collapse: collapse; }
.gm-satz th { width: 100px; padding: 0 8px 0 0; font-size: 22px; text-align: left; }
.gm-satz td { padding: 0; border-bottom: 2px solid var(--color-rule); }
.gm-satz .ub-deck, .gm-satz .orig { display: block; width: 100%; padding: 7px 0; font-size: 27px; line-height: 1.25; text-align: left; letter-spacing: .04em; color: var(--color-ink); }
.gm-satz i { display: inline-block; font-style: normal; margin-right: 13px; white-space: pre; }
.gm-satz i.neu { background: transparent; }
.gm-satz .offen i.neu { background: var(--color-paper-3); box-shadow: 0 3px 0 var(--color-reiz); }
.gm-satz .ub-darunter { font-size: 19px; letter-spacing: 0; color: var(--color-accent); font-weight: 700; margin-left: 6px; }
.gm-organ { margin: 0 0 14px; padding: 10px 18px; background: var(--color-paper-2); font-size: 22px; }
.gm-kette img { height: 140px !important; }
.pr-folie[data-einfach] .gm-organ { font-size: 22px; margin: 0; padding: 10px 18px; }
.pr-folie[data-einfach] .pr-merk { font-size: 23px; line-height: 1.35; }
"""
CODE = (("CAC", "Val"), ("GTG", "His"), ("GAC", "Leu"), ("TGA", "Thr"), ("GGA", "Pro"), ("CTC", "Glu"))
A = "CAC GTG GAC TGA GGA CTC CTC".split()
B = "CAC GTG GAC TGA GGA CAC CTC".split()


def dna(name, folge):
    return '<tr><th scope="row">%s</th>%s</tr>' % (name, "".join('<td><button type="button" class="ub-deck" aria-expanded="false" aria-label="%s, Triplett %d: %s"><b>%s</b><span class="ub-darunter">%s</span></button></td>' % (name, i + 1, t, t, dict(CODE)[t]) for i, t in enumerate(folge)))


def satz(name, woerter, neu, text):
    """neu = Nummern der veränderten Wörter, ab 0"""
    w = "".join('<i%s>%s</i>' % (' class="neu"' if i in neu else "", x) for i, x in enumerate(woerter.split("|")))
    return '<tr><th scope="row">%s</th><td><button type="button" class="ub-deck" aria-expanded="false">%s<span class="ub-darunter">%s</span></button></td></tr>' % (name, w, text)


AUFDECK = '<div class="ub-knoepfe"><button type="button" class="knopf ub-alle">Alle aufdecken</button><button type="button" class="knopf ub-neu">Neu</button></div>'
BLUT = '<img src="' + R.B + 'blut-%s.webp" alt="%s" width="900" height="600">'

FOLIEN = [
    titel(R.PHASE, "Genmutationen und ihre Folgen", "Der Hundezuchtverein, Stunde 8", '<figure class="pr-titel-foto"><img src="' + R.B + 'dna-stueck.webp" alt="Ein Stück DNA, jede Kugel ist ein Atom." width="600" height="450"><figcaption>DNA, eigenes Bild aus gemessenen Atomplätzen</figcaption></figure>'),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, auf den Zettel"), "Richtig oder falsch?",
          auftrag("→", "<b>Entscheide</b>, ob die Aussage richtig oder falsch ist. <b>Begründe</b> mit einem Beispiel aus der letzten Stunde.", "●○○ E") +
          '<p class="pr-impuls">„Eine Mutation ist immer schädlich.“</p><p class="pr-tipp">Schreibe auf deinen <b>Zettel</b>. Oben stehen Name und Datum. Tipp: Denk an die Milch.</p>' +
          loesung("<b>Falsch.</b> Die Mutation, durch die die Laktase an bleibt, war ein Vorteil. Wo es Milchtiere gab, konnten Menschen mit diesem Allel Milch nutzen und überlebten häufiger.", "Abgleich")),

    folie("Impuls", kopfzeile("Impuls", 2, "alle"), "Ein Buchstabe",
          '<div class="gm-paar"><div>' + BLUT % ("rund", "Runde rote Blutzellen mit einer Delle in der Mitte") + '<p>Rote Blutzellen von <b>Person A</b></p></div><div>' + BLUT % ("sichel", "Rote Blutzellen, viele sind lang, spitz und gebogen") + '<p>Rote Blutzellen von <b>Person B</b></p></div></div>'
          '<div class="gm-paar" style="margin-top:12px;-webkit-align-items:center;align-items:center"><p class="gm-gross" style="margin:0">Person A und Person B unterscheiden sich im Hämoglobin-Gen in <b>1</b> Buchstaben.</p><p style="margin:0">Person B hat Blutarmut, starke Schmerzen und Organschäden.</p></div>'
          '<p class="pr-impuls" style="margin:14px 0 0;font-size:27px">Murmelt 1 Minute mit eurem Nachbarn: Was überrascht euch?</p>' + R.nachweis("Eigene Modellbilder, nicht maßstabsgetreu. Zahlen und Beschwerden: Schulbuch, S. 138"), "pr-dunkel ge-dicht"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Was wollt ihr herausfinden?", "Welche Frage stellt sich euch?"]),

    folie("Erarbeitung 1", kopfzeile("Erarbeitung I", 10, "allein, dann zu zweit"), "Detektivarbeit an der DNA",
          '<div data-aufdeck>' + R.zwei('<table class="gm-dna"><thead><tr><th></th>' + "".join("<th>%d</th>" % i for i in range(1, 8)) + '</tr></thead><tbody>' + dna("Person A", A) + dna("Person B", B) + '</tbody></table>' + AUFDECK +
                 R.nachweis("M2 auf dem Arbeitsblatt. Anfang des Hämoglobin-Gens (Beta-Kette), Strang, den die Zelle abliest. Nach NCBI, Gen HBB."),
                 '<table class="gm-code"><tr><th>Triplett</th><th>Aminosäure</th></tr>' + "".join("<tr><td>%s</td><td>%s</td></tr>" % c for c in CODE) + '</table>', "minmax(0,1fr) 270px") + '</div>'
          '<div class="ge-text" style="margin:12px 0;font-size:19px"><p><b>M1 Vom Gen zum Protein:</b> Die Zelle liest die Basen in Dreiergruppen (<b>Basentriplett</b>). Jedes Triplett steht für einen Baustein des Proteins, eine <b>Aminosäure</b>. Die Reihenfolge der Aminosäuren bestimmt die Form des Proteins.</p></div>' +
          auftrag(1, "<b>Vergleiche</b> die DNA von Person A und Person B. Welches Triplett, welche Base ist anders?", "●○○ E") + auftrag(2, "<b>Ermittle</b> mit der Code-Tabelle die Aminosäuren für A und für B.", "●○○ F") +
          '<p class="pr-tipp" style="margin-top:0">Fertig? <b>Vergleiche</b> mit deinem Nachbarn. Dann <b>tippt</b> ein Triplett am Board an: Darunter erscheint die Aminosäure.</p>', "ge-dicht"),

    folie("Erarbeitung 2", kopfzeile("Erarbeitung II", 9, "zu zweit, dann allein"), "Vom Buchstaben zur Krankheit",
          R.zwei('<div class="ge-text"><h3>M3 Was passiert bei Person B?</h3><p>Das veränderte Hämoglobin verklebt, wenn im Blut wenig Sauerstoff ist. Dann werden die roten Blutzellen <b>sichelförmig</b> und starr.</p>'
                 '<p>Die Sichelzellen verstopfen kleine Blutgefäße. Sie zerbrechen auch leichter. Der Körper hat dann zu wenige rote Blutzellen. Das heißt Blutarmut (<b>Anämie</b>).</p>'
                 '<p>Die Organe bekommen zu wenig Sauerstoff. Es kommt zu starken Schmerzen und zu Schäden an Herz, Niere und Gehirn. Die Krankheit heißt <b>Sichelzellenanämie</b>.</p></div>' + R.nachweis("Eigener Text nach Schulbuch, S. 138. Mit Zeilennummern auf dem Arbeitsblatt."),
                 '<video class="gm-film" src="' + R.GARDEN + 'genmutation/sichelzelle.mp4" poster="' + R.GARDEN + 'genmutation/sichelzelle-ende.webp" controls muted playsinline preload="none" width="1440" height="900" aria-label="Film ohne Ton: Hämoglobine geben Sauerstoff ab, haften aneinander und bilden Fasern. Danach werden rote Blutzellen in einer Ader zu Sicheln und stauen sich an einer engen Stelle."></video>' + R.nachweis("Eigener Film, 17 Sekunden, ohne Ton. Hämoglobin aus gemessenen Atomplätzen (PDB 2HBS), Blutzellen und Ader nachgebaut"), "minmax(0,1fr) 440px") + '<div style="height:8px"></div>' +
          auftrag("L", "Lest M3 zu zweit: A liest Absatz 1 und 3 vor, B liest Absatz 2 vor. <b>Markiere</b> pro Satz höchstens ein Schlüsselwort.") +
          auftrag(3, "<b>Erkläre</b> mit der Wirkungskette auf dem Arbeitsblatt, wie der Unterschied in der DNA zur Krankheit führt.", "●●○ F–G") +
          '<p class="pr-hilfe" style="font-size:19px"><b>Satzbausteine:</b> Weil eine Base ausgetauscht ist, … · Dadurch … · Deshalb …&emsp;Schnell fertig? Aufgabe 4 (●●○ F).</p>', "ge-dicht"),

    folie("Sicherung", kopfzeile("Sicherung", 5, "alle"), "Ein Buchstabe, viele Folgen",
          '<ol class="pr-kette gm-kette"><li><img src="' + R.B + 'dna-stueck.webp" alt=""><b>DNA</b><p>Triplett 6: CTC wird zu CAC. Eine Base ist ausgetauscht.</p></li>'
          '<li class="pr-schritt" data-s="1"><img src="' + R.B + 'haemoglobin.webp" alt=""><b>Protein</b><p>Valin statt Glutaminsäure. Das Hämoglobin verklebt bei wenig Sauerstoff.</p></li>'
          '<li class="pr-schritt" data-s="2"><img src="' + R.B + 'blut-sichel.webp" alt=""><b>Zelle</b><p>Rote Blutzellen werden sichelförmig und starr.</p></li>'
          '<li class="pr-schritt" data-s="3"><img src="' + R.GARDEN + 'genmutation/sichelzelle-ende.webp" alt=""><b>Blut und Gefäße</b><p>Sichelzellen verstopfen Kapillaren und zerbrechen: Blutarmut.</p></li></ol>'
          '<p class="gm-organ pr-schritt" data-s="4"><b>→ Organe und Körper:</b> Zu wenig Sauerstoff: Schmerzen, Schäden an Herz, Niere, Gehirn.</p>'
          '<div class="pr-schritt pr-merk" data-s="5" style="margin-top:14px"><b>Genmutation</b> (Buch S. 138, A1): eine Veränderung der Basenfolge (Basensequenz) in einem Gen. Schon der Austausch einer einzigen Base kann ein Protein so verändern, dass der ganze Körper krank wird.</div>'
          '<div class="pr-schritt" data-s="6" style="margin-top:12px">' + auftrag("→", "<b>Vergleiche</b> mit deiner Kette und deiner Definition. <b>Ergänze</b> mit einer anderen Farbe.") + '</div>' +
          R.nachweis("Eigene Modellbilder. DNA und Hämoglobin aus gemessenen Atomplätzen (Protein Data Bank), Farben ausgedacht"), "ge-dicht", "data-aufbau data-einfach"),

    folie("Transfer", kopfzeile("Transfer", 9, "allein, dann zu zweit"), "Ein Satz als Modell",
          '<p class="pr-tipp" style="margin:0 0 4px;font-size:20px;color:var(--color-ink)">Die Zelle liest immer drei Buchstaben, dann die nächsten drei. Im Modell ist jedes Wort ein Triplett, der Satz ist das Protein. Zum Prüfen einen Satz antippen.</p>'
          '<div data-aufdeck><table class="gm-satz"><tr><th scope="row">Original</th><td><span class="orig">' + "".join("<i>%s</i>" % w for w in "DER HUT IST ROT UND DER ARM TUT WEH".split()) + '</span></td></tr>' +
          satz("A", "DER|HUT|IST|TOT|UND|DER|ARM|TUT|WEH", (3,), "Austausch: 1 Buchstabe · wie Sichelzellen") + satz("B", "DER|HUT|IST|ROT|UND|DER|ARM|   |WEH", (7,), "Verlust: 3 Buchstaben · wie Mukoviszidose") +
          satz("C", "DER|UTI|STR|OTU|NDD|ERA|RMT|UTW|EH", range(1, 9), "Verlust: 1 Buchstabe · ab hier Unsinn") + satz("D", "DER|HUT|IST|ROT|UND|DER|AXR|MTU|TWE|H", range(6, 10), "Einfügen: 1 Buchstabe · ab hier Unsinn") + '</table>' + AUFDECK + '</div><div style="height:10px"></div>' +
          auftrag(5, "<b>Vergleiche</b> A bis D mit dem Original: Was wurde verändert? Was passiert mit dem Satz?", "●○○ E–F") +
          auftrag(6, "<b>Ordne</b> zu: Welcher Satz passt zur Sichelzellenanämie, welcher zur Mukoviszidose (3 Basen fehlen, Buch S. 137)?", "●●○ F") +
          auftrag(7, "<b>Erkläre</b>, warum der Verlust von 1 Base meist schlimmer ist als der Verlust von 3 Basen.", "●●● G–H"), "ge-dicht"),

    folie("Reflexion", kopfzeile("Reflexion", 3, "allein, auf den Zettel"), "Zurück zu unserer Frage", R.FRAGE +
          auftrag("E", "<b>Erkläre</b> in zwei bis drei Sätzen auf deinem Zettel, wie ein einziger ausgetauschter Buchstabe in der DNA krank machen kann.", "●●○ F") +
          '<p class="pr-tipp">Gib deinen Zettel ab. Nächste Stunde: Warum merkt man die meisten Mutationen gar nicht?</p>'),
]

R.zeige("hundezuchtverein/genmutation", "Genmutationen und ihre Folgen (Bio 10)", "Präsentation Biologie Klasse 10: Sichelzellen, DNA-Tripletts vergleichen und übersetzen, Wirkungskette und Satzmodell.", FOLIEN, STIL)
