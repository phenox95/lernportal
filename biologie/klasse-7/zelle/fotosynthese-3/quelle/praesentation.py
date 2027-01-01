#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 7, Fotosynthese 3, Priestleys Versuch. Schreibt ../praesentation/index.html
Kerze: tools/zelle-bilder/kerze.py, Maus und Minze: tools/zelle-bilder/freistellen.py. Glasglocke und Wasserbad sind gezeichnet."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

F = "../../bilder/"
STIL = """
.f3-szene { display: block; width: 100%; height: auto; background: #0B1F14; }
.f3-szene .t { opacity: 0; -webkit-transition: opacity .7s; transition: opacity .7s; }
.f3-szene .t.an { opacity: 1; }
.f3-szene .f3-glas { -webkit-transition: -webkit-transform 1.4s ease-in-out; transition: transform 1.4s ease-in-out; }
.f3-szene .f3-hoch { -webkit-transform: translateY(-330px); transform: translateY(-330px); }
.f3-gas { fill: #fff; stroke: #0B1F14; stroke-width: 1.5; }
.f3-gas.co { fill: #F2B21B; }
@-webkit-keyframes f3flack { 0%, 100% { -webkit-transform: scale(1, 1); } 50% { -webkit-transform: scale(.985, 1.02); } }
@keyframes f3flack { 0%, 100% { transform: scale(1, 1); } 50% { transform: scale(.985, 1.02); } }
.f3-knoepfe .knopf { display: block; width: 100%; min-height: 44px; margin: 0 0 5px; padding-top: 4px; padding-bottom: 4px; font-size: 22px; text-align: left; }
#f3hok .ub-haken { font-size: 20px; }
.f3-knoepfe .knopf[disabled] { opacity: .45; cursor: default; }
.pr-dunkel .f3-knoepfe .knopf { color: #fff; border-color: rgba(255, 255, 255, .5); }
.f3-text { min-height: 190px; margin: 0 0 14px; }
.f3-text p { display: none; margin: 0 0 6px; font-size: 24px; line-height: 1.35; color: #fff; }
.f3-text p.an { display: block; }
.f3-beob { display: grid; grid-template-columns: 465px 465px minmax(0, 1fr); grid-gap: 6px 20px; margin-top: 12px; }
.f3-ok { grid-column: 3; grid-row: 1 / 3; }
.f3-ok .knopf { min-height: 42px; margin: 0; padding: 2px 18px; }
.f3-ok .ub-stand { display: block; margin: 6px 0 0; font-size: 18px; line-height: 1.25; }
.f3-beob > p { display: -webkit-flex; display: flex; -webkit-align-items: center; align-items: center; margin: 0; font-size: 20px; }
.f3-beob b { width: 94px; }
.f3-beob button { min-height: 42px; margin-right: 8px; padding: 2px 10px; white-space: nowrap; border: 2px solid var(--color-ink); background: var(--color-druck-papier); font: inherit; cursor: pointer; }
.f3-beob button[aria-pressed="true"] { background: #072311; color: #fff; }
.f3-beob .gut button[aria-pressed="true"] { background: #1F6A19; border-color: #1F6A19; }
.f3-beob .schlecht button[aria-pressed="true"] { background: #B3382C; border-color: #B3382C; }
.f3-antwort { position: relative; margin: 6px 0 0 34px; }
.f3-antwort .ub-schreib { padding-right: 90px; }
.f3-antwort .f3-foto { position: absolute; right: 6px; top: 6px; min-height: 42px; margin: 0; padding: 2px 14px; font-size: 18px; background: var(--color-paper-2); }
.f3-antwort > img { display: block; max-width: 100%; height: 150px; border: 2px solid var(--color-ink); cursor: pointer; }
.f3-antwort > img.gross { position: fixed; z-index: 60; left: 40px; top: 30px; width: auto; max-width: 1140px; height: 640px; }
.f3-auf + .f3-auf { margin-top: 18px; }
.f3-schema { position: relative; }
.f3-balken { margin: 10px 0 16px; }
.f3-balken i { display: block; height: 42px; background: #1F6A19; }
.f3-balken + .f3-balken i { background: #8A5A00; }
.f3-regler { display: block; width: 100%; height: 44px; margin: 6px 0; }
html.lp-lesen-schmal .pr-folie .f3-ok { grid-column: auto !important; grid-row: auto !important; }
html.lp-lesen-schmal .pr-folie .f3-beob b { width: 80px !important; }
html.lp-lesen-schmal .pr-folie .f3-antwort { margin-left: 0; }
@media (prefers-reduced-motion: reduce) { .f3-szene .f3-glas { -webkit-transition: none; transition: none; } }
"""
DEFS = """<defs>
<linearGradient id="f3gl" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".34"/><stop offset=".07" stop-color="#fff" stop-opacity=".1"/><stop offset=".2" stop-color="#fff" stop-opacity=".03"/><stop offset=".8" stop-color="#fff" stop-opacity=".02"/><stop offset=".94" stop-color="#fff" stop-opacity=".1"/><stop offset="1" stop-color="#fff" stop-opacity=".3"/></linearGradient>
<linearGradient id="f3wa" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#8FC6CF" stop-opacity=".55"/><stop offset="1" stop-color="#2E6A78" stop-opacity=".75"/></linearGradient>
<linearGradient id="f3ho" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#B98A55"/><stop offset="1" stop-color="#6E4A28"/></linearGradient>
<radialGradient id="f3li"><stop offset="0" stop-color="#FFC861" stop-opacity=".5"/><stop offset="1" stop-color="#FFC861" stop-opacity="0"/></radialGradient>
<filter id="f3un" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4"/></filter></defs>"""
RAUCH = '<path d="M%d %d c-9 -16 9 -26 1 -44 c-8 -17 8 -27 2 -46" fill="none" stroke="#d9dfe0" stroke-width="5" stroke-linecap="round" opacity=".45" filter="url(#f3un)"/>'


