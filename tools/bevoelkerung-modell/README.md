# Alterspyramiden

Daten und Rechenweg für `werkzeuge/bevoelkerung/`.

## Daten (`daten.py`)

    python3 tools/bevoelkerung-modell/daten.py    # schreibt daten/bevoelkerung.json (rund 66 KB)

Quelle: **World Population Prospects 2019**, United Nations Population Division, CC BY 3.0 IGO.
Die Seiten der UN sind aus dem Container nicht erreichbar, die Textfassungen der Tabellen liegen
aber im R-Paket `wpp2019` auf dem CRAN-Spiegel bei GitHub:

    https://raw.githubusercontent.com/cran/wpp2019/master/data/popM.txt
    …/popF.txt, …/popMprojMed.txt, …/popFprojMed.txt

Tabulatorgetrennt, Werte in Tausend, Fünf-Jahres-Schritte. `pop*` sind die Jahre 1950 bis 2020,
`pop*projMed` die Vorausberechnung 2025 bis 2100 (mittlere Variante).
Ausgewählt werden zehn Länder (Welt, Deutschland, Japan, China, Indien, Nigeria, Brasilien,
Ägypten, Türkei, USA) mit 21 Altersgruppen von 0–4 bis 100+.

Prüfwerte: Deutschland 2020 83,8 Mio., 14,0 % unter 15, 21,7 % ab 65, Medianalter 46 Jahre.
Nigeria 2020 206,1 Mio., 43,5 % unter 15, Medianalter 18 Jahre.

## Eigene Vorausberechnung (`bevoelkerung.js`)

Ab 2020 in Fünf-Jahres-Schritten:

1. **Aufrücken**: Jede Altersgruppe rückt eine Stufe hoch, multipliziert mit einem Anteil, der aus
   den echten Zahlen des Landes abgelesen ist (Mittel der Verhältnisse zwischen 2020 und 2050).
   Darin steckt auch die Wanderung, mit der die UN rechnet.
2. **Geburten**: Zahl der Frauen zwischen 15 und 49 mal einem Faktor, der ebenfalls aus den Daten
   kommt, mal dem Regler. Verteilung 51,3 % Jungen, 48,7 % Mädchen.
3. **Zuwanderung**: der Regler gibt *zusätzliche* Menschen dazu, verteilt auf 15 bis 44 Jahre.
4. Kinder je Frau ≈ 7 mal der abgelesene Faktor (sieben Altersgruppen zwischen 15 und 49).

Die offene Gruppe 100+ sammelt die 95- bis 99-Jährigen und die, die schon 100 waren.
Beide bekommen denselben Anteil, sonst würden Menschen doppelt gezählt.

Die Kinderzahl bleibt bis 2100 gleich, bei der UN ändert sie sich. Deshalb weichen beide
Rechnungen mit der Zeit voneinander ab (Prüfung: `node tools/bevoelkerung-modell/pruefen.js`):
Deutschland 2050 79 gegenüber 80 Mio., 2100 65 gegenüber 75 Mio.; Nigeria 2100 1 609
gegenüber 733 Mio., weil die UN dort von 5,4 auf 2,3 Kinder sinkt. Das steht auch auf der Seite.
