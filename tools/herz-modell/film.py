"""Film zusammensetzen: python3 film.py [Bilder ...] (ohne Angabe: ganzer Film)"""
import numpy as np,cv2,sys,subprocess,numba as nb
from feld import *; from takt import *; from klappen import Segel; import lad
W,H=1440,810; S_=5.0
def px(u,v): return W/2+np.asarray(u)*S_, H/2-(np.asarray(v)-10)*S_
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
hg=np.array((236,232,228),np.float32)*(1.0-.10*np.clip(((xx-720)/1000)**2+((yy-380)/620)**2,0,1.4))[...,None]   # BGR, heller Grund
def lies(p):
    a=cv2.imread(p,-1).astype(np.float32); a[...,:3]*=a[...,3:]/255; return a
def auf(b,l): return b*(1-l[...,3:]/255)+l[...,:3]
# ---- Blutzellen: Scheiben mit Delle, in vielen Lagen vorgerechnet
def zelle(neig,g=44):
    y,x=np.mgrid[0:g,0:g]; x=(x+.5)/g*2.3-1.15; y=(y+.5)/g*2.3-1.15; n=np.array((np.sin(neig),0,np.cos(neig))); e1=np.array((np.cos(neig),0,-np.sin(neig))); e2=np.array((0,1.,0)); z=np.full(x.shape,1.3); tr=np.zeros(x.shape,bool)
    def f(px_,py,pz):
        h=px_*n[0]+pz*n[2]; a=px_*e1[0]+pz*e1[2]; r2=a*a+py*py; d=np.sqrt(np.clip(1-r2,0,1))*(.13+.62*r2-.32*r2*r2); return np.abs(h)-d+np.where(r2>1,np.sqrt(r2)-1,0)
    for _ in range(90):
        d=f(x,y,z); tr|=(d<.012); z=np.where(tr|(z<-1.3),z,z-np.clip(d,.01,.2)*.5)
    e=.02; N=np.stack([f(x+e,y,z)-f(x-e,y,z),f(x,y+e,z)-f(x,y-e,z),f(x,y,z+e)-f(x,y,z-e)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True)+1e-9
    L=np.array((-.45,-.6,.66)); di=np.clip(N@L,0,1); hh=L+np.array((0,0,1.)); hh/=np.linalg.norm(hh); sp=np.clip(N@hh,0,1)**38; ra=(1-np.clip(N[...,2],0,1))**2.5; return np.dstack([.42+.62*di,.55*sp+.16*ra,cv2.GaussianBlur(tr.astype(np.float32),(0,0),.8)*1.]).astype(np.float32)
NEI=16; SP=np.stack([zelle(k/(NEI-1)*1.5) for k in range(NEI)])
@nb.njit(cache=True)
def male(B,M,SP,X,Y,R,NE,DR,FA,AL,VO):
    g=SP.shape[1]; H,W=B.shape[:2]
    for i in range(len(X)):
        r=R[i]*1.15; c,s=np.cos(DR[i]),np.sin(DR[i]); sh=r*.16
        for y in range(max(0,int(Y[i]-r-2)),min(H,int(Y[i]+r+4))):
            for x in range(max(0,int(X[i]-r-2)),min(W,int(X[i]+r+4))):
                m=1. if VO[i] else 1-M[y,x]
                if m<=0: continue
                for schatten in (1,0):
                    dx=(x-X[i]-sh*schatten)/r; dy=(y-Y[i]-1.6*sh*schatten)/r; u=((c*dx+s*dy)+1)/2*g-.5; v=((-s*dx+c*dy)+1)/2*g-.5
                    if u<0 or v<0 or u>=g-1 or v>=g-1: continue
                    iu,iv=int(u),int(v); fu,fv=u-iu,v-iv; T=SP[NE[i]]
                    a=((T[iv,iu,2]*(1-fu)+T[iv,iu+1,2]*fu)*(1-fv)+(T[iv+1,iu,2]*(1-fu)+T[iv+1,iu+1,2]*fu)*fv)*m*AL[i]
                    if a<=0: continue
                    if schatten: a*=.28; 
                    di=(T[iv,iu,0]*(1-fu)+T[iv,iu+1,0]*fu)*(1-fv)+(T[iv+1,iu,0]*(1-fu)+T[iv+1,iu+1,0]*fu)*fv; sp=(T[iv,iu,1]*(1-fu)+T[iv,iu+1,1]*fu)*(1-fv)+(T[iv+1,iu,1]*(1-fu)+T[iv+1,iu+1,1]*fu)*fv
                    for k in range(3):
                        q=B[y,x,k]*.25 if schatten else min(255.,FA[i,k]*di+190*sp); B[y,x,k]=B[y,x,k]*(1-a)+q*a
# ---- Wege der Blutzellen, Zeit in Herzschlaegen
rng=np.random.default_rng(11); NZ=170
def blob(c,r,n,win=0):
    a=rng.uniform(0,2*np.pi,n); q=np.sqrt(rng.uniform(0,1,n)); x,y=q*np.cos(a)*r[0],q*np.sin(a)*r[1]; return np.stack([c[0]+x*np.cos(win)-y*np.sin(win),c[1]+x*np.sin(win)+y*np.cos(win)],-1)
def nah(p,s,n): return np.array(p)+rng.normal(0,1,(n,2)).clip(-1.6,1.6)*np.array(s)
def wege():
    A=[]
    def bau(zeiten,punkte,farbe,frei_ab,frei_bis,tief): A.append((np.stack(zeiten,1),np.stack(punkte,1),farbe,frei_ab,frei_bis,tief))
    n=NZ; j=lambda a,b:rng.uniform(a,b,n)
    oben=rng.random(n)<.45
    # rechts (blau): Hohlvene, Vorhof, Segelklappe, Kammer, Taschenklappe, Lungenarterie
    t1=j(.15,1.0); start=np.where(oben[:,None],nah((-40,92),(4,0),n),nah((-31,-3),(3,3),n)); zwi=np.where(oben[:,None],nah((-37,46),(3.2,2),n),start+rng.normal(0,.8,(n,2)))
    ra=blob((-32,11),(15,23),n,.15); fru=rng.random(n)<.72; tk=np.where(fru,1+np.sort(j(.62,.85))[rng.permutation(n)],2+j(.02,.13)); kl=nah((-23,-17),(4.5,2.2),n); rv=blob((-13,-39),(9.5,19),n,.75); te=np.maximum(2+j(.245,.50),tk+.30); aus1=nah((-3,2),(2.6,2),n); kla=nah((-1,21),(3.6,1.5),n); li=rng.random(n)<.75
    b1=nah((1,45),(3.8,2),n); b2=np.where(li[:,None],nah((26,64),(2,3.4),n),nah((-15,60),(2,3),n)); b3=np.where(li[:,None],nah((44,66),(1,3.2),n),nah((-36,58),(1,3),n))
    bau([t1-.75,t1-.3,t1+.15,tk-.13,tk,tk+.16,te-.10,te-.04,te,te+.10,te+.28,te+.75],[start,zwi,ra,ra*.45+kl*.55+rng.normal(0,1,(n,2)),kl,rv,rv*.55+np.array((-4,-20))*.45,aus1,kla,b1,b2,b3],0,te-.10,np.where(oben,t1-.22,-9),1)
    # links (rot): Lungenvene, Vorhof, Segelklappe, Kammer, Taschenklappe, Aorta
    t1=j(.15,1.0); start=np.where((rng.random(n)<.6)[:,None],nah((15,46),(1.6,1.6),n),nah((3,45),(2,2),n)); la=blob((9,38),(8,11),n); fru=rng.random(n)<.72; tk=np.where(fru,1+j(.62,.85),2+j(.02,.13)); kl=nah((20,14),(2.6,2),n); lv=blob((26,-11),(11.5,24),n,.38); te=np.maximum(2+j(.245,.50),tk+.30); aus1=nah((4.5,8),(1.4,1.6),n); kla=nah((-6,21),(3,1.4),n); b1=nah((-19,42),(4,2),n); b2=nah((-13,70),(4,2.5),n); b3=nah((8,87),(3,3),n); b4=nah((15,62),(2.5,2),n)
    bau([t1-.5,t1-.35,t1+.1,tk-.13,tk,tk+.16,te-.10,te-.04,te,te+.10,te+.26,te+.62,te+1.05],[start,start+rng.normal(0,.6,(n,2)),la,la*.45+np.array((16,25))*.55+rng.normal(0,.8,(n,2)),kl,lv,lv*.45+np.array((9,0))*.55,aus1,kla,b1,b2,b3,b4],1,te+.0,-9+0*te,0)
    # ein Teil des Blutes bleibt bei jedem Schlag in der Kammer
    for c,r,w,fa in(((-14,-41),(8,14),.75,0),((27,-13),(8,17),.38,1)):
        q=blob(c,r,55,w); o=np.zeros(55); bau([o,o+.5,o+1.],[q,q,q],fa,o+99,o-99,0)
    return A
WG=wege()
from scipy.interpolate import PchipInterpolator as PI
IPS=[[(PI(z[i],p[i,:,0]),PI(z[i],p[i,:,1])) for i in range(len(z))] for z,p,*_ in WG]; ZUF=[dict(ph=rng.uniform(0,6.28,(NZ,3)),dr=rng.uniform(-1,1,NZ)*(len(_[0])==NZ),r=rng.uniform(1.45,1.85,NZ)) for _ in WG]
def zellen(b):
    """b: Zeit in Herzschlaegen; liefert je Seite Lage, Groesse, Drehung ..."""
    R=[]
    for (z,p,fa,ab,bis,tief),ip,zu in zip(WG,IPS,ZUF):
        L=[]
        for v in range(-1,5):   # Zellen frueherer und spaeterer Herzschlaege
            t=(b%1)+v
            for i in range(len(z)):
                if t<z[i,0] or t>z[i,-1]: continue
                f=min((t-z[i,0])/.12,(z[i,-1]-t)/.12,1) if len(z)==NZ else 1.; x,y=float(ip[i][0](t)),float(ip[i][1](t)); f2=zu['ph'][i]; ruh=1.0; q=2*np.pi*t
                x+=ruh*np.sin(q+f2[0])+.5*np.sin(2*q+f2[1]); y+=ruh*np.cos(q+f2[1])+.5*np.sin(2*q+f2[2]); L.append((x,y,zu['r'][i],f2[2]+zu['dr'][i]*q*1.0,f2[0]+q*(1 if zu['dr'][i]>0 else -1),f,t>ab[i] or t<bis[i],fa))
        R.append(np.array(L,float).reshape(-1,8))
    return R
# ---- Schnittflaeche als Maske, damit Zellen nicht ueber die Wand laufen
D=lad.lade(); TRI=Segel(D['tricuspid_valve'].vertices,(-10,4),(-45,-27),(.66,-.745),(-27,-11,-12),4.); MIT=Segel(D['mitral_valve'].vertices,(2,24),(29,20),(-.15,-.99),(20,21,-11),3.)
z=np.load('kappe.npz'); T,GU,GV=z['T'],z['u'],z['v']; TEI=[]
for mask,s in((np.isin(T,(1,2,3,4,5,8)),None),(T==7,TRI),(T==6,MIT)):
    a,b=np.nonzero(mask); TEI.append((xyz(GU[b],GV[a],hoehe(GU[b],GV[a])),s))
def maske(A,K,ZU,TA):
    m=np.zeros((H,W),np.uint8)
    for p,s in TEI:
        q=p if s is None else s.zu(p,ZU); a,b,_=uvw(bewege(q,A,K)); x,y=px(a,b); x,y=np.round(x).astype(int),np.round(y).astype(int); g=(x>=0)&(y>=0)&(x<W)&(y<H); m[y[g],x[g]]=255
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); return cv2.GaussianBlur(m,(0,0),.8).astype(np.float32)/255
def schiebe(M):   # Zellen weich von der Wand wegdruecken
    d=cv2.distanceTransform((M<.5).astype(np.uint8),cv2.DIST_L2,5); d=cv2.GaussianBlur(d,(0,0),2); return d,cv2.Sobel(d,cv2.CV_32F,1,0)/8,cv2.Sobel(d,cv2.CV_32F,0,1)/8
