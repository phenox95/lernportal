#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Gesundheit vernetzen (Abschluss der Reihe). Schreibt ../praesentation/index.html
Mia, Linh, Deniz und Jonas sind erfunden."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

STIL = """
.ve-fall .ze-foto img { height: 300px; object-fit: cover; }
.ve-fall .ze-foto p { padding: 12px 16px; font-size: 24px; }
.ve-fall .ze-foto p span { display: block; font-size: 30px; }
.ve-fall .ze-foto p small { display: block; font-size: 19px; font-weight: 400; }
.ve-kopf .ze-foto img { height: 96px; object-fit: cover; }
.ve-pool { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-gap: 8px; }
.ve-pool .ub-karte { width: 100%; margin: 0; text-align: center; }
.ve-netz { position: relative; margin: 4px 0 14px; }
.ve-netz svg { display: block; width: 100%; height: auto; }
.ve-tafel { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); grid-gap: 14px; }
.ve-tafel .ze-foto img { height: 150px; object-fit: cover; }
.ve-tafel .ze-foto p { font-size: 20px; }
.ve-text { margin: 0; padding: 0 12px 12px; background: var(--color-paper-2); font-size: 18px; line-height: 1.35; }
.ve-fazit { margin-top: 14px; padding: 10px 18px; background: #072311; }
.ve-fazit p { margin: 0; font-size: 22px; color: #fff; }
html.lp-lesen-schmal .pr-folie .ve-pool.ve-pool, html.lp-lesen-schmal .pr-folie .ve-tafel.ve-tafel { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; }
html.lp-lesen-schmal .pr-folie .ve-kopf .ze-foto img { height: 110px !important; }
html.lp-lesen-schmal .pr-folie .ve-fall .ze-foto img { height: 120px !important; }
html.lp-lesen-schmal .pr-folie .ve-fall .ze-foto p { padding: 8px; font-size: 16px; }
html.lp-lesen-schmal .pr-folie .ve-fall .ze-foto p span { font-size: 17px; -webkit-hyphens: auto; hyphens: auto; }
"""

FAELLE = (("taschentuecher", "Box mit Taschentüchern", "Mia", 14, "Grippe", "Erreger"), ("birkenpollen", "Birkenzweig, aus dem Kätzchen fliegt Pollen", "Linh", 14, "Heuschnupfen", "Allergie"),
          ("wecker", "Wecker in der Nacht: 4:12 Uhr", "Deniz", 15, "Erkältung", "Lebensweise"), ("inhalator", "Blaues Asthmaspray", "Jonas", 13, "Asthma", "Umwelt"))
MASSNAHMEN = (("Grippeimpfung", "Mia"), ("Allergietest beim Arzt", "Linh"), ("Mehr Schlaf", "Deniz"), ("Hände waschen", "Mia"), ("Pollen meiden, Medikament nehmen", "Linh"), ("Stress abbauen", "Deniz"), ("Schimmel entfernen lassen", "Jonas"), ("Zimmer regelmäßig lüften", "Jonas"))
BEGRIFFE = (("Gesundheit", 560, 130), ("Erreger", 130, 50), ("Infektion", 130, 210), ("Immunsystem", 345, 50), ("Impfung", 345, 210), ("Allergie", 775, 50), ("Lebensweise", 775, 210), ("Umwelt", 990, 50), ("Risiko", 990, 210))


def netz():
    """Die neun Begriffe der Lernlandkarte, dazu ein Beispiel für einen beschrifteten Pfeil"""
    return ('<div class="ve-netz"><svg viewBox="0 0 1120 260" role="img" aria-label="Neun Begriffe: %s. Beispiel: ein Pfeil von Impfung zu Immunsystem mit dem Verb trainiert"><g font-family="Andika, sans-serif" font-size="25" font-weight="700" text-anchor="middle">'
            '<path d="M345 180 V94" stroke="#1F6A19" stroke-width="5"/><path d="M333 98 L345 78 L357 98Z" fill="#1F6A19"/><text x="357" y="138" text-anchor="start" font-size="21" fill="#1F6A19">trainiert</text>%s</g></svg></div>'
            % (", ".join(b[0] for b in BEGRIFFE), "".join('<rect x="%d" y="%d" width="190" height="56" fill="%s" stroke="#072311" stroke-width="3"/><text x="%d" y="%d" fill="%s">%s</text>' % (x - 95, y - 28, "#072311" if n == "Gesundheit" else "#fff", x, y + 9, "#fff" if n == "Gesundheit" else "#072311", n) for n, x, y in BEGRIFFE)))


