"""Folien für die drei Impfen-Präsentationen (impfen, impfen-usa, impfen-doppelstunde), damit gleiche Folien nur einmal gepflegt werden.
Verhalten: ../impfen/assets/praes-impfen.js, Rollentexte: ../impfen/assets/rollen.js, Handyseite der Rollen: ../impfen/rolle/"""
import re

import reihe as R
from praes_garden import auftrag, bild, e, folie, fragenfeld, kopfzeile, qr
from praes_uebung import knoepfe, zwei

IMPFUNG = "../../../../../assets/garden/bilder/impfung/"
SKRIPT = '<script src="../../impfen/assets/rollen.js" defer></script>\n<script src="../../impfen/assets/praes-impfen.js" defer></script>\n'
ROLLEN = (("A", "Mutter"), ("B", "Kinderärztin"), ("C", "Vater von Mia"), ("D", "Jurist"))
VORLESEN = '<p class="pr-tipp">Du arbeitest allein und leise. Du darfst dir die Aufgabe vorlesen lassen.</p>'
FUNKTION = '<span class="im-l"><i></i>geimpft</span><span class="im-l"><i class="U"></i>ungeimpft, gesund</span><span class="im-l"><i class="K"></i>erkrankt</span>'

STIL = """
.im-stufen { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-gap: 16px; margin-top: 16px; }
.im-stufe { background: var(--color-paper-2); }
.im-stufe > div { height: 170px; overflow: hidden; background: #fff; text-align: center; }
.im-stufe img { display: block; width: 100%; height: 170px; object-fit: cover; }
.im-stufe .im-zelle { display: inline-block; width: 78px; height: 78px; margin: 46px 1px 0; object-fit: contain; }
.im-stufe .im-zelle.gross { width: 132px; height: 132px; margin-top: 19px; }
.im-stufe p { margin: 0; padding: 10px 14px 14px; font-size: 20px; line-height: 1.32; }
.im-wort { padding: 0 2px; cursor: pointer; }
.im-wort.an { background: #F2B21B; color: #072311; }
.im-impuls .ze-foto img { height: 225px; }
.im-regeln { margin: 0; padding: 0; list-style: none; }
.im-regeln li { position: relative; margin: 0 0 10px; padding: 12px 16px 12px 66px; background: var(--color-paper-2); font-size: 24px; line-height: 1.35; }
.im-regeln li > b:first-child { position: absolute; left: 20px; top: 8px; font-size: 30px; color: var(--color-accent); }
.im-legende { display: -webkit-flex; display: flex; margin: 0 0 14px; font-size: 20px; }
.im-legende span { margin-right: 18px; white-space: nowrap; }
.im-legende b { display: inline-block; width: 40px; height: 40px; margin-right: 8px; border: 2px solid var(--color-accent); font-size: 22px; line-height: 36px; text-align: center; }
.im-legende .G { background: #DDEBD2; }
.im-legende .U { background: #fff; }
.im-legende .N { border: 5px solid var(--color-ink); line-height: 30px; }
.im-spiel { display: grid; grid-template-columns: 560px minmax(0, 1fr); grid-gap: 44px; }
.im-gitter { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); grid-auto-rows: 104px; grid-gap: 8px; }
.im-feld { position: relative; padding: 0; border: 2px solid var(--color-accent); border-radius: 0; background: #fff; font: inherit; color: var(--color-ink); cursor: pointer; }
.im-feld b { display: block; font-size: 36px; line-height: 1.1; }
.im-feld small { position: absolute; left: 6px; top: 3px; font-size: 14px; }
.im-feld i { display: block; font-size: 20px; font-style: normal; font-weight: 700; line-height: 1.1; }
.im-feld.G { background: #DDEBD2; }
.im-feld.N { border: 6px solid var(--color-ink); }
.im-feld.krank { background: #F2B21B; }
.im-feld.frisch { -webkit-animation: im-auf 500ms ease-out; animation: im-auf 500ms ease-out; }
@-webkit-keyframes im-auf { from { background: #fff; } }
@keyframes im-auf { from { background: #fff; } }
.im-knoepfe { display: -webkit-flex; display: flex; -webkit-flex-wrap: wrap; flex-wrap: wrap; margin: 0 0 12px; }
.im-knoepfe .knopf { min-height: 50px; margin: 0 10px 8px 0; padding: 6px 18px; font-size: 20px; }
.im-knoepfe .knopf[aria-pressed="true"] { background: var(--color-ink); color: var(--color-paper); }
.im-zufall { visibility: hidden; margin: 0 0 10px; }
.im-zufall label, .im-labor label { display: block; font-size: 20px; font-weight: 700; }
.im-regler { display: block; width: 100%; height: 36px; margin: 0; -webkit-accent-color: var(--color-accent); accent-color: var(--color-accent); }
.im-stand { margin: 0 0 4px; padding-bottom: 4px; border-bottom: 2px solid var(--color-rule); font-size: 22px; }
.im-stand b { float: right; font-size: 32px; line-height: 1; color: var(--color-ink); }
.im-melde { min-height: 58px; margin: 10px 0 0; font-size: 22px; line-height: 1.3; color: var(--color-ink); }
.im-labor { padding: 14px 20px; background: var(--color-paper-2); }
.im-labor h3 { margin: 0 0 8px; font-size: 25px; }
.im-punkte { display: grid; grid-template-columns: repeat(10, 22px); grid-gap: 5px; }
.im-punkte i, .im-l i { display: block; width: 22px; height: 22px; box-sizing: border-box; border-radius: 50%; background: #1F6A19; }
.im-punkte i.U, .im-l i.U { border: 3px solid #1F6A19; background: #fff; }
.im-punkte i.K, .im-l i.K { border: 4px solid #072311; background: #F2B21B; }
.im-l { display: block; margin-bottom: 6px; font-size: 18px; line-height: 22px; }
.im-l i { float: left; margin-right: 10px; }
.im-neben { display: grid; grid-template-columns: 265px minmax(0, 1fr); grid-gap: 24px; }
.im-erg { margin: 8px 0 0; font-size: 18px; line-height: 1.35; }
.im-erg b { font-size: 24px; color: var(--color-ink); }
.im-tab th, .im-tab td { padding: 6px 10px; font-size: 22px; }
.im-tab .ub-schreib { min-height: 44px !important; padding: 6px 12px; font-size: 24px; }
.im-drei { padding: 10px 18px; margin: 0 0 10px; background: var(--color-paper-2); font-size: 20px; line-height: 1.32; }
.im-drei b { font-size: 23px; }
.im-drei em { display: block; font-style: normal; color: var(--color-ink); }
.im-urteil .ub-aussage { grid-template-columns: minmax(0, 1fr) var(--breit, 350px); padding: 8px 0; }
.im-urteil .ub-aussage .ub-satz { font-size: 21px; line-height: 1.3; }
.im-urteil .ub-aussage .ub-grund { grid-column: 1 / 2; font-size: 18px; }
.im-urteil .ub-aussage .ub-jn { grid-column: 2 / 3; grid-row: 1 / 3; }
.im-urteil .ub-jn button { min-width: 104px; min-height: 46px; margin-left: 6px; padding: 2px 10px; font-size: 19px; }
.im-runden { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 16px; margin-bottom: 16px; }
.im-runde { padding: 10px 18px 12px; background: var(--color-paper-2); font-size: 20px; line-height: 1.3; }
.im-runde h3 { margin: 0; font-size: 24px; }
.im-runde .pr-zeit { font-size: 20px; }
.im-runde p { margin: 4px 0 0; }
.im-rollen { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-gap: 16px; margin-top: 12px; }
.im-rolle { padding: 12px; background: var(--color-paper-2); text-align: center; }
.im-rolle h3 { margin: 0 0 8px; font-size: 22px; }
.im-rolle .pr-qr-block { width: 150px; margin: 0 auto; font-size: 16px; }
.im-rolle .pr-qr-block .pr-qr { width: 150px; height: 150px; margin-bottom: 2px; }
.im-rolle .ub-buch summary { padding: 6px 16px; }
.im-karte { overflow: auto; max-height: 560px; font-size: 21px; line-height: 1.36; text-align: left; }
.im-karte .rk { --lg: #E3EAD9; --ink: #072311; --g: #1F6A19; }
.im-karte .rk > *, .im-karte .rk p, .im-karte .rk li { max-width: none; }
.im-karte .rk-pos, .im-karte .rk-arg, .im-karte .rk-bel, .im-karte .rk-frage, .im-karte .rk-tag { border-radius: 0; }
.im-karte .rk-tipp summary { display: list-item; min-height: 0; padding: 4px 0; border: 0; list-style: disclosure-closed inside; }
.im-karte .rk-pool { font-size: 20px; }
.im-blitz { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 14px; }
.im-bz { text-align: center; font-size: 20px; }
.im-saeul { position: relative; height: 222px; border-bottom: 3px solid var(--color-ink); }
.im-saeul div { position: absolute; left: 0; right: 0; bottom: 0; }
.im-saeul b { display: block; font-size: 36px; line-height: 1.2; color: var(--color-ink); }
.im-saeul i { display: block; height: 4px; background: #1F6A19; -webkit-transition: height 250ms; transition: height 250ms; }
.im-bz:nth-child(2) i { background: #F2B21B; }
.im-bz:nth-child(3) i { background: #1F5F7A; }
.im-bz p { margin: 8px 0; font-weight: 700; color: var(--color-ink); }
.im-bz .knopf { min-width: 62px; min-height: 48px; margin: 0 4px; padding: 0; font-size: 26px; }
.im-blitze h3 { margin: 0 0 8px; font-size: 26px; }
.im-blitze.ge-zwei { grid-gap: 56px; }
.im-geschafft { visibility: hidden; margin: 10px 0 0; font-size: 30px; font-weight: 700; color: var(--color-accent); }
.im-auftrag .pr-auftrag { font-size: 28px; }
.im-tafel .ub-deck { margin: 0 0 7px; padding: 7px 14px; font-size: 21px; line-height: 1.3; }
.im-tafel .ub-deck.offen { background: var(--color-paper-2); }
.im-tafel h3 { margin: 0 0 8px; font-size: 25px; }
.im-tafel .im-fazit { margin-top: 6px; }
.im-tafel .im-fazit .ub-deck { font-size: 27px; font-weight: 700; }
.im-tafel .im-fazit .ub-deck.offen { background: #072311; color: #fff; }
.im-eingabe { display: -webkit-flex; display: flex; }
.im-eingabe input { -webkit-flex: 1; flex: 1; min-width: 0; min-height: 52px; margin-right: 10px; padding: 4px 14px; border: 2px solid var(--color-ink); border-radius: 0; background: #fff; font: inherit; font-size: 21px; color: var(--color-ink); }
.im-liste { height: 340px; margin-top: 12px; overflow: auto; }
.im-arg { display: -webkit-flex; display: flex; -webkit-align-items: center; align-items: center; max-width: none; margin: 0 0 8px; padding: 8px 8px 8px 16px; background: var(--color-paper-2); font-size: 21px; line-height: 1.3; }
.im-arg span { -webkit-flex: 1; flex: 1; }
.im-arg button { min-width: 84px; min-height: 48px; margin-left: 12px; border: 2px solid var(--color-ink); border-radius: 0; background: #fff; font: inherit; font-weight: 700; color: var(--color-ink); cursor: pointer; }
.im-wert { font-size: 44px; font-weight: 700; line-height: 1.2; color: var(--color-ink); }
.im-auf { visibility: hidden; }
.im-auf p { margin: 0 0 6px; padding: 8px 16px; background: var(--color-paper-2); font-size: 20px; }
.im-svg { display: block; width: 100%; height: auto; }
.im-vergleich { display: grid; grid-template-columns: repeat(2, 265px); grid-gap: 24px; }
.im-vergleich h4 { margin: 0 0 8px; font-size: 20px; }
.im-reihe .im-l { display: inline-block; margin: 8px 18px 0 0; }
.im-foto300 .ze-foto img { height: 300px; object-fit: cover; }
html.lp-lesen .im-zufall { visibility: visible; }
html.lp-lesen .im-karte { max-height: none; }
html.lp-lesen-schmal .pr-folie .im-stufen.im-stufen, html.lp-lesen-schmal .pr-folie .im-rollen.im-rollen { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; grid-gap: 10px !important; }
html.lp-lesen-schmal .pr-folie .im-stufe img, html.lp-lesen-schmal .pr-folie .im-stufe > div { height: 110px !important; }
html.lp-lesen-schmal .pr-folie .im-stufe .im-zelle.im-zelle { width: 46px !important; height: 46px !important; margin: 32px 1px 0 !important; }
html.lp-lesen-schmal .pr-folie .im-stufe .im-zelle.gross { width: 84px !important; height: 84px !important; margin-top: 13px !important; }
html.lp-lesen-schmal .pr-folie .im-spiel.im-spiel, html.lp-lesen-schmal .pr-folie .im-runden.im-runden, html.lp-lesen-schmal .pr-folie .im-neben.im-neben, html.lp-lesen-schmal .pr-folie .im-vergleich.im-vergleich { grid-template-columns: minmax(0, 1fr) !important; }
html.lp-lesen-schmal .pr-folie .im-gitter.im-gitter { grid-template-columns: repeat(5, minmax(0, 1fr)) !important; grid-auto-rows: 64px !important; grid-gap: 5px !important; }
html.lp-lesen-schmal .pr-folie .im-punkte.im-punkte { grid-template-columns: repeat(10, 22px) !important; grid-gap: 5px !important; }
html.lp-lesen-schmal .pr-folie .im-feld b { font-size: 22px; }
html.lp-lesen-schmal .pr-folie .im-feld i { font-size: 13px; }
html.lp-lesen-schmal .pr-folie .im-feld small { font-size: 10px; }
html.lp-lesen-schmal .pr-folie .im-blitz.im-blitz { grid-template-columns: repeat(3, minmax(0, 1fr)) !important; grid-gap: 8px !important; }
html.lp-lesen-schmal .pr-folie .im-bz .knopf { min-width: 42px; margin: 0 1px; }
html.lp-lesen-schmal .pr-folie .im-bz p { font-size: 15px; }
html.lp-lesen-schmal .pr-folie .im-legende { -webkit-flex-wrap: wrap; flex-wrap: wrap; }
html.lp-lesen-schmal .pr-folie .im-legende b { width: 34px; height: 34px; line-height: 30px; }
html.lp-lesen-schmal .pr-folie .im-legende .N { line-height: 24px; }
html.lp-lesen-schmal .pr-folie .im-urteil .ub-aussage.ub-aussage { grid-template-columns: minmax(0, 1fr) !important; }
html.lp-lesen-schmal .pr-folie .im-urteil .ub-aussage .ub-jn { grid-column: 1; grid-row: auto; margin-top: 6px; text-align: left; }
html.lp-lesen-schmal .pr-folie .im-urteil .ub-jn button { min-width: 0; margin: 0 5px 0 0; font-size: 16px; }
html.lp-lesen-schmal .pr-folie .im-liste { height: auto; }
html.lp-lesen-schmal .pr-folie .im-rolle .pr-qr-block .pr-qr { display: none; }
html.lp-lesen-schmal .pr-folie .im-rolle .pr-qr-block { width: auto; }
html.lp-lesen-schmal .pr-folie .im-karte { font-size: 17px; }
"""


