#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 9, Erreger und Infektionen (Übungsstunde nach der LEK). Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import auftrag, bild, folie, fragenfeld, kopfzeile, titel  # noqa: E402,F401

STIL = """
.lr-stufen { margin: 6px 0 16px; padding: 12px 20px; background: var(--color-paper-2); font-size: 28px; line-height: 1.6; }
.lr-kreis { width: 26px; height: 26px; margin-right: 14px; vertical-align: -4px; }
.gs-zitate .ze-foto img[src*="spruehflasche"] { object-position: 50% 12%; }
.lr-stationen { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 24px; }
.lr-stationen .ze-foto img { height: 300px; object-fit: cover; }
.lr-stationen .ze-foto p b { margin-right: 10px; font-size: 30px; color: #1F6A19; }
.lr-stationen .ze-foto p small { display: block; font-size: 19px; font-weight: 400; }
.lr-paar { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 10px; }
.lr-paar .ze-foto img { height: 300px; object-fit: cover; }
.lr-zeilen { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 8px; }
.lr-zeilen .ub-karte { width: 100%; min-height: 58px; margin: 0; }
.lr-m { padding: 10px 16px; background: var(--color-paper-2); font-size: 20px; line-height: 1.4; }
.lr-bakt { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); grid-gap: 10px; }
.lr-bakt .ub-karte { width: 100%; margin: 0; padding: 0 0 6px; font-size: 18px; line-height: 1.2; text-align: center; }
.lr-bakt .ub-karte img { display: block; width: 100%; height: 88px; margin-bottom: 4px; object-fit: cover; pointer-events: none; }
.lr-bakt .ub-karte small { display: block; font-size: 15px; font-weight: 400; }
.lr-korb .ub-ziel { display: -webkit-flex; display: flex; -webkit-flex-wrap: wrap; flex-wrap: wrap; -webkit-align-items: flex-start; align-items: flex-start; }
.lr-korb .ub-ziel .ub-karte { width: 47%; margin: 0 1.5% 8px; padding: 0 0 4px; font-size: 16px; text-align: center; }
.lr-korb .ub-ziel .ub-karte img { display: block; width: 100%; height: 44px; object-fit: cover; }
.lr-korb .ub-ziel .ub-karte small { display: none; }
.lr-ketten { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-gap: 24px; }
.lr-ketten > div { padding: 16px 26px; background: var(--color-paper-2); }
.lr-ketten h3 { margin: 0 0 8px; font-size: 30px; }
.lr-ketten ol { margin: 0; padding-left: 28px; font-size: 25px; line-height: 1.55; }
html.lp-lesen-schmal .pr-folie .lr-kreis.lr-kreis { display: inline-block !important; width: 20px !important; height: 20px !important; }
html.lp-lesen-schmal .pr-folie .lr-stationen.lr-stationen, html.lp-lesen-schmal .pr-folie .lr-ketten.lr-ketten { grid-template-columns: minmax(0, 1fr) !important; }
html.lp-lesen-schmal .pr-folie .lr-paar.lr-paar { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; }
html.lp-lesen-schmal .pr-folie .lr-stationen .ze-foto img, html.lp-lesen-schmal .pr-folie .lr-paar .ze-foto img { height: 150px !important; }
html.lp-lesen-schmal .pr-folie .lr-bakt.lr-bakt { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; }
html.lp-lesen-schmal .pr-folie .lr-bakt .ub-karte img { height: 80px !important; }
html.lp-lesen-schmal .pr-folie .lr-korb .ub-ziel .ub-karte img { height: 40px !important; }
"""

ZEILEN = (("3 Alle 8 Erkrankten haben Nudelsalat vom Buffet gegessen.", "Beleg"), ("4 Eltern haben den Salat mit den Händen angerichtet.", "Beleg"), ("5 Danach stand er 3 Stunden in der Sonne.", "Beleg"),
          ("6 Auch 10 gesunde Jugendliche haben den Salat gegessen.", "schränkt ein"), ("7 Nur 1 der Erkrankten hustet.", "Gegenhinweis"), ("8 Die Erkrankten saßen an 4 verschiedenen Tischen.", "Gegenhinweis"))
BAKTERIEN = (("salmonellen", "Salmonellen", "Durchfall, Erbrechen", "krankmachend"), ("darmbakterien", "Darmbakterien", "unterstützen die Verdauung", "nützlich"), ("milchsaeurebakterien", "Milchsäurebakterien", "machen Joghurt und Käse", "nützlich"),
             ("tetanus", "Tetanusbakterien", "Wundstarrkrampf", "krankmachend"), ("hautbakterien", "Hautbakterien", "schützen die Haut", "nützlich"), ("erde", "Bodenbakterien", "bauen Abgestorbenes ab", "nützlich"))

