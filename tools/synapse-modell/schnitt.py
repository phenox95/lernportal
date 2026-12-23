"""Synapse als Tuschezeichnung, nur die unbewegten Teile (SVG in HTML). Bewegtes zeichnet werkzeuge/synapse/synapse.js."""
import math, numpy as np
from scipy.interpolate import CubicSpline
rng=np.random.default_rng(11); out=[]; T='#1d2420'
def d(p,zu=False): return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in p)+('Z' if zu else '')
def flaeche(p,f,o=1): out.append(f'<path d="{d(p,True)}" fill="{f}" fill-opacity="{o}"/>')
def feder(pts,w=2.4,f=T,o=1,mini=.35):
    P=np.array(pts,float)
    if len(P)<3: P=np.array([P[0]+(P[-1]-P[0])*q for q in np.linspace(0,1,8)])
    t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]+1e-9; n=np.stack([-t[:,1],t[:,0]],1); q=np.linspace(0,1,len(P)); ph=rng.uniform(0,6)
    b=w/2*(mini+(1-mini)*np.sin(np.pi*q)**.5)*(1+.14*np.sin(q*9+ph)); a=P+n*b[:,None]; c=P-n*b[:,None]; out.append(f'<path d="{d(list(a)+list(c[::-1]),True)}" fill="{f}" fill-opacity="{o}"/>')
def weich(pts,n=260):
    P=np.array(pts,float); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.linspace(0,t[-1],n); return np.stack([CubicSpline(t,P[:,0])(q),CubicSpline(t,P[:,1])(q)],1)
def parallel(P,s): t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; return P+np.stack([-t[:,1],t[:,0]],1)*s
def kreis(x,y,r,n=40,u=.02):
    p=rng.uniform(0,6); return [(x+r*(1+u*math.sin(3*a+p))*math.cos(a),y+r*(1+u*math.sin(2*a+p))*math.sin(a)) for a in np.linspace(0,2*math.pi,n)]
def membran(A,I,f,g):
    flaeche(list(A)+list(I[::-1]),f); M=(A+I)/2; L=np.linalg.norm(np.diff(M,axis=0),axis=1).sum(); k=int(L/9.5); q=np.linspace(0,1,k)*(len(M)-1)
    for P in (A*.80+I*.20,A*.20+I*.80):
        for u in q: i=int(u); j=min(i+1,len(P)-1); x,y=P[i]+(P[j]-P[i])*(u-i); out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.1" fill="{g}"/>')
# Endknöpfchen
aus=weich([(-30,372),(90,366),(190,352),(285,300),(385,200),(500,124),(630,96),(760,104),(850,142),(893,205),(900,290),(900,450),(900,610),(893,700),(848,765),(755,806),(620,816),(490,784),(380,712),(290,612),(195,556),(90,540),(-30,534)],520); inn=parallel(aus,22)
flaeche(inn,'#F6DFCF'); membran(aus,inn,'#E3A48A','#A9553C')
nl=[(x,y) for x,y in inn]
from matplotlib.path import Path
drin=Path(inn[::4])
# Schattenpunkte
for _ in range(9000):
    x,y=rng.uniform(0,880),rng.uniform(100,810)
    if not drin.contains_point((x,y)): continue
    e=np.min(np.hypot(inn[::6,0]-x,inn[::6,1]-y)); g=max(0,(y-430)/400)*.8+.12
    if rng.random()<g*math.exp(-e/46): out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rng.uniform(.8,1.5):.2f}" fill="#9c5a40"/>')
# Röhrchen
for i in range(6):
    y0=398+i*22; P=weich([(-20,y0),(120,y0+rng.normal(0,2)),(230,y0+(i-2.5)*5),(330+rng.uniform(-20,25),y0+(i-2.5)*17)],60); A,I=parallel(P,4.5),parallel(P,-4.5); flaeche(list(A)+list(I[::-1]),'#D9D3A8'); feder(A,1.7); feder(I,1.7)
    for u in range(3,58,2): feder([A[u],I[u]],1.0,'#7d774a',.8)
