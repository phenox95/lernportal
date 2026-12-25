#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, die Zellatmung. Schreibt ../praesentation/index.html
Thermoskannen, Keimglas: gezeichnet. Zelle: Modell aus assets/garden/bilder/zelle."""
import random
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

F = "../../bilder/"
WEG = ("Frage", "Beobachten", "Lesen", "Gleichung", "Ort", "Vergleichen", "Merken", "Anwenden", "Antworten")
STIL = """
.za-weg { position: absolute; right: 60px; top: 46px; display: -webkit-flex; display: flex; margin: 0; }
.za-weg i { min-width: 30px; height: 30px; margin-left: 5px; padding: 0 8px; border: 2px solid #1F6A19; border-radius: 15px; font-style: normal; font-size: 15px; font-weight: 700; line-height: 27px; text-align: center; }
.za-weg .ok { background: #DCE9D2; }
.za-weg .jetzt { background: #072311; border-color: #072311; color: #fff; }
.pr-dunkel .za-weg i { border-color: #9BC795; color: #fff; }
.pr-dunkel .za-weg .jetzt { background: #F2B21B; border-color: #F2B21B; color: #072311; }
.za-bild { display: block; width: 100%; height: auto; }
.za-bild .nach { opacity: 0; -webkit-transition: opacity .8s; transition: opacity .8s; }
.za-bild.an .nach { opacity: 1; }
.za-leit { position: absolute; left: 70px; right: 70px; bottom: 12px; }
.za-leit .pr-unsere { margin: 0; font-size: 19px; }
.za-eng .ub-haken { min-height: 42px; padding-top: 6px; padding-bottom: 6px; font-size: 20px; }
.za-eng .ub-haken::before { top: 7px; }
.ze-gl .ub-ziel { min-width: 186px; }
.za-halte { margin-top: 12px; }
.za-frage { min-height: 56px; }
html.lp-lesen-schmal .pr-folie .za-leit { position: static !important; margin-top: 12px; }
html.lp-lesen-schmal .pr-folie .za-weg { position: static !important; -webkit-flex-wrap: wrap; flex-wrap: wrap; margin-bottom: 8px; }
html.lp-lesen-schmal .pr-folie .za-weg i { min-width: 22px; height: 24px; margin: 0 3px 3px 0; padding: 0 5px; font-size: 12px; line-height: 20px; }
"""
z = random.Random(5)
DEFS = """<defs>
<linearGradient id="zast" x1="0" x2="1"><stop offset="0" stop-color="#6E7C80"/><stop offset=".12" stop-color="#E8EEF0"/><stop offset=".28" stop-color="#A9B6BA"/><stop offset=".72" stop-color="#C9D3D6"/><stop offset=".9" stop-color="#F3F6F7"/><stop offset="1" stop-color="#5F6C70"/></linearGradient>
<linearGradient id="zain" x1="0" x2="1"><stop offset="0" stop-color="#2C383B"/><stop offset=".5" stop-color="#55656A"/><stop offset="1" stop-color="#2C383B"/></linearGradient>
<linearGradient id="zado" x1="0" x2="1"><stop offset="0" stop-color="#20282A"/><stop offset=".3" stop-color="#5D6A6E"/><stop offset="1" stop-color="#1A2123"/></linearGradient>
<radialGradient id="zaer" cx=".38" cy=".32" r=".8"><stop offset="0" stop-color="#EDF2A8"/><stop offset=".55" stop-color="#B9C65A"/><stop offset="1" stop-color="#77862B"/></radialGradient>
<radialGradient id="zage" cx=".38" cy=".32" r=".8"><stop offset="0" stop-color="#DADFB4"/><stop offset=".55" stop-color="#A9B07A"/><stop offset="1" stop-color="#6E7550"/></radialGradient>
<linearGradient id="zagl" x1="0" x2="1"><stop offset="0" stop-color="#9FC4CB" stop-opacity=".55"/><stop offset=".12" stop-color="#fff" stop-opacity=".5"/><stop offset=".5" stop-color="#DDEEF1" stop-opacity=".35"/><stop offset="1" stop-color="#8FB7BF" stop-opacity=".55"/></linearGradient>
<linearGradient id="zade" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#C9D0D2"/><stop offset="1" stop-color="#77858A"/></linearGradient></defs>"""


def erbse(x, y, r, art):
    """art: roh (keimt), gekocht (blass, mit Falten)"""
    if art == "gekocht":
        return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="url(#zage)" stroke="#5E6542" stroke-width="1"/><path d="M%.1f %.1f q%.1f 5 %.1f 1" fill="none" stroke="#6E7550" stroke-width="1.5"/>' % (x, y, r, x - r * .5, y + r * .2, r * .5, r), ""
    s, lang = z.choice((-1, 1)), z.uniform(.8, 1.3) * r
    keim = '<path d="M%.1f %.1f q%.1f %.1f %.1f %.1f q%.1f %.1f %.1f %.1f" fill="none" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>'
    form = (x + s * r * .6, y - r * .6, s * lang * .7, -lang * .3, s * lang * .6, -lang * .9, -s * lang * .1, -lang * .5, -s * lang * .5, -lang * .45)
    return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="url(#zaer)" stroke="#66731F" stroke-width="1"/>' % (x, y, r), keim % (form + ("#A79F72", r * .42)) + keim % (form + ("#FBF7E2", r * .3))


def haufen(x, unten, breite, r, reihen, art):
    """Erst alle Erbsen, darüber die Keime"""
    alle = []
    for k in range(reihen):
        n = int(breite / (2 * r)) - k % 2
        for i in range(n):
            alle.append(erbse(x - (n - 1) * r + i * 2 * r + z.uniform(-1.5, 1.5), unten - r - k * r * 1.72, r * z.uniform(.93, 1.02), art))
    return "".join(a for a, _ in alle) + "".join(b for _, b in alle)


def kanne(x, name, inhalt, grad, art):
    """Thermoskanne, vorne aufgeschnitten: doppelte Wand, innen Erbsen, oben das Thermometer"""
    return ('<path d="M%d 150 q0 -34 34 -38 h102 q34 4 34 38 v250 q0 22 -22 22 h-126 q-22 0 -22 -22Z" fill="url(#zast)" stroke="#39464A" stroke-width="2"/>' % (x - 85) +
            '<path d="M%d 172 q0 -26 24 -28 h72 q24 2 24 28 v212 q0 16 -16 16 h-88 q-16 0 -16 -16Z" fill="url(#zain)" stroke="#F4F7F8" stroke-width="4"/>' % (x - 60) + haufen(x, 396, 116, 12.5, 7, art) +
            '<rect x="%d" y="84" width="96" height="38" rx="9" fill="url(#zado)"/>' % (x - 48) + '<path d="M%d 60 V282" stroke="#DCE4E6" stroke-width="5" stroke-linecap="round"/><path d="M%d 200 V282" stroke="#B3382C" stroke-width="5" stroke-linecap="round"/>' % (x, x) +
            '<rect x="%d" y="4" width="140" height="64" rx="12" fill="#1A2123" stroke="#8FA0A5" stroke-width="2"/><rect x="%d" y="12" width="124" height="48" rx="6" fill="#D6E4C6"/><text x="%d" y="49" text-anchor="middle" font-size="36" font-weight="700" fill="#1b241d">%s °C</text>' % (x - 70, x - 62, x, grad) +
            '<text x="%d" y="462" text-anchor="middle" font-size="28" font-weight="700" fill="#fff">%s</text><text x="%d" y="494" text-anchor="middle" font-size="23" fill="#fff">%s</text>' % (x, name, x, inhalt))


KANNEN = '<svg class="za-bild" viewBox="0 0 700 506" role="img" aria-label="Zwei Thermoskannen im Schnitt mit gleich vielen Erbsen. Kanne A mit keimenden Erbsen zeigt 25 Grad, Kanne B mit gekochten Erbsen zeigt 20 Grad."><g font-family="Andika, sans-serif">' + DEFS.replace("zae", "zae") + kanne(190, "Kanne A", "keimende Erbsen", 25, "roh") + kanne(510, "Kanne B", "gekochte Erbsen", 20, "gekocht") + '</g></svg>'


def glas(x, kopf, wasser, milch, unten, dazu=""):
    return ('<text x="%d" y="30" text-anchor="middle" font-size="24" font-weight="700">%s</text>' % (x, kopf) + dazu + haufen(x - 58, 318, 110, 11.5, 3, "roh") +
            '<path d="M%d 66 V310 q0 16 16 16 h208 q16 0 16 -16 V66Z" fill="url(#zagl)" stroke="#5F7C83" stroke-width="3"/><path d="M%d 92 V270" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".85"/><rect x="%d" y="48" width="260" height="22" rx="6" fill="url(#zade)" stroke="#4D5A5E" stroke-width="2"/>' % (x - 120, x - 104, x - 130) +
            '<path d="M%d 262 v44 q0 12 12 12 h62 q12 0 12 -12 v-44" fill="#fff" fill-opacity=".35" stroke="#46636A" stroke-width="2.5"/><path d="M%d 276 v29 q0 10 10 10 h62 q10 0 10 -10 v-29Z" fill="%s"/>' % (x + 18, x + 20, milch) +
            "".join('<text x="%d" y="%d" text-anchor="middle" font-size="22">%s</text>' % (x, 358 + i * 29, t) for i, t in enumerate((wasser, unten))))


KERZE = '<g><path d="M560 60 V170 M612 60 V170" stroke="#5F6C70" stroke-width="2.5"/><rect x="552" y="168" width="68" height="7" rx="3" fill="url(#zade)"/><image href="%skerze-aus.webp" x="567" y="44" width="46" height="126"/><path d="M588 116 c-7 -10 7 -16 1 -28 c-6 -9 5 -14 1 -20" fill="none" stroke="#6b7577" stroke-width="4" stroke-linecap="round" opacity=".55"/></g>' % F
KEIMGLAS = ('<svg class="za-bild" id="zamv" viewBox="0 0 760 400" role="img" aria-label="Keimlinge im geschlossenen Glas mit einem Schälchen Kalkwasser. Beginn: klar. Nach 1 Tag: milchig, die Kerze im Glas erlischt."><g font-family="Andika, sans-serif" fill="#1b241d">' + DEFS + glas(190, "Beginn", "Kalkwasser: klar", "#A9D6E0", "Keimlinge im Glas, Deckel zu") +
            '<g class="nach">' + glas(570, "Nach 1 Tag", "Kalkwasser: milchig", "#FFFFFF", "Kerzentest: Flamme erloschen", KERZE) + '</g></g></svg>')


def weg(n):
    return '<p class="za-weg" role="img" aria-label="Unser Weg, Schritt %d von 9: %s">%s</p>' % (n, WEG[n - 1], "".join('<i class="%s" aria-hidden="true">%d%s</i>' % ("ok" if i + 1 < n else "jetzt" if i + 1 == n else "", i + 1, " " + t if i + 1 == n else "") for i, t in enumerate(WEG)))


def halte(n, platzhalter):
    return '<div class="za-halte">%s%s</div>' % (auftrag(n, "<b>Halte fest</b>, was wir jetzt wissen.", "●●○ E"), R.schreib("Zwischenergebnis " + n, platzhalter, 50))


def pfeil(n, x, y, links, ty):
    ex = -30 if links else 1630
    return '<path d="M%d %d L%d %d" stroke="#fff" stroke-width="13"/><path d="M%d %d L%d %d" stroke="#1b241d" stroke-width="6"/><circle cx="%d" cy="%d" r="12" fill="#1b241d" stroke="#fff" stroke-width="4"/><circle cx="%d" cy="%d" r="38" fill="#fff" stroke="#1b241d" stroke-width="6"/><text x="%d" y="%d" text-anchor="middle" font-family="Andika, sans-serif" font-size="46" font-weight="700" fill="#1b241d">%d</text>' % ((ex, ty, x, y) * 2 + (x, y, ex, ty, ex, ty + 16, n))


ZELLE = R.zellschema("Pflanzenzelle, oben aufgeschnitten, mit den Pfeilen 1 bis 4", pfeil(1, 314, 366, True, 250) + pfeil(2, 200, 735, True, 720) + pfeil(3, 1360, 283, False, 250) + pfeil(4, 1370, 598, False, 720))
GL = ("{Traubenzucker|Sauerstoff}", "+", "{Sauerstoff|Traubenzucker}", "→", "{Kohlenstoffdioxid|Wasser|Energie}", "+", "{Wasser|Kohlenstoffdioxid|Energie}", "+", "{Energie|Wasser|Kohlenstoffdioxid}")
GLW = R.vorrat("Wasser", "Energie", "Sauerstoff", "Traubenzucker", "Kohlenstoffdioxid") + R.knoepfe(True)
LEIT = '<div class="za-leit">%s</div>' % R.FRAGE
FOLIEN = [
    titel(R.PHASE, "Die Zellatmung", "Woher die Zelle ihre Energie bekommt", R.FOTOS.figur("keimlinge", "Viele grüne Keimlinge mit weißen Wurzelspitzen in einem Glas", "Keimlinge im Glas.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, im Heft"), "Fotosynthese: Was weißt du noch?", '<div data-ablegen>' + auftrag(1, "<b>Ergänze</b> die Wortgleichung der Fotosynthese im Heft.", "●○○ D–E") + R.gleichung(("Kohlenstoffdioxid", "+", "{Wasser}", "→", "{Traubenzucker}", "+", "Sauerstoff")) + auftrag(2, "<b>Nenne</b> den Ort der Fotosynthese in der Zelle.", "●○○ D") + R.gleichung(("Ort:", "{Chloroplast}")) +
          '<p class="pr-tipp" style="margin:0 0 12px">Danach prüfen wir gemeinsam.</p>' + R.vorrat("Traubenzucker", "Mitochondrium", "Wasser", "Chloroplast") + R.knoepfe(True) + '</div>', "ge-dicht"),

    folie("Impuls", weg(1) + kopfzeile("Impuls", 2, "alle, wir sehen genau hin"), "Zwei Thermoskannen", R.zwei(KANNEN, '<p style="font-size:27px">Seit Freitag verschlossen.</p><p style="font-size:27px">In jeder Kanne liegen gleich viele Erbsen.</p><p style="font-size:27px">Der Raum hat <b>20 °C</b>.</p>', "700px minmax(0,1fr)"), "ge-dicht pr-dunkel"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Was wollt ihr herausfinden?", "Welche Frage stellt sich euch?"]),

    folie("M1", weg(2) + kopfzeile("Erarbeitung, M1", 3, "allein, im Heft"), "Keimlinge im geschlossenen Glas", R.zwei(R.weiss(KEIMGLAS) + halte("Z1", "Im Glas entsteht … und … wird verbraucht."), '<button type="button" class="knopf voll" id="zanach" aria-pressed="false" style="margin:0 0 14px">Nach 1 Tag zeigen</button>' + auftrag("A1", "<b>Werte</b> M1 <b>aus</b>: Welcher Stoff entsteht im Glas? Welcher Stoff wird verbraucht?", "●○○ D") +
          '<p class="pr-hilfe"><b>Hilfe:</b> Kalkwasser wird mit Kohlenstoffdioxid milchig. Eine Kerze brennt nur mit Sauerstoff.</p>' + R.kurz("Es entsteht <b>Kohlenstoffdioxid</b>, denn das Kalkwasser wird milchig. <b>Sauerstoff</b> wird verbraucht, denn die Kerze erlischt.", "Lösung A1") , "700px minmax(0,1fr)") + LEIT, "ge-dicht"),

    folie("M2", weg(3) + kopfzeile("Erarbeitung, M2", 4, "allein oder im Tandem"), "Was passiert in der Zelle?", R.zwei(R.lesetext(("Alle lebenden Zellen brauchen Energie. Sie brauchen Energie zum Wachsen und zum Bewegen. Die Zelle gewinnt Energie aus <b>Traubenzucker</b>.", "Dazu baut die Zelle den Traubenzucker ab. Das geschieht in den <b>Mitochondrien</b>. Die Mitochondrien brauchen dafür <b>Sauerstoff</b>. Dabei entstehen <b>Kohlenstoffdioxid</b> und <b>Wasser</b>.",
          "Außerdem wird <b>Energie</b> frei. Die Zelle nutzt einen Teil der Energie. Der andere Teil wird als Wärme abgegeben. Den ganzen Vorgang nennt man <b>Zellatmung</b>.", "Zellatmung läuft in allen lebenden Zellen ab. Sie braucht kein Licht. Sie läuft am Tag und in der Nacht."), "M2"),
          auftrag("A2", "<b>Lies</b> M2. <b>Markiere</b> in jedem Absatz ein bis zwei Schlüsselwörter.", "●○○ D") + auftrag("A3", "<b>Nenne</b> den Ort der Zellatmung in der Zelle.", "●○○ D") + R.kurz("Die Zellatmung läuft in den <b>Mitochondrien</b> ab (Absatz 2).", "Lösung A3") + '<p class="pr-hilfe" style="margin-top:12px"><b>Wortspeicher:</b> Zell-at-mung · Mi-to-chond-ri-um · Trau-ben-zu-cker · Koh-len-stoff-di-oxid</p>' + halte("Z2", "Die Zelle gewinnt Energie aus … mit … in den …") , "600px minmax(0,1fr)") + LEIT, "ge-dicht"),

    folie("Wortgleichung", weg(4) + kopfzeile("Erarbeitung", 5, "allein, dann zu zweit"), "Die Wortgleichung der Zellatmung", '<div data-ablegen>' + auftrag("A4", "<b>Stelle</b> die Wortgleichung der Zellatmung <b>auf</b>. Nutze M1 und M2.", "●●○ E") + R.gleichung(GL) + '<p class="pr-tipp" style="margin:0 0 14px">In den Mitochondrien. Erst im Heft aufschreiben, dann hier prüfen.</p>' + GLW + '</div><p class="pr-hilfe" style="margin-top:18px"><b>Hilfe ●○○:</b> Was geht in die Zelle hinein? Lies Absatz 1 und 2. Was entsteht? Lies Absatz 2 und 3.<br><b>Satzanfang:</b> Die Zelle braucht … und … und bildet …</p>' + LEIT, "ge-dicht"),

    folie("M3", weg(5) + kopfzeile("Erarbeitung, M3", 5, "allein, dann zu zweit"), "Wo liegt das Mitochondrium?", '<div data-ablegen>' + auftrag("A5", "<b>Beschrifte</b> die Pfeile 1 bis 4 im Heft. Danach prüfen wir hier.", "●○○ D") + R.zwei(R.ueber(ZELLE, (("Zellkern", .8, 24.7, 17), ("Zellwand", .8, 80, 17), ("Chloroplast", 82.2, 24.7, 17), ("Mitochondrium", 82.2, 80, 17))), R.vorrat("Zellwand", "Chloroplast", "Zellkern", "Mitochondrium") + R.knoepfe(True), "835px minmax(0,1fr)") + '</div>' +
          R.zwei('<p class="pr-hilfe" style="margin-top:12px"><b>Tipp:</b> Das Mitochondrium nennt man auch „Kraftwerk der Zelle“. Auch Pflanzenzellen haben Mitochondrien.</p>', halte("Z3", "Die Zellatmung läuft in den … einer Zelle."), "minmax(0,1fr) minmax(0,1fr)"), "ge-dicht"),

    folie("Wo waren wir?", kopfzeile("Fortsetzung, Do Now", 3, "allein, im Heft"), "Wo waren wir?", auftrag(1, "<b>Formuliere</b> unsere Frage von der letzten Stunde. Ein Kind tippt sie ein.", "●○○ D") + R.schreib("Unsere Frage", "Unsere Frage …", 56).replace('class="ub-schreib"', 'class="ub-schreib za-frage" id="zafrage"') + '<div style="height:16px"></div><div data-ablegen>' + auftrag(2, "<b>Ergänze</b> die Wortgleichung der Zellatmung.", "●●○ E") + R.gleichung(GL) + GLW + '</div>', "ge-dicht"),

    folie("Vergleich", weg(6) + kopfzeile("Sicherung, Vergleichen", 6, "zu zweit, im Heft"), "Fotosynthese und Zellatmung", auftrag("T1", "<b>Vergleiche</b> Fotosynthese und Zellatmung. Füllt die Tabelle zu zweit aus. Dann tippt auf die Felder.", "●●○ E") + '<p class="pr-tipp" style="margin:0 0 8px">Wortspeicher: Chlo-ro-plast · Mi-to-chond-ri-um · Trau-ben-zu-cker · Sau-er-stoff · Ener-gie</p>' +
          R.tabelle(("Merkmal", "Fotosynthese", "Zellatmung"), (("Ort in der Zelle", "Chloroplast", "Mitochondrium"), ("Ausgangsstoffe", "Kohlenstoffdioxid und Wasser", "Traubenzucker und Sauerstoff"), ("Produkte", "Traubenzucker und Sauerstoff", "Kohlenstoffdioxid, Wasser und Energie"), ("Braucht Licht?", "ja", "nein"), ("Wann?", "nur bei Licht", "am Tag und in der Nacht")), spalten=("220px",)) + auftrag("T2", "<b>Beschreibe</b>, was dir bei den Stoffen auffällt.", "●●● E–F") + LEIT, "ge-dicht"),

    folie("Merksatz", weg(7) + kopfzeile("Sicherung, Merksatz", 4, "allein, dann alle"), "Unser Merksatz", auftrag("A6", "<b>Ergänze</b> den Merksatz auf dem Arbeitsblatt. <b>Lies</b> ihn danach deinem Partner vor.", "●○○ D–E") + '<p class="pr-hilfe"><b>Wortspeicher:</b> Mi-to-chond-ri-en · Trau-ben-zu-cker · Sau-er-stoff · Ener-gie</p>' +
          R.kurz("Bei der Zellatmung bauen die <b>Mitochondrien</b> den <b>Traubenzucker</b> mit <b>Sauerstoff</b> ab. Dabei entstehen Kohlenstoffdioxid, Wasser und <b>Energie</b>. Alle lebenden Zellen betreiben Zellatmung, am Tag und in der Nacht.", "Vorschlag zeigen") + '<p style="margin:16px 0 4px;font-size:22px"><b>Prüft</b> den Merksatz der Klasse. Das gehört hinein:</p>' +
          R.haken(("Die Mitochondrien sind der Ort.", "Traubenzucker und Sauerstoff werden gebraucht.", "Kohlenstoffdioxid, Wasser und Energie entstehen.", "Die Zellatmung läuft immer, am Tag und in der Nacht.")).replace("data-haken", 'data-haken class="za-eng"') + '<p class="pr-tipp" style="margin-top:12px">Nicht dasselbe: Beim Atmen holen wir Luft mit der Lunge. Die Zellatmung läuft in den Zellen ab.</p>' + LEIT, "ge-dicht"),

    folie("Alltag", weg(8) + kopfzeile("Transfer, Anwenden", 6, "zu zweit, dann tauschen"), "Zellatmung im Alltag", R.reiter((("A7 Kartoffel", R.zwei(auftrag("A7", "Eine Kartoffelknolle liegt im dunklen Keller. <b>Erkläre</b>, warum ihre Zellen trotzdem Zellatmung betreiben.", "●●○ E") + '<p class="pr-hilfe"><b>Satzanfang:</b> Die Zellen der Kartoffel leben, deshalb … Zellatmung braucht kein …</p>' + R.prueft(("Die Zellen leben.", "Lebende Zellen brauchen immer Energie.", "Zellatmung braucht kein Licht."), "Prüfe die Antwort deines Partners") + R.kurz("Die Zellen der Kartoffel leben und brauchen immer Energie. Sie gewinnen die Energie durch Zellatmung in den Mitochondrien. Dafür brauchen sie <b>kein Licht</b>.", "Vorschlag A7"),
          R.foto("kartoffeln", "Viele Kartoffeln in einem Korb") + R.nachweis("kartoffeln"), "minmax(0,1fr) 420px")),
          ("A8 Muskel", auftrag("A8", "<b>Erläutere</b>, warum Muskelzellen besonders viele Mitochondrien haben.", "●●● E–F") + '<p class="pr-hilfe"><b>Satzanfang:</b> Muskelzellen bewegen sich viel, deshalb … Mitochondrien liefern …</p>' + R.prueft(("Muskelzellen bewegen sich viel.", "Sie brauchen dafür viel Energie.", "Mitochondrien liefern die Energie."), "Prüfe die Antwort deines Partners") + R.kurz("Muskelzellen bewegen sich viel und brauchen deshalb viel Energie. Die Mitochondrien liefern die Energie durch Zellatmung. Viele Mitochondrien liefern mehr Energie.", "Vorschlag A8")))) + LEIT, "ge-dicht"),

    folie("Exit-Ticket", weg(9) + kopfzeile("Reflexion", 4, "allein, auf einem Zettel"), "Exit-Ticket", R.FRAGE + auftrag("A9", "<b>Beantworte</b> unsere Frage von heute in zwei Sätzen. <b>Erkläre</b> dabei die Wärme in Kanne A.", "●●○ E") + '<p class="pr-hilfe"><b>Satzbausteine:</b> Die Zellen bauen in den … Traubenzucker mit … ab. Dabei wird … frei, ein Teil davon ist …</p><div style="height:16px"></div>' + auftrag("A10", "<b>Notiere</b> einen Satz: Das ist mir noch unklar.", "●○○ D"), "ge-dicht"),
]
SKRIPT = """<script>
(function () {
  var k = document.getElementById("zanach"), g = document.getElementById("zamv"), f = document.getElementById("zafrage");
  k.onclick = function () { var ja = k.getAttribute("aria-pressed") !== "true"; k.setAttribute("aria-pressed", ja ? "true" : "false"); k.textContent = ja ? "Nach 1 Tag ausblenden" : "Nach 1 Tag zeigen"; g.setAttribute("class", "za-bild" + (ja ? " an" : "")); };
  /* Fortsetzung: Die eingetippte Frage gilt auf allen Folien danach */
  f.addEventListener("input", function () { var t = f.textContent.trim(); [].forEach.call(document.querySelectorAll("[data-leitfrage]"), function (e) { e.textContent = t; }); });
})();
</script>
"""

R.zeige("zellatmung", "Die Zellatmung (Bio 7)", "Präsentation Biologie Klasse 7: Wie Zellen aus Traubenzucker und Sauerstoff Energie gewinnen.", FOLIEN, STIL, SKRIPT)
