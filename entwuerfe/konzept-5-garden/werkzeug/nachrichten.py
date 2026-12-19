#!/usr/bin/env python3
"""Baut die Nachrichten-Seite (nachrichten.html) aus nachrichten.json und projects.json.
Neueste Meldung groß, danach nach Monat. Vorschaubilder wie im echten Portal als Hotlink (Feld bild), ohne Personenbilder.
Filter nach Fach und Art mit nachrichten.js.

    python3 entwuerfe/konzept-5-garden/werkzeug/nachrichten.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bauen  # noqa: E402
from bauen import titel, e, projekte, stunden_titel, PORTAL, FUSS, ENTWURF, REPO  # noqa: E402

bauen.NAV[1] = ("biologie.html", "Biologie", "bio")
bauen.NAV[2] = ("geografie.html", "Geografie", "geo")
daten = json.load(open(os.path.join(REPO, "nachrichten.json"), encoding="utf-8"))
eintraege = sorted(daten["eintraege"], key=lambda x: x["datum"], reverse=True)
MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]
ARTEN = {"Medienbericht": "Bericht", "Regierung": "Regierung", "Position": "Position"}
KLAR = {"Medienbericht": "Ein Medium berichtet.", "Regierung": "Eine Behörde oder Regierung spricht.", "Position": "Eine Organisation vertritt eine Meinung."}
proj = {p["path"]: p for p in projekte}


def datum(d):
    j, m, t = d.split("-")
    return "%d. %s %s" % (int(t), MONATE[int(m) - 1], j)


def vorschau(x):
    """Vorschaubild wie im echten Portal: Hotlink aufs Bild der Quelle, ohne Referrer. Bilder mit erkennbaren Personen nicht (Regel)."""
    b = x.get("bild", "")
    if not b.startswith("https://") or "merz" in b.lower():
        return ""
    return '<img class="n-bild" src="%s" alt="" loading="lazy" decoding="async" referrerpolicy="no-referrer" onerror="this.remove()">' % e(b)


def eintrag(x, gross=False):
    art = x.get("art", "Medienbericht")
    bild = vorschau(x)
    mats = "".join('<li><a href="%s%s">%s</a></li>' % (PORTAL, e(pf), e(stunden_titel(proj[pf]))) for pf in x.get("material", []) if pf in proj)
    bne = "".join('<a href="bne.html">Ziel %d</a>' % n for n in x.get("bne", []))
    faecher = ", ".join(x.get("faecher", []))
    kopf = '<p class="n-meta klein"><time datetime="%s">%s</time><b>%s</b><span class="n-art">%s</span></p>' % (x["datum"], datum(x["datum"]), e(x["quelle"]), e(ARTEN.get(art, art)))
    h = "h2" if gross else "h3"
    return ('<article class="meldung%s%s" data-fach="%s" data-art="%s">%s%s<%s class="n-titel"><a href="%s" rel="noopener">%s</a></%s>'
            '<p class="n-text">%s</p><p class="n-art-erkl klein neben">%s Der Link öffnet die Seite der Quelle.</p>'
            '%s<p class="n-tags klein"><span class="fach">%s</span>%s</p></article>'
            % (" gross" if gross else "", " mit-bild" if bild else "", e(" ".join(x.get("faecher", []))), e(ARTEN.get(art, art)), bild, kopf, h, e(x["link"]), e(titel(x["titel"])), h,
               e(titel(x["einordnung"])), e(KLAR.get(art, "")),
               ('<div class="n-dazu"><p class="klein"><b>Dazu üben</b></p><ul>%s</ul></div>' % mats) if mats else "",
               e(faecher), (" " + bne) if bne else ""))


erste = eintraege[0]
rest = eintraege[1:]
monate = ""
aktuell = None
for x in rest:
    m = x["datum"][:7]
    if m != aktuell:
        if aktuell:
            monate += "</div>"
        aktuell = m
        monate += '<div class="n-monat"><h2 class="n-monat-kopf">%s %s</h2>' % (MONATE[int(m[5:]) - 1], m[:4])
    monate += eintrag(x)
monate += "</div>"
arten = "".join('<option value="%s">%s</option>' % (e(v), e(v)) for v in ARTEN.values())

SEITE = bauen.kopf("Nachrichten: Lernportal (Entwurf 5)", "Ausgewählte aktuelle Meldungen zu Biologie und Geografie mit Einordnung und passenden Materialien.", "nachrichten")
SEITE += """<main id="inhalt">
<section class="titel rahmen" aria-labelledby="h-nach">
  <div class="titel-text">
    <div>
      <h1 id="h-nach">Nachrichten</h1>
      <p class="lead" style="margin-top:1.25rem">Aktuelle Meldungen aus den Fächern, kurz eingeordnet.</p>
    </div>
    <p class="neben mass">Wir wählen die Meldungen aus. Du prüfst, wer spricht und wofür. <a href="fakten.html">Zum Fakten-Check</a></p>
  </div>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-neu">
  <div class="abschnitt-kopf"><h2 id="h-neu">Neueste Meldung</h2></div>
  """ + eintrag(erste, True) + """
</section>
<section class="abschnitt rahmen" aria-labelledby="h-alle">
  <div class="abschnitt-kopf"><h2 id="h-alle">Frühere Meldungen</h2></div>
  <form class="filter" onsubmit="return false">
    <div class="filter-feld"><label for="n-fach"><b>Fach</b></label><select id="n-fach"><option value="">Alle</option><option value="Biologie">Biologie</option><option value="Geografie">Geografie</option></select></div>
    <div class="filter-feld"><label for="n-art"><b>Art der Quelle</b></label><select id="n-art"><option value="">Alle</option>""" + arten + """</select></div>
  </form>
  <p class="klein neben" id="n-zahl" aria-live="polite"></p>
  <div id="n-liste">""" + monate + """</div>
  <p class="klein neben">Es erscheinen nur Quellen aus einer festen Liste: öffentlich-rechtliche Medien, Bundesbehörden und Ministerien, Fachinstitute, Wissenschaftsmedien und anerkannte Umweltverbände.</p>
</section>
</main>
<script src="nachrichten.js" defer></script>
"""
SEITE += FUSS
open(os.path.join(ENTWURF, "nachrichten.html"), "w", encoding="utf-8").write(SEITE)
print("nachrichten.html geschrieben, %d Meldungen." % len(eintraege))