LI=[(i,t) for i,t in liste()]; ID=[i for i,_ in LI]; _c={}
def platte(p):
    i=(p%1)*N; k=max(j for j in range(len(ID)) if ID[j]<=i); k2=(k+1)%len(ID); i2=ID[k2] if k2 else N
    def g(j):
        if j not in _c:
            if len(_c)>6: _c.pop(next(iter(_c)))
            _c[j]=lies('pl/%03d.png'%ID[j])
        return _c[j]
    f=(i-ID[k])/(i2-ID[k]); return g(k) if f<.02 else g(k)*(1-f)+g(k2)*f
GL=None
def glas(A,K,TA):
    global GL
    if GL is None: GL=[lies(f'gl/{x}.png') for x in('0','.33','.67','1')]
    x=TA*3; k=min(int(x),2); g=GL[k] if x==k else GL[k]*(1-(x-k))+GL[k+1]*(x-k)
    if K<.004: return g
    s=6; u=(xx[::s,::s]-W/2)/S_; v=10-(yy[::s,::s]-H/2)/S_; a,b,_=uvw(bewege(xyz(u,v,0*u+12.),0,K)); X,Y=px(a,b); du=cv2.resize((X-xx[::s,::s]).astype(np.float32),(W,H)); dv=cv2.resize((Y-yy[::s,::s]).astype(np.float32),(W,H)); return cv2.remap(g,xx-du,yy-dv,1,borderMode=cv2.BORDER_CONSTANT)
