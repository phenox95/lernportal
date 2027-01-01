"""Film „Insulin öffnet die Zelle für Zucker“. Jede Kugel ist ein Atom an der gemessenen Stelle (Eiweiße) oder ein Teil eines Fettmoleküls (Zellhaut).
python3 film.py ORDNER VON BIS SCHRITT [BREITE]"""
import sys,os,math,numpy as np,contourpy
sys.path.insert(0,os.environ.get('KUGELN','/home/user/lp-zucker/tools/film-wald-atom')); import membran as M
from scipy.spatial.transform import Rotation as Rt, Slerp
from scipy.ndimage import gaussian_filter1d
hier=os.path.dirname(os.path.abspath(__file__)); T=np.load(os.environ.get('TEILE',hier+'/teile.npz')); K=2; FPS=24; DAUER=32.; NB=int(DAUER*FPS)
def st(a,b,t): t=min(max((t-a)/(b-a),0),1); return t*t*(3-2*t)
def auf(t): return st(7.2,8.8,t)-st(25.0,26.4,t)              # Rezeptor zusammengeklappt
def an(t): return st(8.6,9.4,t)-st(25.6,26.6,t)               # innere Teile angeschaltet
def verschm(t): return max(0,min(1,(t-13.6)/3.4))-max(0,min(1,(t-26.4)/3.0))   # 0 Bläschen zu, 1 flach
# --- Zellhaut mit Bläschen: Drehkörper um die Achse durch (XV,ZV)
XV,ZV,RV=330.,150.,215.; RA=1500.; G=6.8
rg=np.random.default_rng(3)
gr=np.arange(-8,RA,8.); gy=np.arange(-760,140,8.); GR,GY=np.meshgrid(gr,gy)
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def mitte_y(t):
    if t<26.4: ruhe=-RV-330+290*st(10.4,13.6,t); v=verschm(t)
    else: v=verschm(t); ruhe=-RV-40-290*st(29.4,31.6,t)
    return ruhe+v*(2*RV+46)*1. if v>0 else ruhe
def feld(t):
    """negativ: im Zellsaft"""
    yc=mitte_y(t); v=verschm(t); eb=GY; ku=np.hypot(GR,GY-yc)-RV
    if v<=0: return None,yc
    return smin(-eb,ku,10+70*min(1,v*5)*(1-v)+1),yc
def profile(t):
    """Linien (r,y) mit Normalen nach außen (Blutseite); erste Linie: Zellhaut, vom Rand gezählt"""
    F,yc=feld(t); L=[]
    if F is None:
        L.append((np.stack([np.arange(RA,0,-2.),np.zeros(int(RA/2))],1),False)); w=np.linspace(0,math.pi,int(math.pi*RV/2)); L.append((np.stack([RV*np.sin(w),yc+RV*np.cos(w)],1),True))
    else:
        for l in contourpy.contour_generator(gr,gy,F).lines(0.):
            if len(l)<10: continue
            l=l[l[:,0]>=0]
            if l[0,0]<l[-1,0]: l=l[::-1]
            L.append((l,False))
        L=[max(L,key=lambda a:len(a[0]))]
    A=[]
    for l,bl in L:
        s=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(l,axis=0).T))]); S=np.arange(0,s[-1],G); r,y=np.interp(S,s,l[:,0]),np.interp(S,s,l[:,1])
        if not bl and F is not None: r,y=gaussian_filter1d(r,2.,mode='nearest'),gaussian_filter1d(y,2.,mode='nearest')
        tr,ty=np.gradient(r),np.gradient(y); le=np.hypot(tr,ty)+1e-6; nr,ny=ty/le,-tr/le     # läuft nach innen: außen ist oben
        if bl: nr,ny=-np.sin(S/RV),-np.cos(S/RV)
        A.append((S,r,y,nr,ny,bl))
    return A
