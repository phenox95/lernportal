#!/usr/bin/env python3
"""Präsentation im Garden-Stil: Bio 10, Genetik, Hundezuchtverein Stunde 6 „Autosomal oder gonosomal?“. Schreibt ../praesentation/index.html"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "quelle"))
import reihe as R  # noqa: E402  (setzt den Pfad zu tools/)
from praes_garden import kopfzeile, auftrag, fragenfeld, titel, folie  # noqa: E402

STIL = """
.ag-obst { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 24px; }
.ag-obst img { display: block; width: 100%; height: auto; }
.ag-obst p { margin: 8px 0 0; font-size: 22px; }
.ag-zahl { display: grid; grid-template-columns: 1fr 1fr; grid-gap: 24px; margin: 16px 0 0; }
.ag-zahl b { display: block; font: 500 44px/1.15 var(--font-display, serif); color: var(--color-tinte-kopf); }
.ag-zahl p { margin: 0; font-size: 22px; }
.ag-zahl i { display: block; height: 14px; margin-top: 8px; background: rgba(255, 255, 255, .18); }
.ag-zahl i span { display: block; height: 14px; background: var(--color-tinte-kopf); }
.ag-text { margin: 0 0 10px; padding: 10px 18px; list-style: none; background: var(--color-paper-2); }
.ag-text li { display: -webkit-flex; display: flex; font-size: 21px; line-height: 1.5; }
.ag-text i { -webkit-flex: none; flex: none; width: 30px; font-style: normal; font-size: 16px; line-height: 2; color: var(--color-muted); }
.ag-kq { border-collapse: collapse; margin: 0 0 4px; }
.ag-kq th, .ag-kq td { border: 2px solid var(--color-ink); width: 130px; height: 42px; padding: 0; text-align: center; font-size: 23px; }
.ag-kq th { background: var(--color-paper-2); font-weight: 700; }
.ag-kq tr:first-child th:first-child { border: 0; background: none; }
.ag-kq input { width: 100%; height: 40px; box-sizing: border-box; border: 0; border-radius: 0; background: var(--color-druck-papier); font: inherit; text-align: center; color: var(--color-ink); }
.ag-kq input.gut { background: var(--color-paper-3); font-weight: 700; }
.ag-kq input.nicht { box-shadow: inset 0 0 0 3px var(--color-reiz); }
.ag-regel p { margin: 0 0 12px; font-size: 26px; line-height: 1.5; }
.ag-tab { width: 100%; border-collapse: collapse; font-size: 21px; line-height: 1.3; }
.ag-tab th, .ag-tab td { padding: 7px 12px; border-bottom: 2px solid var(--color-rule); text-align: left; }
.ag-eng .ub-kurz p { font-size: 18px; padding: 8px 14px !important; }
.ag-eng .pr-auftrag { font-size: 21px; margin-bottom: 8px; }
.ag-weg { margin: 18px 0 0; padding: 16px 22px 16px 50px; background: var(--color-paper-2); font-size: 24px; line-height: 1.45; }
"""
XA, Xa = "X<sup>A</sup>", "X<sup>a</sup>"


def feld(soll, name):
    return '<td><input type="text" data-kq="%s" aria-label="%s" autocomplete="off" autocapitalize="off" spellcheck="false"></td>' % (soll, name)


def lies(text):
    return "" if not text else '<p class="pr-tipp" style="margin-top:6px">%s</p>' % text


SKRIPT = """<script>
/* Kreuzungsquadrat: XAXa, XaXA, X^A X^a … gelten gleich, Groß- und Kleinschreibung von A/a zählt */
document.addEventListener("DOMContentLoaded", function () {
  "use strict";
  function norm(w) { return (w.replace(/[\\s\\^]/g, "").match(/[Xx][Aa]|[Yy]/g) || []).map(function (a) { return a.length === 1 ? "Y" : "X" + a.charAt(1); }).sort().join(","); }
  var felder = [].slice.call(document.querySelectorAll("[data-kq]")), st = document.getElementById("ag-stand");
  felder.forEach(function (f) { f.addEventListener("input", function () { f.className = ""; st.textContent = ""; }); });
  document.getElementById("ag-pruefen").addEventListener("click", function () {
    var gut = 0;
    felder.forEach(function (f) { var s = f.getAttribute("data-kq").split(","), ok = norm(f.value) === norm(s.join("")); f.className = ok ? "gut" : "nicht"; if (ok) gut++; });
    st.textContent = gut === 4 ? "Alles richtig." : gut + " von 4 richtig. In jedes Feld kommen zwei Chromosomen: eins von Elsa, eins von Franz.";
    st.className = "ub-stand " + (gut === 4 ? "richtig" : "falsch");
  });
});
</script>
"""

FOLIEN = [
    titel(R.PHASE, "Autosomal oder gonosomal?", "Der Hundezuchtverein, Stunde 6", R.FOTOS.figur("obst", "Rote und grüne Äpfel liegen auf einem Marktstand.", "", "pr-titel-foto")),

    folie("Do Now", kopfzeile("Do Now", 3, "allein, Arbeitsblatt Seite 3"), "M7: Familie Wolf",
          R.zwei(R.stammbaum("G", 540) + lies("Ausgefüllt = Merkmal. Jan hat eingeheiratet."),
                 auftrag(10, "<b>Bestimme</b> den Erbgang in M7. <b>Begründe</b> in einem Satz mit den Namen der Personen.", "●●○ F") + '<p class="pr-tipp">Arbeitsblatt Stammbaumanalyse, Seite 3, Aufgabe 10. Allein und leise. Tipp: Prüfe jedes Elternpaar einzeln.</p>' +
                 R.kurz("<b>Dominant.</b> Selin und Jan haben das Merkmal, ihre Tochter Mila nicht (Regel 2). Emre und Katrin allein entscheiden nichts."), "540px minmax(0,1fr)"), "ge-dicht"),

    folie("Impuls 1", kopfzeile("Impuls", 1, "alle"), "Zwei Sichtweisen auf dasselbe Obst",
          '<div class="ag-obst"><div>' + R.FOTOS.img("obst", "Rote und grüne Äpfel, die Farben sind klar zu unterscheiden.") + '<p>Normales Farbsehen</p></div><div>' + R.FOTOS.img("obst-rot-gruen", "Dasselbe Foto. Rote und grüne Äpfel sehen beide gelblich-braun aus.") + '<p>Rot-Grün-Sehschwäche (berechnet)</p></div></div>'
          '<div class="ag-zahl"><p><b>80 von 1000</b>Männern haben eine Rot-Grün-Sehschwäche.<i><span style="width:8%"></span></i></p><p><b>4 von 1000</b>Frauen haben eine Rot-Grün-Sehschwäche.<i><span style="width:.4%"></span></i></p></div>' +
          R.nachweis("obst", "Rechts: Farben umgerechnet nach Machado u. a. 2009", "Zahlen: gesund.bund.de, „Farbenblindheit“ (8 % der Männer, 0,4 % der Frauen, meist Rot-Grün)"), "pr-dunkel ge-dicht"),

    folie("Impuls 2", kopfzeile("Impuls", 1, "alle"), "Eine Familie",
          R.zwei(R.stammbaum("E", 640), '<p class="pr-gross" style="font-size:28px">Ausgefüllt = Rot-Grün-Sehschwäche.<br>Franz hat eingeheiratet.</p><p class="pr-impuls" style="margin-top:36px">Was fällt euch auf?</p><p class="pr-impuls">Was überrascht euch?</p>', "640px minmax(0,1fr)"), "pr-dunkel ge-dicht"),

    fragenfeld(3, ["Was fällt euch auf?", "Was überrascht euch?", "Welche Frage stellt sich euch?"]),

    folie("Erarbeitung 1", kopfzeile("Erarbeitung I", 11, "allein, dann zu zweit, Arbeitsblatt Stunde 6"), "M8: Gene auf dem X-Chromosom",
          R.zwei('<ul class="ag-text">' + "".join("<li><i>%d</i><span>%s</span></li>" % (i + 1, t) for i, t in enumerate((
              "Frauen haben zwei X-Chromosomen: XX.", "Männer haben ein X und ein Y: XY.", "Das Gen für das Rot-Grün-Sehen liegt auf dem X-Chromosom.", "Auf dem Y-Chromosom gibt es dieses Gen nicht.",
              XA + " = normales Farbsehen. " + Xa + " = Rot-Grün-Sehschwäche."))) + '</ul>'
              '<p class="pr-hilfe" style="font-size:19px"><b>Lies</b> M8 (Tandem: eine Person liest laut). <b>Gib</b> danach <b>an</b>, wo das Gen liegt. Fertig? Aufgabe 12 auf dem Blatt (●●● G–H).<br><b>Gonosom</b> = X oder Y. <b>Autosom</b> = alle anderen 44 Chromosomen.</p>',
              auftrag(11, "<b>Fülle</b> das Kreuzungsquadrat für Elsa (" + XA + Xa + ") und Franz (" + XA + "Y) aus M6 <b>aus</b>. Schreibe zum Beispiel XAXa.", "●○○ F") +
              '<table class="ag-kq" aria-label="Kreuzungsquadrat Elsa und Franz"><tr><th></th><th>' + XA + '</th><th>' + Xa + '</th></tr><tr><th>' + XA + '</th>' + feld("XA,XA", "Feld oben links") + feld("XA,Xa", "Feld oben rechts") + '</tr><tr><th>Y</th>' + feld("XA,Y", "Feld unten links") + feld("Xa,Y", "Feld unten rechts") + '</tr></table>'
              '<div class="ub-knoepfe" style="margin-bottom:8px"><button type="button" class="knopf voll" id="ag-pruefen">Prüfen</button><span class="ub-stand" id="ag-stand" role="status" style="font-size:18px"></span></div>' +
              auftrag("11b", "<b>Erkläre</b> mit dem Kreuzungsquadrat, warum Gustav betroffen ist und Hanna nicht.", "●○○ F") + R.schreib("Erklärung zu Aufgabe 11b", "Gustav hat von Elsa … und von Franz …, weil …") +
              R.kurz("Gustav hat von Elsa " + Xa + " und von Franz Y bekommen. Er hat kein zweites X, also zeigt er das Merkmal. Hanna hat von Franz sicher " + XA + ". Darum ist sie höchstens Konduktorin.<br><b>Ergebnis:</b> Söhne: 50 % betroffen. Töchter: 0 % betroffen, 50 % Konduktorinnen."), "460px minmax(0,1fr)"), "ge-dicht ag-eng"),

    folie("Erarbeitung 2", kopfzeile("Erarbeitung II", 9, "zu zweit, Arbeitsblatt Stammbaumanalyse Seite 3"), "M6: Autosomal oder X-chromosomal?",
          R.zwei(R.stammbaum("E", 460) + lies("Ausgefüllt = Rot-Grün-Sehschwäche. Franz hat eingeheiratet.") + '<div style="height:10px"></div>' +
                 auftrag("8c", "<b>Gib</b> die Genotypen von Arno, Berta, Carl und Elsa <b>an</b> (Heft).", "●●○ G") + R.kurz("Arno " + XA + "Y · Berta " + XA + Xa + " · Carl " + Xa + "Y · Elsa " + XA + Xa, "Lösung"),
                 auftrag("8a", "<b>Beurteile</b>, welcher Erbgang in M6 am wahrscheinlichsten ist. <b>Begründe</b> auch, welcher Erbgang sicher ausgeschlossen ist.", "●●● G–H") +
                 R.wahl([("autosomal-dominant", False, "Ausgeschlossen: Arno und Berta haben das Merkmal nicht, ihr Sohn Carl schon (Regel 1)."),
                         ("autosomal-rezessiv", False, "Möglich, aber unwahrscheinlicher: Dann müsste auch Franz zufällig Aa sein. Und es sind nur Männer betroffen."),
                         ("X-chromosomal-rezessiv", True, "Am wahrscheinlichsten: Nur Männer sind betroffen, über Mütter ohne Merkmal. Das passt zu M8.")]) +
                 R.schreib("Begründung zu Aufgabe 8a", "Ausgeschlossen: …, weil … Wahrscheinlich: …, weil …") + '<div style="height:12px"></div>' +
                 auftrag("8b", "<b>Gib an</b>, welche Frauen sicher Konduktorinnen sind und welche es nur sein können.", "●●○ G") +
                 '<p class="pr-tipp" style="margin-top:0"><b>Konduktorin</b> = Frau mit ' + XA + Xa + '. Sie gibt ' + Xa + ' weiter, sieht aber selbst normal.</p>' +
                 R.kurz("Sicher: Berta und Elsa, denn sie haben Söhne mit Merkmal. Möglich (je 50 %): Dora und Hanna.", "Lösung"), "460px minmax(0,1fr)"), "ge-dicht ag-eng"),

    folie("Regel 3", kopfzeile("Sicherung", 6, "alle, ins Logbuch"), "Regel 3",
          auftrag("→", "<b>Leite</b> aus dem Kreuzungsquadrat eine dritte Regel <b>ab</b> und <b>schreibe</b> sie ins Logbuch.") +
          '<div class="ag-regel"><p>Hat eine Frau das Merkmal, aber ihr Vater ' + R.luecke("Regel 3 Lücke 1", 130) + ', dann ist X-chromosomal-rezessiv ' + R.luecke("Regel 3 Lücke 2") + '.</p><p>Warum? Sie braucht ' + Xa + Xa + '. Ein ' + Xa + ' muss vom ' + R.luecke("Regel 3 Lücke 3", 150) + ' kommen.</p></div>' +
          '<details class="pr-loesung ub-kurz"><summary>Abgleich</summary><div><p>1 nicht · 2 ausgeschlossen · 3 Vater. Dann wäre der Vater ' + Xa + 'Y und hätte das Merkmal.</p><table class="ag-tab"><tr><th></th><th>autosomal-rezessiv</th><th>X-chromosomal-rezessiv</th></tr>'
          '<tr><td>Wo liegt das Gen?</td><td>auf einem Autosom</td><td>auf dem X-Chromosom (Gonosom)</td></tr><tr><td>Wer ist betroffen?</td><td>Männer und Frauen gleich oft</td><td>fast nur Männer</td></tr>'
          '<tr><td>Genotyp, betroffen</td><td>aa</td><td>Mann ' + Xa + 'Y, Frau ' + Xa + Xa + '</td></tr></table></div></details>', "ge-dicht"),

    folie("Transfer", kopfzeile("Transfer und Exit-Ticket", 7, "allein"), "M9: Familie Peters",
          R.zwei(R.stammbaum("H", 500) + lies("Ausgefüllt = Mukoviszidose (eine Erbkrankheit). Ben hat eingeheiratet."),
                 auftrag("13a", "<b>Bestimme</b> mit Regel 1 oder Regel 2, ob das Merkmal dominant oder rezessiv ist.", "●●○ F") +
                 R.wahl([("dominant", False, "Noch nicht. Suche ein Elternpaar ohne Merkmal mit einem Kind mit Merkmal."), ("rezessiv", True, "Peter und Nina haben das Merkmal nicht, Aylin schon (Regel 1).")]) + '<div style="height:10px"></div>' +
                 auftrag("13b", "<b>Begründe</b> mit den Namen, warum der Erbgang nicht <span style=\"white-space:nowrap\">X-chromosomal-rezessiv</span> sein kann.", "●●○ G") + R.schreib("Begründung zu Aufgabe 13b", "Aylin hat das Merkmal, aber ihr Vater …") +
                 '<p class="pr-hilfe" style="font-size:19px"><b>Satzbausteine:</b> Aylin hat …, aber ihr Vater … · Wäre das Allel auf dem X-Chromosom, dann müsste …</p>' +
                 R.kurz("Aylin müsste " + Xa + Xa + " haben, ein " + Xa + " vom Vater. Peter hätte dann " + Xa + "Y und wäre betroffen. Er ist es nicht (Regel 3). Der Erbgang ist <b>autosomal-rezessiv</b>."), "500px minmax(0,1fr)"), "ge-dicht"),

    folie("Reflexion", kopfzeile("Reflexion", 3, "alle"), "Zurück zu unserer Frage", R.FRAGE +
          auftrag("→", "<b>Beantworte</b> unsere Frage in einem Satz. Nutze die Wörter Gonosom, <span style=\"white-space:nowrap\">X-Chromosom</span> und Y-Chromosom.", "●●○ F") +
          '<ol class="ag-weg"><li>Dominant oder rezessiv? Regel 1 und Regel 2.</li><li>Autosomal oder X-chromosomal? Wer ist betroffen? Regel 3.</li><li>Nur ein <b>Ausschluss</b> ist sicher. „Fast nur Männer“ ist ein Hinweis, kein Beweis.</li></ol>'
          '<p class="pr-tipp"><b>Hausaufgabe (freiwillig):</b> Arbeitsblatt Stammbaumanalyse, Seite 3, Aufgabe 9 (M1).</p>'),
]

R.zeige("hundezuchtverein/autosomal-gonosomal", "Autosomal oder gonosomal? (Bio 10)", "Präsentation Biologie Klasse 10: Rot-Grün-Sehschwäche, Gene auf dem X-Chromosom, Kreuzungsquadrat, Regel 3 und Mukoviszidose im Stammbaum.", FOLIEN, STIL, stammbaeume=True, skript=SKRIPT)
