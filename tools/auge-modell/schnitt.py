"""Auge als Tuschezeichnung im Schulbuch-Stil (SVG in HTML). Gleiche Maße wie das Blender-Modell."""
import math, numpy as np
rng=np.random.default_rng(5); K=330; CX,CY=890,560
def p(x,z): return (CX+x*K, CY-z*K)
def bog(R,a,b,n=60,cx=0): return [p(cx-R*math.cos(t),R*math.sin(t)) for t in np.radians(np.linspace(a,b,n))]
def d(pts,zu=False): return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+('Z' if zu else '')
out=[]
T='#1d2420'
def flaeche(pts,f,o=1,extra=''): out.append(f'<path d="{d(pts,True)}" fill="{f}" fill-opacity="{o}" {extra}/>')
def feder(pts,w=2.4,f=T,o=1,mini=.35):
    """Federstrich: Strichstärke schwillt an und ab"""
    P=np.array(pts,float); 
    if len(P)<3: P=np.array([P[0]+(P[-1]-P[0])*q for q in np.linspace(0,1,8)])
    t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]+1e-9; n=np.stack([-t[:,1],t[:,0]],1); q=np.linspace(0,1,len(P)); ph=rng.uniform(0,6)
    b=w/2*(mini+(1-mini)*np.sin(np.pi*np.clip(q*1.0,0,1))**.5)*(1+.14*np.sin(q*9+ph)); a=P+n*b[:,None]; c=P-n*b[:,None]
    out.append(f'<path d="{d(list(a)+list(c[::-1]),True)}" fill="{f}" fill-opacity="{o}"/>')
def voll(a1,a2): # geschlossener Ringstreifen
    return a1+a2[::-1]
W0=360-28.9
# Lichtraum/Glaskörper
flaeche(bog(1.10,42,318,160),'#F4E9D2'); 
# Punktierung im Glaskörper: dichter am Rand unten rechts
for _ in range(5200):
    r=1.0*math.sqrt(rng.random()); a=rng.uniform(0,2*math.pi); x,z=r*math.cos(a),r*math.sin(a); g=max(0,(.62*x-.78*z)/1.0)*r**3
    if x<-.33 or rng.random()>g*1.0-.03: continue
    X,Y=p(x,z); out.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{rng.uniform(.7,1.35):.2f}" fill="#7a5638"/>')
# Hüllen
flaeche(voll(bog(1.2,28.9,331.1,200),bog(1.108,31,329,200)),'#F7F1E2')
flaeche(voll(bog(1.108,60,300,180),bog(1.072,60,300,180)),'#9C2F2A')
flaeche(voll(bog(1.072,66,294,180),bog(1.034,66,294,180)),'#EFA35E')
# Schraffur der Lederhaut (Faserlagen)
for _ in range(620):
    a=rng.uniform(33,327); R=rng.uniform(1.118,1.19); l=rng.uniform(1.2,4.2)
    if 158<a-0<0: continue
    s=(.5+.5*math.sin(math.radians(a-200))); 
    if rng.random()>.35+.65*s: continue
    feder(bog(R,a,a+l,8),rng.uniform(.8,1.5),'#6d675a',.75)
for _ in range(420):
    a=rng.uniform(66,293); R=rng.uniform(1.078,1.10); feder(bog(R,a,a+rng.uniform(.6,2),6),1.4,'#5a1512',.8)
for a in np.arange(67,293,.55): 
    feder([*bog(1.040,a,a,2,)][:1]+[p(-1.066*math.cos(math.radians(a+.1)),1.066*math.sin(math.radians(a+.1)))],1.0,'#a2561f',.6)
# Hornhaut
c0=-1.05+math.sqrt(.8**2-.58**2); w=math.degrees(math.asin(.58/.8)); wi=math.degrees(math.asin(.575/.735))
aus=bog(.80,-w,w,90,c0); inn=bog(.735,-wi,wi,90,c0)
kammer=inn+[p(-.93,.60),p(-.86,.68),p(-.83,.66),p(-.79,.57),p(-.64,.42),p(-.64,-.42),p(-.79,-.57),p(-.83,-.66),p(-.86,-.68),p(-.93,-.60)]; flaeche(kammer,'#E3EEF0'); flaeche(voll(aus,inn),'#BFD9E0')
for q in (.2,.4,.6,.8):
    R=.735+.065*q
    for k in range(9): a=-w+4+k*10.2+rng.uniform(0,3); feder(bog(R,a,a+rng.uniform(3,8),10,c0),1.0,'#5f8792',.8)
