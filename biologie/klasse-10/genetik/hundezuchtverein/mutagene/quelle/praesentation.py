#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 10, Genetik, Hundezuchtverein Stunde 9 „Warum merkt man die meisten Mutationen nicht?“. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, fragenfeld, loesung, titel, folie  # noqa: E402

STIL = """
.pr-titelfolie h1 { font-size: 72px; }
.mu-foto img { display: block; width: 100%; height: auto; }
.mu-zahl { margin: 0 0 14px; font-size: 28px; line-height: 1.35; }
.mu-hoch img { height: 245px; object-fit: cover; }
.mu-zahl b { font: 500 64px/1 var(--font-display, serif); color: var(--color-tinte-kopf); }
.mu-sort .ub-vorrat { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 8px 14px; min-height: 0; }
.mu-sort .ub-vorrat .ub-karte { margin: 0; }
.mu-sort .ub-karte { font-size: 20px; }
.mu-ziele { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 14px; }
.mu-ziele .ub-ziel { display: block; min-height: 162px; padding: 6px 10px; }
.mu-ziele .ub-ziel > b { display: block; margin-bottom: 6px; font-size: 21px; color: var(--color-ink); }
.mu-ziele .ub-ziel .ub-karte { display: block; width: 100%; margin: 0 0 6px; }
.mu-drei { display: grid; grid-template-columns: repeat(3, 1fr); grid-gap: 18px; margin: 0 0 18px; }
.mu-drei h3 { margin: 0 0 6px; font-size: 26px; }
.mu-drei .pr-schritt { padding: 16px 20px; background: var(--color-paper-2); font-size: 23px; line-height: 1.38; }
.mu-kette { margin: 0 0 14px; padding: 0; list-style: none; }
.mu-kette li { display: -webkit-flex; display: flex; padding: 9px 0; border-bottom: 2px solid var(--color-rule); font-size: 26px; }
.mu-kette b { width: 160px; }
"""