def kerze(x, unten, an_id, aus_id, an_an, hoch=210):
    """Kerze mit und ohne Flamme an derselben Stelle. x: Mitte, unten: Standhöhe"""
    b = hoch * 220 / 600
    lage = 'x="%.1f" y="%.1f" width="%.1f" height="%d"' % (x - b * .47, unten - hoch * .975, b, hoch)
    return ('<g id="%s" class="t%s"><circle cx="%d" cy="%d" r="120" fill="url(#f3li)"/><image href="%skerze-an.webp" %s/></g><g id="%s" class="t%s"><image href="%skerze-aus.webp" %s/>%s</g>'
            % (an_id, " an" if an_an else "", x, unten - hoch * .55, F, lage, aus_id, "" if an_an else " an", F, lage, RAUCH % (x, unten - hoch * .4)))


def glas(id_=""):
    """Glasglocke, 320 breit, 370 hoch, Ursprung oben links"""
    return ('<g%s><path d="M4 368 V150 C4 60 62 22 160 22 C258 22 316 60 316 150 V368" fill="url(#f3gl)" stroke="#dfeeea" stroke-opacity=".75" stroke-width="3"/><path d="M12 366 V152 C12 68 68 30 160 30 C252 30 308 68 308 152 V366" fill="none" stroke="#fff" stroke-opacity=".18" stroke-width="2"/>'
            '<circle cx="160" cy="10" r="12" fill="#fff" fill-opacity=".2" stroke="#dfeeea" stroke-opacity=".75" stroke-width="3"/><path d="M34 210 V152 C34 104 56 72 96 56" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="7" stroke-linecap="round"/><path d="M36 262 V234" stroke="#fff" stroke-opacity=".45" stroke-width="7" stroke-linecap="round"/><path d="M292 330 V170" stroke="#fff" stroke-opacity=".22" stroke-width="5" stroke-linecap="round"/></g>' % id_)


def wanne(x, y, b):
    """Wasserbad vor den Glocken, durchsichtig"""
    return '<path d="M%d %d v96 q0 12 12 12 h%d q12 0 12 -12 v-96" fill="url(#f3wa)" stroke="#dfeeea" stroke-opacity=".7" stroke-width="3"/><path d="M%d %d h%d" stroke="#E4F6F5" stroke-opacity=".8" stroke-width="3"/>' % (x, y, b - 24, x, y + 18, b)


def brett(x, y, b):
    return '<rect x="%d" y="%d" width="%d" height="14" rx="3" fill="url(#f3ho)"/><rect x="%d" y="%d" width="16" height="60" fill="#5E3F22"/><rect x="%d" y="%d" width="16" height="60" fill="#5E3F22"/>' % (x, y, b, x + 26, y + 14, x + b - 42, y + 14)


def minze(x, unten, hoch=170):
    b = hoch * 565 / 700
    return '<image href="%sminze.webp" x="%d" y="%d" width="%d" height="%d"/>' % (F, x - b / 2, unten - hoch, b, hoch)


def maus(x, unten, breit=130, liegt=False):
    h = breit * 321 / 700
    if liegt:
        return '<image href="%smaus.webp" x="0" y="0" width="%d" height="%d" transform="translate(%d %d) scale(1 -.86) rotate(4)"/>' % (F, breit, h, x - breit / 2, unten + 6)
    return '<image href="%smaus.webp" x="%d" y="%d" width="%d" height="%d"/>' % (F, x - breit / 2, unten - h + 2, breit, h)


def gase(x, sauer, kohlen, klasse):
    """Teilchen in einer Glocke. Kreis = Sauerstoff, Quadrat = Kohlenstoffdioxid. Anzahl nur als Modell"""
    orte = ((70, 110), (120, 70), (170, 92), (220, 66), (262, 116), (60, 176), (110, 138), (160, 150), (212, 134), (270, 180), (64, 246), (120, 208), (252, 238), (180, 196), (276, 290))
    n = sauer + kohlen
    kreis = {round(i * n / sauer) for i in range(sauer)}
    return '<g class="%s">%s</g>' % (klasse, "".join('<circle class="f3-gas" cx="%d" cy="%d" r="9"/>' % (x + a, b + 26) if i in kreis else '<rect class="f3-gas co" x="%d" y="%d" width="16" height="16"/>' % (x + a - 8, b + 18) for i, (a, b) in enumerate(orte[:n])))