NM=int(2*RA+800)//int(G)+80; NW=int(2*math.pi*RA/G); HA=np.random.default_rng(5).random((420,NW)).astype('f'); HB=np.random.default_rng(6).random((420,NW)).astype('f')
KOPF=np.array([(.70,.66,.70),(.77,.71,.66),(.66,.68,.75)],'f')
def haut(P,ad,t,WEG):
    for S,r,y,nr,ny,bl in P:
        n=len(S); of=0 if not bl else 210; p=2*math.pi*np.maximum(r,1)/(NW*G); a,b=np.nonzero(HA[of:of+n]<p[:,None]); ph=(b+HB[of+a,b])*2*math.pi/NW; q=HB[of+a,(b*7)%NW]; rr=r[a]+(q-.5)*G; c,s=np.cos(ph),np.sin(ph); x,z=XV+rr*c,ZV+rr*s; g=(z>-2)&(z<520)&(np.abs(x)<900); a,x,z,c,s,q=a[g],x[g],z[g],c[g],s[g],q[g]
        if len(WEG):
            Q=np.stack([x,y[a],z],1); o=np.ones(len(x),bool)
            for c0,ra,vo in WEG:
                D_=Q-c0
                if vo: D_[:,2]=np.maximum(D_[:,2],0)
                o&=(D_**2).sum(1)>ra*ra
            a,x,z,c,s,q=a[o],x[o],z[o],c[o],s[o],q[o]
        w=3*np.sin(x/37+t*1.3)+2.4*np.sin(z/29-t*1.1); N=np.stack([nr[a]*c,ny[a],nr[a]*s],1); X=np.stack([x,y[a],z],1); f=KOPF[(q*3).astype(int)%3]*(1+.12*(q[:,None]*7%1-.5))
        ad(X+N*(19+w)[:,None],f,4.7,4); ad(X+N*(-19+w)[:,None],f*.93,4.7,5)
        v=z<34; Xv,Nv,wv=X[v],N[v],w[v]
        for h in (13.5,9.5,5.5,1.8,-1.8,-5.5,-9.5,-13.5): ad(Xv+Nv*(h+wv)[:,None]+np.stack([1.6*np.sin(h*1.3+q[v]*40),0*wv,1.6*np.cos(h+q[v]*30)],1),np.array((.90,.80,.55),'f')*(1+.07*(q[v][:,None]-.5)),2.7,6 if h>0 else 7)
def basis(n,d):
    n=n/np.linalg.norm(n); h=np.array([0,0,1.]) if abs(n[2])<.9 else np.array([1.,0,0]); a=np.cross(h,n); a/=np.linalg.norm(a); b=np.cross(n,a); x=a*math.cos(d)+b*math.sin(d); return np.stack([x,n,np.cross(x,n)])      # Zeilen: x, y(=Normale), z
# --- Tore: Lage auf dem Bläschen (Anteil vom Boden) und am Ende (Abstand von der Achse)
TORE=[(.50,math.hypot(150,126),math.atan2(-126,-150)),(.66,math.hypot(150,126),math.atan2(-126,150)),(.36,126,-math.pi/2),(.60,250,.15),(.80,330,.75),(.34,120,1.9),(.86,330,2.35),(.66,215,2.9),(.24,28,4.1)]
TOR,TN=T['tor'],T['torN']; TX=-0.
def torlage(P,j,t):
    an_,rf,ph=TORE[j]; v=verschm(t); S,r,y,nr,ny,bl=P[-1]; 
    d0=an_*math.pi*RV; d=d0*(1-st(0,1,v))+rf*st(0,1,v); s=S[-1]-d; i=lambda a:np.interp(s,S,a); c,q=math.cos(ph),math.sin(ph); R=i(r); X=np.array([XV+R*c,i(y),ZV+R*q]); X[2]=max(X[2],24.); n=np.array([i(nr)*c,i(ny),i(nr)*q]); 
    if j<3: a=np.array([1.,0,0]); a-=n*(a@n); a=np.array([0,1.,0])-n*n[1] if np.linalg.norm(a)<.3 else a; a/=np.linalg.norm(a); return X,np.stack([a,n,np.cross(a,n)])
    return X,basis(n,ph*3+j)
DUR=1.15; TAKT=2.1
EREIG=sorted((16.9+TAKT*k+(j*.77)%TAKT,j) for j in range(9) for k in range(4) if 16.9+TAKT*k+(j*.77)%TAKT<25.2)
def kipp(j,t):
    """-1: außen offen, 1: innen offen"""
    w=-1.
    for te,jj in EREIG:
        if jj==j and te-.2<t<te+DUR+.7: w=max(w,-1+2*(st(te+.25,te+.75,t)-st(te+DUR+.1,te+DUR+.6,t)))
    return w