FARB=np.array([(196,98,52),(52,46,244)],float)   # BGR: blau, rot
def innen(b,p=None,ganz=1.):
    """Herz von innen zur Zeit b (in Herzschlaegen)"""
    A,K,ZU,TA=takt(b); B=auf(hg,platte(b)).astype(np.float32); M=maske(A,K,ZU,TA); dd,gx,gy=schiebe(M); R=zellen(b)
    for q in (np.vstack([R[3],R[1]]),np.vstack([R[2],R[0]])):
        a,b_,_=uvw(bewege(xyz(q[:,0],q[:,1],hoehe(q[:,0],q[:,1])),A,K)); X,Y=px(a,b_); r=q[:,2]*S_*(.55+.45*q[:,5]); vo=q[:,6]>0
        for _ in range(3):
            iy,ix=np.clip(Y.astype(int),0,H-1),np.clip(X.astype(int),0,W-1); fehl=np.clip(r*.75-dd[iy,ix],0,6)*(~vo); X=X+gx[iy,ix]*fehl; Y=Y+gy[iy,ix]*fehl
        nei=np.abs((q[:,3]/np.pi)%2-1)*(NEI-1); o=np.argsort(r); male(B,M,SP,X[o],Y[o],r[o],nei.astype(np.int64)[o],q[o,4],FARB[q[o,7].astype(int)],(q[:,5]*ganz)[o],vo[o])
    return auf(B,glas(A,K,TA))
