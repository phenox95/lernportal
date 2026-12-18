#!/usr/bin/env python3
"""Baut die Fakten-Check-Seite (fakten.html) aus mythen.json und nachrichten.json.
Mythen als Karten mit Tipp (Stimmt / Stimmt nicht), Quellencheck, Meldungsbogen, Gesprächskarten. Die Antworten stehen im HTML,
bleiben aber bis zum Tipp ausgeblendet (fakten.js). Ohne JavaScript sind sie sichtbar.

    python3 entwuerfe/konzept-5-garden/werkzeug/fakten.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bauen  # noqa: E402
from bauen import e, titel, FUSS, ENTWURF, REPO  # noqa: E402

bauen.NAV[1] = ("biologie.html", "Biologie", "bio")
bauen.NAV[2] = ("geografie.html", "Geografie", "geo")
my = json.load(open(os.path.join(REPO, "mythen.json"), encoding="utf-8"))
nach = sorted(json.load(open(os.path.join(REPO, "nachrichten.json"), encoding="utf-8"))["eintraege"], key=lambda x: x["datum"], reverse=True)
themen = {t["id"]: t for t in my["themen"]}

filt = '<button type="button" class="f-thema" data-t="alle" aria-pressed="true">Alle</button>' + "".join(
    '<button type="button" class="f-thema" data-t="%s" aria-pressed="false">%s</button>' % (e(t["id"]), e(t["titel"])) for t in my["themen"])
hinweise = "".join('<p class="klein neben f-hinweis" data-t="%s" hidden>%s</p>' % (e(t["id"]), e(t["hinweis"])) for t in my["themen"] if t.get("hinweis"))

karten = ""
for i, m in enumerate(my["mythen"]):
    t = themen[m["thema"]]
    karten += ('<article class="f-karte" data-t="%s" data-stimmt="%s">'
               '<p class="klein neben">%s</p><p class="f-aussage">„%s“</p>'
               '<div class="f-tipp" role="group" aria-label="Stimmt das?"><button type="button" class="knopf" data-tipp="ja">Stimmt</button><button type="button" class="knopf" data-tipp="nein">Stimmt nicht</button></div>'
               '<div class="f-antwort"><p class="f-urteil"><span class="f-wort">%s</span><span class="f-richtig" aria-live="polite"></span></p><p>%s</p>'
               '<p class="klein neben">Quelle: <a href="%s" rel="noopener">%s</a> (externe Seite)</p></div></article>'
               % (e(m["thema"]), "ja" if m["stimmt"] else "nein", e(t["titel"]), e(titel(m["aussage"])),
                  "Stimmt" if m["stimmt"] else "Mythos", e(titel(m["fakt"])), e(m["quelle"]["link"]), e(m["quelle"]["name"])))

fragen = [("Wer schreibt?", "Name, Fachgebiet, Organisation, Impressum.", "anonym, kein Impressum."),
          ("Wo steht es?", "Fachzeitschrift, Hochschule, Behörde, seriöses Medium.", "Forum, Blog, Video ohne Quelle."),
          ("Gibt es Belege?", "Zahlen und ein Link zur Studie.", "„Studien zeigen …“ ohne Namen."),
          ("Passt es zum Gesamtbild?", "Viele unabhängige Quellen sagen dasselbe.", "eine Quelle gegen alle anderen."),
          ("Wie ist der Ton?", "sachlich.", "Panik, Verschwörung, „die da oben“.")]
frageliste = "".join('<li><span class="f-nr">%d</span><div><h3>%s</h3><p><b>Gut:</b> %s</p><p><b>Vorsicht:</b> %s</p></div></li>'
                     % (i + 1, e(f[0]), e(titel(f[1])), e(titel(f[2]))) for i, f in enumerate(fragen))
optionen = "".join('<option value="%d" data-link="%s">%s: %s</option>' % (i, e(n["link"]), e(n["quelle"]), e(titel(n["titel"] if len(n["titel"]) < 71 else n["titel"][:67] + " …")))
                   for i, n in enumerate(nach))

sandwich = [("Fakt", "„Impfstoffe können die Krankheit nicht auslösen.“"), ("Mythos", "„Manche sagen, man werde von der Impfung krank.“"),
            ("Erklärung", "„Fieber nach der Impfung zeigt, dass das Immunsystem arbeitet. Das ist nicht die Krankheit.“"), ("Fakt noch einmal", "„Impfstoffe können die Krankheit nicht auslösen.“")]
sand = "".join('<li><b>%s</b><span>%s</span></li>' % (e(a), e(b)) for a, b in sandwich)
sprech = [("Woher weißt du das?", "Du fragst nach der Quelle. Das ist kein Vorwurf."), ("Was würde dich überzeugen?", "So merkst du, was der anderen Person wichtig ist."),
          ("Da sind wir uns einig: …", "Suche zuerst etwas Gemeinsames."), ("Ich habe gelesen, dass … Quelle: …", "Du nennst einen Fakt und die Quelle dazu."),
          ("Ich weiß es nicht. Wir können nachschauen.", "Nicht alles wissen ist in Ordnung."), ("Wir müssen uns nicht einig werden.", "Du darfst das Gespräch freundlich beenden.")]
spr = "".join('<li><b>%s</b><span>%s</span></li>' % (e(a), e(b)) for a, b in sprech)

# Druckblatt (Felix 18.12.: Druckknopf fehlte). Nur im Druck sichtbar, Schwarz-Weiß, Andika 9 pt, Rand 10 mm.
blatt_fragen = "".join('<div class="f-blatt-frage"><p><b>%d. Prüfe:</b> %s <span>Gut: %s Vorsicht: %s</span></p><div class="f-blatt-linie"></div><div class="f-blatt-linie"></div></div>'
                       % (i + 1, e(f[0]), e(titel(f[1])), e(titel(f[2]))) for i, f in enumerate(fragen))
blatt_karten = "".join('<li><b>%s</b>%s</li>' % (e(a), e(b)) for a, b in sprech)
BLATT = """<section class="f-blatt" aria-hidden="true">
  <div class="f-blatt-bogen">
    <div class="f-blatt-kopf"><span>Fakten-Check: Meldung prüfen</span><span>Name: ______________________ Klasse: ______</span><span>●●○</span></div>
    <div class="f-blatt-box"><b>Stimmt diese Meldung?</b> Prüfe sie mit fünf Fragen.</div>
    <p><b>Meldung (Titel und Quelle):</b></p><div class="f-blatt-linie"></div>
    """ + blatt_fragen + """
    <div class="f-blatt-frage"><p><b>6. Beurteile</b> die Meldung: glaubwürdig, eher glaubwürdig oder nicht glaubwürdig? Begründe mit zwei Fragen von oben.</p><div class="f-blatt-linie"></div><div class="f-blatt-linie"></div><div class="f-blatt-linie"></div></div>
    <div class="f-blatt-box"><b>Satzbausteine:</b> Die Meldung ist glaubwürdig, weil … · Ich bin vorsichtig, weil … · Eine zweite Quelle sagt …</div>
    <p class="f-blatt-quelle">Lernportal, Fakten-Check. Du darfst dir das Blatt vorlesen lassen.</p>
  </div>
  <div class="f-blatt-karten">
    <div class="f-blatt-kopf"><span>Fakten-Check: Gesprächskarten zum Ausschneiden</span><span>Klasse: ______</span></div>
    <ul>""" + blatt_karten + """</ul>
    <p class="f-blatt-quelle">Lernportal, Fakten-Check. Ausschneiden, mischen, ziehen: Probiere den Satz im Gespräch aus.</p>
  </div>