GRUEN=(np.array((.16,.52,.40),'f'),np.array((.27,.62,.46),'f'))
def tore(P,ad,t):
    L=[]
    for j in range(len(TORE)):
        X,B=torlage(P,j,t); k=kipp(j,t); vorn=X[2]<150; q=[]
        for h in (0,1):
            m=TN==h; w=math.radians(8.5)*(k)*(1 if h else -1); c,s=math.cos(w),math.sin(w); p=TOR[m]*1.0; p=np.stack([p[:,0]*c-p[:,1]*s,p[:,0]*s+p[:,1]*c,p[:,2]],1)+np.array([(3.2 if h else -3.2),0,0]); p=p@B+X; p=p[p[:,2]>X[2]+1] if j<3 else p; ad(p,GRUEN[h]*(1.12 if j<3 else 1),2.15,1000+j*2+h)
        L.append((X,B))
    return L
# --- Insulin-Rezeptor
XR,ZR=-300.,95.; LILA=(np.array((.42,.36,.66),'f'),np.array((.55,.48,.76),'f')); OR=np.array((.93,.58,.08),'f'); DY=34.
def mischR(Ra,e): return Slerp([0,1],Rt.from_matrix(np.stack([Ra,np.eye(3)])))(e).as_matrix()
DREH=Rt.from_euler('y',22,degrees=True).as_matrix()
def rezeptor(ad,t):
    e=auf(t); FU=[]
    for k in (0,1):
        X,g=T[f'rez{k}'],T[f'dom{k}']; Y=np.empty_like(X)
        for i in range(6):
            m=g==i; c=X[m].mean(0); R0,t0=T[f'R{k}'][i],T[f't{k}'][i]; c0=c@R0+t0; Y[m]=(X[m]-c)@mischR(R0,e)+c0*(1-e)+c*e
        fu=Y[g==5]; fu=fu[fu[:,1]<fu[:,1].min()+14].mean(0); Y=Y+[0,DY,0]; ad(Y@DREH+[XR,0,ZR],LILA[k],2.15,2000+k); FU.append(fu)
        ff=np.array([fu[0],0,fu[2]]); ad((T['helix']+ff)@DREH+[XR,0,ZR],LILA[k],2.3,2000+k)
        kn=T['kin']@Rt.from_euler('yxz',[0 if k else 180,0,20*(1-e)*(1 if k else -1)],degrees=True).as_matrix(); q=an(t); z=ff*[1.0,1,1]+[np.sign(ff[0])*(16-4*e),-62,0]; col=LILA[k]*(1-q)+np.array((.98,.80,.16),'f')*q; ad((kn+z)@DREH+[XR,0,ZR],col,2.2,2010+k)
        s=np.linspace(0,1,12)[:,None]; ad(((ff+[0,-17,0])*(1-s)+(z+[0,18,0])*s)@DREH+[XR,0,ZR],LILA[k],3.2,2000+k)
def bahn(seed,n,sig,am): a=gaussian_filter1d(np.random.default_rng(seed).normal(size=(n,NB+80,3)),sig,axis=1); return (a/a.std()*am).astype('f')
# Insulin
INS=[T[f'ins{i}'] for i in range(4)]; NI=9; IB=bahn(8,NI,34,70); ID=[Rt.from_rotvec(gaussian_filter1d(np.random.default_rng(90+i).normal(size=(NB+80,3)),30,axis=0)*26) for i in range(NI)]
IS=np.array([[-520,330,60],[-60,400,120],[-250,300,30],[120,300,200],[-640,220,240],[330,360,150],[560,250,90],[-420,440,300],[60,190,40]],float)
def insulin(ad,t,f):
    for i in range(NI):
        nr=i%2; Z=INS[nr]; m0=Z.mean(0); zt,rt=6.0+.9*i,None; an_=st(4.0,5.2,t)-(st(27,29,t) if i>1 else 0)
        frei=IS[i]+IB[i,f]+np.array([0,420*(1-st(2.6,5.4,t)),0]); weg=st(25.2,28.5,t); frei=frei+np.array([-60*weg,420*weg,0]); frei[1]=max(frei[1],70)
        R=ID[i][f].as_matrix(); 
        if i<2:
            e=st(5.0+.9*i,6.4+.8*i,t)*(1-st(24.7,25.9,t)); ziel=(m0+[0,DY,0])@DREH+[XR,0,ZR]; bog=math.sin(math.pi*e)*np.array([(-1 if nr else 1)*60,20,-60 if nr==0 else 60]); X=frei*(1-e)+ziel*e+bog; Rm=Slerp([0,1],Rt.from_matrix(np.stack([R,DREH])))(e).as_matrix()
        else: X,Rm=frei,R
        ad((Z-m0)@Rm+X,OR,2.3,3000+i)
