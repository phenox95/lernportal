"""Film „Ein Signal kommt über den Spalt“: bewegt Bläschen, Transmitter und Signal über den Blender-Bildern.
Aufruf: python3 film.py ERSTES LETZTES [einzelne,Bilder]. Vorher modell.py (platte, stufe:1, paesse, teile), siehe FILM.md."""
import sys, math, os, numpy as np, numba as nb
from PIL import Image
from scipy.ndimage import gaussian_filter
O='/tmp/syn/'; W,H=2880,1620; AW,AH=1440,810; FPS=24; DAUER=18.0; os.makedirs(O+'b',exist_ok=True)
FL,NX=.62,.90
ziel=np.array([-.28,.2,0]); KO=ziel+np.array([-1.9,-8.6,1.9]); v=ziel-KO; v/=np.linalg.norm(v)
re=np.cross(v,[0,0,1]); re/=np.linalg.norm(re); ob=np.cross(re,v); F=74/36*W
def bild(P):
    d=np.asarray(P,float)-KO; t=d@v; return np.stack([W/2+F*(d@re)/t,H/2-F*(d@ob)/t],-1),t
def gl(t,a,b): q=np.clip((t-a)/(b-a),0,1); return q*q*(3-2*q)
Z=np.load(O+'platte.npz'); R=Z['R']; OFFEN=Z['OFFEN']; START=Z['START']; NB=len(OFFEN); DOCK=np.array([(FL-r*.92,0,z) for z,r in OFFEN]); ANF=np.array([(x,0,z) for x,z in START])
# ---------- Bläschen: warten, wandern zur Membran, öffnen, schließen, zurück
def blase(b,t):
    q=gl(t,2.7+b*.18,4.7+b*.18)*(1-gl(t,13.0+b*.2,15.2+b*.2)); P=ANF[b]+(DOCK[b]-ANF[b])*q
    w=(1-q)*.006; return P+np.array([w*math.sin(t*1.7+b*2),0,w*math.cos(t*1.3+b)])
def offen(b,t): return float(gl(t,4.95+b*.12,5.7+b*.12)*(1-gl(t,12.1+b*.15,12.9+b*.15)))
# ---------- Transmitter
rng=np.random.default_rng(11); JE=24; T=[]; TRANS=[.62,-.62,.22,-.18]
rez=[(y,z) for y,z in R if y<.62 and abs(z)<.72]; rng.shuffle(rez); frei=list(rez)
for i in range(JE*NB):
    b=i%NB
    while True:
        l=rng.normal(0,.5,3); l[1]=abs(l[1])
        if .1<np.linalg.norm(l)<1 and all(np.linalg.norm(l*.078-m['l'])>.028 for m in T if m['b']==b): break
    l=l*.078; zb=OFFEN[b][0]; los=5.35+.05*b+(.078-l[0])*5+rng.uniform(0,.5); m=dict(b=b,l=l,los=los,rez=None)
    if i<JE*NB*.5 and frei:
        k=min(range(len(frei)),key=lambda j:abs(frei[j][1]-zb)+.5*frei[j][0]+rng.uniform(0,.25)); m['rez']=frei.pop(k); m['z']=np.array([NX-.088,max(0,m['rez'][0])+.012,m['rez'][1]+.012]); m['an']=los+rng.uniform(1.1,2.2)
    else: m['z']=np.array([rng.uniform(FL+.05,NX-.12),abs(rng.normal(0,.10))+.01,np.clip(zb+rng.normal(0,.17),-.68,.68)]); m['an']=los+rng.uniform(1.4,2.6)
    m['e']=np.array([FL+.015,.012+abs(rng.normal(0,.02)),zb+rng.uniform(-.045,.045)]); m['weg']=12.2+rng.uniform(0,1.5); m['tr']=min(TRANS,key=lambda z:abs(z-m['z'][2])+rng.uniform(0,.15)); m['ph']=rng.uniform(0,6.3,6); T.append(m)
