"""Namen und Bildpunkte für den Blutzucker-Film: python3 namen.py > namen.html"""
import numpy as np,math,film as f
def o(p,t): x,y=f.ort(p,t); return x/14.40,y/8.10
def tor(j,t):
    P=f.profile(t); X,B=f.torlage(P,j,t); return X
N=[(1,'Zellhaut',2.0,7.0,lambda t:np.array([-430.,-26,60]),'oben'),
   (2,'Traubenzucker',2.6,7.0,lambda t:f.GS[20]+f.GB[20,int(t*24)],'rechts'),
   (3,'Insulin',6.6,9.2,lambda t:(f.INS[0].mean(0)+[0,f.DY+22,0])@f.DREH+[f.XR,0,f.ZR],'oben'),
   (4,'Insulin-Empfänger',4.6,9.2,lambda t:np.array([f.XR,215.,f.ZR]),'oben'),
   (5,'Empfänger schaltet ein',9.6,12.2,lambda t:np.array([f.XR+20,-95.,f.ZR]),'unten'),
   (6,'Bläschen mit Zucker-Toren',11.0,13.6,lambda t:np.array([f.XV,f.mitte_y(t)+f.RV+30,f.ZV]),'rechts'),
   (7,'Bläschen verschmilzt',14.6,17.0,lambda t:np.array([f.XV,-60.,f.ZV]),'oben'),
   (8,'Zucker-Tor',18.6,24.8,lambda t:tor(0,t)+np.array([0,42,0]),'oben'),
   (9,'Zucker geht hinein',20.2,24.8,lambda t:tor(1,t)+np.array([0,-70,0]),'unten'),
   (10,'Blutzucker sinkt',27.0,31.4,lambda t:np.array([250.,150.,40.]),'oben')]
out=[]
for nr,name,a,b,p,s in N:
    T=np.linspace(a,b,10); B=[(t,)+o(p(t),t) for t in T]; x,y=B[0][1],B[0][2]
    bahn=' data-bahn="'+';'.join('%.2f,%.1f,%.1f'%q for q in B)+'"' if max(abs(q[1]-x)+abs(q[2]-y) for q in B)>.4 else ''
    rand=' data-rand="links"' if x<20 and s!='rechts' else ' data-rand="rechts"' if x>80 and s!='links' else ''
    out.append(f'<span class="bfilm-name" data-von="{a}" data-bis="{b}" data-seite="{s}"{rand}{bahn} style="left:{x:.1f}%;top:{y:.1f}%" aria-hidden="true"><i></i><b><span class="bfilm-nr">{nr}</span>{name}</b></span>')
print(''.join(out))
