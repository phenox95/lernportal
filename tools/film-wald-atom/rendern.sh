#!/bin/sh
# Rechnet alle Szenen (1280 x 720):  sh rendern.sh ORDNER FOTO_ORDNER TIEFENMODELL.onnx PDB_ORDNER
# PDB_ORDNER: 5xnl, 5l8r, 6rqf, 6fkf, 1rcx, 1ag6 als .cif.gz, siehe membran-bauen.py. Braucht außerdem: pip install gemmi numba rdkit scipy
# Fertige Bilder bleiben stehen, nach einem Abbruch einfach neu starten. Die 5 Platten der Zelle dauern am längsten (etwa 40 Minuten).
H=$(cd "$(dirname "$0")" && pwd); Z=$1; mkdir -p "$Z"; export OMP_NUM_THREADS=1
vier() { for k in 0 1 2 3; do python3 "$H/$1" $2 "$Z/$3" $k $4 4 1280 & done; wait; }
vier fotos.py "$2 $3" s1 215
OMP_NUM_THREADS=4 python3 "$H/zelle-platten.py" 1920 40 "$Z/platten" 1 2 4.2 9 19 && python3 "$H/zelle-fahrt.py" "$Z/platten" "$Z/s2"
python3 "$H/membran-bauen.py" "$4" "$Z/membran.npz"      # etwa 90 Sekunden
vier chloroplast.py "" s3 121; vier membran.py "$Z/membran.npz" s4 303; vier atom.py "$Z/membran.npz" s5 209
# Schneiden, Ton, Kodieren (etwa 10 MB je Format; hqdn3d nimmt das Bildrauschen heraus, sonst werden die Dateien dreimal so groß)
python3 "$H/schnitt.py" "$Z" "$Z/schnitt" && python3 "$H/ton.py" "$Z/ton.wav"
F="ffmpeg -loglevel error -y -framerate 24 -i $Z/schnitt/f%04d.png -i $Z/ton.wav -vf hqdn3d=5:4:12:12 -pix_fmt yuv420p"
$F -c:v libvpx-vp9 -b:v 0 -crf 50 -row-mt 1 -deadline good -cpu-used 3 -c:a libopus -b:a 80k "$Z/wald-atom.webm"
$F -c:v libx264 -crf 31 -preset slow -profile:v main -c:a aac -b:a 112k -movflags +faststart "$Z/wald-atom.mp4"
