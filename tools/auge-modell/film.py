"""Film „Von der Tafel ins Buch“: legt Licht, Nervensignale und das Sehbild über die Blender-Bilder.
Aufruf: python3 film.py ERSTES LETZTES (Bilder nach /tmp/auge/b/). Vorher: modell.py (platte.png und f/n0..n24.png, siehe FILM.md)."""
import sys, math, os, numpy as np, numba as nb
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.ndimage import gaussian_filter
W,H=1440,810; FPS=24; DAUER=19.0; O='/tmp/auge/'
os.makedirs(O+'b',exist_ok=True)
# ---------- Kamera wie in modell.py
ziel=np.array([.32,.2,-.06]); KO=ziel+np.array([-4.6,-8.0,1.75]); v=ziel-KO; v/=np.linalg.norm(v)
re=np.cross(v,[0,0,1]); re/=np.linalg.norm(re); ob=np.cross(re,v); F=66/36*W
def bild(P):
    d=np.asarray(P)-KO; t=d@v; return np.stack([W/2+F*(d@re)/t, H/2-F*(d@ob)/t],-1)
def glatt(t,a,b): q=np.clip((t-a)/(b-a),0,1); return q*q*(3-2*q)
# ---------- Zeitplan (Sekunden)
def nah(t): return float(glatt(t,10.6,13.4))
FERN=(1.0,3.2,6.9,7.5); BUCH=(8.0,9.4,98,99)         # Licht läuft los, kommt an, geht aus
def grund(lagen,t):
    a=nah(t)*24; i=min(23,int(a)); q=a-i; return lagen[i]*(1-q)+lagen[i+1]*q
# ---------- Lichtstrahlen: halbes Bündel (hinter der Schnittfläche)
N=26000; gold=(1+5**.5)/2; k=np.arange(N); RHO=np.sqrt((k+.5)/N); PHI=(k/gold%1)*math.pi
XH,XL,XN=-1.23,-.64,1.034; X0=-2.75; XB=-2.12
def buendel(art,n):
    """Stützstellen (x, Radius) des Randstrahls. n: Naheinstellung der Linse."""
    if art=='fern': return [(X0,.250),(XH,.250),(XL,.175),(XN,.004)]
    rN=.150*(1-n)+.004*n; q=1-.13*n
    return [(XB,.004),(XH,.250*q),(XL,.198*q),(XN,rN)]
@nb.njit(cache=True)
def streue(A,x,y,g):
    h,w=A.shape
    for i in range(len(x)):
        a=x[i]; b=y[i]
        if a<1 or b<1 or a>=w-2 or b>=h-2: continue
        c=int(a); d=int(b); p=a-c; q=b-d
        A[d,c]+=g[i]*(1-p)*(1-q); A[d,c+1]+=g[i]*p*(1-q); A[d+1,c]+=g[i]*(1-p)*q; A[d+1,c+1]+=g[i]*p*q
def licht(art,n,front,t):
    S=buendel(art,n); xs=np.array([s[0] for s in S]); rs=np.array([s[1] for s in S]); A=np.zeros((H,W),np.float32)
    if front<=xs[0]: return A
    M=14; rng=np.random.default_rng(int(t*FPS)*0+5)
    for m in range(M):
        x=xs[0]+((k*.7548776662+m/M+.31*m)%1)*(xs[-1]-xs[0]); r=RHO*np.interp(x,xs,rs)
        P=np.stack([x,r*np.sin(PHI),r*np.cos(PHI)],1); q=bild(P)
        g=1/(1+np.exp((x-front)/.03))*(1+.55*np.exp(-((x-front+.05)/.09)**2))
        g*=1+.16*np.sin(x*17-t*7)                                # laufende Wellen zeigen die Richtung
        streue(A,q[:,0],q[:,1],g.astype(np.float32))
    return A
def fleck(art,n):
    """Lichtfleck auf der Netzhaut"""
    r=buendel(art,n)[-1][1]; R=1.036; y=RHO*r*np.sin(PHI); z=RHO*r*np.cos(PHI); A=np.zeros((H,W),np.float32)
    q=bild(np.stack([np.sqrt(R*R-y*y-z*z),y,z],1)); streue(A,q[:,0],q[:,1],np.ones(N,np.float32)); return A
# ---------- Weg der Signale: auf der Netzhaut zum Blinden Fleck, dann im Sehnerv
wk=np.linspace(0,math.radians(15),40); weg=[(1.036*math.cos(a),0,-1.036*math.sin(a)) for a in wk]
A17=math.radians(17)
def nerv(q): return [(math.cos(A17)*L-math.sin(A17)*q,-.012,-math.sin(A17)*L-.10*max(0,L-1.2)**2-math.cos(A17)*q) for L in np.linspace(1.05,2.03,90)]
BAHN=[]
for q in np.linspace(-.105,.105,7):
    p=bild(np.array(weg+nerv(q))); s=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; BAHN.append((p,s))
