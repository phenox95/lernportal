for i in $(seq 0 24); do c=$(python3 -c "print(9 if $i==0 else round(5.9-($i-1)*.478,3))"); [ -f p/$i.png ] || python3 szene.py p/$i.png $c 1440 16 >/dev/null 2>&1; echo $i $c; done