def zitter(m,t,a): p=m['ph']; return a*np.array([math.sin(2.3*t+p[0])+.6*math.sin(5.1*t+p[1]),.5*math.sin(1.9*t+p[2]),math.sin(2.0*t+p[3])+.6*math.sin(4.4*t+p[4])])
def teil(m,t):
    """Ort, Tiefentest ja/nein"""
    innen=blase(m['b'],t)+m['l']+zitter(m,t,.0022)
    if t<m['los']: return innen,False
    if t<m['weg']:
        a=(t-m['los'])/.45
        if a<1: a=a*a*(3-2*a); return innen*(1-a)+m['e']*a,False
        q=float(np.clip((t-m['los']-.45)/(m['an']-m['los']-.45),0,1)); q=1-(1-q)**1.7; s=math.sin(math.pi*min(1,q))
        P=m['e']*(1-q)+m['z']*q+zitter(m,t,.016*s+(.003 if m['rez'] is not None else .012)*q); P[0]=min(max(P[0],FL+.022),NX-.03); P[1]=max(P[1],.006); return P,True
    u=(t-m['weg']); tor=np.array([FL+.045,.0,m['tr']]); drin=np.array([FL-.13,-.03,m['tr']]); zu=blase(m['b'],t)+m['l']
    A=m['z']+zitter(m,m['weg'],.003 if m['rez'] is not None else .012)
    if u<.9: q=gl(u,0,.9); P=A*(1-q)+tor*q; P[1]=max(P[1],.004); return P,True
    if u<1.4: q=gl(u,.9,1.4); return tor*(1-q)+drin*q,False
    q=float(gl(u,1.4,2.9)); return drin*(1-q)+zu*q+np.array([0,-.02*math.sin(math.pi*q),0]),False
def belegt(m,t): return 0 if m['rez'] is None else float(gl(t,m['an']-.1,m['an']+.15)*(1-gl(t,m['weg'],m['weg']+.35)))
# ---------- Bilder
def rgb(f): return np.asarray(Image.open(O+f).convert('RGB'),np.float32)
PL=rgb('platte.png'); OF=rgb('offen.png')
import OpenEXR
_c=OpenEXR.File(O+'orte.exr').parts[1].channels; PX,PY,PZ=[_c['ViewLayer.Position.'+a].pixels.astype(np.float32) for a in 'XYZ']; TIEF=((PX-KO[0])*v[0]+(PY-KO[1])*v[1]+(PZ-KO[2])*v[2]).astype(np.float32)
MAT=(PY<2.4); KNOPF=gaussian_filter((MAT&(PX<FL+.03)).astype(np.float32),1.2); ZELLE=gaussian_filter((MAT&(PX>NX-.004)).astype(np.float32),1.2)
_t=np.asarray(Image.open(O+'teile.png').convert('RGBA'),np.float32)
def schnitt(P,r):
    (x,y),t=bild(P); k=int(r*F/t*1.06)+2; x,y=int(round(x)),int(round(y)); return _t[y-k:y+k,x-k:x+k],k
BLS,BLK=schnitt((.1,0,0),.125); BOS,BOK=schnitt((.76,.12,0),.10)
@nb.njit(cache=True)
def kugel(I,D,tex,cx,cy,r,tief,test,k):
    n=tex.shape[0]; s=n/2/(r*k)
    for y in range(max(0,int(cy-r-2)),min(I.shape[0],int(cy+r+3))):
        for x in range(max(0,int(cx-r-2)),min(I.shape[1],int(cx+r+3))):
            if test and D[y,x]<tief: continue
            u=(x-cx)*s+n/2; w=(y-cy)*s+n/2
            if u<0 or w<0 or u>=n-1 or w>=n-1: continue
            a=int(u); b=int(w); p=u-a; q=w-b; al=((tex[b,a,3]*(1-p)+tex[b,a+1,3]*p)*(1-q)+(tex[b+1,a,3]*(1-p)+tex[b+1,a+1,3]*p)*q)/255
            for c in range(3): I[y,x,c]=I[y,x,c]*(1-al)+al*((tex[b,a,c]*(1-p)+tex[b,a+1,c]*p)*(1-q)+(tex[b+1,a,c]*(1-p)+tex[b+1,a+1,c]*p)*q)
def leg_blase(I,b,t):
    P=blase(b,t); (x,y),ti=bild(P); f=OFFEN[b][1]/.125; k=BLK; n=2*k; yy,xx=np.mgrid[0:n,0:n]; from scipy.ndimage import map_coordinates
    x0,y0=int(x)-k,int(y)-k; S=np.stack([map_coordinates(BLS[...,c],[(yy-(y-int(y))-k)/f+k,(xx-(x-int(x))-k)/f+k],order=1) for c in range(4)],-1)
    al=S[...,3]/255; wx=PX[y0:y0+n,x0:x0+n]; wy=PY[y0:y0+n,x0:x0+n]; al=al*(1-gaussian_filter((((wx>FL-.064)&(wy<.006))|(xx+x0>bild((FL-.0625,0,P[2]))[0][0])).astype(np.float32),.8))
    # weicher Schatten auf dem, was dahinter liegt
    sch=gaussian_filter(np.pad(S[...,3]/255,24),9)[24:-24,24:-24]*.22*(wx<FL-.06); B=I[y0:y0+n,x0:x0+n]; B*=1-sch[...,None]*(1-al[...,None]); B*=1-al[...,None]; B+=S[...,:3]*al[...,None]
    a=offen(b,t)
    if a>0:
        zb,r=OFFEN[b]; (xm,ym),ti=bild(DOCK[b]); e=F/ti; h=r*.5*a*e; X0,X1=int(xm-r*1.1*e),int(xm+r*1.35*e); Y0,Y1=int(ym-r*1.1*e),int(ym+r*1.1*e); yy,xx=np.mgrid[Y0:Y1,X0:X1]
        m=np.clip((h+1-abs(yy-ym))/2,0,1)*np.clip((xx-(xm+r*.35*e))/10,0,1); m*=np.clip((X1-6-xx)/4,0,1); rund=np.clip((r*1.05*e-np.hypot(xx-xm,yy-ym))/3,0,1); m=np.maximum(m,gl(a,.6,1)*rund)[...,None]
        C=I[Y0:Y1,X0:X1]; C*=1-m; C+=OF[Y0:Y1,X0:X1]*m
