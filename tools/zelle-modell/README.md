# Zelle aufschneiden: so entstehen die Bilder

**Tierzelle** (`echt/`): Fresszelle `jrc_macrophage-2` von OpenOrganelle (HHMI Janelia, CC BY 4.0). Alles im selben Arbeitsordner starten:
1. `python3 lade.py jrc_macrophage-2 <Pfad im N5> s3 m3-<name>.npy` für em und die Masken nucleus, ne, nucleolus, mito, golgi, er, lyso, endo, ld
2. `python3 feld2.py` macht daraus glatte Felder `f-*.npy`
3. `python3 scheibe.py jrc_macrophage-2 <2 × (Schnitt + 34)> s2 e2-<Schnitt + 34>.npy` lädt die feinen Aufnahmen für jeden Schnitt
4. `bash reihe.sh .8` rechnet `tier-0..6.png` (rund 5 Min.), `python3 mikro.py .` die grauen Schnitte daneben

**Pflanzenzelle**: `python3 pflanze.py ORDNER 1600` (Abstandsfelder, rund 1 Min. je Schnitt). Chloroplasten gemalt nach EMPIAR-11831 (Tabakblatt, CC0).