def urteil(zeilen, knopf, breit):
    """Aussagen einordnen. zeilen: (Satz, Nummer des richtigen Knopfs, Begründung), knopf: Namen der Knöpfe"""
    return '<div data-jn class="im-urteil" style="--breit:%dpx">' % breit + "".join('<div class="ub-aussage" data-a="%s"><p class="ub-satz">%s</p><p class="ub-jn">%s</p><p class="ub-grund">%s</p></div>' % (
        e(knopf[r]), s, "".join('<button type="button" data-w="%s" aria-pressed="false">%s</button>' % (e(k), k) for k in knopf), g) for s, r, g in zeilen) + knoepfe(True) + '</div>'


def fenster(knopf, titel, karte):
    """Karte aus rollen.js über der ganzen Folie"""
    return ('<details class="ub-buch"><summary>%s</summary><div class="ub-buch-flaeche" role="dialog" aria-label="%s"><div class="ub-buch-kopf"><b>%s</b><button type="button" class="knopf ub-buch-zu">Schließen</button></div><div class="im-karte" data-im-karte="%s"></div></div></details>'
            % (knopf, e(titel), titel, karte))


def mensch(x, y, farbe, rand="none", g=1.0, dazu=""):
    return '<g transform="translate(%s %s) scale(%s)"><circle cx="0" cy="-17" r="11" fill="%s" stroke="%s" stroke-width="3"/><path d="M-19 24 V12 C-19 -1 -10 -4 0 -4 S19 -1 19 12 V24Z" fill="%s" stroke="%s" stroke-width="3"/>%s</g>' % (x, y, g, farbe, rand, farbe, rand, dazu)


