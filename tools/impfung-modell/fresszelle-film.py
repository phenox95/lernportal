"""Fresszelle nimmt ein Virus auf. Virus und Antikörper aus gemessenen Strukturen, Atom für Atom.  film.py ORDNER ERSTES LETZTES SCHRITT BREITE"""
import sys,os,math,numpy as np
hier='/home/user/phenox95/lernportal/tools/'; ORT,FA,FB,FS,BRT=sys.argv[1],*map(int,sys.argv[2:6]); os.environ['KUGELN']=hier+'film-wald-atom'; os.chdir('/tmp/w/im'); sys.argv=['','640','x']
q=open(hier+'impfung-modell/szene.py').read(); a=q.split('# Virus\n')[0]; exec(a.replace('print(','(lambda *a:0)(')); import contourpy
from scipy.spatial.transform import Rotation as Rt, Slerp
from scipy.ndimage import gaussian_filter1d
def w_(a,b,t): t=min(max((t-a)/(b-a),0),1); return t*t*(3-2*t)
W=int(BRT); H=W*10//16; K=2; rng=np.random.default_rng(7)
# --- Virus im eigenen Koordinatensystem, ganz
n=150000; i=np.arange(n)+.5; ph=np.arccos(1-2*i/n); th=math.pi*(1+5**.5)*i; u=np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],1); well=1+.012*np.sin(u[:,0]*5+1)+.014*np.sin(u[:,1]*4)+.01*np.sin(u[:,2]*6); RV=560.
dazu(u*RV*well[:,None]+rng.normal(0,1.4,(n,3)),(.80,.73,.55),5.4)
ns=210; i=np.arange(ns)+.5; ph=np.arccos(1-2*i/ns); th=math.pi*(1+5**.5)*i; us=np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],1)+rng.normal(0,.035,(ns,3)); us/=np.linalg.norm(us,axis=1)[:,None]; HV=[]
for j,z in enumerate(us):
    h=j%3!=0; q=HK if h else FK; B=basis(z,rng.uniform(0,6.28)); ab=42 if h else 8
    if h: q=q[:,[0,2,1]]; lang=q[:,2].max(); t=np.linspace(0,ab+6,26); st=np.concatenate([np.stack([6*np.cos(t*.22+a),6*np.sin(t*.22+a),t],1) for a in(0,1.57,3.14,4.71)]); dazu(z*RV+st@B,(.66,.33,.24),3.4)
    lang=q[:,2].max(); dazu(z*RV+(q+np.array([0,0,lang+ab]))@B,(.78,.36,.25) if h else (.88,.62,.28),2.1)
    if h: HV.append((z,z*(RV+lang*2+ab)))
VX,VF,VR,VN=np.concatenate(X),np.concatenate(F),np.concatenate(R),np.concatenate(NR); X.clear();F.clear();R.clear();NR.clear()
# --- Antikörper: freie Bahn, dann gebunden im Koordinatensystem des Virus
blau=[(.27,.47,.70),(.33,.54,.76),(.23,.41,.62)]; HV.sort(key=lambda a:a[1][2]); frei=[]; AB=[]
for z,sp in HV:
    if z[2]>.55 or len(frei)>=30 or any(np.linalg.norm(sp-f)<205 for f in frei): continue
    frei.append(sp); r=z+rng.normal(0,.2,3); r/=np.linalg.norm(r); B=basis(-r,rng.uniform(0,6.28)); arm=np.array([AK[k=="A"].mean(0)[0]*1.25,0,AK[:,2].max()]); AB.append((B,sp-z*6-arm@B,z))
nb=len(AB); r=np.random.default_rng(12); NF=22; BAHN=[]
def drift(rr,am,sig=16): a=gaussian_filter1d(rr.normal(0,1,(460,3)),sig,axis=0); return a/a.std()*am
for j in range(nb+NF):
    tb=52+100*((j*7)%nb)/nb if j<nb else 9999
    if j<nb: s0=AB[j][2]*np.array([1,1,.6]); s0=s0/np.linalg.norm(s0)*r.uniform(1250,1900); s0[2]=-abs(s0[2])*.5+r.uniform(-250,150)
    else: s0=np.array([r.uniform(-1500,1500),r.choice([-1,1])*r.uniform(760,1250) if j%3 else r.uniform(-1100,1100),r.uniform(80,700)])
    BAHN.append((tb,s0,drift(r,55),Rt.from_rotvec(gaussian_filter1d(r.normal(0,1,(460,3)),22,axis=0)*22+r.normal(0,1.5,3))))
