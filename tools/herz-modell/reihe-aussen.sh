cd /tmp/herz
python3 -c "
from takt import *
for i in range(0,192,16):
    A,K,Z,T=takt(i/N); print('%03d %.4f %.4f'%(i,A,K))" | while read i a k; do [ -s au3/$i.png ] || nice python3 aussen.py /tmp/herz/au3/$i $a $k 32 100 >/dev/null 2>&1; done; echo FERTIG > au3/fertig