def herde():
    """Schema: Erkrankte am Rand, Geimpfte halten den Erreger auf, die Person ohne Impfung in der Mitte bleibt gesund"""
    r = []
    for z in range(5):
        for s in range(5):
            x, y = 95 + s * 62, 46 + z * 62
            r.append(mensch(x, y, "#fff" if (z, s) == (2, 2) else "#1F6A19", "#072311" if (z, s) == (2, 2) else "none"))
    for y in (108, 232):
        r.append(mensch(26, y, "#F2B21B", "#072311") + '<path d="M50 %d H68" stroke="#072311" stroke-width="4"/><path d="M71 %d V%d" stroke="#A8452E" stroke-width="6"/>' % (y, y - 17, y + 17))
    r.append('<rect x="191" y="137" width="56" height="64" fill="none" stroke="#072311" stroke-width="3" stroke-dasharray="7 5"/>')
    return ('<svg class="im-svg" viewBox="0 0 370 330" role="img" aria-label="Schema: 25 Menschen, 24 sind geimpft. In der Mitte steht eine Person, die nicht geimpft werden kann. Zwei Erkrankte am Rand können niemanden anstecken.">%s</svg>'
            '<p class="im-erg"><span class="im-l"><i></i>geimpft</span><span class="im-l"><i class="U" style="border-color:#072311"></i>kann nicht geimpft werden</span><span class="im-l"><i class="K"></i>erkrankt</span></p>') % "".join(r)