IMPULS = ('<svg class="f3-szene" id="f3i" viewBox="0 0 560 500" role="img" aria-label="Versuch: Eine Kerze unter einer Glasglocke, später mit einer Pflanze"><title>Kerze unter der Glasglocke</title>' + DEFS + brett(120, 372, 300) + '<g id="ipl" class="t">' + minze(202, 372, 172) + '</g>' +
          kerze(320, 372, "ian", "iaus", True, 230) + '<g transform="translate(110 56)">' + glas(' id="igl" class="f3-glas f3-hoch"') + '</g>' + wanne(50, 384, 460) + '<text id="itag" x="280" y="34" text-anchor="middle" font-family="Andika, sans-serif" font-size="26" font-weight="700" fill="#F2B21B"></text></svg>')


def glocke(x, s, pflanze):
    kx = x + (235 if pflanze else 120)
    mx = x + (165 if pflanze else 232)
    return (brett(x + 22, 356, 276) + ('<g>' + minze(x + 88, 356, 176) + '</g>' if pflanze else "") + kerze(kx, 356, "k%san" % s, "k%saus" % s, False, 190) + '<g id="m%ssitzt" class="t">%s</g>' % (s, maus(mx, 356)) + ("" if pflanze else '<g id="mAliegt" class="t">%s</g>' % maus(mx, 356, liegt=True)) +
            (gase(x, 11, 4, "t f3-luft") if pflanze else gase(x, 3, 12, "t f3-luft")) + '<g transform="translate(%d 40)">%s</g>' % (x, glas()))


VERSUCH = ('<svg class="f3-szene" id="f3v" viewBox="0 0 800 500" role="img" aria-label="Zwei Glasglocken im Wasserbad. Glocke A ohne Pflanze, Glocke B mit Minze">' + DEFS + glocke(50, "A", False) + glocke(430, "B", True) + wanne(20, 368, 760) +
           '<g font-family="Andika, sans-serif" font-size="22" font-weight="700" fill="#fff" text-anchor="middle"><text x="210" y="456">Glocke A: ohne Pflanze</text><text x="590" y="456">Glocke B: mit Minzzweig</text><text id="f3ttl" x="400" y="27" fill="#F2B21B">Beginn: Die Kerzen sind erloschen</text></g></svg>')


def pfeil(d, spitze, text, x, y, farbe):
    return '<path d="%s" fill="none" stroke="%s" stroke-width="6"/><path d="M-20 -11 L0 0 L-20 11Z" fill="%s" transform="translate(%s)"/><text x="%d" y="%d" fill="%s">%s</text>' % (d, farbe, farbe, spitze, x, y, farbe, text)


SCHEMA = ('<svg class="f3-szene" style="background:#fff" viewBox="0 0 760 520" role="img" aria-label="Oben links scheint Licht auf eine Pflanze. Rechts sind eine Maus und eine Kerze."><defs><radialGradient id="f3so"><stop offset="0" stop-color="#FFE08A"/><stop offset=".45" stop-color="#F9C338"/><stop offset="1" stop-color="#F9C338" stop-opacity="0"/></radialGradient></defs>'
          '<circle cx="62" cy="58" r="90" fill="url(#f3so)"/><path d="M104 92 L142 128" stroke="#C98A00" stroke-width="6"/><path d="M-20 -11 L0 0 L-20 11Z" fill="#C98A00" transform="translate(152 138) rotate(43)"/>' + minze(175, 420, 270) + maus(620, 150, 210) +
          '<g transform="translate(560 260)"><rect width="120" height="196" fill="#0B1F14"/><image href="%skerze-an.webp" x="32" y="8" width="66" height="180"/></g>' % F +
          '<g font-family="Andika, sans-serif" font-size="24" font-weight="700" fill="#1b241d" text-anchor="middle"><text x="150" y="82">Licht</text><text x="175" y="456">Pflanze</text><text x="620" y="186">Maus</text><text x="620" y="488">Kerze</text>'
          '<g id="f3lsg" class="t" font-size="20">' + pfeil("M300 200 L486 90", "502 81) rotate(-30", "Sauerstoff", 366, 118, "#1F6A19") + pfeil("M520 158 L334 266", "318 275) rotate(150", "Kohlenstoffdioxid", 516, 246, "#8A5A00") + pfeil("M300 320 L530 320", "548 320", "Sauerstoff", 420, 310, "#1F6A19") + pfeil("M548 400 L318 400", "300 400) rotate(180", "Kohlenstoffdioxid", 420, 430, "#8A5A00") + '</g></g></svg>')