# Strahlenkörper + Iris + Fasern + Linse, oben und unten
lx=-.635
def linse(n=120):
    r=[]
    for t in np.linspace(0,2*math.pi,n,endpoint=False):
        D=.185 if math.cos(t)>0 else .235; r.append((lx-D*math.copysign(abs(math.cos(t))**.93,math.cos(t)),.425*math.copysign(abs(math.sin(t))**.86,math.sin(t))))
    return r
for s in (1,-1):
    for i in range(17):
        q=i/16; x0=lx+(-.08+.16*q); z0=.425*(1-((x0-lx)/.2)**2*.35); feder([p(x0,s*z0),p(-.80+.10*q,s*(.575+.02*math.sin(i*2.1)))],1.15,'#6b6f68',.95,.7)
    z=[(-.832,.67),(-.829,.62),(-.815,.585),(-.79,.572),(-.765,.60),(-.745,.578),(-.72,.612),(-.70,.60),(-.68,.65),(-.655,.70),(-.62,.785),(-.575,.865),(-.52,.935),(-.455,.985)]
    zp=[p(x,s*r) for x,r in z]; hint=[(x,(2*CY-y) if s<0 else y) for x,y in bog(1.108,66,41,30)]; flaeche(zp+hint,'#C96F5B')
    for k in range(64):
        a=math.radians(rng.uniform(43,62)); f0=rng.uniform(.0,.22); R=1.095-f0*rng.random(); g=[(-R*math.cos(a+o),R*math.sin(a+o)) for o in np.linspace(0,rng.uniform(.05,.13),8)]
        if any(r<.625+max(0,(x+.72))*1.85 or x<-.82 for x,r in g): continue
        feder([p(x,s*r) for x,r in g],1.5,'#7a2c22',.9)
    feder(zp,3.0); feder(hint,2)
    ir=[(-.845,.672),(-.838,.5),(-.84,.32),(-.855,.215),(-.878,.205),(-.897,.225),(-.905,.33),(-.915,.38),(-.900,.45),(-.898,.55),(-.885,.672)]
    ip=[p(x,s*r) for x,r in ir]; flaeche(ip,'#3F7C86')
    for r in np.arange(.225,.665,.0125): feder([p(-.897+.004*rng.normal(),s*r),p(-.846,s*(r+rng.uniform(-.006,.012)))],1.3,'#123a42',.85)
    feder(ip+[ip[0]],2.6,mini=.8)
L=[p(x,z) for x,z in linse()]; flaeche(L,'#FBF3D6')
for f in (.86,.70,.52,.33):
    for a,b in ((-1.25,1.0),(1.95,4.2)):
        tt=np.linspace(a,b,40); feder([p(lx-(.185 if math.cos(t)>0 else .235)*f*math.copysign(abs(math.cos(t))**.93,math.cos(t)),.425*f*math.copysign(abs(math.sin(t))**.86,math.sin(t))) for t in tt],1.2,'#b0924a',.85)
feder(L+[L[0]],3.6,mini=.8)
# Sehnerv
A=math.radians(17); ca_,sa_=math.cos(A),math.sin(A)
def nv(Lg,q): 
    e=max(0,Lg-1.2); return (ca_*Lg-sa_*q, -sa_*Lg-.10*e**2-ca_*q)
def rN(Lg): return .150*(1 if Lg>1.1 else .80+.42*max(0,Lg-1.03)/.07)
LL=np.linspace(1.030,2.06,50); flaeche([p(*nv(l,.2)) for l in np.linspace(1.17,1.98,30)]+[p(*nv(l,-.2)) for l in np.linspace(1.98,1.17,30)],'#F7F1E2')
flaeche([p(*nv(l,rN(l))) for l in LL]+[p(*nv(l,-rN(l))) for l in LL[::-1]],'#F2D58C')
for k in range(150):
    q=rng.uniform(-.93,.93); a=rng.uniform(1.04,1.95); l=np.linspace(a,min(2.05,a+rng.uniform(.06,.34)),14); feder([p(*nv(x,rN(x)*q)) for x in l],1.35,'#8f6a22',.8)