def do_now(minuten=3):
    def zellen(n, name, alt, cls=""):
        return "".join(bild(IMPFUNG + name + ".webp", 131, 132, alt if not i else "", ("im-zelle " + cls).strip()) for i in range(n))
    stufen = ((R.FOTOS.img("impfstoff", "Spritze in einem Fläschchen mit Impfstoff"), "Impfung: Der Impfstoff enthält Erreger-Teile. Er macht nicht krank."),
              (zellen(3, "leg-gedaechtniszelle", "Modell: drei Gedächtniszellen"), "Das Immunsystem lernt den Erreger kennen und bildet <b>Gedächtniszellen</b>."),
              (zellen(1, "leg-virus", "Modell: ein Virus als Erreger", "gross"), "Später: Der echte Erreger dringt in den Körper ein."),
              (bild(IMPFUNG + "abwehr.webp", 1920, 1080, "Modell: Antikörper sitzen auf dem Erreger"), "Die Gedächtniszellen sorgen schnell für viele <b>Antikörper</b>. Der Erreger wird bekämpft."))
    return folie("Do Now", kopfzeile("Do Now", minuten, "allein, ins Heft"), "Warum schützt eine Impfung?", auftrag(1, "<b>Erkläre</b> in zwei Sätzen, warum ein geimpfter Mensch bei Kontakt mit dem Erreger nicht erkrankt.", "●●○ F") +
                 '<p class="pr-hilfe"><b>Nutze:</b> Gedächtniszellen · Antikörper</p>' + VORLESEN + '<div class="im-stufen">' + "".join('<div class="pr-schritt" data-s="%d"><div class="im-stufe"><div>%s</div><p><b>%d</b> %s</p></div></div>' % (i + 1, b, i + 1, t) for i, (b, t) in enumerate(stufen)) +
                 '</div>' + R.nachweis("impfstoff", "Modelle: eigene Berechnung, nicht im gleichen Maßstab"), "ge-dicht", "data-aufbau data-einfach")


def impuls():
    def z(foto, alt, wer, text):
        return '<div>%s<p class="gs-zitat"><small>%s</small><span data-woerter>%s</span></p></div>' % (R.foto(foto, alt), wer, text)
    return folie("Impuls", kopfzeile("Impuls", 2, "alle, erst still lesen"), "Zwei Aussagen", '<div class="gs-zitate im-impuls">' + z("impfung", "Eine Person bekommt eine Impfung in den Oberarm", "Herr Lehmann, Vater", "„Masern? Die hatten wir früher alle. Mein Sohn braucht keine Impfung.“") +
                 z("stuehle", "Leere Stühle mit Schreibplatten in einem Klassenraum", "Mia, 8 Jahre", "„Wegen meiner Behandlung darf ich nicht gegen Masern geimpft werden. Ab Montag gehe ich wieder zur Schule.“") +
                 '</div><p class="pr-tipp" style="color:#fff">Tippe die wichtigsten Wörter an. Die Aussagen sind für den Unterricht erfunden.</p>' + R.nachweis("impfung", "stuehle"), "ge-dicht pr-dunkel")


def fragen():
    return fragenfeld(3, ["Was fällt euch auf?", "Was passt hier nicht zusammen?", "Wer hängt hier von wem ab?", "Welche Frage stellt sich euch?"])


LEGENDE = '<p class="im-legende"><span><b class="G">G</b>geimpft</span><span><b class="U">U</b>ungeimpft</span><span><b class="N">N</b>nicht impfbar</span></p>'


def regeln():
    f = lambda x, y, leer=False: '<rect x="%d" y="%d" width="92" height="92" fill="%s" stroke="%s" stroke-width="3"%s/>' % (x, y, "none" if leer else "#fff", "#8A9484" if leer else "#1F6A19", ' stroke-dasharray="8 6"' if leer else "")
    t = lambda x, y, w: '<text x="%d" y="%d" text-anchor="middle">%s</text>' % (x, y, w)
    kreuz = ('<svg class="im-svg" style="width:330px" viewBox="0 0 316 316" role="img" aria-label="Beispiel: Eine kranke Person steckt die vier Nachbarn oben, unten, links und rechts an, schräg nicht."><g font-family="Andika, sans-serif" font-size="25" font-weight="700" fill="#072311">' +
             "".join(f(x, y, True) for x in (4, 220) for y in (4, 220)) + f(112, 4) + f(4, 112) + f(220, 112) + f(112, 220) + '<rect x="112" y="112" width="92" height="92" fill="#F2B21B" stroke="#072311" stroke-width="3"/>' + t(158, 166, "krank") + t(158, 48, "U 1") + t(50, 166, "U 1") + t(266, 166, "N 1") + t(158, 288, "U 1") +
             '<g stroke="#072311" stroke-width="6" stroke-linecap="round"><path d="M158 114 V82 M148 92 L158 80 L168 92" fill="none"/><path d="M158 202 V234 M148 224 L158 236 L168 224" fill="none"/><path d="M114 158 H82 M92 148 L80 158 L92 168" fill="none"/><path d="M202 158 H234 M224 148 L236 158 L224 168" fill="none"/></g></g></svg>')
    liste = ("Die Person mit „Start“ ist krank. Schreibe 0 hinein.", "Kranke Personen stecken ihre Nachbarn an: oben, unten, links, rechts.", "U und N werden krank. Schreibe die Nummer der Runde hinein.", "G wird nie krank und gibt nichts weiter.", "Stopp, wenn niemand neu erkrankt.")
    return folie("Spielregeln", kopfzeile("Erarbeitung 1", 2, "alle"), "Spiel: Der Ausbruch", zwei(auftrag(1, "<b>Lest</b> die Regeln. <b>Spielt</b> dann Feld 1 und Feld 2 auf dem Arbeitsblatt.", "●○○ E") + '<ol class="im-regeln">%s</ol>' % "".join("<li><b>%d</b>%s</li>" % (i + 1, x) for i, x in enumerate(liste)),
                 LEGENDE + kreuz + '<p class="pr-tipp">Beispiel nach Runde 1. Schräg steckt sich niemand an.</p>', "minmax(0,1fr) 470px"), "ge-dicht")