def leuchten(I,g,farbe):
    g=g[...,None]; c=np.array(farbe,np.float32); I+=np.minimum(g,1.2)*.62*c*(255-I)*(.25+I/255*.9)
def kamera(t):
    """Vergrößerung und Mitte (Anteile)"""
    a=float(gl(t,3.9,5.9)*(1-gl(t,9.0,10.6))); b=float(gl(t,11.4,12.8)*(1-gl(t,15.8,17.4))); z=1+1.05*a+.75*b; m=np.array([.5,.5]); ziel_=np.array([.728,.485]) if a>=b else np.array([.655,.49]); q=(1-1/z)/(1-1/(2.05 if a>=b else 1.75)); return z,m+(ziel_-m)*min(1,q)
def fenster(t):
    z,m=kamera(t); b,h=W/z,H/z; x=min(max(m[0]*W-b/2,0),W-b); y=min(max(m[1]*H-h/2,0),H-h); return x,y,b,h
def ort_im_film(P,t): (x,y),_=bild(P); X,Y,b,h=fenster(t); return (x-X)/b*100,(y-Y)/h*100
def mach(i):
    t=i/FPS; I=PL.copy()
    # Signal im Axon und im Endknöpfchen
    if .4<t<5.2:
        f=-3.3+(FL+3.3)*np.clip((t-.6)/2.2,0,1)**1.15; g=np.exp(-((PX-f)/.30)**2)*float(gl(t,.4,.8))+.45*np.exp(-np.clip(f-PX,0,None)/.5)*(PX<f)
        g=g*float(1-gl(t,3.2,4.6)); leuchten(I,(g*KNOPF*1.25).astype(np.float32),(1,.86,.38))
    for m in T:                                             # besetzte Rezeptoren leuchten
        k=belegt(m,t)
        if k>0:
            (x,y),ti=bild((NX-.04,m['rez'][0],m['rez'][1])); s=slice(int(y)-70,int(y)+70),slice(int(x)-80,int(x)+80); q=(PY[s]-max(m['rez'][0],0)-(.03 if m['rez'][0]<.05 else 0))**2+(PZ[s]-m['rez'][1])**2
            w=(gaussian_filter(((q<.055**2)&(PX[s]>NX-.10)&(PX[s]<NX-.002)).astype(np.float32),1)*k)[...,None]; I[s]=I[s]*(1-w*.62)+np.array([150,240,205],np.float32)*w*.62*(.45+.55*I[s].max(-1,keepdims=True)/200)
    if 8.5<t<12.6:                                          # neues Signal
        f=NX+(3.4)*np.clip((t-9.0)/2.6,0,1)**1.2; g=np.exp(-((PX-f)/.34)**2)+.45*np.exp(-np.clip(f-PX,0,None)/.6)*(PX<f); leuchten(I,(g*ZELLE*1.25*float(gl(t,8.5,9.2)*(1-gl(t,11.4,12.6)))).astype(np.float32),(1,.74,.2))
    for b in range(NB): leg_blase(I,b,t)
    L=[(*teil(m,t),m) for m in T]; L.sort(key=lambda a:-((a[0]-KO)@v))
    for P,test,m in L: (x,y),ti=bild(P); kugel(I,TIEF,BOS,x,y,.0175*F/ti,ti-.012,test,1.06)
    X,Y,b,h=fenster(t); return Image.fromarray(np.clip(I,0,255).astype('uint8')).resize((AW,AH),Image.LANCZOS,box=(X,Y,X+b,Y+h))
if __name__=='__main__':
    ids=[int(a) for a in sys.argv[3].split(',')] if len(sys.argv)>3 else range(int(sys.argv[1]),min(int(sys.argv[2]),int(DAUER*FPS)))
    for i in ids: mach(i).save(O+f'b/{i:04d}.png',compress_level=1)
