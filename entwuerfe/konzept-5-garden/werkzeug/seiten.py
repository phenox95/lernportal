#!/usr/bin/env python3
"""Baut Hilfe, Impressum, Datenschutz, 404 und den Lehrkraft-Bereich im Garden-Stil.
Impressum und Datenschutz: Text wörtlich aus dem echten Portal (origin/main), damit er nur an einer Stelle gepflegt wird.
Der Lehrkraft-Bereich ist öffentlich: keine Lösungen, Erwartungshorizonte oder Klassenarbeiten.
Die stehen wie bisher im verschlüsselten Bereich des Portals (lehrkraft/).

    python3 entwuerfe/konzept-5-garden/werkzeug/seiten.py
"""
import html
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bauen  # noqa: E402
from bauen import e, FUSS, ENTWURF, REPO, PORTAL  # noqa: E402


def git(name):
    return subprocess.check_output(["git", "-C", REPO, "show", "origin/main:" + name]).decode("utf-8")


def schreiben(datei, s):
    open(os.path.join(ENTWURF, datei), "w", encoding="utf-8").write(s)


def kopfbereich(pfad, h1, lead, rechts=""):
    return """<section class="titel rahmen" aria-labelledby="h-seite">
  <p class="klein neben">%s</p>
  <div class="titel-text">
    <div><h1 id="h-seite">%s</h1>%s</div>
    %s
  </div>
</section>""" % (pfad, e(h1), '<p class="lead" style="margin-top:1.25rem">%s</p>' % lead if lead else "", rechts)


# ---------------------------------------------------------------- Hilfe
HILFE_SUS = [
    ("finden", "Material finden", [
        "<b>Fach:</b> Wähle oben Biologie oder Geografie. Dort siehst du die Themen.",
        "<b>Material:</b> Hier stehen alle Stunden, Lernmodule und Übungen. Du kannst nach Fach und Klasse filtern.",
        "<b>Stunden:</b> Jede Stunde hat eine eigene Seite. Deine Lehrkraft gibt dir den Link oder einen QR-Code.",
        "<b>Begriffe:</b> Alle Fachwörter von A bis Z, mit Silben und Übungen."]),
    ("lesen", "Besser lesen", [
        "Tippe oben rechts auf <b>Lesen</b>. Dort stellst du Schriftgröße, Zeilenabstand, Abstand zwischen Buchstaben und Schrift ein.",
        "Bei <b>Darstellung</b> wählst du Hell, Hoher Kontrast oder Dunkel.",
        "Das <b>Leselineal</b> zeigt dir die Zeile, die du gerade liest.",
        "Die Einstellung gilt für alle Seiten. Sie bleibt nur auf deinem Gerät."]),
    ("vorlesen", "Vorlesen lassen", [
        "Neben jeder Aufgabe steht der Knopf <b>Vorlesen</b>. Tippe darauf. Das Wort, das gerade gesprochen wird, ist markiert.",
        "Unter <b>Lesen</b> kannst du <b>Text antippen</b> wählen. Dann liest das Gerät jeden Absatz vor, den du antippst.",
        "Mit <b>Pause</b> und <b>Stopp</b> in der Leiste unten hältst du das Vorlesen an.",
        "Fehlt der Knopf? Dann hat dein Gerät keine deutsche Stimme. Frage eine Mitschülerin oder einen Mitschüler, ob sie dir vorlesen."]),
    ("aufgaben", "Aufgaben und Hilfen", [
        "Jede Aufgabe beginnt mit einem fetten Wort, zum Beispiel <b>Beschreibe</b> oder <b>Erkläre</b>. Es sagt dir, was du tun sollst.",
        "Die Punkte zeigen das Niveau: ●○○ Mindest, ●●○ Regel, ●●● Erweiterung.",
        "Hilfen deckst du nacheinander auf. Erst kommt ein Hinweis, dann ein Zwischenschritt.",
        "Was du schreibst, bleibt nur auf diesem Gerät. Niemand sonst sieht es."]),
    ("offline", "Ohne Internet und als App", [
        "Seiten, die du einmal geöffnet hast, gehen auch ohne Internet. Öffne zu Hause im WLAN alle Seiten, die du später brauchst.",
        "<b>iPhone und iPad:</b> Tippe auf Teilen. Wähle „Zum Home-Bildschirm“.",
        "<b>Android:</b> Tippe auf das Menü mit den 3 Punkten. Wähle „Zum Startbildschirm hinzufügen“."]),
]
TASTEN = [("→", "Nächster Schritt oder nächste Folie"), ("←", "Zurück"), ("Leertaste", "Nächster Schritt"),
          ("Bild ↓", "Nächster Schritt (Präsentations-Fernbedienung)"), ("Bild ↑", "Zurück")]