def spielfeld(minuten):
    zeile = lambda t, k: '<p class="im-stand">%s <b class="%s">0</b></p>' % (t, k)
    return folie("Spielfeld", kopfzeile("Erarbeitung 1", minuten, "zu zweit, Blatt und Board"), "Wer steckt sich an?", '<div data-ausbruch class="im-spiel"><div><div class="im-gitter"></div><p class="pr-tipp">Tippe auf ein Feld: Aus G wird U, dann N. Das Startfeld bleibt.</p></div><div>' +
                 '<p class="im-knoepfe"><button type="button" class="knopf" data-feld="1" aria-pressed="true">Feld 1</button><button type="button" class="knopf" data-feld="2" aria-pressed="false">Feld 2</button><button type="button" class="knopf" data-feld="r" aria-pressed="false">Zufallsfeld</button></p>' +
                 '<p class="im-knoepfe"><button type="button" class="knopf voll im-weiter">Nächste Runde</button><button type="button" class="knopf im-film">Abspielen</button><button type="button" class="knopf im-zurueck">Zurück</button></p>' +
                 zeile("Erkrankte (mit Start)", "im-e") + zeile("Runden mit neuen Fällen", "im-r") + zeile("Erkrankte mit N", "im-n") + '<p class="im-melde" role="status"></p>' +
                 '<div class="im-zufall"><label>Impfquote: <span class="im-quote">60</span> %<input type="range" class="im-regler" min="0" max="100" step="5" value="60"></label><p class="im-knoepfe" style="margin:4px 0 0"><button type="button" class="knopf im-mischen">Neu mischen</button></p></div></div></div>', "ge-dicht")


def auswertung():
    zeilen = (("Impfquote", "60 %", "90 %"), ("Erkrankte (mit Start)", "7", "1"), ("Runden mit neuen Fällen", "4", "0"), ("Erkrankte mit N", "2", "0"))
    tab = '<table class="gs-tab im-tab"><thead><tr><th style="width:280px"></th><th>Feld 1</th><th>Feld 2</th></tr></thead><tbody>' + "".join(
        "<tr><td><b>%s</b></td>%s</tr>" % (z[0], "".join("<td>%s</td>" % (w if not i else R.schreib("%s, Feld %d" % (z[0], k + 1), "", 44)) for k, w in enumerate(z[1:]))) for i, z in enumerate(zeilen)) + "</tbody></table>"
    labor = ('<div data-labor class="im-labor"><h3>Labor: 100 Menschen</h3><div class="im-neben"><div class="im-punkte"></div><div>' + FUNKTION + '<p class="im-erg">Dieser Ausbruch: <b class="im-l1"></b> erkrankt<br>Schnitt aus 100 Ausbrüchen: <b class="im-l2"></b></p><p class="im-knoepfe" style="margin:10px 0 0"><button type="button" class="knopf voll im-los">Neuer Ausbruch</button></p></div></div>'
             '<label style="margin-top:14px">Impfquote: <span class="im-lqw">60</span> %<input type="range" class="im-regler im-lq" min="0" max="100" value="60"></label><label>Kontakte pro Person: <span class="im-lkw">4</span><input type="range" class="im-regler im-lk" min="1" max="20" value="4"></label></div>')
    return folie("Auswertung", kopfzeile("Sicherung 1", 6, "alle"), "Was zeigt das Spiel?", zwei(auftrag(1, "<b>Vergleiche</b> Feld 1 und Feld 2. <b>Trage</b> die Zahlen <b>ein</b>.", "●○○ E") + tab +
                 R.kurz("Feld 1: 7 Erkrankte, 4 Runden, 2 mit N. Feld 2: 1 Erkrankter, 0 Runden, 0 mit N.", "Lösung zeigen") + '<div style="height:12px"></div>' + auftrag(2, "<b>Erkläre</b>, warum in Feld 2 auch N geschützt ist.", "●●○ F"), labor, "minmax(0,1fr) 570px"), "ge-dicht")


def beleg(minuten):
    links = "".join('<div class="im-drei"><b>%s</b><br>%s<em>%s</em></div>' % x for x in (("Meinung", "Ich finde etwas. Ohne Grund.", "„Ich bin für eine Impfpflicht.“"), ("Argument", "Meinung plus Grund. Der Grund beginnt oft mit „weil“.", "„Ich bin für eine Impfpflicht, weil Mia sich nicht selbst schützen kann.“"),
                                                                                    ("Beleg", "Fakt, Zahl oder Quelle. Er stützt das Argument.", "„Mia darf wegen ihrer Behandlung nicht geimpft werden.“")))
    rechts = auftrag(1, "<b>Ordne zu</b>: Meinung, Argument oder Beleg?", "●○○ E") + urteil((
        ("Eltern sollen selbst über Impfungen entscheiden.", 0, "Meinung: keine Begründung."), ("Eltern sollen entscheiden, weil eine Impfung ein Eingriff in den Körper ist.", 1, "Argument: Begründung mit „weil“."),
        ("Laut RKI sind für Masern etwa 95 % Geimpfte nötig.", 2, "Beleg: Zahl mit Quelle."), ("Masern sind gefährlich, weil sie zu einer Lungenentzündung führen können.", 1, "Argument: Begründung mit „weil“.")), ("Meinung", "Argument", "Beleg"), 340)
    return folie("Meinung, Argument, Beleg", kopfzeile("Erarbeitung 2", minuten, "allein, dann alle"), "Meinung, Argument, Beleg", zwei(links + fenster("Beispiel zeigen", "Vom Beleg zum Argument", "beispiel"), rechts, "370px minmax(0,1fr)"), "ge-dicht")


