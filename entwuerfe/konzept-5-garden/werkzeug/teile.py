"""Gemeinsame Bausteine für Aufgaben und Werkzeugseiten (Entwurf 5 Garden).
Vorher nur in labor.py; jetzt auch für Bausteine-Seiten und weitere Werkzeuge."""
import os

import bauen
from bauen import FUSS, ENTWURF, e


def niveau(n):
    return '<span class="lm-g-niveau" title="Niveau %s">%s</span>' % (("Mindest", "Regel", "Erweiterung")[n - 1], "●" * n + "○" * (3 - n))


def aufgabe(nr, n, auftrag, rest=""):
    return ('<section class="lm-g-aufgabe" aria-labelledby="a%d"><p class="lm-g-kopf"><b id="a%d">Aufgabe %d</b>%s</p><p class="lm-g-auftrag">%s</p>%s</section>'
            % (nr, nr, nr, niveau(n), auftrag, rest))


def bausteine(*s):
    return '<div class="lm-g-hilfe"><p class="lm-g-hilfe-titel">Satzbausteine</p><ul>' + "".join("<li>%s</li>" % e(x) for x in s) + "</ul></div>"


def wortspeicher(*w):
    return '<div class="lm-g-hilfe"><p class="lm-g-hilfe-titel">Wortspeicher</p><ul class="wz-g-woerter">' + "".join("<li>%s</li>" % e(x) for x in w) + "</ul></div>"


def hilfen(*stufen):
    """Hilfen auf Abruf (bausteine.js): Stufen werden nacheinander aufgedeckt. Ohne JavaScript sind alle sichtbar."""
    return '<div data-hilfen>' + "".join('<p data-name="%s">%s</p>' % (e(n), e(t)) for n, t in stufen) + '</div>'


def schreib(id_, nr, zeilen=4):
    return ('<label class="vh" for="%s">Schreibraum für Aufgabe %d</label><textarea class="lm-g-schreib" id="%s" rows="%d" data-merken></textarea>'
            % (id_, nr, id_, zeilen))


SO = ('Jede Aufgabe hat ein Niveau: ●○○ Mindest, ●●○ Regel, ●●● Erweiterung. Du darfst dir alle Texte vorlesen lassen, '
      'auch mit dem Knopf Vorlesen. Hilfen deckst du nacheinander auf. Deine Eingaben bleiben auf diesem Gerät.')


def seite(datei, titel, beschreibung, ort, lead, inhalt, fach, schluessel, skripte=("werkzeuge.js", "werkzeuge-mehr.js"), so=SO):
    """Unterseite mit einheitlichem Seitenkopf (Pfadzeile, Titel, Vorspann, So arbeitest du)."""
    s = bauen.kopf(titel, beschreibung, fach) + """
<main id="inhalt" class="wz-g" data-werkzeug="%s">
<section class="titel rahmen" aria-labelledby="h-wz">
  <p class="klein neben">%s</p>
  <div class="titel-text">
    <div><h1 id="h-wz">%s</h1><p class="lead" style="margin-top:1.25rem">%s</p></div>
    <aside class="lm-g-legende" aria-labelledby="h-so"><p><b id="h-so">So arbeitest du</b></p>
      <p class="klein">%s</p></aside>
  </div>
</section>
%s
</main>
%s""" % (schluessel, ort, e(titel), e(lead), so, inhalt, "".join('<script src="%s" defer></script>\n' % s for s in skripte)) + FUSS
    open(os.path.join(ENTWURF, datei), "w", encoding="utf-8").write(s)