def liste(punkte):
    return "<ul class=\"hl-liste\">" + "".join("<li>%s</li>" % p for p in punkte) + "</ul>"


sus = "".join('<section class="hl-block" aria-labelledby="h-%s"><h3 id="h-%s">%s</h3>%s</section>' % (k, k, e(t), liste(p)) for k, t, p in HILFE_SUS)
tasten = "".join('<li><kbd>%s</kbd><span>%s</span></li>' % (e(k), e(t)) for k, t in TASTEN)
inhalt = "".join('<li><a href="#h-%s">%s</a></li>' % (k, e(t)) for k, t, _ in HILFE_SUS)
HILFE = bauen.kopf("Hilfe: Lernportal (Entwurf 5)", "So nutzt du das Lernportal: finden, lesen, vorlesen, Aufgaben, ohne Internet.", "hilfe")
HILFE += '<main id="inhalt" class="hl-seite">' + kopfbereich(
    "Hilfe", "So nutzt du das Lernportal", "Kurze Antworten für Schülerinnen und Schüler. Weiter unten stehen Hinweise für Lehrkräfte.",
    '<aside class="lm-g-legende"><p><b>Kurz gesagt</b></p><ul class="hl-kurz klein"><li>Du brauchst kein Konto und kein Passwort.</li>'
    '<li>Mit <b>Lesen</b> oben rechts machst du die Schrift größer.</li><li>Neben jeder Aufgabe kannst du dir den Text vorlesen lassen.</li>'
    '<li>Was du eintippst, bleibt auf deinem Gerät.</li></ul></aside>') + """
<section class="abschnitt rahmen" aria-labelledby="h-sus">
  <div class="abschnitt-kopf"><h2 id="h-sus">Für Schülerinnen und Schüler</h2><ul class="hl-sprung klein">""" + inhalt + """</ul></div>
  <div class="hl-raster">""" + sus + """</div>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-lk">
  <div class="abschnitt-kopf"><h2 id="h-lk">Für Lehrkräfte</h2><p class="mass">Das Portal läuft in jedem aktuellen Browser, auch an der digitalen Tafel. Eine Anmeldung gibt es nicht.</p></div>
  <div class="hl-raster">
    <section class="hl-block" aria-labelledby="h-zeigen"><h3 id="h-zeigen">Eine Stunde zeigen und teilen</h3>""" + liste([
        "Jede Stunde hat eine Seite mit Präsentation, Arbeitsblättern und Begriffen. Alle Stunden stehen unter <a href=\"stunde.html\">Alle Stunden</a>.",
        "Unten auf der Stundenseite steht ein <b>QR-Code</b>. Die Klasse scannt ihn mit der Handykamera.",
        "Arbeitsblätter öffnen als PDF. Sie haben echten Text, darum funktioniert Vorlesen auch dort.",
        "Werkzeuge für den Ablauf (Do Now, Rückkanal, Papierkarten, Planspiel) stehen im <a href=\"lehrkraft.html\">Bereich für Lehrkräfte</a>."]) + """</section>
    <section class="hl-block" aria-labelledby="h-praes"><h3 id="h-praes">Präsentation bedienen</h3>
      <ul class="hl-tasten">""" + tasten + """</ul>""" + liste([
        "Auf dem Board: Pfeile am Rand antippen oder über die Folie wischen.",
        "<b>Uhr:</b> Ein Tipp auf die Minutenangabe einer Folie startet die Uhr mit dieser Zeit.",
        "Die Leitfrage steht nie vorab auf einer Folie. Die Klasse sammelt ihre Fragen im Fragenfeld."]) + """</section>
    <section class="hl-block" aria-labelledby="h-vor"><h3 id="h-vor">Vor dem Unterricht</h3>""" + liste([
        "Öffnen Sie die Präsentation einmal an dem Gerät, das Sie im Unterricht nutzen. Blättern Sie alle Folien durch. Danach läuft sie auch ohne WLAN.",
        "Prüfen Sie, ob das Gerät eine deutsche Stimme hat (Hilfe beim Lesen, Probe). Sonst erscheint kein Vorlesen-Knopf."]) + """</section>
    <section class="hl-block" aria-labelledby="h-daten"><h3 id="h-daten">Daten</h3>""" + liste([
        "Das Portal speichert keine Namen und keine Antworten auf einem Server.",
        "Einstellungen und Eingaben bleiben nur im Browser des Geräts. An geteilten Geräten sehen andere sie auch.",
        "Mehr steht unter <a href=\"datenschutz.html\">Datenschutz</a>."]) + """</section>
  </div>
</section>
</main>
""" + FUSS
schreiben("hilfe.html", HILFE)