def rollen(zwei_=False):
    return '<div class="im-rollen">' + "".join('<div class="im-rolle"><h3>%s: %s</h3>%s%s</div>' % (k, n, qr("biologie/klasse-9/gesundheit/impfen/rolle/?r=%s%s" % (k, "&s=2" if zwei_ else ""), "Karte %s am Handy" % k),
                                               fenster("Karte zeigen", "Rolle %s%s: %s" % (k, ", Runde 2" if zwei_ else "", n), k + ("2" if zwei_ else ""))) for k, n in ROLLEN) + '</div>'


def debatte(minuten):
    runde = lambda t, m, d: '<div class="im-runde"><h3>%s <button type="button" class="im-uhr pr-zeit" data-min="%s">%s Min.</button></h3><p>%s</p></div>' % (t, m.replace(",", "."), m, d)
    return folie("Debatte", kopfzeile("Transfer, Urteil", minuten, "Gruppen zu viert"), "Debatte in vier Rollen", '<div class="im-runden">' + runde("Runde 1", "3", "Statements: jede Rolle 45 Sekunden, ein Argument mit Beleg") + runde("Runde 2", "4,5", "Diskussion: Geht auf andere ein.") + runde("Runde 3", "1,5", "Entscheidung der Gruppe") + '</div>' +
                 zwei(auftrag(1, "<b>Wähle</b> Belege aus und <b>formuliere</b> Argumente für deine Rolle. <b>Diskutiert</b> in drei Runden.", "●●● F–G"), fenster("Materialpool M1 bis M8", "Materialpool: Belege M1 bis M8", "pool"), "minmax(0,1fr) 270px") + rollen() +
                 '<p class="pr-tipp">Argument und Beleg statt Meinung. Ausreden lassen. Alle Rollen sind ernst zu nehmen.</p>', "ge-dicht")


def blitz(titel, name):
    return '<h3>%s</h3><div class="im-blitz" data-blitz="%s">%s</div>' % (titel, name, "".join('<div class="im-bz"><div class="im-saeul"><div><b>0</b><i></i></div></div><p>%s</p><button type="button" class="knopf voll im-plus" aria-label="%s: eins mehr">+</button><button type="button" class="knopf im-minus" aria-label="%s: eins weniger">−</button></div>' % (t, t, t)
                                                                                           for t in ("Impfpflicht ja", "keine Pflicht", "andere Lösung")))


def blitze(a, b):
    return zwei(blitz(*a), blitz(*b), "repeat(2,minmax(0,1fr))").replace("ge-zwei", "ge-zwei im-blitze", 1)


def blitzlicht():
    return folie("Blitzlicht", kopfzeile("Reflexion", 1, "alle"), "Blitzlicht: Wie entscheidet ihr?", auftrag(1, "<b>Entscheidet</b> euch per Handzeichen. <b>Vergleicht</b>: Was hat sich geändert?", "●○○ E") + blitze(("Nach dem Impuls", "vorher"), ("Nach der Debatte", "nachher")), "ge-dicht")


def ich_kann():
    return R.ich_kann(2, ["Ich kann mit dem Spiel <b>erklären</b>, was Herdenimmunität ist.", "Ich kann eine Meinung mit Argument und Beleg <b>begründen</b>.", "Ich kann <b>beurteilen</b>, ob eine Impfpflicht gegen Masern gerechtfertigt ist."])


def exit_ticket(minuten, usa=False):
    aufgabe = "<b>Beurteile</b>, ob eine Impfpflicht gegen Masern in Schulen gerechtfertigt ist. <b>Begründe</b> mit dem Begriff Herdenimmunität und " + ("nutze ein Beispiel aus den USA als Beleg." if usa else "nenne ein Gegenargument, das du ernst nimmst.")
    satz = ("In den USA zeigt sich, dass …<br>Deshalb halte ich eine Impfpflicht für (nicht) gerechtfertigt, weil …<br>Ein Gegenargument ist …, aber …" if usa else "Ich halte eine Impfpflicht für (nicht) gerechtfertigt, weil …<br>Ein wichtiges Gegenargument ist …, aber …")
    liste = ["Ich habe mich für eine Position entschieden.", "Ich habe Herdenimmunität erklärt.", "Ich habe ein Beispiel aus den USA als Beleg genannt." if usa else "Ich habe einen Fakt als Beleg genannt.", "Ich habe ein Gegenargument ernst genommen."]
    return folie("Exit-Ticket", kopfzeile("Exit-Ticket", minuten, "allein"), "Ist eine Impfpflicht gerechtfertigt?", '<div class="im-auftrag">' + auftrag(1, aufgabe, "●●● G") + '</div>' +
                 zwei('<div data-im-fertig>' + R.haken(liste) + '<p class="im-geschafft" role="status">✓ Geschafft!</p></div>', '<p class="pr-hilfe"><b>Satzbausteine:</b><br>%s</p>' % satz, "minmax(0,1fr) 470px"), "ge-dicht")


def tafelbild(minuten, usa=False):
    links = (["Viele Menschen sind geimpft, der Erreger findet kaum Ansteckungswege."] if usa else ["Viele Menschen sind geimpft.", "Der Erreger findet kaum Ansteckungswege."]) + ["Auch Menschen, die nicht geimpft werden können, sind geschützt.", "Masern: etwa 95 % Geimpfte nötig (RKI)."] + (
        ["USA: 92,4 % bei Kindergartenkindern, viele Ausbrüche."] if usa else [])
    rechts = ["<b>Pro:</b> Schutz für Schwache, hohe Quote nötig", "<b>Contra:</b> Selbstbestimmung, Sorge vor Nebenwirkungen", "<b>Rahmen:</b> keine Zwangsimpfung, aber Nachweispflicht"] + (["<b>Zahlen prüfen:</b> Wer zählt? Wann? Was zählt als Fall?"] if usa else [])
    d = lambda liste: "".join(R.Z.deck(x) for x in liste)
    return folie("Tafelbild", kopfzeile("Sicherung, Tafelbild", minuten, "alle"), "Herdenimmunität", '<div data-aufdeck class="im-tafel ub-voll">' + '<div class="ge-zwei" style="grid-template-columns:290px repeat(2,minmax(0,1fr));grid-gap:24px"><div>%s</div><div><h3>So wirkt sie</h3>%s</div><div><h3>Impfpflicht</h3>%s</div></div>' % (herde(), d(links), d(rechts)) +
                 '<div class="im-fazit">%s</div><div class="ub-knoepfe"><button type="button" class="knopf ub-alle">Alles zeigen</button><button type="button" class="knopf ub-neu">Verdecken</button></div></div>' % d(["Impfen schützt mich und andere."]), "ge-dicht")