def antwort(name, muster, hoch=54):
    """Schreibfeld mit Foto-Knopf und Musterlösung. Das Foto bleibt nur im Browser"""
    return '<div class="f3-antwort" data-antwort>%s<button type="button" class="knopf f3-foto">Foto</button><input type="file" accept="image/*" hidden><img alt="Foto einer Lösung aus der Klasse" hidden></div><div style="margin-left:34px">%s</div>' % (R.schreib("Antwort zu " + name, "Antwort tippen oder Foto", hoch), R.kurz(muster, "Mit Musterlösung vergleichen"))


def aufgabe(n, text, stufe, muster):
    return '<div class="f3-auf">%s%s</div>' % (auftrag(n, text, stufe), antwort("Aufgabe %s" % n, muster))


KN = lambda id_, text, zu=True: '<button type="button" class="knopf" id="%s"%s>%s</button>' % (id_, " disabled" if zu else "", text)  # noqa: E731
TIPP = '<p class="pr-tipp" style="margin-top:16px">Schreibt zuerst eure Antwort auf. Dann vergleicht ihr mit der Musterlösung. Foto von einem Heft: ohne Namen.</p>'
FOLIEN = [
    titel(R.PHASE, "Eine Kerze unter Glas", "Fotosynthese, Teil 3", R.FOTOS.figur("kerze", "Eine brennende Kerze hinter Glas", "Eine Kerze hinter Glas.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, schriftlich"), "Was braucht die Fotosynthese?", auftrag(1, "<b>Nenne</b> zwei Bedingungen, die eine Pflanze für die Fotosynthese braucht.", "●○○ D") + R.kurz("<b>Licht</b> und <b>Kohlenstoffdioxid</b> (auch Wasser).") + '<div style="height:18px"></div><div data-ablegen>' + auftrag(2, "<b>Ergänze</b> die Wortgleichung.", "●○○ D–E") +
          R.gleichung(("{Kohlenstoffdioxid|Wasser}", "+", "{Wasser|Kohlenstoffdioxid}", "→", "{Traubenzucker|Sauerstoff}", "+", "{Sauerstoff|Traubenzucker}")) + '<p class="pr-tipp" style="margin:0 0 12px">mit Licht, im Chloroplast</p>' + R.vorrat("Sauerstoff", "Wasser", "Traubenzucker", "Kohlenstoffdioxid") + R.knoepfe(True) + '</div>', "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 0, "alle, wir sehen zu"), "Ein Versuch von 1771", R.zwei(IMPULS, '<div class="f3-text"><p class="an">1771: Eine Kerze brennt.</p><p id="s1">Unter der Glasglocke erlischt sie.</p><p id="s2">Eine Pflanze wird dazugestellt.</p><p id="s5">Eine Woche vergeht.</p><p id="s3">Dann wird eine neue Kerze angezündet.</p><p id="s4"><b>Sie brennt.</b></p></div><div class="f3-knoepfe">' +
          KN("st1", "1 Glasglocke aufsetzen", False) + KN("st2", "2 Pflanze dazustellen") + KN("st3", "3 Eine Woche warten") + KN("st4", "4 Kerze anzünden") + KN("ir", "Zurücksetzen", False) + '</div>', "560px minmax(0,1fr)") + R.nachweis("kerze", "minze"), "ge-dicht pr-dunkel"),

    fragenfeld(0, ["Was fällt euch auf?", "Was überrascht euch?", "Was wollt ihr herausfinden?", "Welche Frage stellt sich euch?"]),

    folie("M1 lesen", kopfzeile("Erarbeitung, M1", 7, "allein, Arbeitsblatt Seite 1"), "Ein Versuch aus dem Jahr 1771", R.zwei(R.lesetext(("Joseph Priestley (1733–1804) war ein englischer Naturforscher. Er wollte wissen, was mit der Luft passiert, wenn Lebewesen sie nutzen.", "Dazu stellte er zwei Glasglocken in ein Wasserbad. So konnte keine Luft hinein oder hinaus. Unter jede Glocke setzte er eine brennende Kerze. Die Kerzen erloschen nach kurzer Zeit. Priestley nannte die Luft nun „verdorben“.",
          "In Glocke A änderte er nichts. In Glocke B stellte er einen Minzzweig dazu. Beide Glocken standen eine Woche an einem hellen Platz. Danach zündete er in jeder Glocke eine neue Kerze an. Zuletzt setzte er in jede Glocke eine Maus."), "M1", "Text nach dem historischen Versuch von J. Priestley (1771/72), vereinfacht."),
          R.foto("priestley-buch", "Titelseite des Buches: Experiments and Observations on Different Kinds of Air, by Joseph Priestley, London 1775", "Priestleys Buch über die Luft") + R.nachweis("priestley-buch"), "minmax(0,1fr) 262px"), "ge-dicht"),

    folie("Hypothese", kopfzeile("Erarbeitung, Hypothese", 0, "allein, Arbeitsblatt Seite 1"), "Was ist „verdorbene Luft“?", aufgabe("L", "<b>Lies</b> M1 und markiere die wichtigsten Wörter. <b>Beschreibe</b> danach in einem Satz, was Priestley in Glocke B anders macht als in Glocke A.", "●○○ D", "In Glocke B stellt Priestley einen Minzzweig (eine Pflanze) dazu. In Glocke A nicht.") +
          aufgabe(1, "<b>Stelle</b> eine Hypothese <b>auf</b>, was Priestley mit „verdorbener Luft“ gemeint haben könnte. Schreibe sie auf, bevor du den Versuch ansiehst.", "●●○ E", "Zum Beispiel: Es fehlt etwas, das die Kerze braucht (Sauerstoff). Andere begründete Hypothesen gelten auch.") + '<p class="pr-hilfe" style="margin-top:16px"><b>Satzanfang:</b> Ich vermute, dass in der verdorbenen Luft …, weil die Kerze …</p>', "ge-dicht"),

    folie("Versuch", kopfzeile("Erarbeitung, M2", 3, "alle"), "Priestleys Versuch", R.zwei(VERSUCH, '<div data-haken id="f3hok"><button type="button" class="ub-haken" aria-pressed="false">Meine Hypothese (Aufgabe 1) steht auf dem Blatt.</button></div><div class="f3-knoepfe" style="margin-top:12px">' + KN("bw", "1 Eine Woche warten") + KN("bk", "2 Neue Kerzen anzünden") + KN("bm", "3 Mäuse hineinsetzen") + KN("bl", "Luft sichtbar machen") + KN("rs", "Zurücksetzen", False) +
          '</div><p class="pr-tipp" id="f3luft" style="margin:4px 0" hidden>Kreis: Sauerstoff. Quadrat: Kohlenstoffdioxid (Modell).</p><p class="pr-tipp" style="margin:4px 0 0">Die Mäuse werden sofort wieder herausgenommen und erholen sich.</p>', "630px minmax(0,1fr)") +
          '<div class="f3-beob ub-voll" id="f3b">' + "".join('<p data-ok="%s"><b>%s</b>%s</p>' % (ok, n, "".join('<button type="button" aria-pressed="false">%s</button>' % x for x in w)) for n, ok, w in (("A, Kerze", "erlischt", ("brennt", "erlischt")), ("B, Kerze", "brennt", ("brennt", "erlischt")), ("A, Maus", "liegt ohnmächtig", ("sitzt munter", "liegt ohnmächtig")), ("B, Maus", "sitzt munter", ("sitzt munter", "liegt ohnmächtig")))) +
          '<div class="f3-ok"><button type="button" class="knopf voll" id="oc">Prüfen</button><span class="ub-stand" id="om" role="status"></span></div></div>', "ge-dicht"),

    folie("Aufgaben 2 und 3", kopfzeile("Erarbeitung, Auswerten", 4, "allein, Arbeitsblatt Seite 2"), "Was geschieht in den Glocken?", aufgabe(2, "<b>Vergleiche</b> Glocke A und Glocke B nach einer Woche mit M2: Was geschieht mit Kerze und Maus?", "●○○ D–E", "Glocke A: Die neue Kerze erlischt, die Maus liegt ohnmächtig. Glocke B: Die Kerze brennt, die Maus sitzt munter.") +
          aufgabe(3, "<b>Erkläre</b> mit der Wortgleichung, warum die Kerze in Glocke B wieder brennt.", "●●○ E", "Kohlenstoffdioxid + Wasser → Traubenzucker + Sauerstoff (mit Licht). Die Pflanze bildet Sauerstoff. Die Kerze braucht Sauerstoff zum Brennen. Darum brennt sie in Glocke B wieder.") + TIPP, "ge-dicht"),

    folie("Aufgaben 4 und 5", kopfzeile("Erarbeitung, Auswerten", 4, "allein, dann zu zweit, Arbeitsblatt Seite 2"), "Passt deine Hypothese?", aufgabe(4, "<b>Gib an</b>, ob deine Hypothese aus Aufgabe 1 zur Beobachtung in M2 passt.", "●●○ E", "Sie passt, wenn du vermutet hast, dass in der verdorbenen Luft etwas fehlt, das die Pflanze wieder bildet (Sauerstoff). Sonst: Hypothese überarbeiten.") +
          aufgabe(5, "<b>Erkläre</b>, woher die Pflanze in Glocke B das Kohlenstoffdioxid für die Fotosynthese bekommt.", "●●○ E", "Aus der Luft in der Glocke: Die Kerze bildet beim Brennen Kohlenstoffdioxid, Tiere wie die Maus atmen es aus.") + '<p class="pr-hilfe" style="margin-top:16px"><b>Tipp zu 5:</b> Was entsteht, wenn eine Kerze brennt? Was atmet eine Maus aus?</p><p class="pr-tipp">Schnell fertig? Aufgaben 10 bis 12 am Ende (●●●).</p>', "ge-dicht"),

    folie("Schema", kopfzeile("Sicherung", 4, "allein, mit Stift, Arbeitsblatt Seite 3"), "Der Austausch der Gase", R.zwei(SCHEMA, auftrag(6, "<b>Zeichne</b> vier Pfeile ein und <b>beschrifte</b> sie mit Sauerstoff oder Kohlenstoffdioxid.", "●●○ E") + '<p class="pr-hilfe"><b>Frage dich bei jedem Pfeil:</b> Wer gibt das Gas ab? Wer nimmt es auf?<br><b>Wortspeicher:</b> Sau-er-stoff · Koh-len-stoff-di-oxid</p><p class="pr-tipp">Auf dem Arbeitsblatt zeichnest du selbst. Hier zeichnet ein Kind mit dem Stift (Taste P).</p><button type="button" class="knopf" id="f3lk" aria-pressed="false">Lösung zeigen</button>', "740px minmax(0,1fr)") + R.nachweis("minze", "maus", "kerze"), "ge-dicht"),

    folie("Partner prüft", kopfzeile("Sicherung", 2, "zu zweit"), "Prüft euer Schema gegenseitig", auftrag(7, "<b>Prüfe</b> das Schema deines Partners mit der Checkliste. Tauscht die Blätter. Hake ab, was stimmt.", "●●○ E") + R.haken(("Von der Pflanze gehen zwei Pfeile weg: zur Maus und zur Kerze.", "An den Pfeilen von der Pflanze weg steht Sauerstoff.", "Zur Pflanze führen zwei Pfeile: von der Maus und von der Kerze.", "An den Pfeilen zur Pflanze hin steht Kohlenstoffdioxid.")) + '<p class="pr-hilfe" style="margin-top:18px"><b>Sagt euch zum Schluss:</b> „Das ist dir gut gelungen: …“ und „Das kannst du noch verbessern: …“</p>', "ge-dicht"),

    folie("Merksatz", kopfzeile("Sicherung, Merksatz", 4, "zu zweit, dann alle"), "Unser Merksatz", R.FRAGE + auftrag(8, "<b>Formuliere</b> mit deinem Partner einen Merksatz: Wie verändern Pflanzen die Luft? Schreibt ihn auf das Arbeitsblatt.", "●●○ E") + '<p class="pr-hilfe"><b>Satzbausteine:</b> Pflanzen nehmen bei der … auf. Sie bilden … Tiere und Kerzen verbrauchen … und geben … ab.</p>' + R.schreib("Merksatz der Klasse", "Merksatz der Klasse", 60) +
          R.prueft(("Fotosynthese wird genannt.", "Pflanzen bilden Sauerstoff.", "Pflanzen nehmen Kohlenstoffdioxid auf.", "Tiere oder Kerzen liefern das Kohlenstoffdioxid."), "Das gehört in einen guten Merksatz") + R.kurz("Pflanzen nehmen bei der Fotosynthese Kohlenstoffdioxid auf und bilden Sauerstoff. Tiere und brennende Kerzen verbrauchen Sauerstoff und geben Kohlenstoffdioxid ab. So verändern Pflanzen die Luft.", "Vorschlag zeigen"), "ge-dicht"),

    folie("Exit-Ticket", kopfzeile("Reflexion", 4, "allein, Arbeitsblatt Seite 3"), "Exit-Ticket", R.FRAGE + aufgabe(9, "Ein Aquarium steht hell am Fenster. Es enthält Fische und Wasserpflanzen. <b>Erkläre</b> in zwei Sätzen, warum die Fische genug Sauerstoff haben.", "●●○ E", "Die Wasserpflanzen nehmen Kohlenstoffdioxid auf und bilden bei der Fotosynthese Sauerstoff (mit Licht). Die Fische atmen Sauerstoff ein und Kohlenstoffdioxid aus. So bekommen die Pflanzen wieder Kohlenstoffdioxid.") + '<p class="pr-hilfe" style="margin-top:16px"><b>Satzanfang:</b> Die Pflanzen nehmen … auf und bilden … Die Fische …</p>', "ge-dicht"),

    R.ich_kann(2, ["Ich kann <b>beschreiben</b>, was Priestley in seinem Versuch beobachtet hat.", "Ich kann mit der Wortgleichung <b>erklären</b>, warum die Kerze in Glocke B wieder brennt.", "Ich kann <b>erklären</b>, wie Pflanzen und Tiere die Luft gegenseitig verändern."]),

    folie("Zusatz", kopfzeile("Vertiefung", 0, "für Schnelle, Arbeitsblatt Seite 4"), "Zusatz für Schnelle", '<div data-einzeln>' + aufgabe(10, "Eine Schülerin wiederholt den Versuch. Im Winter bei kurzen Tagen wird die Maus in Glocke B nach einiger Zeit wieder schwach. Im Sommer geschieht das nicht. <b>Stelle</b> eine Hypothese <b>auf</b>, die den Unterschied erklärt.", "●●● F", "Im Winter ist es kürzer hell. Die Pflanze bekommt weniger Licht und bildet weniger Sauerstoff. Maus und Kerze verbrauchen mehr, als die Pflanze bildet. Im Sommer reicht der Sauerstoff.") +
          aufgabe(11, "<b>Begründe</b>, warum Priestley Glocke A ohne Pflanze braucht (Kontrollversuch).", "●●● F", "Glocke A zeigt, was ohne Pflanze geschieht. Nur im Vergleich sieht man, dass die Pflanze die Luft verändert und nicht die Zeit.") + aufgabe(12, "<b>Beurteile</b>, ob die Mäuse für den Versuch nötig waren.", "●●● F", "Die Kerze zeigt schon, ob Sauerstoff vorhanden ist. Die Maus zeigt zusätzlich, dass Tiere die Luft brauchen, aber nötig ist sie nicht. Jede begründete Beurteilung gilt.") + '</div>', "ge-dicht"),

    folie("Modell zu Aufgabe 10", kopfzeile("Vertiefung, Modell zu Aufgabe 10", 0, ""), "Prüfe deine Hypothese am Modell", R.zwei('<p style="margin:0;font-size:26px">Licht pro Tag: <b id="hh">12</b> <b>Stunden</b></p><input class="f3-regler" type="range" id="sl" min="4" max="16" value="12" aria-label="Stunden Licht pro Tag"><p style="margin:0 0 22px"><button type="button" class="knopf" id="w8">Winter (8 Stunden)</button> <button type="button" class="knopf" id="s15">Sommer (15 Stunden)</button></p>'
          '<div class="f3-balken">Sauerstoff, den die Pflanze bildet<i id="bb"></i></div><div class="f3-balken">Sauerstoff, den Maus und Kerze verbrauchen<i style="width:56.25%"></i></div><p id="mm" role="status" style="font-weight:700"></p><p class="pr-tipp">Modell, keine Messwerte. Die Grenze ist ausgedacht, damit man den Zusammenhang sieht.</p>',
          '<svg class="f3-szene" id="f3m" viewBox="0 0 400 480" role="img" aria-label="Maus und Minze unter der Glasglocke">' + DEFS + brett(62, 356, 276) + minze(130, 356, 190) + '<g id="mo" class="t">' + maus(260, 356, 135) + '</g><g id="ml" class="t">' + maus(260, 356, 135, True) + '</g><g transform="translate(40 40)">' + glas() + '</g>' + wanne(16, 368, 368) + '</svg>', "minmax(0,1fr) 420px"), "ge-dicht"),
]
SKRIPT = """<script>
(function () {
  "use strict";
  function $(id) { return document.getElementById(id); }
  var T = [], V = [];
  function tm(f, ms) { T.push(setTimeout(f, ms)); }
  function stop() { T.forEach(clearTimeout); V.forEach(clearInterval); T = []; V = []; }
  function an(id, ja) { var e = $(id), k = (e.getAttribute("class") || "").replace(/ ?\\ban\\b/g, ""); e.setAttribute("class", k + (ja ? " an" : "")); }
  function frei(id, ja) { $(id).disabled = !ja; }
  function woche(feld, fertig) { var d = 0, iv = setInterval(function () { d++; $(feld).textContent = "Tag " + d; if (d >= 7) { clearInterval(iv); fertig(); } }, 450); V.push(iv); }

  /* Impuls */
  function glockeHoch(ja) { $("igl").setAttribute("class", "f3-glas" + (ja ? " f3-hoch" : "")); }
  function flamme(ja) { an("ian", ja); an("iaus", !ja); }
  $("st1").onclick = function () { frei("st1", false); glockeHoch(false); tm(function () { flamme(false); an("s1", true); frei("st2", true); }, 3200); };
  $("st2").onclick = function () { frei("st2", false); an("ipl", true); an("s2", true); tm(function () { frei("st3", true); }, 900); };
  $("st3").onclick = function () { frei("st3", false); woche("itag", function () { $("itag").textContent = "Eine Woche später"; an("s5", true); frei("st4", true); }); };
  $("st4").onclick = function () { frei("st4", false); an("s3", true); flamme(true); tm(function () { an("s4", true); }, 1400); };
  $("ir").onclick = function () { stop(); glockeHoch(true); flamme(true); an("ipl", false); $("itag").textContent = ""; ["s1", "s2", "s3", "s4", "s5"].forEach(function (x) { an(x, false); }); frei("st1", true); ["st2", "st3", "st4"].forEach(function (x) { frei(x, false); }); };

  /* Versuch M2 */
  var haken = $("f3hok").querySelector("button"), laeuft = false;
  function kerze(s, ja) { an("k" + s + "an", ja); an("k" + s + "aus", !ja); }
  function luft(ja) { [].forEach.call($("f3v").querySelectorAll(".f3-luft"), function (g) { g.setAttribute("class", "t f3-luft" + (ja ? " an" : "")); }); $("f3luft").hidden = !ja; $("bl").setAttribute("aria-pressed", ja ? "true" : "false"); }
  function sagt(t) { $("f3ttl").textContent = t; }
  function bereit() { if (!laeuft) frei("bw", haken.getAttribute("aria-pressed") === "true"); }
  haken.addEventListener("click", function () { setTimeout(bereit, 0); });
  $("bw").onclick = function () { laeuft = true; frei("bw", false); woche("f3ttl", function () { sagt("Nach einer Woche"); frei("bk", true); }); };
  $("bk").onclick = function () { frei("bk", false); kerze("A", true); kerze("B", true); sagt("Neue Kerzen werden angezündet"); tm(function () { kerze("A", false); sagt("Glocke A: Die Kerze erlischt. Glocke B: Sie brennt."); frei("bm", true); }, 1800); };
  $("bm").onclick = function () { frei("bm", false); an("mAsitzt", true); an("mBsitzt", true); sagt("Die Mäuse sind in den Glocken"); tm(function () { an("mAsitzt", false); an("mAliegt", true); sagt("Beobachtung: Kerze und Maus"); frei("bl", true); }, 1100); };
  $("bl").onclick = function () { luft($("bl").getAttribute("aria-pressed") !== "true"); };
  var zeilen = [].slice.call($("f3b").querySelectorAll("p"));
  zeilen.forEach(function (z) {
    [].forEach.call(z.querySelectorAll("button"), function (b) { b.onclick = function () { [].forEach.call(z.querySelectorAll("button"), function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); }); z.className = ""; }; });
  });
  $("oc").onclick = function () {
    var gut = 0, leer = 0;
    zeilen.forEach(function (z) { var w = z.querySelector('[aria-pressed="true"]'); if (!w) { leer++; z.className = ""; return; } var ok = w.textContent === z.getAttribute("data-ok"); if (ok) gut++; z.className = ok ? "gut" : "schlecht"; });
    $("om").textContent = gut === 4 ? "Alles richtig." : leer ? "Wähle in jeder Zeile eine Angabe." : "Sieh dir die Glocken noch einmal an.";
    $("om").className = "ub-stand " + (gut === 4 ? "richtig" : "falsch");
  };
  $("rs").onclick = function () {
    stop(); laeuft = false; kerze("A", false); kerze("B", false); ["mAsitzt", "mAliegt", "mBsitzt"].forEach(function (x) { an(x, false); }); luft(false); sagt("Beginn: Die Kerzen sind erloschen"); ["bk", "bm", "bl"].forEach(function (x) { frei(x, false); }); bereit();
    zeilen.forEach(function (z) { z.className = ""; [].forEach.call(z.querySelectorAll("button"), function (x) { x.setAttribute("aria-pressed", "false"); }); }); $("om").textContent = "";
  };

  $("f3lk").onclick = function () { var ja = $("f3lk").getAttribute("aria-pressed") !== "true"; $("f3lk").setAttribute("aria-pressed", ja ? "true" : "false"); $("f3lk").textContent = ja ? "Lösung verdecken" : "Lösung zeigen"; an("f3lsg", ja); };

  /* Foto einer Lösung: bleibt nur im Browser, wird nicht gespeichert oder gesendet */
  [].forEach.call(document.querySelectorAll("[data-antwort]"), function (w) {
    var ein = w.querySelector("input"), kn = w.querySelector(".f3-foto"), feld = w.querySelector(".ub-schreib"), img = w.querySelector("img"), url = null;
    function weg() { if (url) URL.revokeObjectURL(url); url = null; img.removeAttribute("src"); img.className = ""; img.hidden = true; feld.hidden = false; kn.textContent = "Foto"; }
    function zeige(f) { if (!f || !/^image\\//.test(f.type)) return; weg(); url = URL.createObjectURL(f); img.src = url; img.hidden = false; feld.hidden = true; kn.textContent = "Foto entfernen"; }
    kn.onclick = function () { if (url) weg(); else ein.click(); };
    ein.onchange = function () { zeige(ein.files[0]); ein.value = ""; };
    img.onclick = function () { img.className = img.className ? "" : "gross"; };
    w.addEventListener("paste", function (e) { var it = [].filter.call((e.clipboardData && e.clipboardData.items) || [], function (i) { return /^image\\//.test(i.type); })[0]; if (it) { e.preventDefault(); zeige(it.getAsFile()); } });
    w.addEventListener("dragover", function (e) { e.preventDefault(); });
    w.addEventListener("drop", function (e) { e.preventDefault(); if (e.dataTransfer.files[0]) zeige(e.dataTransfer.files[0]); });
  });

  /* Modell zu Aufgabe 10 */
  function mod() { var h = +$("sl").value, ok = h >= 9; $("hh").textContent = h; $("bb").style.width = (h / 16 * 100) + "%"; $("mm").textContent = ok ? "Die Maus bekommt genug Sauerstoff und ist munter." : "Es entsteht zu wenig Sauerstoff. Die Maus wird schwach."; an("mo", ok); an("ml", !ok); }
  $("sl").addEventListener("touchstart", function (e) { e.stopPropagation(); });
  $("sl").oninput = mod; $("w8").onclick = function () { $("sl").value = 8; mod(); }; $("s15").onclick = function () { $("sl").value = 15; mod(); }; mod();
})();
</script>
"""

R.zeige("fotosynthese-3", "Fotosynthese 3: Priestley und die Maus (Bio 7)", "Präsentation Biologie Klasse 7: Priestleys Versuch mit Kerze, Minze und Maus unter der Glasglocke.", FOLIEN, STIL, SKRIPT)