# ---------------------------------------------------------------- Impressum und Datenschutz (Text aus dem Portal)
def rechtstext(quelle):
    t = git(quelle)
    t = t[t.index('<article'):t.index('</article>')]
    t = re.sub(r"^<article[^>]*>", "", t)
    t = t.replace('href="../impressum/"', 'href="impressum.html"').replace('href="../datenschutz/"', 'href="datenschutz.html"')
    t = re.sub(r'<section class="kurz"[^>]*>', '<section class="hl-kurzgesagt">', t)
    return t


for datei, quelle, h1, beschr in (("impressum.html", "impressum/index.html", "Impressum", "Anbieter und Kontakt des Lernportals."),
                                  ("datenschutz.html", "datenschutz/index.html", "Datenschutz", "Welche Daten das Lernportal speichert und welche nicht.")):
    s = bauen.kopf(h1 + ": Lernportal (Entwurf 5)", beschr, "recht")
    s += ('<main id="inhalt" class="hl-seite">' + kopfbereich("Rechtliches", h1, "") +
          '<section class="abschnitt rahmen"><div class="hl-recht mass">%s</div>'
          '<p class="klein neben hl-quelle">Der Text ist unverändert aus dem jetzigen Portal übernommen. Die Platzhalter in eckigen Klammern müssen vor der Veröffentlichung ausgefüllt werden.</p></section></main>\n'
          % rechtstext(quelle)) + FUSS
    schreiben(datei, s)


# ---------------------------------------------------------------- 404
FEHLER = bauen.kopf("Seite nicht gefunden: Lernportal (Entwurf 5)", "Diese Seite gibt es nicht.", "404")
FEHLER += """<main id="inhalt" class="hl-seite hl-404">
<section class="titel rahmen" aria-labelledby="h-seite">
  <p class="klein neben">Fehler 404</p>
  <div class="titel-text">
    <div><h1 id="h-seite">Diese Seite gibt es nicht</h1>
      <p class="lead" style="margin-top:1.25rem">Vielleicht ist die Adresse falsch geschrieben. Oder das Material liegt jetzt an einem anderen Ort.</p></div>
  </div>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-weiter">
  <h2 id="h-weiter">So findest du es</h2>
  <ul class="lab-g-liste hl-wege">
    <li><a class="lab-g-karte" href="index.html"><span class="lab-g-titel">Zur Startseite</span><span class="lab-g-text">Dort wählst du Biologie oder Geografie.</span></a></li>
    <li><a class="lab-g-karte" href="materialien.html"><span class="lab-g-titel">Alles Material</span><span class="lab-g-text">Alle Stunden und Übungen, nach Fach und Klasse.</span></a></li>
    <li><a class="lab-g-karte" href="stunde.html"><span class="lab-g-titel">Alle Stunden</span><span class="lab-g-text">Jede Stunde mit Präsentation und Arbeitsblättern.</span></a></li>
    <li><a class="lab-g-karte" href="begriffe.html"><span class="lab-g-titel">Begriffe</span><span class="lab-g-text">Ein Fachwort suchen, von A bis Z.</span></a></li>
  </ul>
  <p class="klein neben hl-quelle">Du hast einen Link von deiner Lehrkraft? Sag ihr Bescheid, dass er nicht funktioniert.</p>
</section>
</main>
""" + FUSS
schreiben("404.html", FEHLER)