# Mitochondrien
def mito(cx,cy,L,R,w):
    dr=lambda p:[(cx+x*math.cos(w)-y*math.sin(w),cy+x*math.sin(w)+y*math.cos(w)) for x,y in p]; el=lambda k:[((L-k)*math.copysign(abs(math.cos(t))**.8,math.cos(t)),(R-k)*math.copysign(abs(math.sin(t))**.85,math.sin(t))) for t in np.linspace(0,2*math.pi,90)]
    flaeche(dr(el(0)),'#E9A46F'); flaeche(dr(el(9)),'#C4643A'); feder(dr(el(0)),3,mini=.8); feder(dr(el(9)),1.6,mini=.8)
    for i,x in enumerate(np.linspace(-L*.78,L*.78,10)):
        s=1 if i%2 else -1; H=(R-9)*(1-(abs(x)/(L-7))**2.3)**.5; t=H*(1-2*rng.uniform(.5,.75)); b=5.2; q=[(x-b,s*H),(x-b+rng.normal(0,2),s*(H+t)/2),(x-b,s*(t+4)),(x,s*(t-2)),(x+b,s*(t+4)),(x+b+rng.normal(0,2),s*(H+t)/2),(x+b,s*H)]; q=weich(q,40); flaeche(dr(q),'#F2BE8C'); feder(dr(q),1.9,mini=.7)
mito(455,262,98,46,-.42); mito(450,668,92,43,.35)
# ruhende Bläschen
FREI=[]; ZIEL=[(250+80*i) for i in range(6)]; START=[(668,232),(716,318),(655,398),(720,476),(660,560),(702,650)]
v=0
while len(FREI)<17 and v<20000:
    v+=1; x,y=rng.uniform(330,800),rng.uniform(150,770); r=rng.uniform(29,34)
    if not drin.contains_point((x,y)) or np.min(np.hypot(inn[:,0]-x,inn[:,1]-y))<r+10: continue
    if any(math.hypot(x-a,y-b)<r+s+6 for a,b,s in FREI) or any(math.hypot(x-a,y-b)<r+42 for a,b in START): continue
    if any(abs(math.cos(-w)*(x-a)-math.sin(-w)*(y-b))<L+r-6 and abs(math.sin(-w)*(x-a)+math.cos(-w)*(y-b))<R+r+3 for a,b,L,R,w in ((455,262,98,46,-.42),(450,668,92,43,.35))): continue
    if x>610 and 215<y<690: continue
    if x<400 and 380<y<530: continue
    FREI.append((x,y,r))
for x,y,r in FREI:
    flaeche(kreis(x,y,r),'#B9A9D6'); flaeche(kreis(x,y,r-7),'#E9E2F2'); feder(kreis(x,y,r),2.4,mini=.8); feder(kreis(x,y,r-7),1.2,mini=.8)
    for a in np.arange(.3,1.9,.16): feder([(x+(r-6)*math.cos(a),y+(r-6)*math.sin(a)),(x+(r-1)*math.cos(a),y+(r-1)*math.sin(a))],1.3,'#4b3a72')
    for k in range(6): a=k*1.05+x; q=(.42 if k else 0)*r; out.append(f'<circle cx="{x+q*math.cos(a):.1f}" cy="{y+q*math.sin(a):.1f}" r="5" fill="#E2A21B" stroke="#6b4700" stroke-width="1.3"/>')
feder(aus,4.6,mini=.8); feder(inn,1.7,mini=.8)
# nächste Zelle
na=weich([(1640,30),(1480,62),(1310,104),(1180,150),(1108,206),(1084,290),(1080,450),(1084,612),(1108,696),(1180,752),(1310,798),(1480,840),(1640,872)],420); ni=parallel(na,-24)
flaeche(list(ni)+[(1700,872),(1700,30)],'#D3E3D6'); membran(na,ni,'#8FB5A4','#3F7263')
dq=weich([(1108,226),(1126,300),(1132,450),(1126,602),(1108,676)],60); flaeche([(1106,226)]+list(dq)+[(1106,676)],'#6F9A98')
for _ in range(260): y=rng.uniform(236,666); x=rng.uniform(1108,1128); feder([(x,y),(x+rng.uniform(4,10),y+rng.uniform(-6,6))],1.3,'#1f4b4c',.7)
for _ in range(70):
    x=rng.uniform(1150,1500); y=450+rng.normal(0,150); L=rng.uniform(70,230); m=300+(x-1150)*.12
    if abs(y-450)>m-60: continue
    w=rng.normal(0,.35); P=weich([(x,y),(x+L*.35,y+L*.35*w+rng.normal(0,8)),(x+L*.7,y+L*.7*w+rng.normal(0,8)),(x+L,y+L*w)],30); feder(P,2.0,'#5f8a7a',.75)
for _ in range(190):
    x=rng.uniform(1150,1600); y=rng.uniform(150,750); m=290+(x-1150)*.2
    if abs(y-450)<m-40: out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rng.uniform(1.6,3.6):.1f}" fill="#48766a" fill-opacity=".8"/>')
feder(na,4.6,mini=.8); feder(ni,1.7,mini=.8)
open('schnitt.html','w').write('<!DOCTYPE html><meta charset="utf-8"><style>body{margin:0;background:transparent}</style><svg width="1600" height="900" viewBox="0 0 1600 900">'+''.join(out)+'</svg>')
