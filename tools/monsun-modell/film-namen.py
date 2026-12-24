"""Wege der wandernden Namen für film.js: python3 film-namen.py > namen.html"""
import numpy as np, film as f
from hoehe import zu
def ort(lo,la,h=0.): x,y=zu(lo,la,80.,20.); x,y=float(x)/400,float(y)/400; return np.array([x,y,max(0.,float(f.gelaende([[x]],[[y]])[0,0]))+h])
def name(t,a,b,P,seite,rand=''):
    T=[*np.arange(a,b-.05,1/3),b]; Q=[f.ort_im_film(P,q) if P is not None else (seite[1],seite[2]) for q in T]; s=seite if P is not None else seite[0]; bahn=';'.join(f'{q:.2f},{x:.1f},{y:.1f}' for q,(x,y) in zip(T,Q))
    return f'<span class="bfilm-name" data-von="{a:.2f}" data-bis="{b:.2f}" data-seite="{s}"{rand} data-bahn="{bahn}" style="left:{Q[0][0]:.1f}%;top:{Q[0][1]:.1f}%" aria-hidden="true"><i></i><b>{t}</b></span>'
# Monate oben rechts: die Uhr des Films
zeiten=np.arange(0,f.DAUER+.01,1/24); M=np.array([f.monat(t) for t in zeiten]); mon=[]
for k,n in ((4,'Mai'),(5,'Juni'),(6,'Juli'),(7,'August'),(8,'September')):
    q=zeiten[(M>=k)&(M<k+1)]; mon.append(name(n,max(.3,q[0]),q[-1],None,('mitte',84,8)))
print(''.join(mon+[name('Das Land ist heiß',.9,2.7,ort(78,24),'oben'),
 name('feuchter Wind vom Meer',3.0,5.6,ort(67.5,15.5,.05),'unten',' data-rand="links"'),
 name('Wolken stauen sich, es regnet',6.4,9.2,ort(75.2,15.5,.6),'rechts'),
 name('Der Himalaya hält die Wolken auf',11.6,14.6,ort(84,28.3,.12),'oben'),
 name('Das Land wird grün',17.0,19.6,ort(78,23),'unten')]),end='')