# ---------------------------------------------------------------- Lehrkraft-Bereich
lab = git("labor/index.html")
eintr = {}
for href, t, x in re.findall(r'<li><a href="([^"]+)">(.*?)</a><p>(.*?)</p>', lab):
    eintr[href.strip("/").split("/")[-1]] = (html.unescape(t), html.unescape(re.sub(r"<[^>]+>", "", x)), PORTAL + "labor/" + href)
ABLAUF = ["rueckkanal", "papierkarten", "planspiel", "zaehlbogen", "mystery"]  # seit 21.12. im Garden-Stil (werkzeuge_ablauf.py)
abl = "".join('<li><a class="lab-g-karte" href="werkzeug-%s.html"><span class="lab-g-titel">%s</span><span class="lab-g-text">%s</span></a></li>'
              % (k, e(eintr[k][0]), e(eintr[k][1])) for k in ABLAUF if k in eintr)

PHASEN = [("Do Now", "3 Min.", "Stille Wiederholung der Vorstunde, schriftlich, ohne Erklärung."),
          ("Impuls", "bis 2 Min.", "Bild, Zahl oder Widerspruch, ohne Vorerklärung erschließbar."),
          ("Fragen", "bis 3 Min.", "Die Klasse formuliert ihre Frage. Sie steht im Fragenfeld, nicht vorab auf einer Folie."),
          ("Erarbeitung", "", "Aufgaben mit Operator und Niveau ●○○ / ●●○ / ●●●, klares Schülerprodukt."),
          ("Sicherung", "", "Ergebnis am Board aufbauen, Tafelbild oder Hefteintrag."),
          ("Reflexion", "", "Die Klasse beantwortet ihre Frage und schätzt sich ein.")]
phasen = "".join('<li><span class="st-min">%s</span><span class="st-phase">%s</span><span class="st-was">%s</span></li>' % (e(m), e(p), e(w)) for p, m, w in PHASEN)

