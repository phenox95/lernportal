#!/usr/bin/env python3
"""Baut die zweite Runde der Labor-Nachbauten (Nacht 18./19.12.) im Garden-Stil.
Bausteine für alle Seiten: Begriffe in Familiensprachen, Karteikasten, Quellenblatt.
Fachwerkzeuge: Kreuzungsquadrat, Mikroskop-Foto vermessen (Bio), Maßstab, Weltzeit (Geo).
Vorlagen: labor/<name>/ im echten Portal (origin/main). Skript für alle Seiten: werkzeuge-mehr.js.

    python3 entwuerfe/konzept-5-garden/werkzeug/werkzeuge_mehr.py
Danach labor.py ausführen (Labor-Seite und Abschnitt „Ausprobieren“ der Fachseiten).
"""
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bauen import ENTWURF, REPO, PORTAL, e  # noqa: E402
from teile import aufgabe, bausteine, hilfen, schreib, seite, wortspeicher  # noqa: E402


def git(name):
    return subprocess.check_output(["git", "-C", REPO, "show", "origin/main:" + name]).decode("utf-8")


def original(name, titel):
    return '<p class="klein neben">Nachgebaut aus dem Labor im Portal: <a href="%slabor/%s/">%s (Original)</a>.</p>' % (PORTAL, name, e(titel))


# ------------------------------------------------------------------ 1 Begriffe in Familiensprachen
sp = json.loads(git("daten/begriffe-sprachen.json"))
open(os.path.join(ENTWURF, "daten", "begriffe-sprachen.js"), "w", encoding="utf-8").write(
    "/* Aus daten/begriffe-sprachen.json im Portal (ungeprüft). */\nwindow.BEGRIFFE_SPRACHEN = " + json.dumps(sp, ensure_ascii=False, separators=(",", ":")) + ";\n")
SPR = """
<section class="abschnitt rahmen" aria-labelledby="h-sp">
  <h2 class="vh" id="h-sp">Begriffe in Familiensprachen</h2>
  <p class="wz-g-warn"><b>Noch nicht geprüft.</b> Die Übersetzungen hat niemand gegengelesen, der die Sprache spricht. Siehst du einen Fehler? Sag es deiner Lehrkraft.</p>
  <div class="filter" id="sp-leiste" hidden>
    <div class="filter-feld"><label for="sp-sprache"><b>Meine Sprache</b></label><select id="sp-sprache"></select></div>
    <div class="filter-feld"><label for="sp-suche"><b>Suchen</b></label><input id="sp-suche" type="search" autocomplete="off"></div>
  </div>
  <div class="wz-g-tabelle-rahmen"><table class="sp-tabelle"><thead><tr><th scope="col">Deutsch</th><th scope="col" id="sp-kopf">Übersetzung</th><th scope="col">Mein Wort</th><th scope="col"><span class="vh">Vorlesen</span></th></tr></thead>
    <tbody id="sp-zeilen"><tr><td colspan="4">Die Tabelle braucht JavaScript.</td></tr></tbody></table></div>
  <p class="klein neben" id="sp-stimme"></p>
  <div class="wz-g-aufgaben">
  """ + aufgabe(1, 1, '<b>Suche</b> drei Begriffe in deiner Sprache. Schreibe in die Spalte „Mein Wort“, wie ihr zu Hause dazu sagt.',
                wortspeicher("Zel-le", "Zell-kern", "Fo-to-syn-the-se", "Sau-er-stoff")) + """
  """ + aufgabe(2, 2, '<b>Erkläre</b> einen Begriff auf Deutsch in einem Satz. Nutze dein Wort aus deiner Sprache als Hilfe.',
                bausteine("… ist ein Teil der Zelle, der …", "Bei mir zu Hause sagen wir …. Auf Deutsch heißt das …") + schreib("sp-s2", 2, 3)) + """
  """ + aufgabe(3, 3, '<b>Vergleiche</b> mit einer Mitschülerin oder einem Mitschüler: Welche Begriffe klingen in euren Sprachen ähnlich? <b>Erkläre</b>, woran das liegen könnte.',
                hilfen(("Hinweis", "Schau auf Fotosynthese und Chloroplast. Viele Fachwörter kommen aus dem Griechischen oder Lateinischen."),
                       ("Satzanfang", "In beiden Sprachen klingt … ähnlich, weil …")) + schreib("sp-s3", 3, 3)) + """
  </div>
  """ + original("begriffe-sprachen", "Begriffe in Familiensprachen") + """
</section>
"""
seite("sprachen.html", "Begriffe in Familiensprachen", "Fachbegriffe auf Deutsch und in fünf Familiensprachen, mit eigenem Wort und Vorlesen.",
      'Baustein für alle Seiten, Kommunizieren', "Wie heißt Zellkern auf Türkisch, Ukrainisch oder Arabisch? Such dein Wort und schreib dazu, wie ihr zu Hause sagt.",
      SPR, "begriffe", "sprachen", skripte=("daten/begriffe-sprachen.js", "werkzeuge.js", "werkzeuge-mehr.js"))