# ---------- Masern in den USA ----------
NENNE = auftrag(1, "<b>Nenne</b> ein Argument einer anderen Rolle aus Runde 1, das dich überzeugt hat. <b>Begründe</b>, warum.", "●●○ F")
SAMMLER = '<div data-argumente><p class="im-eingabe"><input type="text" maxlength="140" aria-label="Argument eintippen" placeholder="Argument eintippen …"><button type="button" class="knopf voll im-dazu">Dazu</button></p><div class="im-liste"></div></div>'


def do_now_usa():
    return folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Was hat dich überzeugt?", '<div class="im-auftrag">' + NENNE + '</div><p class="pr-hilfe"><b>Rollen:</b> Mutter · Kinderärztin · Vater von Mia · Jurist</p>' + VORLESEN, "ge-dicht")


def sammler(minuten, mit_auftrag=False):
    return folie("Argumente sammeln", kopfzeile("Argumente sammeln", minuten, "allein, dann alle" if mit_auftrag else "alle"), "Argumente aus Runde 1", (NENNE + '<p class="pr-tipp">Schreibe zuerst ins Heft. Du darfst dir die Aufgabe vorlesen lassen.</p>' if mit_auftrag else auftrag(1, "<b>Nennt</b> eure Argumente. <b>Stimmt</b> den überzeugenden Argumenten zu (antippen).", "●○○ E")) + SAMMLER, "ge-dicht")


def schaetzen():
    s = lambda i, t: '<rect class="im-saeule" x="%d" y="267" width="130" height="3" fill="%s"/><text class="im-zahl" x="%d" y="255" font-size="28" font-weight="700" text-anchor="middle">?</text><text x="%d" y="300" font-size="19" text-anchor="middle">%s</text>' % (30 + i * 190, ("#1F5F7A", "#8A9484", "#F2B21B")[i], 95 + i * 190, 95 + i * 190, t)
    return folie(
        "Schätzfrage", kopfzeile("Schätzfrage", 4, "allein, dann alle"), "Masern in den USA", '<div data-im-schaetzen>' + zwei(auftrag(1, "<b>Schätze</b>: Wie viele bestätigte Masernfälle gab es 2026 bis Mitte November in den USA?", "●○○ E") +
        '<input type="range" class="im-regler" min="0" max="10000" step="100" value="2000" aria-label="Schätzung"><p class="im-wert">2.000</p><p class="im-knoepfe" style="margin-top:8px"><button type="button" class="knopf voll im-los">Auflösen</button></p><p class="im-melde" role="status"></p><div class="im-bus">' +
        R.foto("schulbus", "Gelber Schulbus in den USA") + '</div>' + R.nachweis("schulbus"),
        '<svg class="im-svg" viewBox="0 0 570 312" role="img" aria-label="Säulen: deine Schätzung, Masernfälle in den USA 2025 und 2026"><g font-family="Andika, sans-serif" fill="#072311">' + s(0, "Deine Schätzung") + s(1, "2025, ganzes Jahr") + s(2, "2026, bis 12.11.") + '<path d="M10 271 H560" stroke="#072311" stroke-width="3"/></g></svg>'
        '<div class="im-auf"><p><b>43</b> neue Ausbrüche 2026 (CDC, Stand 12.11.)</p><p><b>96 %</b> der Fälle: ungeimpft oder Impfstatus unbekannt</p></div>', "480px minmax(0,1fr)") + '</div>', "ge-dicht")


def quote():
    x = lambda p: 10 + (p - 80) * 23
    balken = ('<svg class="im-svg" viewBox="0 0 490 150" role="img" aria-label="Skala von 80 bis 100 Prozent: Impfquote 92,4 Prozent, Ziel 95 Prozent"><g font-family="Andika, sans-serif" fill="#072311"><rect x="10" y="50" width="460" height="38" fill="#fff" stroke="#072311" stroke-width="2"/><rect x="10" y="50" width="%.0f" height="38" fill="#1F6A19"/>'
              '<path d="M%.0f 38 V100" stroke="#A8452E" stroke-width="6"/><text x="%.0f" y="32" font-size="25" font-weight="700" text-anchor="end">92,4 %%</text><text x="%.0f" y="32" font-size="25" font-weight="700" fill="#A8452E">Ziel 95 %%</text>' % (x(92.4) - 10, x(95), x(92.4), x(95) - 12)
              + "".join('<path d="M%d 88 V98" stroke="#072311" stroke-width="2"/><text x="%d" y="122" font-size="18" text-anchor="%s">%d %%</text>' % (x(p), x(p), "start" if p == 80 else "end" if p == 100 else "middle", p) for p in (80, 85, 90, 100)) + '</g></svg>')
    feld = lambda q, t: '<div data-quote="%d"><h4>%s</h4><div class="im-punkte"></div><p class="im-erg">Hier: <b class="im-l1"></b> von 100 krank<br>Im Schnitt: <b class="im-l2"></b></p></div>' % (q, t)
    return folie("Impfquote", kopfzeile("Erarbeitung, Impfquote", 4, "alle"), "Quote 92,4 %, Ziel 95 %", zwei('<p style="margin:0 0 6px;font-size:19px"><b>Masern-Impfquote bei Kindergartenkindern, USA 2025/26</b></p>' + balken + '<p class="pr-tipp" style="margin:0 0 14px">Die Skala beginnt bei 80 %.</p><p style="margin:0 0 14px;font-size:21px">Der Wert klingt hoch. Vor Ort können einzelne Gemeinden aber viel niedriger liegen.</p>' +
                 auftrag(1, "<b>Starte</b> die Simulation mehrmals. <b>Beschreibe</b>, was sich zwischen 92 % und 95 % ändert.", "●●○ F") + '<div class="im-buse">' + R.foto("schulbusse", "Viele gelbe Schulbusse auf einem Parkplatz, von oben") + '</div>' + R.nachweis("schulbusse"),
                 '<div data-im-vergleich class="im-labor"><p class="im-kopf"><b>Simulation: Ausbruch</b><button type="button" class="knopf voll im-los">Ausbruch starten</button></p><p style="margin:0 0 10px;font-size:19px;line-height:1.35"><b>1 Person ist krank.</b> Jede Person kennt 18 andere. Nur Ungeimpfte stecken sich an und geben die Krankheit weiter.</p>'
                 '<div class="im-vergleich">' + feld(92, "92 % geimpft (USA)") + feld(95, "95 % geimpft (Ziel)") + '</div><p class="im-reihe" style="margin:0">' + FUNKTION + '</p></div>', "minmax(0,1fr) 600px"), "ge-dicht")


