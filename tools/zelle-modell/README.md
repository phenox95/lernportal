# Zelle aufschneiden: so entstehen die Bilder

Je Zelle 25 Bilder: 0 ist die ganze Zelle, 1 bis 24 sind Schnitte von oben nach unten. Dazu 24 graue Schnitte.

**Tierzelle** (`echt/`): Fresszelle `jrc_macrophage-2` von OpenOrganelle (HHMI Janelia, CC BY 4.0). Alles im selben Arbeitsordner:
1. `bash hol.sh` lädt Aufnahme, Masken der Zellbestandteile und die feinen Schnitte (rund 3 GB, 5 Min.)
2. `python3 feld2.py` macht daraus glatte Felder `f-*.npy`
3. `bash reihe.sh` rechnet die Modelle (30 s je Schnitt), `python3 mikro.py ORDNER` die grauen Schnitte

**Pflanzenzelle**: `zelle.py` baut die Formen als Abstandsfelder und malt die Schnittfläche nach echten Aufnahmen vom Tabakblatt (EMPIAR-11831, CC0).
1. `python3 netze.py` macht daraus Netze für Zellwand und Haut der Vakuole, mit Farbmerkmalen je Punkt
2. `bash reihe.sh` rechnet mit Blender (rund 1 Min. je Schnitt, Studiolicht `studio_small_09` von Poly Haven), `python3 mikro.py` die grauen Schnitte
