# Energiebilanz der Erde (werkzeuge/energiebilanz)

Rechnung in `werkzeuge/energiebilanz/energie.js`, zwei Schichten (Land mit oberem Meer, tiefes Meer), ein Schritt je Zehnteljahr:

- Überschuss N = F − λ·T. F = 5,67·ln(CO₂/280) + S(1−a)/4 − 1361·0,7/4. Das sind 3,93 W/m² je CO₂-Verdopplung (IPCC AR6, Kapitel 7).
- λ = 1,31 W/m²K (3 °C je Verdopplung, AR6: wahrscheinlich 2,5 bis 4 °C). Ohne Verstärkung λ = 3,2 (nur mehr Abstrahlung).
- Wärmespeicher 8,2 und 109 W·a/m²K, Austausch 0,67 W/m²K (Werte wie bei Held u. a. 2010 und Geoffroy u. a. 2013).
- Prüfung: Mit gemessenem CO₂ rechnet das Modell für 2025 +1,1 °C und 0,8 W/m² Überschuss. Gemessen sind +1,4 °C und 0,79 W/m² (AR6, 2006 bis 2018). Ohne Verstärkung kommen nur +0,6 °C heraus.

Daten neu holen: `python3 -I tools/energie-modell/daten.py ZWISCHENORDNER werkzeuge/energiebilanz/daten.js`.