# ------------------------------------------------------------------ 2 Karteikasten
KK = """
<section class="abschnitt rahmen" aria-labelledby="h-kk">
  <h2 class="vh" id="h-kk">Karteikasten</h2>
  <div class="filter" id="kk-leiste" hidden>
    <div class="filter-feld f-breit"><label for="kk-stunde"><b>Stunde</b></label><select id="kk-stunde"></select></div>
  </div>
  <ol class="kk-faecher" id="kk-faecher" aria-label="Fächer des Karteikastens"></ol>
  <div class="kk-karte" id="kk-karte" aria-live="polite"><p>Der Karteikasten braucht JavaScript.</p></div>
  <div class="lm-g-leiste kk-knoepfe">
    <button type="button" class="knopf voll" id="kk-auf" disabled>Karte umdrehen</button>
    <button type="button" class="knopf" id="kk-ja" disabled>✓ Gewusst</button>
    <button type="button" class="knopf" id="kk-nein" disabled>✗ Noch nicht</button>
  </div>
  <p class="lm-g-rm" id="kk-stand" aria-live="polite"></p>
  <div class="lm-g-leiste"><button type="button" class="knopf" id="kk-ics">Erinnerung als Kalenderdatei</button><button type="button" class="knopf" id="kk-leeren">Diesen Kasten leeren</button></div>
  <div class="wz-g-aufgaben">
  """ + aufgabe(1, 1, '<b>Erkläre</b> den Begriff auf der Karte laut oder leise in deinen Worten. Drehe die Karte erst danach um.',
                bausteine("… ist …", "… bedeutet, dass …")) + """
  """ + aufgabe(2, 2, '<b>Vergleiche</b> deine Erklärung mit der Rückseite. Entscheide ehrlich: gewusst oder noch nicht?',
                hilfen(("Hinweis", "Gewusst heißt: Du hattest das Wichtigste. Es muss nicht Wort für Wort gleich sein."))) + """
  </div>
  <details class="kk-so"><summary>So funktioniert der Karteikasten</summary>
    <p>Jede Karte beginnt im Fach <b>Neu</b>. Weißt du sie, rutscht sie ein Fach weiter. Dann kommt sie erst nach 1, 3, 7 oder 14 Tagen wieder. Weißt du sie nicht, kommt sie morgen wieder in Fach 1. So übst du nur, was du noch nicht sicher kannst.</p></details>
  """ + original("karteikasten", "Karteikasten (Leitner)") + """
</section>
"""
seite("karteikasten.html", "Karteikasten", "Begriffe aus den Stunden mit Abstand wiederholen: nach 1, 3, 7 und 14 Tagen.",
      'Baustein für alle Seiten, Wiederholen', "Begriffe, die du kannst, kommen später wieder. Begriffe, die du noch nicht kannst, übst du morgen.",
      KK, "begriffe", "karteikasten", skripte=("daten/stunden-begriffe.js", "werkzeuge.js", "werkzeuge-mehr.js"))