AF=[np.clip(np.tile(np.array(blau[j%3],'f'),(len(AK),1))*(1+rng.normal(0,.035,(len(AK),1))),0,1).astype('f') for j in range(3)]
# --- Fresszelle: Rand als Schnittlinie eines weichen Körpers
RL=112.; XC=0.; gx=np.arange(-1900,2700,12.); gr=np.arange(-12,2300,12.); GX,GR=np.meshgrid(gx,gr)
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def koerper(x,r,cx,rw,th,neig):
    d=np.hypot(x-cx,r); an=np.arctan2(np.abs(r),x-cx); rm=rw+RL; ex,er=cx+rm*math.cos(th),rm*math.sin(th); hu=np.where(an<=th,np.abs(d-rm)-RL,np.hypot(x-ex,np.abs(r)-er)-RL)
    f=(XC-x)+28*np.sin(r/210.+.6)+neig; f=np.where(th>.02,smin(f,hu,150*min(1,th*2)+1),f); return -smin(-f,d-rw,26.) if th>.0 else np.maximum(f,rw-d)
rh=np.random.default_rng(5)
def haut(f,cx,rw,th,mitte):
    Z=koerper(GX,GR,cx,rw,th,0.); L=[l for l in contourpy.contour_generator(gx,gr,Z).lines(0.) if len(l)>12]; P=[];Q=[];I=[]
    for l in L:
        ges=l[0,1]<0 and l[-1,1]<0 or abs(l[0]-l[-1]).sum()<1; aussen=max(l[:,1])>2000
        if aussen and l[0,1]<l[-1,1]: l=l[::-1]                          # vom ruhigen Rand her zählen
        if not aussen and l[0,0]<l[-1,0]: l=l[::-1]
        s=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(l,axis=0).T))]); g=7.2; S=np.arange(0,s[-1],g); px,pr=np.interp(S,s,l[:,0]),np.interp(S,s,l[:,1]); px,pr=gaussian_filter1d(px,2.5),gaussian_filter1d(pr,2.5); tx,tr=np.gradient(px),np.gradient(pr); le=np.hypot(tx,tr)+1e-6; nx,nr_=-tr/le,tx/le
        pru=koerper(px+nx*25,pr+nr_*25,cx,rw,th,0.); vz=np.where(np.median(pru)>0,1,-1); nx*=vz; nr_*=vz                 # nach außen
        N=360; ho=np.random.default_rng(3).random((len(S)+N,N)); ph0=np.random.default_rng(4).random((len(S)+N,N)); a,b=np.mgrid[:len(S),:N]; rr=np.maximum(pr,0)[a]; ok=ho[a,b]<np.pi*rr/(N*g); a,b=a[ok],b[ok]; jt=ho[a,b]*97%1; phi=-math.pi/2*0+(b+ph0[a,b])/N*math.pi; 
        wob=7*np.sin(phi*5+a*g/70.)+5*np.sin(phi*11-a*g/43.+f*.03); rr=np.maximum(pr[a]+(jt-.5)*g,0)
        for sch in(0,-36):
            of=wob+sch; R_=rr+nr_[a]*of; P.append(np.stack([px[a]+nx[a]*of,R_*np.cos(phi),R_*np.sin(phi)-8],1)); I.append(np.full(len(a),4 if sch==0 else 5)); Q.append(np.where((ho[a,b]*31%1<.86)[:,None],np.array((.60,.60,.72)),np.array((.72,.66,.62)))*(1+.10*(jt[:,None]-.5))*(1 if sch==0 else .82))
        if aussen or True:
            HL.append((S,px,pr,nx,nr_,aussen))
    return np.concatenate(P),np.concatenate(Q),np.concatenate(I)
# Fühler (Rezeptoren): Stiel mit Kopf
kp=rh.normal(size=(260,3)); kp/=np.linalg.norm(kp,axis=1)[:,None]; kp=kp*rh.random((260,1))**.33*np.array([20,17,25])+[0,0,62]; t=np.linspace(-10,44,30); RZ=np.concatenate([kp,np.concatenate([np.stack([5*np.cos(t*.2+a),5*np.sin(t*.2+a),t],1) for a in(0,2.1,4.2)])]); RO=[(rh.uniform(0,3600),rh.uniform(.08,math.pi-.08),rh.uniform(0,6.28)) for _ in range(210)]
# Zellsaft: viele kleine Eiweiße hinter der Schnittfläche
nz=17000; ZO=np.stack([rh.uniform(-1500,2500,nz),rh.uniform(-1500,1500,nz),rh.random(nz)**1.3*330+6],1); ZG=rh.uniform(14,36,nz); ZC=np.array([(.80,.79,.82),(.765,.75,.81),(.82,.785,.77),(.76,.785,.79)])[rh.integers(0,4,nz)]; KU=26; kv=rh.normal(size=(nz,KU,3)); kv/=np.linalg.norm(kv,axis=2)[...,None]; kv*=rh.random((nz,KU,1))**.4; zp=rh.uniform(0,6.28,(nz,3))
def vpos(f):
    a=w_(0,70,f); x=-2150+800*a; x+=w_(118,196,f)*(XC-800-10-(-1350)); return np.array([x+470*w_(196,296,f)+560*w_(288,352,f),(1-w_(110,190,f))*(60*math.sin(f/34.)+40)+0,0.])
