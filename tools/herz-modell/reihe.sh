cd /tmp/herz
for ta in 0 .33 .67 1; do [ -s gl/$ta.png ] || python3 szene.py /tmp/herz/gl/$ta 0 0 0 $ta glas 100 >/dev/null 2>&1; done
python3 -c "
from takt import *
for i,t in liste(): print('pl/%03d'%i,*['%.4f'%x for x in t],'platte')
for i in range(0,192,16):
    A,K,Z,T=takt(i/N); print('au/%03d'%i,'%.4f %.4f 0 0'%(A,K),'aussen')"|while read a b c d e f; do [ -s $a.png ] || python3 szene.py /tmp/herz/$a $b $c $d $e $f 12 >/dev/null 2>&1; done; echo FERTIG