# ------------------------------------------------------------------ 3 Quellenblatt
QB = """
<section class="abschnitt rahmen" aria-labelledby="h-qb1">
  <div class="abschnitt-kopf"><h2 id="h-qb1">1. Quellenvermerk schreiben</h2><p class="mass">Ein Bild aus dem Netz darfst du nur zeigen, wenn die Lizenz es erlaubt. Dann schreibst du dazu, woher es kommt. Die Regel heißt <b>TULLU</b>.</p></div>
  <ul class="qb-tullu"><li><b>T</b>itel</li><li><b>U</b>rheber</li><li><b>L</b>izenz</li><li><b>L</b>ink zur Quelle</li><li><b>U</b>mgeändert? Dann sag wie.</li></ul>
  <div class="wz-g-raster">
  <div class="qb-formular">
    <p class="wz-g-eingabe"><label for="qb-ti">Titel des Bildes</label></p><input class="wz-g-text qb-feld" id="qb-ti" maxlength="80" data-merken>
    <p class="wz-g-eingabe"><label for="qb-ur">Urheberin oder Urheber</label></p><input class="wz-g-text qb-feld" id="qb-ur" maxlength="60" data-merken>
    <p class="wz-g-eingabe"><label for="qb-li">Lizenz</label></p><select class="wz-g-text qb-feld" id="qb-li"></select>
    <p class="wz-g-eingabe"><label for="qb-qu">Link zur Seite, auf der du es gefunden hast</label></p><input class="wz-g-text qb-feld" id="qb-qu" type="url" maxlength="200" data-merken>
    <p class="wz-g-eingabe"><label for="qb-be">Was hast du verändert? (leer lassen, wenn nichts)</label></p><input class="wz-g-text qb-feld" id="qb-be" maxlength="80" placeholder="zum Beispiel: zugeschnitten" data-merken>
  </div>
  <div>
    <figure class="wz-g-bild qb-vorschau" aria-labelledby="qb-cap"><p class="qb-ausgabe" id="qb-aus" aria-live="polite"></p>
      <figcaption id="qb-cap" class="klein">So steht dein Vermerk unter dem Bild.</figcaption></figure>
    <div class="lm-g-leiste wz-g-leiste"><button type="button" class="knopf" id="qb-kop">Vermerk kopieren</button></div>
  </div>
  </div>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-qb2">
  <div class="abschnitt-kopf"><h2 id="h-qb2">2. Darf ich das verwenden?</h2><p class="mass">Lies den Fall. Entscheide. Dann siehst du die Antwort.</p></div>
  <ol class="qb-faelle" id="qb-faelle"></ol>
  <p class="lm-g-rm" id="qb-punkte" aria-live="polite"></p>
  <p class="wz-g-warn"><b>Vereinfacht, keine Rechtsberatung.</b> Die Fälle zeigen Grundregeln. In der Schule gibt es zusätzliche Regeln. Frag im Zweifel deine Lehrkraft.</p>
  <div class="wz-g-aufgaben">
  """ + aufgabe(1, 1, '<b>Erstelle</b> einen Quellenvermerk für ein Bild aus deinem Plakat oder deiner Präsentation.',
                hilfen(("Hinweis", "Auf Wikimedia Commons steht die Lizenz unter dem Bild. Tippe auf „Weitere Einzelheiten“."))) + """
  """ + aufgabe(2, 2, '<b>Entscheide</b> bei allen sechs Fällen. <b>Begründe</b> einen Fall mit der Lizenz.',
                bausteine("Ich darf das Bild (nicht) verwenden, weil die Lizenz … erlaubt / verbietet.") + schreib("qb-s2", 2, 3)) + """
  """ + aufgabe(3, 3, '<b>Beurteile</b>: Warum ist es fair, die Urheberin oder den Urheber zu nennen, auch wenn niemand es kontrolliert?',
                bausteine("Es ist fair, weil …", "Wenn niemand Quellen nennt, dann …") + schreib("qb-s3", 3, 3)) + """
  </div>
  """ + original("quellenblatt", "Quellenblatt und Lizenz-Check") + """
</section>
"""
seite("quellenblatt.html", "Quellenblatt", "Quellenvermerk nach TULLU erzeugen und sechs Lizenzfälle entscheiden.",
      'Baustein für alle Seiten, Medienbildung', "Du willst ein Bild aus dem Netz zeigen? Prüfe zuerst die Lizenz. Dann schreibst du den Vermerk.",
      QB, "material", "quellenblatt")