LK = bauen.kopf("Für Lehrkräfte: Lernportal (Entwurf 5)", "Stunden vorbereiten, zeigen und teilen. Werkzeuge für den Ablauf.", "lehrkraft")
LK += '<main id="inhalt" class="lk-seite" data-werkzeug="lehrkraft">' + kopfbereich(
    "Für Lehrkräfte", "Unterricht vorbereiten",
    "Stunden finden, am Board zeigen und mit der Klasse teilen. Dazu eine Do Now aus der Vorstunde.",
    '<aside class="lm-g-legende lk-schutz"><p><b>Lösungen und Klassenarbeiten</b></p><p class="klein">Dieser Bereich ist öffentlich, '
    'Schülerinnen und Schüler sehen ihn auch. Erwartungshorizonte, Begleitansichten und Klassenarbeiten stehen deshalb nur im '
    '<a href="%slehrkraft/">geschützten Bereich mit Passwort</a>.</p></aside>' % PORTAL) + """
<section class="abschnitt rahmen st-zwei" aria-labelledby="h-st">
  <div><h2 id="h-st">Stunden und Präsentationen</h2>
    <p class="mass">Jede Stunde hat eine Seite mit Präsentation, Arbeitsblättern, Begriffen und QR-Code zum Teilen.</p>
    <ul class="st-material">
      <li><a href="stunde.html">Alle Stunden</a><span class="klein neben">Nach Fach, Klasse und Thema. Filter „Nur mit Präsentation“.</span></li>
      <li><a href="stunde.html?fach=b">Biologie</a> · <a href="stunde.html?fach=g">Geografie</a><span class="klein neben">Direkt gefiltert.</span></li>
      <li><a href="stunde-allergie.html">Beispiel im neuen Stil: Allergie, Biologie 9</a><span class="klein neben">Stundenseite mit Zeitleiste und Präsentation mit Fragenfeld, Aufbau-Folie und Beschriften.</span></li>
    </ul></div>
  <div><h2 id="h-ab">So sind die Stunden aufgebaut</h2>
    <ol class="st-ablauf lk-ablauf">""" + phasen + """</ol></div>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-dn">
  <div class="abschnitt-kopf"><h2 id="h-dn">Do Now aus der Vorstunde</h2>
    <p class="mass">Wähle die Stunde, die zuletzt dran war. Das Portal stellt drei kurze Aufgaben aus ihren geprüften Begriffen zusammen. Zeige sie am Board, wenn die Klasse hereinkommt.</p></div>
  <div class="filter lk-dn-wahl" id="lk-dn-wahl" hidden>
    <div class="filter-feld f-breit"><label for="lk-dn-stunde"><b>Vorstunde</b></label><select id="lk-dn-stunde"></select></div>
    <div class="filter-feld sd-knopf-feld"><button type="button" class="f-thema" id="lk-dn-neu">Neu mischen</button></div>
    <div class="filter-feld sd-knopf-feld"><button type="button" class="f-thema" id="lk-dn-gross" aria-pressed="false">Groß zeigen</button></div>
  </div>
  <div class="lk-dn" id="lk-dn" aria-live="polite"><p class="klein neben">Die Do Now braucht JavaScript.</p></div>
</section>
<section class="abschnitt rahmen st-zwei" aria-labelledby="h-qr">
  <div><h2 id="h-qr">Link als QR-Code</h2>
    <p class="mass">Füge eine Adresse ein, zum Beispiel ein Arbeitsblatt oder eine Übung. Die Klasse scannt den Code mit der Handykamera.</p>
    <p class="wz-g-eingabe"><label for="lk-qr-adresse">Adresse</label></p>
    <input class="wz-g-text lk-qr-feld" id="lk-qr-adresse" type="url" inputmode="url" placeholder="https://…">
    <div class="sd-teilen" id="lk-qr"></div></div>
  <div><h2 id="h-wz">Werkzeuge für den Ablauf</h2>
    <p class="mass">Ergebnisse sammeln, abstimmen, verhandeln, zählen. Keine Konten, keine Namen. Die Kamera startet erst nach Antippen.</p>
    <ul class="lab-g-liste lk-liste">""" + abl + """</ul></div>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-reg">
  <div class="abschnitt-kopf"><h2 id="h-reg">Regeln für Material im Portal</h2><p class="mass">Das Portal ist öffentlich. Darum gilt für alles, was hier steht:</p></div>
  <ul class="hl-liste lk-regeln mass">
    <li>Keine Lösungen und Erwartungshorizonte. Lösungen nur, wenn die Klasse sie selbst per Knopf prüft.</li>
    <li>Keine Namen von Schülerinnen und Schülern, keine erkennbaren Personen auf Bildern.</li>
    <li>Nur eigene oder klar lizenzierte Bilder und Texte, mit Urheber und Lizenz. Das <a href="quellenblatt.html">Quellenblatt</a> hilft beim Vermerk.</li>
    <li>PDFs mit echtem Text, damit Vorlesen funktioniert.</li>
  </ul>
</section>
</main>
<script src="daten/stunden-begriffe.js"></script>
<script src="qrcode.js" defer></script>
<script src="lehrkraft.js" defer></script>
""" + FUSS
schreiben("lehrkraft.html", LK)
print("hilfe, impressum, datenschutz, 404, lehrkraft geschrieben (%d Ablauf-Werkzeuge verlinkt)." % len(ABLAUF))
