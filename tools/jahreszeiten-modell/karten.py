"""Setzt die zwoelf Monatsbilder (NASA Blue Marble Next Generation, 2004) aus Kacheln zusammen.
Aufruf: python3 -I karten.py ORDNER_MIT_SQLITE ZIEL.npy"""
import sqlite3,sys,numpy as np,cv2
A=np.zeros((12,2048,4096,3),np.uint8)
for m in range(12):
    c=sqlite3.connect(f'file:{sys.argv[1]}/bluemarble-2004-{m+1:02d}.sqlite?mode=ro',uri=True)
    for x,y,d in c.execute('select x,y,data from tiles where level=3'): A[m,y*256:y*256+256,x*256:x*256+256]=cv2.imdecode(np.frombuffer(d,np.uint8),1)[...,::-1]
np.save(sys.argv[2],A)