VD=drift(np.random.default_rng(2),1.,30)
def bild(f):
    global HL; HL=[]; v=vpos(f); VRt=Rt.from_rotvec([.10+.35*w_(0,330,f)*1.6+.12*VD[f,0],.5-1.1*f/360+.1*VD[f,1],.2*VD[f,2]]).as_matrix()
    xs,fs,rs,ns_=[],[],[],[]
    def ad(p,c,r_,nn): xs.append(p.astype('f'));fs.append(np.broadcast_to(c,p.shape).astype('f'));rs.append(np.full(len(p),r_,'f') if np.isscalar(r_) else r_);ns_.append(np.full(len(p),nn,'i4') if np.isscalar(nn) else nn)
    P=VX@VRt.T; vor=P[:,2]<260; ad(P[vor]+v,VF[vor],VR[vor],VN[vor])
    for j,(tb,s0,dr,ro) in enumerate(BAHN):
        F0=ro[f].as_matrix(); 
        if j<nb:
            B,p0,z=AB[j]; m1=p0@VRt.T+v; B1=B@VRt.T; e=w_(tb-34,tb,f); lose=min(1,max(0,(f-tb)/8)); start=s0+dr[f]+vpos(min(f,tb))*.85+np.array([-120.,0,0]); z1=(z@VRt.T); aus=m1+z1*230*(1-w_(tb-14,tb,f)); m=start*(1-e)+aus*e; M_=Slerp([0,1],Rt.from_matrix(np.stack([F0,B1])))(e).as_matrix(); wk=2.2*math.sin(f*.21+j)
            p=AK@M_+m
        else:
            m=s0+dr[f]*1.6+np.array([-1300*0,0,0])+np.array([-650.,0,0]); p=AK@F0+m
            if koerper(np.array([m[0]]),np.array([math.hypot(m[1],0)]),v[0],800.,.0,0.)[0]<150: continue
        ad(p,AF[j%3],2.1,int(100000+j))
    rw=800.+0*f; th=w_(188,292,f)*3.02 if f<292 else math.pi; th=th if f>188 else 0.
    if f>=286: th=3.02+(math.pi-3.02)*w_(286,292,f)
    P,Q,I=haut(f,v[0],rw,th,v); P[:,1]+=v[1]*0; ad(P,Q,7.4,I.astype('i4'))
    for s,phi,d in RO:
        for S,px,pr,nx,nr_,au in HL:
            if not au or s>S[-1]-30: continue
            i=int(s/7.2); no=np.array([nx[i],nr_[i]*math.cos(phi),nr_[i]*math.sin(phi)]); q=np.array([px[i],pr[i]*math.cos(phi),pr[i]*math.sin(phi)]); ad(RZ@basis(no,d)+q,(.24,.50,.44),4.2,int(200000+s*10))
    fz=koerper(ZO[:,0],np.hypot(ZO[:,1],ZO[:,2]),v[0],rw,th,0.); ok=fz<-(ZG+42); c=ZO[ok]+np.sin(zp[ok]+f/24*1.6)*7; p=(c[:,None]+kv[ok]*ZG[ok][:,None,None]).reshape(-1,3); ad(p,np.repeat(ZC[ok],KU,0),np.repeat(ZG[ok]*.42,KU).astype('f'),np.repeat(np.arange(len(ZO))[ok],KU).astype('i4')+300000)
    X_,F_,R_,N_=[np.ascontiguousarray(np.concatenate(a)) for a in(xs,fs,rs,ns_)]
    z=w_(20,175,f); br=2250*(1-z)+4000*z-350*w_(300,355,f); vx=v[0]*(1-z)+(-330+v[0]*.45)*z if f<196 else -330+v[0]*.45; m=np.array([vx,0,-60.],'f'); D=br*1.9; w,h=W*K,H*K
    b=np.tile(M.PAPIER,(h,w,1)).astype('f'); ti=np.full((h,w),1e4,'f'); tn=np.zeros((h,w),'i4'); M.kugeln(X_,F_,R_,N_,m,D,w/br,b,ti,tn,260.,1900.,M.PAPIER,np.ones(len(X_),bool)); b=M.tusche(b,ti,tn,br,1,.9); return M.koernung(b.reshape(H,K,W,K,3).mean((1,3)),1,.006)
if __name__=='__main__':
    os.makedirs(ORT,exist_ok=True)
    for f in range(FA,FB,FS): bild(f).save('%s/%04d.png'%(ORT,f),compress_level=1); print(f,flush=True)
