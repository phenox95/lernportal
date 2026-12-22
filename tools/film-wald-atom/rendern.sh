#!/bin/sh
# Rendert alle Szenen mit 4 Prozessen, die sich die Bilder teilen:  sh rendern.sh ORDNER
# Abgebrochen? Übrige Sperrdateien ohne Bild löschen und noch einmal starten, fertige Bilder bleiben.
H=$(cd "$(dirname "$0")" && pwd); Z=$1; mkdir -p "$Z"; export FADEN=1
[ -e "$Z/s5/f139.png" ] || python3 "$H/atom.py" "$Z/s5"
for p in 1 2 3 4; do
  ( for s in 4 3 2; do SZENE=$s python3 "$H/innen.py" -- film 14 960 0 999 "$Z/s$s"; done
    SCHRITT=4 python3 "$H/wald.py" -- film 8 960 0 36 "$Z/s1"      # hier steht die Kamera fast, siehe schnitt.py
    python3 "$H/wald.py" -- film 8 960 36 999 "$Z/s1" ) > "$Z/log$p" 2>&1 &
done
wait