FOLIEN = [
    titel(R.PHASE, "Erreger und Infektionen", "Übungsstunde nach der Leistungsüberprüfung", R.FOTOS.figur("salmonellen", "Salmonellen (rot) an menschlichen Zellen (gelb), Elektronenmikroskop, gefärbt", "Salmonellen (rot) an menschlichen Zellen, Farben ergänzt.", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, ins Heft"), "Impfen", auftrag(1, "<b>Erkläre</b> in zwei Sätzen, wie eine Impfung schützt.", "●●○ F") + '<p class="pr-tipp">Du darfst dir die Aufgabe vorlesen lassen.</p>' +
          R.kurz("Eine Impfung enthält ungefährliche Erreger oder Teile von ihnen. Das Immunsystem lernt sie kennen und bildet Gedächtniszellen. Bei einer echten Infektion wehrt es die Erreger schneller ab.", "Beispiel zeigen"), "ge-dicht"),

    folie("LEK-Check A", kopfzeile("LEK-Check, Teil A", 4, "allein, Blatt"), "Wie sicher warst du?", auftrag(1, "<b>Markiere</b> auf deinem Blatt bei jeder Aufgabe, wie sicher du warst.") + '<p class="lr-stufen"><svg class="lr-kreis" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9.5" fill="#072311" stroke="#072311" stroke-width="2.5"/></svg>sicher<br><svg class="lr-kreis" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9.5" fill="none" stroke="#072311" stroke-width="2.5"/><path d="M12 2.5 A9.5 9.5 0 0 0 12 21.5Z" fill="#072311"/></svg>unsicher<br><svg class="lr-kreis" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9.5" fill="none" stroke="#072311" stroke-width="2.5"/></svg>keine Ahnung</p>' + auftrag(2, "<b>Schätze</b>, wie viel Prozent du geschafft hast. Schreibe die Zahl auf.") + '<p class="pr-tipp">Die Arbeit bekommst du später. Dann vergleichst du mit deiner Schätzung.</p>', "ge-dicht"),

    folie("Impuls", kopfzeile("Impuls", 2, "alle, erst still lesen"), "Zwei Aussagen über Bakterien", '<div class="gs-zitate"><div>' + R.foto("spruehflasche", "Sprühflasche") + '<p class="gs-zitat"><small>Aus der Werbung für Reinigungsmittel</small>„Tötet 99,9 % aller Bakterien ab.“</p></div><div><div class="lr-paar">' + R.foto("joghurt", "Joghurt in einem Becher") + R.foto("kaese", "Käsebrett mit mehreren Sorten Käse") + '</div><p class="gs-zitat"><small>Aussage im Alltag</small>„Joghurt und Käse werden mit Bakterien hergestellt.“</p></div></div>' +
          '<p class="pr-tipp">Was fällt dir auf?</p>' + R.nachweis("spruehflasche", "joghurt", "kaese"), "ge-dicht pr-dunkel"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Wo sehen wir das im Alltag?", "Welche Frage stellt sich euch?"]),

    folie("Plan", kopfzeile("Plan", 0, "alle"), "Zwei Stationen, dann die Rückgabe", '<div class="lr-stationen">' + R.foto("nudelsalat", "Nudelsalat, ganz nah", "<b>C</b>Infektionsweg<small>Wandertag: Wie haben sich die Jugendlichen angesteckt?</small>") + R.foto("hautbakterien", "Hautbakterien unter dem Elektronenmikroskop, gefärbt", "<b>D</b>Bakterien<small>Nützlich oder krankmachend?</small>") +
          '</div><p style="margin:16px 0 0;font-size:23px">Danach: Rückgabe und Fehleranalyse.</p><p class="pr-tipp">Ab Minute 6 darfst du die Lösungskarte am Pult holen. Kontrolliere mit einer anderen Farbe.</p>' + R.nachweis("nudelsalat", "hautbakterien"), "ge-dicht"),

    folie("Station C", kopfzeile("Station C, Infektionsweg", 9, "allein"), "M1 Der Wandertag", '<div data-ablegen><p class="lr-m"><b>1</b> Nach dem Wandertag erkranken 8 von 25 Jugendlichen. <b>2</b> Sie haben Durchfall und Bauchschmerzen.</p><div style="height:10px"></div>' +
          auftrag(1, "<b>Ordne</b> die Zeilen 3 bis 8 <b>ein</b>: Beleg, Gegenhinweis oder schränkt ein.", "●●○ F") + R.pool(ZEILEN).replace("gs-pool", "gs-pool lr-zeilen") + '<div style="height:12px"></div>' + R.koerbe((("Beleg", "Beleg"), ("Gegenhinweis", "Gegenhinweis"), ("schränkt ein", "schränkt ein")), "gs-drei", 64) + R.knoepfe(True) + '</div>', "ge-dicht"),

    folie("Schluss", kopfzeile("Station C, Schluss", 3, "allein"), "Welchen Infektionsweg vermutest du?", auftrag(1, "<b>Entwickle</b> eine Vermutung zum Infektionsweg. <b>Begründe</b> sie mit zwei Belegen aus M1 (Z. 3 bis 5).", "●●○ F") + auftrag(2, "<b>Überprüfe</b> die Zeilen 6 bis 8 und <b>ziehe</b> einen Schluss.", "●●● F–G") + R.schreib("Mein Schluss", "Ich vermute …, weil … (Z. …) und … (Z. …). Z. … spricht dagegen, weil …", 120) +
          R.kurz("<b>Schluss:</b> Ich vermute eine Schmier- oder Lebensmittelinfektion. Alle Erkrankten aßen den Salat (Z. 3). Er wurde mit den Händen angerichtet (Z. 4) und stand 3 Stunden in der Sonne (Z. 5). Z. 7 und 8 sprechen gegen eine Tröpfcheninfektion. Z. 6 schränkt ein: Nicht jeder wird krank.", "Beispiel-Schluss zeigen"), "ge-dicht"),

    folie("Station D", kopfzeile("Station D, Bakterien", 9, "allein"), "„Tötet 99,9 % aller Bakterien ab.“ Ist das sinnvoll?", '<div data-ablegen>' + R.zwei(auftrag(1, "<b>Ordne</b> jedes Bakterium <b>zu</b>: krankmachend oder nützlich.", "●○○ E") + '<div class="ub-vorrat lr-bakt">' + "".join(R.karte(R.FOTOS.img(f, "") + n + "<small>%s</small>" % t, w).replace("<button", '<button aria-label="%s: %s"' % (n, t), 1) for f, n, t, w in BAKTERIEN) + '</div>',
          '<div class="lr-korb">' + R.koerbe((("krankmachend", "krankmachend"), ("nützlich", "nützlich")), "gs-zwei-koerbe", 90) + '</div>' + R.knoepfe(True), "620px minmax(0,1fr)") + '</div>' + R.nachweis(*[b[0] for b in BAKTERIEN]), "ge-dicht"),

    folie("Urteil", kopfzeile("Station D, Urteil", 0, "allein"), "Sollte man alle Bakterien abtöten?", auftrag(2, "<b>Beurteile</b>, ob man alle Bakterien abtöten sollte. <b>Begründe</b> mit Beispiel, Funktion und Folge.", "●●● G") + R.schreib("Mein Urteil", "Mein Urteil: …, weil …", 130) +
          R.kurz("<b>Urteil:</b> Nein. Krankmachende Bakterien wie Salmonellen bekämpft man gezielt. Ohne Darmbakterien wäre die Verdauung gestört, ohne Hautbakterien hätte die Haut weniger Schutz. Deshalb ist die Werbung nicht sinnvoll.", "Urteil zeigen"), "ge-dicht"),

    folie("LEK-Check B", kopfzeile("Rückgabe, LEK-Check Teil B", 10, "allein, dann Blitzlicht"), "Analysiere deine Fehler", auftrag(1, "<b>Ordne</b> jeder Aufgabe mit Fehler eine Ursache <b>zu</b>. Trage Prozent und Note ein und <b>vergleiche</b> mit deiner Schätzung.") + auftrag(2, "<b>Nenne</b> im Blitzlicht deine häufigste Ursache. Die Klasse zählt mit (antippen).") +
          '<div style="height:10px"></div>' + R.zahlen(["<b>F</b> Fachwissen fehlte", "<b>O</b> Operator nicht beachtet", "<b>B</b> Beleg oder Zeile fehlte", "<b>S</b> Sprache oder Schrift", "<b>Z</b> keine Zeit"], 5), "ge-dicht"),

    folie("Tafelbild", kopfzeile("Sicherung, Tafelbild", 2, "alle"), "So begründe und beurteile ich", '<div class="lr-ketten"><div class="pr-schritt" data-s="1"><h3>Begründen</h3><ol><li>Vermutung</li><li>Beleg 1 mit Zeile</li><li>Beleg 2 mit Zeile</li><li>Gegenhinweis prüfen</li><li>Schluss</li></ol></div><div class="pr-schritt" data-s="2"><h3>Beurteilen</h3><ol><li>Beispiel</li><li>Funktion</li><li>Folge</li><li>Urteil mit „deshalb“</li></ol></div></div>'
          '<p class="pr-schritt" data-s="3" style="margin-top:18px;font-size:23px">Das gilt auch für die nächste Leistungsüberprüfung.</p>', "ge-dicht", "data-aufbau data-einfach"),

    folie("Reflexion", kopfzeile("Reflexion, Hausaufgabe", 3, "allein"), "Was mache ich bei der nächsten LEK anders?", '<p style="font-size:26px">Ich nehme mir vor:</p>' + R.schreib("Mein Vorsatz", "…", 90) + '<div style="height:18px"></div>' + auftrag(1, "<b>Berichtige</b> freiwillig zwei Aufgaben, bei denen du Punkte verloren hast."), "ge-dicht"),
]

R.zeige("lek-rueckgabe", "Erreger und Infektionen, Übungsstunde (Bio 9)", "Präsentation Biologie Klasse 9: Übungen zu Infektionswegen und Bakterien, dazu die Fehleranalyse nach der Leistungsüberprüfung.", FOLIEN, STIL)
