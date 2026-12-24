"""Wege der wandernden Namen für film.js: python3 film-namen.py > namen.html"""
import numpy as np, film as f
def name(t,a,b,ort,seite,rand=''):
    T=[*np.arange(a,b-.05,1/3),b]; P=[f.ort_im_film(ort(q),q) for q in T]; bahn=';'.join(f'{q:.2f},{x:.1f},{y:.1f}' for q,(x,y) in zip(T,P))
    return f'<span class="bfilm-name" data-von="{a:.2f}" data-bis="{b:.2f}" data-seite="{seite}"{rand} data-bahn="{bahn}" style="left:{P[0][0]:.1f}%;top:{P[0][1]:.1f}%" aria-hidden="true"><i></i><b>{t}</b></span>'
Y=f.YV; tx,ty,_=f.TOK
welle=lambda v,x,z:lambda t:f.HERD+v*f.tau(t)*np.array([x,0,z])/np.hypot(x,z)
print(''.join([name('Platte taucht ab',1.9,3.5,lambda t:(1.75,Y,f.iface(1.75)-.16),'unten'),
 name('Platten haken fest',3.7,5.2,lambda t:(1.0,Y,f.iface(1.0)),'links'),
 name('Gestein bricht',5.4,6.6,lambda t:f.HERD,'rechts'),
 name('schnelle Welle',6.7,7.9,welle(f.VP,-1,.25),'links'),
 name('starke Welle',8.0,9.0,welle(f.VS,-1,.1),'links'),
 name('Messstation',9.1,9.9,lambda t:(.52,-1.22,.05),'rechts'),
 name('Alarm in Tokio',10.6,12.6,lambda t:(tx,ty,.13),'oben'),
 name('starke Welle ist da',13.3,15.6,lambda t:(tx+.02,ty-.15,0),'unten')]),end='')