def signale(t,an,aus):
    A=np.zeros((H,W),np.float32)
    if t<an: return A
    for j,(p,s) in enumerate(BAHN):
        for m in range(40):
            t0=an+m*.42+(j*.37%1)*.42
            if t0>aus: break
            u=(t-t0)*190
            if u<=0 or u>=s[-1]: continue
            d=u-np.arange(0,34,.5); d=d[d>0]; x=np.interp(d,s,p[:,0]); y=np.interp(d,s,p[:,1]); g=np.linspace(1,0,68)[:len(d)]**1.6*min(1,(s[-1]-u)/30)
            streue(A,x,y,g.astype(np.float32))
    return A
# ---------- Sehbild unten links
AND='/tmp/auge/andika-bold.ttf'
def tafel(art,un,an):
    w,h=300,186; b=Image.new('RGB',(w*2,h*2),(38,72,58) if art=='fern' else (252,251,243)); d=ImageDraw.Draw(b)
    f=ImageFont.truetype(AND,130)
    if art=='fern':
        d.text((w,h-14),'Zelle',font=f,fill=(245,247,238),anchor='mm')
    else:
        d.text((w,h-60),'Auge',font=f,fill=(16,22,18),anchor='mm')
        for i,l in enumerate((470,430,300)): d.rounded_rectangle((w-235,h+62+i*38,w-235+l,h+74+i*38),6,fill=(70,76,72))
    if un>.05: b=b.filter(ImageFilter.GaussianBlur(un*2))
    b=b.resize((w,h),Image.LANCZOS); r=Image.new('RGB',(w+6,h+6),(29,36,32)); r.paste(b,(3,3)); return np.asarray(r,np.float32)
def tafel_auf(I,t):
    for art,(a,b,c,e) in (('fern',FERN),('buch',BUCH)):
        s=float(glatt(t,b-.1,b+.5)*(1-glatt(t,c,e)))
        if s<=0: continue
        T=tafel(art,0 if art=='fern' else 11*(1-nah(t)),s); h,w=T.shape[:2]; y,x=H-h-26,26; I[y:y+h,x:x+w]=I[y:y+h,x:x+w]*(1-s)+T*s
def leuchte(I,A,farbe,st):
    """Licht auf das Bild legen: dichter ist heller, der Kern wird fast weiß"""
    g=1-np.exp(-A*st); c=np.array(farbe,np.float32)
    kern=np.clip(g*1.25-.45,0,1)[...,None]; f=c*(1-kern)+np.array([255,252,232],np.float32)*kern
    I*=1-g[...,None]*.92; I+=f*g[...,None]*.92
def mach(i,lagen):
    t=i/FPS; I=grund(lagen,t).copy(); n=nah(t)
    for art,(a,b,c,e) in (('fern',FERN),('buch',BUCH)):
        s=float(1-glatt(t,c,e))
        if t<a or s<=0: continue
        xa=X0 if art=='fern' else XB; front=xa+(XN+.1-xa)*np.clip((t-a)/(b-a),0,1)+(.6 if t>b else 0)
        A=gaussian_filter(licht(art,n if art=='buch' else 0,front,t),1.3)*s; leuchte(I,A,(255,205,70),.42)
        if t>b-.15:
            q=float(glatt(t,b-.15,b+.2))*s; Fl=fleck(art,n if art=='buch' else 0); G=gaussian_filter(Fl,2.2)*.05+gaussian_filter(Fl,9)*.16; leuchte(I,G*q,(255,226,120),1.0)
    for an,aus in ((FERN[1]+.3,FERN[2]-.3),(13.5,99)):
        A=signale(t,an,aus)
        if A.any(): leuchte(I,gaussian_filter(A,1.4)*7+gaussian_filter(A,5)*5,(25,95,225),.8)
    tafel_auf(I,t); return Image.fromarray(np.clip(I,0,255).astype('uint8'))
def lade():
    P=np.asarray(Image.open(O+'platte.png').convert('RGB'),np.float32); x0,x1,y0,y1=int(.2*W)+6,int(.46*W)-6,int(.2*H)+6,int(.8*H)-6
    M=np.zeros((H,W),np.float32); M[y0+10:y1-10,x0+10:x1-10]=1; M=gaussian_filter(M,5)[...,None]; L=[]
    for j in range(25):
        n=np.asarray(Image.open(O+f'f/n{j}.png').convert('RGB'),np.float32); L.append(P*(1-M)+n*M)
    return L
if __name__=='__main__':
    L=lade(); ids=[int(a) for a in sys.argv[3].split(',')] if len(sys.argv)>3 else range(int(sys.argv[1]),min(int(sys.argv[2]),int(DAUER*FPS)))
    for i in ids: mach(i,L).save(O+f'b/{i:04d}.png',compress_level=1)