def quellen():
    q = lambda k, wer, n: '<div class="im-drei"><b>Quelle %s</b> (%s)<br><b style="font-size:40px;line-height:1.2">%d</b> Todesfälle durch Masern in den USA 2026</div>' % (k, wer, n)
    return folie("Quellencheck", kopfzeile("Erarbeitung, Quellen", 3, "zu zweit"), "Quellencheck: Warum 4, warum 10?", zwei(q("A", "CDC, Anfang November", 4) + q("B", "CNN, 13. November", 10), auftrag(1, "<b>Prüfe</b>: Welche Gründe für den Unterschied sind möglich?", "●●○ F") + urteil((
        ("Die Zahlen stammen aus verschiedenen Zeitpunkten.", 0, "Die Meldung vom 13. November ist neuer als die CDC-Zahl von Anfang November."), ("Die CDC prüft Todesfälle noch und zählt anders als die Bundesstaaten.", 0, "Die CDC bestätigt Todesfälle erst nach Prüfung. Das dauert."),
        ("Eine der Quellen hat sich die Zahl ausgedacht.", 1, "Beide Quellen sind seriös. Unterschiede kommen meist von Zeitpunkt und Zählweise."), ("Masern-Todesfälle gibt es in den USA nicht.", 1, "Mehrere Todesfälle sind belegt, auch bei Kindern.")), ("möglich", "nicht möglich"), 270) +
        '<p class="pr-tipp">CDC: Gesundheitsbehörde der USA. CNN: Nachrichtensender.</p>', "340px minmax(0,1fr)"), "ge-dicht")


def elimination():
    return folie("Elimination", kopfzeile("Erarbeitung, Begriff", 3, "alle"), "Was heißt „Elimination“?", auftrag(1, "<b>Entscheide</b>: Stimmt die Aussage?", "●●○ F") + urteil((
        ("„Elimination“ bedeutet: Es gibt keinen einzigen Masernfall mehr.", 1, "Einzelne, eingeschleppte Fälle sind möglich. Entscheidend ist, ob sich ein Virusstamm im Land dauerhaft verbreitet."),
        ("Ein Land verliert den Status, wenn ein Virusstamm 12 Monate lang im Land weitergegeben wird.", 0, "Das ist das Kriterium."), ("Kanada und Großbritannien haben den Status schon verloren.", 0, "Das haben beide Länder vor den USA erlebt."),
        ("Die USA haben den Status im November 2026 verloren.", 0, "Das hat die Gesundheitsorganisation für Amerika (PAHO) bekannt gegeben. Vorher galten Masern dort 26 Jahre lang als eliminiert.")), ("stimmt", "stimmt nicht"), 280) +
        '<p class="pr-tipp">Quelle zu den USA: CNBC, 17.11.2026, über die Bekanntgabe der PAHO.</p>', "ge-dicht im-weit")


def runde2(minuten):
    return folie("Debatte Runde 2", kopfzeile("Transfer, Runde 2", minuten, "Gruppen zu viert"), "Debatte: Runde 2", auftrag(1, "<b>Lies</b> die Karte deiner Rolle. Sie hat zwei neue Belege aus den USA. <b>Diskutiert</b> mit den neuen Belegen.", "●●● F–G") +
                 '<p class="pr-tipp">Scanne den Code deiner Rolle oder tippe auf „Karte zeigen“.</p>' + rollen(True) + '<p class="pr-hilfe"><b>Regeln:</b> Argumente statt Meinungen. Ausreden lassen. Bezieht euch auf die Zahlen.</p>', "ge-dicht")


def runde3(vorher):
    return folie("Runde 3 und Blitzlicht", kopfzeile("Urteil, Runde 3", 7, "Gruppen, dann alle"), "Runde 3 und Blitzlicht", auftrag(1, "<b>Einigt</b> euch in der Gruppe (4 Min.): Pflicht, keine Pflicht oder andere Lösung? <b>Nennt</b> einen Fakt als Grund.", "●●● G") + blitze((vorher, "nachher"), ("Jetzt nach Runde 3", "ende")), "ge-dicht")


STIL += """
.im-bus { margin-top: 14px; }
.im-bus .ze-foto img, .im-buse .ze-foto img { height: 160px; object-fit: cover; object-position: 50% 82%; }
.im-kopf { display: -webkit-flex; display: flex; -webkit-justify-content: space-between; justify-content: space-between; -webkit-align-items: center; align-items: center; max-width: none; margin: 0 0 8px; font-size: 25px; }
.im-kopf .knopf { min-height: 48px; padding: 4px 16px; font-size: 20px; }
.im-vergleich .im-punkte { grid-template-columns: repeat(10, 20px); grid-gap: 5px; }
.im-vergleich .im-punkte i { width: 20px; height: 20px; }
.im-buse .ze-foto img { height: 110px; object-position: 50% 60%; }
.im-weit .im-urteil .ub-aussage .ub-satz { font-size: 24px; }
.im-weit .im-urteil .ub-aussage { padding: 13px 0; }
"""


def zeige(ordner, titel, beschreibung, folien):
    folien = [re.sub(r"(?<=\d) %(?=[ .,<)])", "\u00a0%", f) for f in folien]  # Zahl und Prozentzeichen bleiben zusammen
    R.zeige(ordner, titel, beschreibung, folien, STIL, SKRIPT)
