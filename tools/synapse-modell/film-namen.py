"""Wege der wandernden Namen für film.js: python3 film-namen.py > namen.html"""
import numpy as np, film as f
def name(t,a,b,ort,seite):
    T=[*np.arange(a,b-.05,1/3),b]; P=[f.ort_im_film(ort(q),q) for q in T]; bahn=';'.join(f'{q:.2f},{x:.1f},{y:.1f}' for q,(x,y) in zip(T,P))
    return f'<span class="bfilm-name" data-von="{a:.2f}" data-bis="{b:.2f}" data-seite="{seite}" data-bahn="{bahn}" style="left:{P[0][0]:.1f}%;top:{P[0][1]:.1f}%" aria-hidden="true"><i></i><b>{t}</b></span>'
front=lambda t:(-3.3+(f.FL+3.3)*min(1,max(0,(t-.6)/2.2))**1.15,0,-.06)
print(''.join([name('Signal',1.5,2.6,front,'unten'),
 name('Bläschen wandert',3.3,4.9,lambda t:f.blase(1,t)+[-.10,0,0],'links'),
 name('Bläschen öffnet sich',5.3,6.6,lambda t:f.blase(0,t)+[-.10,0,0],'links'),
 name('Transmitter',7.0,8.3,lambda t:(f.FL+.12,0,.19),'links'),
 name('Rezeptor ist besetzt',8.2,9.4,lambda t:(f.NX-.03,0,-.07),'rechts'),
 name('neues Signal',9.8,11.4,lambda t:(1.45,0,.1),'unten'),
 name('Transporter',12.8,15.0,lambda t:(f.FL-.03,0,.22),'links'),
 name('Bläschen wird wieder gefüllt',15.4,17.9,lambda t:f.blase(1,t)+[-.10,0,0],'links')]),end='')