def spalte(nr, foto, alt, kopf, text):
    return '<div class="pr-schritt" data-s="%d">%s<p class="ve-text">%s</p></div>' % (nr, R.foto(foto, alt, kopf), text)


FOLIEN = [
    titel(R.PHASE, "Gesundheit vernetzen", "Stunde 7, Abschluss der Reihe", R.FOTOS.figur("birkenpollen", "Birkenzweig, aus dem Kätzchen fliegt Pollen", "Pollen der Birke.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Gesund leben", auftrag(1, "<b>Erkläre</b> in zwei bis drei Sätzen, warum gesund leben das Risiko senkt, aber nicht vollständig schützt.", "●●○ F") + '<p class="pr-hilfe"><b>Wortspeicher:</b> Ri-si-ko · Erb-an-la-gen · Um-welt</p><p class="pr-tipp">Du arbeitest allein und leise. Du darfst dir die Aufgabe vorlesen lassen.</p>' +
          R.kurz("Schlaf, Bewegung und Hygiene stärken den Körper und senken das Risiko. Es schützt aber nicht vollständig, weil Erbanlagen, Alter und Zufall mitspielen. Auch wer vorsichtig ist, kann sich anstecken.", "Beispiel zeigen"), "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "alle, erst still schauen"), "Vier Krankmeldungen", '<div class="gs-vier ve-fall">' + "".join(R.foto(f, a, "%s (%d)<span>%s</span><small>fehlt heute</small>" % (n, j, k)) for f, a, n, j, k, _ in FAELLE) + '</div>' + R.nachweis(*[f[0] for f in FAELLE]), "ge-dicht pr-dunkel"),

    fragenfeld(4, ["Was fällt euch auf?", "Was haben die vier gemeinsam, was nicht?", "Woher kommt jede dieser Krankheiten? Was wisst ihr schon?", "Welche Frage stellt sich euch?"]),

    folie("M1", kopfzeile("Erarbeitung 1, M1", 12, "allein, dann zu zweit"), "Was steckt hinter den Krankmeldungen?", R.zwei(auftrag(1, "<b>Lies</b> M1 auf dem Arbeitsblatt. <b>Markiere</b> in jedem der vier Fälle ein Schlüsselwort.", "●○○ E") + auftrag(2, "<b>Ordne</b> jeden Fall einer Ursache <b>zu</b> (A1). Du darfst mehrere Kreuze setzen.", "●○○ E") + auftrag(3, "<b>Begründe</b> deine Zuordnung für Deniz und Jonas mit je einem Beleg aus M1 (A2).", "●●○ F") + auftrag(4, "<b>Vergleiche</b> deine Lösung mit deinem Partner oder deiner Partnerin (3 Min.).", "●●○ F") +
          '<p class="pr-hilfe">Du darfst dir M1 vorlesen lassen. <b>Hilfen:</b> Wortspeicher und Satzbausteine auf dem Blatt.</p>', R.foto("schimmel", "Dunkle Schimmelflecken an der Decke eines Zimmers", "Eine Wohnung mit Schimmel an der Decke") + R.nachweis("schimmel"), "minmax(0,1fr) 420px"), "ge-dicht"),

    folie("Maßnahmen", kopfzeile("Sicherung 1", 5, "am Board"), "Welche Maßnahme passt zu welchem Fall?", '<div data-ablegen>' + auftrag(1, "<b>Ordne</b> jede Maßnahme dem Fall <b>zu</b>, bei dem sie am meisten hilft.", "●●○ E–F") + R.pool(MASSNAHMEN).replace("gs-pool", "gs-pool ve-pool") + '<div style="height:12px"></div><div class="gs-vier ve-kopf">' +
          "".join('<div class="gs-korb">%s%s</div>' % (R.foto(f, a, "%s: %s" % (n, u)), R.ziel(n, "%s: %s" % (n, u), "min-height:116px", viele=True)) for f, a, n, _, _, u in FAELLE) + '</div>' + R.knoepfe(True) + '</div><p class="pr-tipp">Hände waschen hilft auch Deniz. Warum?</p>' + R.nachweis(*[f[0] for f in FAELLE]), "ge-dicht"),

    folie("Lernlandkarte", kopfzeile("Erarbeitung 2", 9, "zu zweit"), "Unsere Lernlandkarte zur Reihe", netz() + auftrag(1, "<b>Verbinde</b> die neun Begriffe auf dem Blatt mit mindestens 6 Pfeilen. <b>Beschrifte</b> jeden Pfeil mit einem Verb (A3).", "●●○ F") + auftrag(2, "<b>Erkläre</b> mit deiner Karte, warum Deniz sich leichter ansteckt als eine ausgeschlafene Mitschülerin (A4).", "●●○ F") +
          '<p class="pr-hilfe"><b>Verben:</b> löst aus · schützt vor · trainiert · schwächt · erhöht · senkt</p><p class="pr-tipp">Beispiel: Impfung → trainiert → Immunsystem. Wer fertig ist, bearbeitet A5.</p>', "ge-dicht"),

    folie("Tafelbild", kopfzeile("Sicherung 2", 5, "alle"), "Wodurch werden wir krank, was schützt uns?", auftrag(1, "<b>Vergleiche</b> deine Lernlandkarte mit dem Tafelbild. <b>Ergänze</b> sie.", "●●○ F") + '<div class="ve-tafel">' +
          spalte(1, "salmonellen", "Salmonellen (rot) an menschlichen Zellen", "1 Erreger, Infektion", "Das Immunsystem wehrt Erreger ab. Impfung trainiert es. Hygiene hält Erreger fern.") + spalte(2, "birkenpollen", "Birkenzweig mit Pollen", "2 Allergie", "Das Immunsystem überreagiert auf einen harmlosen Stoff. Schutz: Allergen meiden, Arzt fragen.") +
          spalte(3, "wecker", "Wecker in der Nacht: 4:12 Uhr", "3 Lebensweise", "Schlafmangel und Dauerstress schwächen die Abwehr. Das Risiko für eine Infektion steigt.") + spalte(4, "schimmel", "Schimmelflecken an der Decke", "4 Umwelt, Anlagen", "Schimmel, Luft und Erbanlagen beeinflussen die Gesundheit. Schutz: Wohnung lüften, Vorsorge nutzen.") +
          '</div><div class="pr-schritt ve-fazit" data-s="5"><p><b>Fazit:</b> Meist wirken mehrere Ursachen zusammen. Deniz: Erreger und Schlafmangel. Gesund leben senkt das Risiko.</p></div>' + R.nachweis("salmonellen", "birkenpollen", "wecker", "schimmel"), "ge-dicht", "data-aufbau data-einfach"),

    folie("Zurück zur Frage", kopfzeile("Reflexion", 4, "alle, dann allein"), "Zurück zu unserer Frage", R.FRAGE + auftrag(1, "<b>Erkläre</b> mündlich: Krankheiten haben verschiedene Ursachen, zum Beispiel … Deshalb helfen verschiedene Maßnahmen, zum Beispiel …", "●●○ F") + auftrag(2, "<b>Nenne</b> auf einem Zettel einen Zusammenhang aus der Reihe, der dir neu war.", "●○○ E") + '<div style="height:18px"></div>' +
          R.selbst(["Ich kann drei Ursachen von Krankheiten <b>unterscheiden</b>.", "Ich kann <b>erklären</b>, wie Impfung, Hygiene und Lebensweise zusammenhängen."]) + '<p class="pr-tipp">Hausaufgabe (freiwillig): A5 auf dem Arbeitsblatt.</p>', "ge-dicht"),
]

R.zeige("vernetzen", "Gesundheit vernetzen (Bio 9)", "Präsentation Biologie Klasse 9: Woher Krankheiten kommen und was schützt, Abschluss der Reihe Gesundheit und Krankheit.", FOLIEN, STIL)