# ------------------------------------------------------------------ 4 Kreuzungsquadrat (Bio 10)
KR = """
<section class="abschnitt rahmen" aria-labelledby="h-kr">
  <h2 class="vh" id="h-kr">Kreuzungsquadrat</h2>
  <div class="wz-g-raster">
  <div>
    <div class="wz-g-regler">
      <p class="wz-g-regler-titel"><b>Eltern wählen</b></p>
      <div class="kr-eltern">
        <div><p class="kr-titel">Elternteil 1</p><div class="kr-wahl" role="group" aria-label="Elternteil 1" data-elter="1"><button type="button" class="su-g-fknopf" data-g="BB">BB</button><button type="button" class="su-g-fknopf" data-g="Bb" aria-pressed="true">Bb</button><button type="button" class="su-g-fknopf" data-g="bb">bb</button></div></div>
        <div><p class="kr-titel">Elternteil 2</p><div class="kr-wahl" role="group" aria-label="Elternteil 2" data-elter="2"><button type="button" class="su-g-fknopf" data-g="BB">BB</button><button type="button" class="su-g-fknopf" data-g="Bb" aria-pressed="true">Bb</button><button type="button" class="su-g-fknopf" data-g="bb">bb</button></div></div>
      </div>
    </div>
    """ + aufgabe(1, 1, '<b>Sage vorher</b>: Wie viele von 4 Welpen sind schwarz, wie viele braun? Schreibe deine Vermutung auf, bevor du das Quadrat aufdeckst.',
                  '<p class="wz-g-eingabe"><label for="kr-vermutung">Meine Vermutung: schwarz von 4</label> <input id="kr-vermutung" class="wz-g-zahl" type="number" min="0" max="4" step="1" inputmode="numeric" data-merken></p>'
                  '<button type="button" class="knopf voll" id="kr-auf">Quadrat aufdecken</button>') + """
  </div>
  <div>
    <figure class="wz-g-bild" aria-labelledby="kr-cap">
      <div class="kr-quadrat zu" id="kr-quadrat" role="table" aria-label="Kreuzungsquadrat"></div>
      <figcaption id="kr-cap" class="klein">Oben und links stehen die Keimzellen der Eltern. In jedem Feld steht ein möglicher Welpe. <span class="wz-g-leg"><span class="kr-farbe schwarz"></span>schwarz</span> <span class="wz-g-leg"><span class="kr-farbe braun"></span>braun</span></figcaption>
    </figure>
    <p class="lm-g-rm" id="kr-erwartung" aria-live="polite">Erst vermuten, dann aufdecken.</p>
  </div>
  </div>
  <div class="wz-g-raster kr-wurf-raster">
  <div>
    """ + aufgabe(2, 2, '<b>Würfle</b> Würfe mit 4, 20 und 100 Welpen. <b>Vergleiche</b> jedes Ergebnis mit der Erwartung aus dem Quadrat.',
                  '<div class="kr-wahl" role="group" aria-label="Anzahl Welpen"><button type="button" class="su-g-fknopf" data-n="4">4 Welpen</button><button type="button" class="su-g-fknopf" data-n="20" aria-pressed="true">20 Welpen</button><button type="button" class="su-g-fknopf" data-n="100">100 Welpen</button></div>'
                  '<button type="button" class="knopf voll" id="kr-wurf">Würfeln</button>' +
                  bausteine("Erwartet waren … %, gewürfelt habe ich … %.", "Bei 100 Welpen liegt das Ergebnis näher an …") + schreib("kr-s2", 2, 3)) + """
  </div>
  <div>
    <figure class="wz-g-bild" aria-labelledby="kr-wcap"><div class="kr-welpen" id="kr-welpen" aria-hidden="true"></div>
      <figcaption id="kr-wcap" class="klein"><span id="kr-wurf-text">Noch nicht gewürfelt.</span></figcaption></figure>
  </div>
  </div>
  <div class="wz-g-aufgaben">
  """ + aufgabe(3, 3, '<b>Erkläre</b>, warum bei wenigen Welpen das Verhältnis oft nicht 3 : 1 ist. <b>Beurteile</b> dann, wo das Modell die Wirklichkeit vereinfacht.',
                hilfen(("Hinweis", "Jeder Welpe ist ein neuer Zufall, wie ein Münzwurf. Bei 4 Würfen kommt selten genau 2-mal Kopf."),
                       ("Zwischenschritt", "Beim echten Labrador entscheidet ein zweites Gen, ob das Fell gelb wird. Das zeigt dieses Modell nicht.")) + schreib("kr-s3", 3, 4)) + """
  """ + aufgabe(4, 2, '<b>Nenne</b> die Eltern, bei denen alle Welpen schwarz sind. Es gibt mehr als eine Lösung. Prüfe mit dem Quadrat.', schreib("kr-s4", 4, 2)) + """
  </div>
  <p class="wz-g-warn"><b>Modell:</b> ein Gen, zwei Allele, B (schwarz) ist dominant über b (braun). Die Keimzellen treffen zufällig aufeinander. Gelbe Labradore und andere Gene zeigt das Modell nicht.</p>
  """ + original("kreuzung", "Kreuzungsquadrat") + """
</section>
"""
seite("werkzeug-kreuzung.html", "Schwarz oder braun?", "Kreuzungsquadrat: Erbgang vorhersagen, prüfen und Welpen würfeln.",
      '<a href="biologie.html">Biologie</a>, Klasse 10, Werkzeug zum Thema Genetik (Hundezuchtverein)',
      "Zwei schwarze Labradore bekommen Welpen. Einer ist braun. Wie kann das sein? Das Kreuzungsquadrat zeigt es.",
      KR, "biologie", "kreuzung")

