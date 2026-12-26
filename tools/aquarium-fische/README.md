# Fische und Riff der Lärmampel (Ansicht „Aquarium“, Riff „Echt“)

Echte Fotos von iNaturalist (CC BY 4.0), freigestellt. Keine 3D-Bilder, keine KI-Bilder.

1. `freistellen.py <Arbeitsordner> <model.onnx>` lädt die Fotos und trennt die Fische vom Hintergrund.
2. `fische.py <Arbeitsordner>` säubert den Rand, dreht den Kopf nach rechts, speichert `assets/garden/bilder/aquarium/fische-echt/*.webp`.
3. `riff.py <Arbeitsordner>` macht das Hintergrundbild `riff-echt.webp` und die Maske `riff-echt-vorn.webp`. Fische mit gerader Nummer schwimmen hinter dem vorderen Riff.

Braucht `numpy`, `pillow`, `opencv-python-headless`, `onnxruntime`.

Neue Art: Foto in `FOTOS` (Schritt 1) und `FISCHE` (Schritt 2) eintragen, dann in `assets/garden/praes-werkzeuge.js` in `FISCHE` mit Länge, Biegung, Urheber, Lizenz und Beobachtungsnummer. Der Nachweis unter „Fische und Fotos“ entsteht daraus von selbst. Gut sind Fotos genau von der Seite, der ganze Fisch scharf im Bild.