FOLIEN = [
    titel(R.PHASE, "Warum merkt man die meisten Mutationen nicht?", "Der Hundezuchtverein, Stunde 9", R.FOTOS.figur("strand", "Ein voller Strand in der Sonne.", "", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, auf den Zettel"), "Von der DNA zum Körper",
          auftrag("→", "<b>Ergänze</b> die Wirkungskette zur Sichelzellenanämie auf deinem Zettel.", "●○○ E") +
          '<ul class="mu-kette"><li><b>DNA</b>Eine Base ist ausgetauscht.</li><li><b>Protein</b>?</li><li><b>Zelle</b>?</li><li><b>Körper</b>?</li></ul><p class="pr-tipp">Oben stehen Name und Datum. Du darfst dir die Aufgabe vorlesen lassen.</p>' +
          loesung("Protein: Valin statt Glutaminsäure, Hämoglobin verklebt. Zelle: rote Blutzellen sichelförmig und starr. Körper: Gefäße verstopft, Blutarmut, Schmerzen, Organschäden.", "Abgleich")),

    folie("Impuls", kopfzeile("Impuls", 2, "alle"), "Mutationen überall",
          R.zwei('<div class="mu-foto mu-hoch">' + R.FOTOS.img("babyfuss", "Der Fuß eines Babys") + '</div><p class="mu-zahl" style="margin-top:14px">Jedes Baby hat etwa <b><span data-zaehler data-bis="60" data-stellen="0" data-start="600" data-dauer="1600">60</span></b> neue Mutationen, die seine Eltern nicht haben. Meistens merkt man davon nichts.</p>',
                 '<div class="mu-foto mu-hoch">' + R.FOTOS.img("strand", "Viele Menschen liegen am Strand in der Sonne") + '</div><p class="mu-zahl" style="margin-top:14px;font-size:25px">UV-Strahlung der Sonne verändert an jedem sonnigen Tag die DNA in deinen Hautzellen. Wer als Kind oft Sonnenbrand hatte, bekommt häufiger <b style="font:inherit;font-weight:700">Hautkrebs</b>.</p>', "1fr 1fr") +
          '<p class="pr-impuls" style="margin:0;font-size:28px">Murmelt 1 Minute mit eurem Nachbarn: Was überrascht euch?</p>' +
          R.nachweis("babyfuss", "strand", "Neue Mutationen: Jónsson u. a. (2017), Nature 549", "Sonnenbrand und Hautkrebs: Deutsche Krebshilfe, Ratgeber Hautkrebs"), "pr-dunkel ge-dicht", "data-film"),

    fragenfeld(3, ["Was fällt euch auf?", "Was passt hier nicht zusammen?", "Was wollt ihr herausfinden?", "Welche Frage stellt sich euch?"]),

    folie("Erarbeitung", kopfzeile("Erarbeitung", 12, "allein, dann zu zweit"), "Wo passiert die Mutation?",
          R.zwei('<div class="ge-text" style="font-size:19px"><h3>M1 Was verändert die DNA?</h3><p>Beim Kopieren der DNA entstehen manchmal zufällig Fehler. <b>Mutagene</b> machen diese Fehler häufiger: UV-Strahlung, radioaktive Strahlung, Tabakrauch, Formalin.</p>'
                 '<p>Das <b>Reparatursystem</b> der Zelle erkennt die meisten Schäden und behebt sie. Deshalb mutieren nur wenige Zellen.</p>'
                 '<p>Eine <b>Körperzelle</b> betrifft nur diesen Menschen. Manchmal teilt sie sich dann ohne Kontrolle: Krebs. Eine <b>Keimzelle</b> (Eizelle, Spermium) gibt die Mutation an das Kind weiter. Sie wird vererbt.</p></div><p class="pr-tipp">Tandem: Eine Person liest laut, die andere zeigt mit.</p>',
                 auftrag(2, "Erst Aufgabe 1 auf dem Arbeitsblatt. Dann <b>entscheide</b> für jeden Fall: Wird die Mutation vererbt? Danach <b>ordnet</b> eine Person am Board. Fertig? Aufgabe 2b.", "●○○ E") +
                 '<div data-ablegen class="mu-sort"><div class="ub-vorrat">' + "".join(R.karte(t, w) for w, t in (("k", "A · Sonnenbrand, später Hautkrebs"), ("v", "B · Mutation im Spermium, ein Kind entsteht"), ("k", "C · Raucherin, Tumor in der Lunge"), ("v", "D · Mutation in Eizelle, Welpe mit neuem Fell"))) +
                 '</div><div class="mu-ziele">' + R.ziel("k", "Körperzelle: nicht vererbt", viele=True, vorn="<b>Körperzelle: nicht vererbt</b>") + R.ziel("v", "Keimzelle: wird vererbt", viele=True, vorn="<b>Keimzelle: wird vererbt</b>") + '</div>' + R.knoepfe() + '</div>', "400px minmax(0,1fr)"), "ge-dicht"),

    folie("Daumen", kopfzeile("Sicherung", 2, "alle"), "Daumen hoch oder runter",
          '<p class="pr-tipp" style="margin:0 0 10px;font-size:22px">Daumen hoch heißt richtig, Daumen runter heißt falsch. Wer anders abstimmt als die Mehrheit, <b>begründet</b>. Dann wird angetippt.</p>' + R.aussagen([
              ("Wer als Kind oft Sonnenbrand hatte, vererbt Hautkrebs an seine Kinder.", False, ""), ("Die meisten Schäden an der DNA repariert die Zelle selbst.", True, ""), ("Man kann vorhersagen, welches Gen durch Tabakrauch verändert wird.", False, "")])),

    folie("Sicherung", kopfzeile("Sicherung", 3, "alle, auf den Zettel"), "Warum meistens nichts passiert", R.FRAGE +
          '<div class="mu-drei"><div class="pr-schritt" data-s="1"><h3>Reparatur</h3>Die Zelle repariert die meisten Schäden an der DNA. Die Mutationsrate ist gering.</div><div class="pr-schritt" data-s="2"><h3>Ort im Gen</h3>Viele Mutationen treffen keine wichtige Stelle. Das Protein bleibt gleich oder arbeitet weiter.</div>'
          '<div class="pr-schritt" data-s="3"><h3>Welche Zelle?</h3>Körperzelle: betrifft nur diesen Menschen, manchmal Krebs. Keimzelle: wird vererbt.</div></div>'
          '<div class="pr-schritt pr-merk" data-s="4"><b>Merksatz:</b> Mutagene wie UV-Strahlung und Tabakrauch machen Mutationen häufiger. Die meisten Schäden repariert die Zelle. Nur Mutationen in Keimzellen werden vererbt.</div>'
          '<div class="pr-schritt" data-s="5" style="margin-top:16px">' + auftrag("→", "<b>Übertrage</b> den Merksatz auf deinen Zettel.") + '</div>', "ge-dicht", "data-aufbau data-einfach"),

    folie("Transfer", kopfzeile("Transfer", 10, "allein, zu zweit, alle"), "Sichelzellen und Malaria",
          R.zwei('<div class="ge-text" style="font-size:19px"><p><b>M3</b> <b>Malaria</b> ist eine gefährliche Krankheit. Mücken übertragen die Erreger. Sie vermehren sich in den roten Blutzellen.</p>'
                 '<p>Das Sichelzell-Allel ist rezessiv. Menschen mit zwei Sichelzell-Allelen (aa) sind krank. Menschen mit einem Sichelzell-Allel (Aa) sind fast immer gesund. Sie erkranken viel seltener schwer an Malaria.</p></div>'
                 '<table class="pr-tab" style="font-size:19px;margin-top:8px"><tr><th>Gebiet</th><th>Malaria</th><th>mit einem Sichelzell-Allel (von 100)</th></tr><tr><td>Teile Afrikas südlich der Sahara</td><td>sehr häufig</td><td>10 bis 40</td></tr><tr><td>Nordeuropa</td><td>keine</td><td>fast 0</td></tr></table>',
                 '<div class="mu-foto">' + R.FOTOS.img("muecke", "Eine Anopheles-Mücke sticht in die Haut und saugt Blut.") + '</div><p class="pr-tipp">Anopheles-Mücke beim Stechen</p>', "minmax(0,1fr) 400px") +
          R.nachweis("muecke", "Werte gerundet nach WHO (2006), Bericht A59/9; Taylor u. a. (2012), Lancet Infectious Diseases 12") + '<div style="height:10px"></div>' +
          auftrag(3, "<b>Stelle</b> eine Vermutung <b>auf</b>, warum das Sichelzell-Allel in Malaria-Gebieten so häufig ist.", "●●○ G") +
          '<p class="pr-tipp" style="margin:-4px 0 8px 40px">Tipp: Denk an die Wirkungskette zur Milch aus Stunde 7. 4 Min. allein, 3 Min. zu zweit, 3 Min. alle.</p>' +
          auftrag(4, "<b>Beurteile</b> die Aussage: „Die Sichelzell-Mutation ist immer schädlich.“", "●●● H"), "ge-dicht"),

    folie("Reflexion", kopfzeile("Reflexion", 3, "allein, auf den Zettel"), "Zurück zu unserer Frage", R.FRAGE +
          auftrag("E", "<b>Vervollständige</b> den Satz auf deinem Zettel:", "●●○ F") + '<p class="pr-impuls">Viele Mutationen bleiben ohne Folgen, weil …</p><p class="pr-tipp">Gib deinen Zettel ab.</p>'
          '<p class="pr-hilfe"><b>Hausaufgabe:</b> Buch S. 138, A3. <b>Begründe</b>, dass der Mukoviszidose ein autosomal-rezessiver Erbgang zugrunde liegt (Buch S. 137).</p>'),
]

R.zeige("hundezuchtverein/mutagene", "Warum merkt man die meisten Mutationen nicht? (Bio 10)", "Präsentation Biologie Klasse 10: Mutagene, Reparatur, Körperzelle oder Keimzelle, Sichelzellen und Malaria.", FOLIEN, STIL)