# ------------------------------------------------------------------ 5 Mikroskop-Foto vermessen (Bio 7)
MI = """
<section class="abschnitt rahmen" aria-labelledby="h-mi">
  <h2 class="vh" id="h-mi">Mikroskop-Foto vermessen</h2>
  <div class="wz-g-raster breit-links">
  <div>
    <div class="wz-g-eb-steuer mi-steuer">
      <button type="button" class="su-g-fknopf" id="mi-kal" aria-pressed="false">1 Maßstab setzen</button>
      <button type="button" class="su-g-fknopf" id="mi-mess" aria-pressed="false">2 Zelle messen</button>
      <button type="button" class="knopf" id="mi-loeschen">Punkte löschen</button>
      <button type="button" class="knopf" id="mi-foto">Eigenes Foto</button><input type="file" id="mi-datei" accept="image/*" hidden>
    </div>
    <figure class="wz-g-karte mi-bild" aria-labelledby="mi-cap"><canvas id="mi-cv" width="960" height="600" role="img" aria-label="Bild zum Vermessen. Punkte setzt du durch Antippen."></canvas>
      <figcaption id="mi-cap" class="klein"><span id="mi-bildtext">Übungsbild: Zwiebelhaut, gezeichnet. Der Balken unten rechts ist 100 µm lang (1 µm ist ein Tausendstel Millimeter).</span></figcaption></figure>
    <p class="lm-g-rm" id="mi-status" aria-live="polite">Tippe auf „1 Maßstab setzen“. Setze dann einen Punkt an jedes Ende des Balkens.</p>
  </div>
  <div>
    <p class="wz-g-eingabe"><label for="mi-laenge">Länge des Balkens</label> <input id="mi-laenge" class="wz-g-zahl" type="number" min="1" step="any" value="100" inputmode="decimal"> µm</p>
    <table class="mi-tabelle"><caption class="vh">Messungen</caption><thead><tr><th scope="col">Zelle</th><th scope="col">Länge</th></tr></thead><tbody id="mi-tabelle"><tr><td colspan="2">noch keine Messung</td></tr></tbody></table>
    <dl class="wz-g-werte mi-werte"><div><dt>Mittelwert</dt><dd id="mi-mw">noch offen</dd></div><div><dt>Kürzeste</dt><dd id="mi-min">noch offen</dd></div><div><dt>Längste</dt><dd id="mi-max">noch offen</dd></div></dl>
  </div>
  </div>
  <div class="wz-g-aufgaben">
  """ + aufgabe(1, 1, '<b>Miss</b> die Länge von fünf Zellen. Setze die Punkte an die Zellwand links und rechts.',
                hilfen(("Hinweis", "Erst den Maßstab setzen. Sonst weiß das Werkzeug nicht, wie lang 1 Pixel ist."))) + """
  """ + aufgabe(2, 2, '<b>Vergleiche</b> deine fünf Werte. Sind alle Zellen gleich lang? <b>Berechne</b> mit dem Mittelwert, wie viele Zellen hintereinander 1 mm lang wären.',
                bausteine("Die kürzeste Zelle ist … µm, die längste … µm.", "1 mm sind 1000 µm. Also passen etwa … Zellen auf 1 mm.") + schreib("mi-s2", 2, 3)) + """
  """ + aufgabe(3, 3, '<b>Beurteile</b>, wie genau deine Messung ist. Nenne zwei Fehlerquellen.',
                hilfen(("Hinweis", "Wie genau triffst du die Zellwand mit dem Finger? Ist das Foto schräg aufgenommen?")) + schreib("mi-s3", 3, 3)) + """
  </div>
  <p class="klein neben">Ein eigenes Foto bleibt im Browser. Es wird nicht hochgeladen. Am besten fotografierst du ein Objektmikrometer mit, dann hast du einen echten Maßstab.</p>
  """ + original("mikroskop", "Mikroskop-Foto vermessen") + """
</section>
"""
seite("werkzeug-mikroskop.html", "Wie groß ist eine Zelle?", "Mikroskopbild vermessen: Maßstab setzen, Zellen messen, Mittelwert bilden.",
      '<a href="biologie.html">Biologie</a>, Klasse 7, Werkzeug zum Thema Zelle',
      "Unter dem Mikroskop sehen Zellen groß aus. Wie lang sind sie wirklich? Setze den Maßstab und miss nach.",
      MI, "biologie", "mikroskop")