AU={}
def aussen(b,zoom=1.):
    """Herz von aussen. Die Bilder zeigen 1,25-mal so viel wie das Filmbild (1800x1012); zoom 0,8 = alles, 1 = genau passend zum Schnitt."""
    def au(k):
        if k not in AU: AU[k]=lies('au3/%03d.png'%(k%12*16))
        return AU[k]
    x=(b%1)*12; k=int(x); g=au(k)*(1-x+k)+au(k+1)*(x-k); h,w=g.shape[:2]
    return auf(hg,cv2.warpAffine(g,np.float32([[zoom,0,W/2-zoom*w/2],[0,zoom,H/2-zoom*h/2]]),(W,H),flags=cv2.INTER_AREA if zoom<1 else cv2.INTER_LINEAR))
FPS=24; T1,T2=80,118; T2b=T2+15*24; T3=T2b+8*24; T4=T3+100   # aussen, oeffnen, Zeitlupe mit Erklaerung, Zeitlupe mit Weg, echtes Tempo
_ph=PI([0,3,5.5,9.5,11.5,15],[0,.145,.232,.53,.60,1])   # die wichtigen Stellen laufen langsamer
def bild(n):
    if n<T1: q=np.clip((n-14)/(T1-16),0,1); return aussen(n/20.,.8+.2*q*q*(3-2*q))
    if n<T2:   # Vorderseite verblasst von links nach rechts
        f=(n-T1)/(T2-T1); a=aussen(0); c=innen(.86+.14*f); g=np.clip((f*1.35-(xx-380)/760)/.3,0,1)[...,None]; g=g*g*(3-2*g); return a*(1-g)+c*g
    if n<T2b: return innen(float(_ph((n-T2)/24)))
    if n<T3: return innen((n-T2b)/192)
    return innen(min((n-T3)/20.,4.86))
def einbild(n): return np.clip(bild(n),0,255).astype(np.uint8)
if __name__=='__main__':
    import multiprocessing as mp
    if len(sys.argv)>1:
        for n in map(int,sys.argv[1:]): cv2.imwrite(f'f{n}.png',einbild(n))
    else:
        cv2.setNumThreads(1); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1440x810','-r','24','-i','-','-c:v','libx264','-preset','slow','-crf','25','-g','16','-pix_fmt','yuv420p','-movflags','+faststart','film-herz.mp4'],stdin=subprocess.PIPE)
        with mp.Pool(4) as q:
            for b in q.imap(einbild,range(T4),chunksize=8): p.stdin.write(b.tobytes())
        p.stdin.close(); p.wait(); print(T4/24)