for s in (1,-1):
    feder([p(*nv(l,s*rN(l))) for l in LL],2.6); feder([p(*nv(l,s*.2)) for l in np.linspace(1.17,1.98,40)],3.0)
feder([p(*nv(2.06,q)) for q in np.linspace(-.15,.15,12)],2.2)
# Gelber Fleck: kleine Grube
g=[p(1.036*math.cos(t),1.036*math.sin(t)) for t in np.linspace(-.05,.15,24)]; gi=[p((1.036+.022*math.sin(math.pi*i/23))*math.cos(t),(1.036+.022*math.sin(math.pi*i/23))*math.sin(t)) for i,t in enumerate(np.linspace(-.05,.15,24))]; flaeche(g+gi[::-1],'#F4E9D2'); feder(gi,4.2,'#C98A12')
# Muskeln
for s in (1,-1):
    P=np.array([(-.52,1.09),(-.38,1.148),(-.15,1.205),(.10,1.222),(.35,1.215),(.62,1.18),(.9,1.12),(1.2,1.03),(1.5,.92)]); from scipy.interpolate import CubicSpline
    c=CubicSpline(range(9),P); t=np.linspace(0,8,120); D=lambda q:.004+.088*(1-math.exp(-q*5))
    def b(q,v): x,z=c(q*8); dx,dz=c(q*8,1); l=math.hypot(dx,dz); D_=D(q); return p(x-dz/l*D_*v,s*(z+dx/l*D_*v))
    q=np.linspace(0,1,90); flaeche([b(a,0) for a in q]+[b(a,2) for a in q[::-1]],'#C65C4C')
    for _ in range(230): a=rng.uniform(.05,.93); v=rng.uniform(.1,1.9); feder([b(x,v) for x in np.linspace(a,min(1,a+rng.uniform(.03,.12)),10)],1.6,'#6e1d18',.8)
    feder([b(a,0) for a in q],2.6); feder([b(a,2) for a in q],3.4); feder([b(1,v) for v in np.linspace(0,2,10)],2.6)
# Konturen
feder(aus,4.4); feder(inn,1.8); 
for a,b in ((28.9,163 if 0 else 187.5),(207,331.1)): feder(bog(1.2,a,b if a>100 else 187.3,160),4.6)
feder(bog(1.108,31,188,140),1.7);feder(bog(1.108,206,329,140),1.7);feder(bog(1.072,66,189,120),1.3);feder(bog(1.072,205,294,120),1.3);feder(bog(1.034,66,177,120),2.0);feder(bog(1.034,189,190,6),1.6);feder(bog(1.034,204,294,120),2.0)
for s in (1,-1): feder([p(-1.05,s*.58),p(-.98,s*.545)],2.2)
# Namen
def name(txt,ziel,ort,anker,unter=None):
    X,Y=p(*ziel); x,y=ort; e=x+(-10 if anker=='start' else 10)
    out.append(f'<path d="M{X:.1f} {Y:.1f}L{e} {y-9}" stroke="{T}" stroke-width="1.5" fill="none"/><circle cx="{X:.1f}" cy="{Y:.1f}" r="4" fill="{T}"/>')
    out.append(f'<text x="{x}" y="{y}" text-anchor="{anker}">{txt}</text>')
b=lambda f:open(f,'rb').read(); import base64
fo=base64.b64encode(b('/home/user/phenox95/lernportal/assets/fonts/andika-regular.woff2')).decode()
open('zeichnung-leer.html','w').write(f'<!DOCTYPE html><meta charset="utf-8"><style>@font-face{{font-family:Andika;src:url(data:font/woff2;base64,{fo})}}body{{margin:0;background:transparent}}text{{font:30px Andika;fill:{T}}}</style><svg width="1920" height="1080" viewBox="0 0 1920 1080">'+''.join(out)+'</svg>')