# ------------------------------------------------------------------ 6 Maßstab (Geo 7)
MA = """
<section class="abschnitt rahmen" aria-labelledby="h-ma">
  <div class="abschnitt-kopf"><h2 id="h-ma">A) Maßstab ausrechnen</h2><p class="mass">1 : 5000 heißt: 1 cm auf der Karte sind 5000 cm in Wirklichkeit. Das sind 50 m.</p></div>
  <div class="wz-g-raster">
  <div class="wz-g-regler">
    <label for="ma-m">Maßstab 1 : <output id="ma-m-w">5000</output></label>
    <input id="ma-m" type="range" min="0" max="6" step="1" value="2" aria-valuetext="1 : 5000">
    <p class="wz-g-eingabe"><label for="ma-k">Strecke auf der Karte</label> <input id="ma-k" class="wz-g-zahl" type="number" min="0" step="0.1" value="3" inputmode="decimal"> cm</p>
    <p class="ma-ergebnis" id="ma-erg" aria-live="polite"></p>
  </div>
  <figure class="wz-g-bild" aria-labelledby="ma-cap">
    <svg id="ma-leiste" viewBox="0 0 520 120" role="img" aria-labelledby="ma-cap"></svg>
    <figcaption id="ma-cap" class="klein">Die Maßstabsleiste: Jedes Kästchen ist 1 cm auf der Karte. Darunter steht, wie viel das in Wirklichkeit ist.</figcaption>
  </figure>
  </div>
  <div class="wz-g-aufgaben">
  """ + aufgabe(1, 1, '<b>Berechne</b>: Wie viele Meter sind 4 cm auf einer Karte mit dem Maßstab 1 : 25 000? Prüfe mit dem Regler.',
                hilfen(("Hinweis", "4 cm mal 25 000 sind 100 000 cm. 100 cm sind 1 m."), ("Zwischenschritt", "100 000 cm geteilt durch 100 sind … m."))) + """
  """ + aufgabe(2, 2, '<b>Vergleiche</b> 1 : 5000 und 1 : 1 000 000. Auf welcher Karte siehst du deine Schule, auf welcher ganz Berlin? <b>Begründe</b>.',
                bausteine("Bei 1 : 5000 ist 1 cm …, darum sieht man …", "Ein großer Maßstab zeigt …, ein kleiner Maßstab zeigt …") + schreib("ma-s2", 2, 3)) + """
  </div>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-mb">
  <div class="abschnitt-kopf"><h2 id="h-mb">B) Auf dem Schulhof messen</h2><p class="mass">Geh mit einem Handy zu zwei Punkten auf dem Schulhof. Das Handy misst die Luftlinie. Zähle dabei deine Schritte.</p></div>
  <div class="lm-g-leiste"><button type="button" class="knopf voll" id="ma-a">Punkt A setzen</button><button type="button" class="knopf" id="ma-b" disabled>Punkt B setzen</button><button type="button" class="knopf" id="ma-neu">Zurücksetzen</button></div>
  <p class="lm-g-rm" id="ma-status" aria-live="polite">Der Standort wird erst gelesen, wenn du tippst. Er bleibt im Browser und wird nicht gespeichert.</p>
  <dl class="wz-g-werte"><div><dt>Luftlinie A bis B</dt><dd id="ma-d">noch offen</dd></div><div><dt>Ungenauigkeit</dt><dd id="ma-u">noch offen</dd></div><div><dt>Schritte (70 cm)</dt><dd id="ma-s">noch offen</dd></div></dl>
  <div class="wz-g-aufgaben">
  """ + aufgabe(3, 2, '<b>Miss</b> eine Strecke mit dem Handy und mit deinen Schritten. <b>Vergleiche</b> beide Werte.',
                '<p class="wz-g-eingabe"><label for="ma-schritte">Meine Schritte:</label> <input id="ma-schritte" class="wz-g-zahl" type="number" min="0" step="1" inputmode="numeric" data-merken></p>' + schreib("ma-s3", 3, 2)) + """
  """ + aufgabe(4, 3, '<b>Beurteile</b>, welche Messung genauer ist. Nutze die Ungenauigkeit, die das Handy anzeigt.',
                hilfen(("Hinweis", "Zwischen Häusern und unter Bäumen misst das Handy schlechter als auf freier Fläche.")) + schreib("ma-s4", 4, 3)) + """
  </div>
  """ + original("massstab", "Schulhof-Maßstab") + """
</section>
"""
seite("werkzeug-massstab.html", "Wie weit ist das in echt?", "Maßstab ausrechnen mit Regler und Maßstabsleiste, Strecken auf dem Schulhof messen.",
      '<a href="geografie.html">Geografie</a>, Klasse 7, Werkzeug zum Thema Karten',
      "3 cm auf der Karte. Sind das 150 m oder 30 km? Das verrät der Maßstab.",
      MA, "geografie", "massstab")

