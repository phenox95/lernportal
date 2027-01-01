python3 lade.py jrc_macrophage-2 em/fibsem-uint16 s3 m3-em.npy
for n in nucleus ne nucleolus mito golgi er lyso endo ld; do python3 lade.py jrc_macrophage-2 labels/${n}_seg s3 m3-$n.npy; done
python3 schnitte.py $(python3 -c "print(*[round(154-i*4.18) for i in range(24)])")
echo FERTIG