# Traubenzucker, 1,5-fach vergrößert
GX=T['glc']-T['glc'].mean(0); GE=T['glcE']; GF=np.array([(.98,.62,.60) if e=='O' else (.93,.80,.80) if e=='H' else (.82,.10,.26) for e in GE],'f'); GRa=np.array([1.75 if e=='O' else 1.15 if e=='H' else 1.95 for e in GE],'f')*1.5; GX=GX*1.5
NG=130; r=np.random.default_rng(21); GS=np.stack([r.uniform(-760,760,NG),r.uniform(60,520,NG),r.uniform(10,400,NG)],1); GB=bahn(22,NG,15,42); GO=[Rt.from_rotvec(gaussian_filter1d(np.random.default_rng(500+i).normal(size=(NB+80,3)),14,axis=0)*20) for i in range(NG)]
def zuordnen():
    """jedem Durchgang ein Zuckermolekül in der Nähe geben"""
    fr=set(range(NG)); Z={}
    for te,j in EREIG:
        x=np.array([XV+TORE[j][1]*math.cos(TORE[j][2]),60,ZV+TORE[j][1]*math.sin(TORE[j][2])]); i=min(fr,key=lambda i:np.linalg.norm((GS[i]-x)*[1,.7,.6])); fr.remove(i); Z[i]=(te,j)
    return Z
ZU=zuordnen(); IB2=bahn(23,NG,20,38)
def zucker(ad,t,f,TL):
    for i in range(NG):
        X=GS[i]+GB[i,f]; X[1]=abs(X[1]-48)+48; X[2]=abs(X[2]-8)+8
        rez=X-[XR,0,ZR]; 
        if abs(rez[0])<80 and X[1]<215 and abs(rez[2])<80: X[2]=ZR+ (95 if rez[2]>=0 else -88)
        if i in ZU and t>ZU[i][0]-1.5:
            te,j=ZU[i]; O,B=TL[j]; oben,mi,unt=O+B[1]*44,O,O-B[1]*46
            if t<te: e=st(te-1.5,te,t); X=X*(1-e)+oben*e
            elif t<te+.5: X=oben+(mi-oben)*st(te,te+.45,t)
            elif t<te+DUR: X=mi+(unt-mi)*st(te+.55,te+DUR,t)
            else: d=t-te-DUR; z=GS[i]; X=unt+np.array([(z[0]-XV)*.55*(1-math.exp(-d/3.5)),-(60+z[1]*.75)*(1-math.exp(-d/2.4)),(z[2]-150)*.4*(1-math.exp(-d/3))])+(IB2[i,f]-IB2[i,min(NB,int((te+DUR)*24))])*min(1,d); X[2]=max(X[2],6)
        ad(GX@GO[i][f].as_matrix()+X,GF,GRa,5000+i)
# Zellsaft: blasse Eiweiße im Hintergrund
rh=np.random.default_rng(31); nz=2300; ZO=np.stack([rh.uniform(-950,950,nz),-60-rh.random(nz)*620,120+rh.random(nz)**.8*420],1); ZG=rh.uniform(13,29,nz); ZC=np.array([(.90,.89,.86),(.86,.875,.88),(.90,.87,.835),(.865,.89,.845)],'f')[rh.integers(0,4,nz)]; KU=110; kv=rh.normal(size=(nz,KU,3)); kv/=np.linalg.norm(kv,axis=2)[...,None]; kv*=rh.random((nz,KU,1))**.35; zp=rh.uniform(0,6.28,(nz,3))
def zellsaft(ad,P,t):
    X=ZO+np.sin(zp+t*1.4)*6; yc=mitte_y(t); d=np.hypot(np.hypot(X[:,0]-XV,X[:,1]-yc),X[:,2]-ZV); v=verschm(t); ok=(d>RV+30+ZG)&((np.abs(X[:,0]-XR)>95)|(X[:,1]<-125)|(X[:,2]>200)); 
    X,g,c,nr=X[ok],ZG[ok],ZC[ok],np.arange(nz)[ok]; ad((X[:,None]+kv[ok]*g[:,None,None]).reshape(-1,3).astype('f'),np.repeat(c,KU,0),np.repeat(g*.27,KU).astype('f'),np.repeat(nr,KU).astype('i4')+10000)