# ------------------------------------------------------------------ 7 Weltzeit (Geo 7)
welt = json.loads(git("daten/weltkarte.json"))
W, H = 720, 360


def px(lon, lat):
    return "%.1f %.1f" % ((lon + 180) / 360 * W, (90 - lat) / 180 * H)


land = "".join("M" + "L".join(px(*p) for p in r) + "Z" for r in welt["ringe"])
zonen = "".join('<rect class="wt-zone%s" x="%.1f" y="0" width="30" height="360"/>' % (" b" if i % 2 else "", i * 30 - 15) for i in range(25))
WT = """
<section class="abschnitt rahmen" aria-labelledby="h-wt">
  <h2 class="vh" id="h-wt">Weltzeit</h2>
  <div class="wz-g-eb-steuer">
    <p class="wz-g-eingabe"><label for="wt-datum">Datum</label> <input id="wt-datum" class="wz-g-text wt-feld" type="date"></p>
    <p class="wz-g-eingabe"><label for="wt-zeit">Uhrzeit in Berlin</label> <input id="wt-zeit" class="wz-g-text wt-feld" type="time"></p>
    <button type="button" class="knopf" id="wt-jetzt">Jetzt</button>
    <button type="button" class="su-g-fknopf" id="wt-sommer" aria-pressed="false">21. Juni</button>
    <button type="button" class="su-g-fknopf" id="wt-winter" aria-pressed="false">21. Dezember</button>
  </div>
  <figure class="wz-g-karte" aria-labelledby="wt-cap">
    <svg id="wt-karte" viewBox="0 0 720 360" role="img" aria-labelledby="wt-cap">
      <rect class="eb-meer" width="720" height="360"/>""" + zonen + """
      <path class="wt-land" d=\"""" + land + """\"/>
      <path class="wt-nacht" id="wt-nacht" d=""/>
      <path class="eb-aequator" d="M0 180 H720"/>
      <g id="wt-orte"></g>
    </svg>
    <figcaption id="wt-cap" class="klein">Die Streifen sind je 15 Längengrade breit. Das ist 1 Stunde. Die dunkle Fläche zeigt, wo gerade Nacht ist. <span class="wz-g-leg"><span class="wt-l-nacht"></span>Nacht</span></figcaption>
  </figure>
  <div class="wz-g-tabelle-rahmen"><table class="wt-tabelle"><thead><tr><th scope="col">Ort</th><th scope="col">Uhrzeit</th><th scope="col">Tag</th><th scope="col">Tag oder Nacht</th><th scope="col">Zeitzone</th><th scope="col">nach Länge erwartet</th></tr></thead><tbody id="wt-zeilen"></tbody></table></div>
  <div class="wz-g-aufgaben">
  """ + aufgabe(1, 1, '<b>Lokalisiere</b> drei Orte auf der Karte, an denen es gerade Nacht ist. <b>Nenne</b> ihre Uhrzeit.',
                bausteine("In … ist es gerade … Uhr. Dort ist Nacht.")) + """
  """ + aufgabe(2, 2, '<b>Erkläre</b>, warum es in Tokio schon später ist als in Berlin. Nutze die Wörter Erde, drehen und Osten.',
                hilfen(("Hinweis", "Die Erde dreht sich von West nach Ost. Die Sonne geht im Osten zuerst auf."),
                       ("Zwischenschritt", "Tokio liegt etwa 126 Längengrade östlich von Berlin. 15 Grad sind 1 Stunde.")) + schreib("wt-s2", 2, 3)) + """
  """ + aufgabe(3, 3, '<b>Vergleiche</b> die Spalten „Zeitzone“ und „nach Länge erwartet“. <b>Erkläre</b>, warum sie bei manchen Orten nicht gleich sind. Stelle danach den 21. Juni und den 21. Dezember ein und <b>beschreibe</b>, was sich ändert.',
                hilfen(("Hinweis", "Schau auf Madrid und Peking. Wer legt fest, welche Uhrzeit in einem Land gilt?"),
                       ("Zwischenschritt", "Achte bei Reykjavík und Sydney auf die Nachtfläche im Juni und im Dezember.")) + schreib("wt-s3", 3, 4)) + """
  </div>
  <p class="klein neben">Uhrzeiten und Sommerzeit kommen aus dem Browser (Zeitzonendatenbank des Geräts). Die Nachtfläche ist berechnet, ohne Dämmerung. Küsten: Natural Earth, gemeinfrei.</p>
  """ + original("weltzeit", "Weltzeit-Uhr") + """
</section>
"""
seite("werkzeug-weltzeit.html", "Wie spät ist es in Tokio?", "Weltzeit: Uhrzeiten vieler Orte, Zeitzonen, Tag und Nacht auf der Karte.",
      '<a href="geografie.html">Geografie</a>, Klasse 7, Werkzeug zum Thema Orientierung (Gradnetz und Zeitzonen)',
      "In Berlin ist es Mittag. In Tokio gehen die Leute schon ins Bett. Warum ist die Uhrzeit nicht überall gleich?",
      WT, "geografie", "weltzeit")

print("7 Seiten geschrieben: sprachen, karteikasten, quellenblatt, werkzeug-kreuzung, -mikroskop, -massstab, -weltzeit.")