</section>
"""

SEITE = bauen.kopf("Fakten-Check: Lernportal (Entwurf 5)", "Mythen prüfen, Quellen bewerten, Meldungen vergleichen und ruhig über Fakten sprechen.", "fakten")
SEITE += """<main id="inhalt" class="fach-bne fakten">
<section class="bne-kopf" aria-labelledby="h-f">
  <div class="rahmen bne-kopf-innen">
    <p class="bne-groesse" aria-hidden="true">?</p>
    <div>
      <p class="pfad klein">Fakten-Check</p>
      <h1 id="h-f">Stimmt das wirklich?</h1>
      <p class="lead">Im Netz steht vieles. Nicht alles ist richtig. Rate zuerst, schau dann nach.</p>
    </div>
  </div>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-my">
  <div class="abschnitt-kopf"><h2 id="h-my">Mythen-Check</h2><p class="mass">Lies die Aussage. Tippe, ob sie stimmt. Dann siehst du die Antwort und die Quelle.</p></div>
  <div class="f-themen" role="group" aria-label="Thema wählen">""" + filt + """</div>
  """ + hinweise + """
  <p class="klein neben" id="f-punkte" aria-live="polite"></p>
  <div class="f-karten" id="f-karten">""" + karten + """</div>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-q">
  <div class="abschnitt-kopf"><h2 id="h-q">Quellencheck in fünf Fragen</h2><p class="mass">Diese fünf Fragen helfen bei jedem Text, Video oder Beitrag.</p></div>
  <ol class="f-fragen">""" + frageliste + """</ol>
  <p class="f-druck-leiste" hidden><button type="button" class="knopf voll" data-drucken="bogen">Prüfbogen drucken</button><span class="klein neben">Ein A4-Blatt in Schwarz-Weiß mit den fünf Fragen und Schreiblinien.</span></p>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-m">
  <div class="abschnitt-kopf"><h2 id="h-m">Prüfe selbst eine Meldung</h2><p class="mass">Wähle eine Meldung, öffne sie und beantworte die fünf Fragen. Auch bei diesen Meldungen gilt: Vergleiche mehrere Quellen.</p></div>
  <div class="filter"><div class="filter-feld f-breit"><label for="f-wahl"><b>Meldung</b></label><select id="f-wahl"><option value="">Meldung wählen</option>""" + optionen + """</select></div></div>
  <div id="f-bogen" hidden></div>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-g">
  <div class="abschnitt-kopf"><h2 id="h-g">Ruhig darüber sprechen</h2><p class="mass">Du musst niemanden überzeugen. Es hilft, ruhig zu bleiben und nachzufragen.</p></div>
  <div class="f-gespraech">
    <div><h3>Das Faktensandwich in vier Schritten</h3><p class="klein neben">Diese Methode nutzt das Robert Koch-Institut, um Mythen zu erklären. Der Fakt steht am Anfang und am Ende.</p><ol class="f-sandwich">""" + sand + """</ol></div>
    <div><h3>Gesprächskarten</h3><p class="klein neben">Wenn jemand etwas sagt, das du nicht glaubst: Probiere einen dieser Sätze.</p><ul class="f-sprech">""" + spr + """</ul></div>
  </div>
  <p class="f-druck-leiste" hidden><button type="button" class="knopf" data-drucken="karten">Gesprächskarten drucken</button><span class="klein neben">Sechs Karten zum Ausschneiden.</span></p>
  <p class="klein neben bne-quelle">Alle Antworten stammen aus Quellen der festen Liste (Bundesbehörden, Fachinstitute, öffentlich-rechtliche Medien). Es wird nur verlinkt, nichts kopiert.</p>
</section>
""" + BLATT + """</main>
<script src="fakten.js" defer></script>
"""
SEITE += FUSS
open(os.path.join(ENTWURF, "fakten.html"), "w", encoding="utf-8").write(SEITE)
print("fakten.html geschrieben, %d Aussagen, %d Meldungen." % (len(my["mythen"]), len(nach)))