SIG=[(9.2+.16*i,rh.uniform(-1,1,3)) for i in range(16)]
def signal(ad,t):
    k=np.random.default_rng(1).normal(size=(60,3)); k/=np.linalg.norm(k,axis=1)[:,None]
    for i,(ts,o) in enumerate(SIG):
        e=(t-ts)/2.0
        if 0<e<1: yb=mitte_y(t)+RV*.35; a=np.array([XR+30,-85,ZR-40]); b=np.array([XV-RV*.93-10,yb,40]); X=a+(b-a)*st(0,1,e)+np.array([0,-120*math.sin(math.pi*e),0])+o*[14,30,20]; gr=min(1,e*6,(1-e)*6); ad(k*7.5*gr+X,np.array((.99,.80,.10),'f'),3.2*gr,8000+i)
KAM=[(0,(0,20,1240)),(3.6,(0,20,1240)),(5.6,(-285,90,560)),(9.0,(-285,60,560)),(11.0,(20,-110,1200)),(16.0,(110,-60,1120)),(18.2,(315,-15,440)),(23.4,(335,-20,420)),(25.4,(0,-20,1240)),(32,(0,-20,1240))]
def kamera(t):
    ts=[k[0] for k in KAM]; i=max(0,min(len(KAM)-2,int(np.searchsorted(ts,t,'right'))-1)); a,b=KAM[i],KAM[i+1]; e=st(a[0],b[0],t); x,y,w=[p+(q-p)*e for p,q in zip(a[1],b[1])]; return x,y,math.exp(math.log(a[1][2])+(math.log(b[1][2])-math.log(a[1][2]))*e)
NEIG=math.radians(13); NM_=np.array([[1,0,0],[0,math.cos(NEIG),-math.sin(NEIG)],[0,math.sin(NEIG),math.cos(NEIG)]],'f')   # hinten höher
def ort(p,t,W=1440,H=810):
    """Bildort eines Punktes, für die Namen"""
    x,y,br=kamera(t); q=np.asarray(p,float)@NM_; D=br*1.7; s=W/br*D/(D+q[2]); return W/2+(q[0]-x)*s,H/2-(q[1]-y)*s
def bild(f,W=1440):
    t=f/FPS; H=W*9//16; xs,fs,rs,ns=[],[],[],[]
    def ad(p,c,r_,n): xs.append(p.astype('f')); fs.append(np.broadcast_to(c,p.shape).astype('f')); rs.append(np.full(len(p),r_,'f') if np.isscalar(r_) else r_); ns.append(np.full(len(p),n,'i4') if np.isscalar(n) else n)
    P=profile(t); zellsaft(ad,P,t); hinten=[np.ascontiguousarray(np.concatenate(a)) for a in (xs,fs,rs,ns)]; [a.clear() for a in (xs,fs,rs,ns)]; TL=tore(P,ad,t); haut(P,ad,t,[(O,27.,j<3) for j,(O,_) in enumerate(TL)]); rezeptor(ad,t); insulin(ad,t,f); zucker(ad,t,f,TL); signal(ad,t)
    X,F,R,N=[np.ascontiguousarray(np.concatenate(a)) for a in (xs,fs,rs,ns)]; X=np.ascontiguousarray((X@NM_).astype('f')); x,y,br=kamera(t); m=np.array([x,y,0.],'f'); w,h=W*K,H*K
    XH=np.ascontiguousarray((hinten[0]@NM_).astype('f')); b=np.tile(M.PAPIER,(h,w,1)).astype('f'); ti=np.full((h,w),1e4,'f'); tn=np.zeros((h,w),'i4'); M.kugeln(XH,*hinten[1:],m,br*1.7,w/br,b,ti,tn,60.,620.,M.PAPIER,np.ones(len(XH),bool)); b=(M.tusche(b,ti,tn,br,1,.6)*.62+np.array((.905,.895,.85),'f')*.38).astype('f'); ti=np.full((h,w),1e4,'f'); tn=np.zeros((h,w),'i4'); M.kugeln(X,F,R,N,m,br*1.7,w/br,b,ti,tn,110.,900.,M.PAPIER,np.ones(len(X),bool)); b=M.tusche(b,ti,tn,br,2 if br<800 else 1,.95); return M.koernung(b.reshape(H,K,W,K,3).mean((1,3)),1,.006)
if __name__=='__main__':
    A,V,B,S=sys.argv[1],*map(int,sys.argv[2:5]); os.makedirs(A,exist_ok=True)
    for f in range(V,B,S): bild(f,int(sys.argv[5]) if len(sys.argv)>5 else 1440).save('%s/%04d.png'%(A,f),compress_level=1)
