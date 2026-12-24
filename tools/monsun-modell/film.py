"""Film „Ein Jahr mit dem Monsun“ (Mai bis April): Satellitenfarben, Wind und räumliche Wolken aus den Regendaten (ERA5) über dem Blender-Block.
Aufruf: python3 film.py ERSTES LETZTES [Sekunden,einzeln]. Vorher block.py (trocken, gruen, paesse) und wetter.py, siehe FILM.md. 1 Einheit = 400 km."""
import sys, math, os, numpy as np, cv2, OpenEXR, numba as nb
from scipy.ndimage import gaussian_filter, distance_transform_edt
O='/tmp/mon/'; W,H=2160,1215; AW,AH=1440,810; WW,WH=960,540; FPS=24; DAUER=34.0; os.makedirs(O+'b',exist_ok=True); cv2.setNumThreads(1)
Z=np.load(O+'orte.npz'); PM=Z['PM'].astype(np.float64); KO=Z['KO'].astype(np.float64); XA,XE,YV,YH,ZB=(float(Z[k]) for k in ('XA','XE','YV','YH','ZB')); GEL=gaussian_filter(Z['Z'].astype(np.float32),3)
def gl(t,a,b): q=np.clip((t-a)/(b-a),0,1); return q*q*(3-2*q)
# ---------- Wetter: Halbmonate, Raster der Karte (3700 x 3850 km)
D=np.load(O+'wetter.npz'); RE,WU,WV=(D[k].astype(np.float32) for k in 'ruv'); RE=np.stack([gaussian_filter(a,.8) for a in RE]); SUM=np.cumsum(np.where(np.arange(24)[:,None,None]>=8,RE*15.2,0),0)
monat=lambda t:float(np.interp(t,[0,2.4,5.5,9.5,12.5,16.5,20,22.6,25.4,28.2,31,34],[4.2,4.6,5.45,6.3,7.1,8.35,8.8,9.75,10.8,12.45,13.9,15.8]))      # 4 = 1. Mai, 12 = 1. Januar
def zeit(A,M): q=M*2-.5; i=int(math.floor(q)); f=q-i; return A[i%24]*(1-f)+A[(i+1)%24]*f
def karte(a,x,y): h,w=a.shape; return cv2.remap(a.astype(np.float32),((np.asarray(x)*400+1950)/3700*w-.5).astype(np.float32),((1900-np.asarray(y)*400)/3850*h-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def gelaende(x,y): h,w=GEL.shape; return cv2.remap(GEL,((np.asarray(x)-XA)/(XE-XA)*(w-1)).astype(np.float32),((np.asarray(y)-YV)/(YH-YV)*(h-1)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def ort2d(P): q=np.asarray(P,np.float64); w=q@PM[3,:3]+PM[3,3]; return np.stack([.5+.5*(q@PM[0,:3]+PM[0,3])/w,.5-.5*(q@PM[1,:3]+PM[1,3])/w],-1)
# ---------- Kamera: Zeit, Vergrößerung, Mitte
KAM=[(0,1,.5,.5),(3.4,1,.5,.5),(6.2,2.3,.375,.49),(9.2,2.3,.375,.49),(11.8,1.9,.575,.29),(14.6,1.9,.575,.29),(17.2,1,.5,.5),(21.6,1,.5,.5),(23.8,1.75,.53,.57),(25.6,1.75,.53,.57),(27.8,1.4,.45,.46),(31,1.4,.45,.46),(33,1,.5,.5),(34.1,1,.5,.5)]
def kamera(t):
    for a,b in zip(KAM,KAM[1:]):
        if t<=b[0]:
            q=float(gl(t,a[0],b[0])); z=math.exp(math.log(a[1])*(1-q)+math.log(b[1])*q); return z,a[2]+(b[2]-a[2])*q,a[3]+(b[3]-a[3])*q
IM=np.linalg.inv(PM)
def strahlen(U,V):
    n=np.stack([U*2-1,1-V*2,np.full_like(U,.5),np.ones_like(U)],-1)@IM.T; p=n[...,:3]/n[...,3:]; d=p-KO; d/=np.linalg.norm(d,axis=-1,keepdims=True); return d.astype(np.float32)
# ---------- Rauschen für die Wolken, kachelbar, Werte gleich verteilt
def rauschen(n,seed):
    r=np.random.default_rng(seed); a=np.zeros((n,n,n),np.float32)
    for s,g in ((9,1.),(4.5,.55),(2.2,.30),(1.1,.16)): b=gaussian_filter(r.normal(0,1,(n,n,n)).astype(np.float32),s,mode='wrap'); b/=b.std(); a+=g*(b if s>5 else -np.abs(b)*1.2)
    o=np.argsort(a.ravel()); u=np.empty(n**3,np.float32); u[o]=np.linspace(0,1,n**3); return u.reshape(n,n,n)
if not os.path.exists(O+'rausch.npy'): np.save(O+'rausch.npy',rauschen(96,5))
RA=np.load(O+'rausch.npy')
@nb.njit(fastmath=True,inline='always')
def r3(R,x,y,z):
    n=R.shape[0]; x=x*n; y=y*n; z=z*n; i=int(math.floor(x)); j=int(math.floor(y)); k=int(math.floor(z)); a=x-i; b=y-j; c=z-k; i%=n; j%=n; k%=n; i1=(i+1)%n; j1=(j+1)%n; k1=(k+1)%n
    return ((R[i,j,k]*(1-a)+R[i1,j,k]*a)*(1-b)+(R[i,j1,k]*(1-a)+R[i1,j1,k]*a)*b)*(1-c)+((R[i,j,k1]*(1-a)+R[i1,j,k1]*a)*(1-b)+(R[i,j1,k1]*(1-a)+R[i1,j1,k1]*a)*b)*c
@nb.njit(fastmath=True,inline='always')
def g2(A,x,y,XA,XE,YV,YH):
    h,w=A.shape; u=(x-XA)/(XE-XA)*(w-1); v=(y-YV)/(YH-YV)*(h-1); u=min(max(u,0.),w-1.001); v=min(max(v,0.),h-1.001); i=int(u); j=int(v); a=u-i; b=v-j
    return (A[j,i]*(1-a)+A[j,i+1]*a)*(1-b)+(A[j+1,i]*(1-a)+A[j+1,i+1]*a)*b
@nb.njit(fastmath=True)
def dichte(R,C,T,x,y,z,ox,oy,oz,G,fein):
    if x<G[0] or x>G[1] or y<G[2] or y>G[3]: return 0.
    c=g2(C,x,y,G[0],G[1],G[2],G[3])
    if c<.03: return 0.
    zb=max(.36,g2(T,x,y,G[0],G[1],G[2],G[3])+.05); dz=.06+.32*c; h=(z-zb)/dz
    if h<=0 or h>=1: return 0.
    n=r3(R,(x-ox)*1.05,(y-oy)*1.05,(z-oz)*1.5); 
    if fein: n=n*.76+.24*r3(R,(x-ox)*3.1+.3,(y-oy)*3.1+.7,(z-oz)*3.6)
    else: n=n*.76+.12
    thr=1.-.80*c+.30*h*h; d=(n-thr)/.16; rand=min(1.,min(x-G[0],G[1]-x,y-G[2],G[3]-y)/.18)
    return min(max(d,0.),1.)*min(h*7,1.)*min(1.,(1-h)*3.)*rand
@nb.njit(fastmath=True)
def wolken(R,C,RG,T,KO,D,tief,P,block,zoom,ox,oy,oz,tz,G,L):
    hh,ww=tief.shape; A=np.zeros((hh,ww,5),np.float32); OB=1.0; K=30.; LS=.045
    for j in range(hh):
        for i in range(ww):
            dx,dy,dz=D[j,i,0],D[j,i,1],D[j,i,2]; s=1.
            if block[j,i]:                                                        # Schatten auf dem Boden
                q=0.; x,y,z=P[j,i,0],P[j,i,1],max(P[j,i,2],0.)
                for k in range(9): f=(k+.5)*.075; q+=dichte(R,C,T,x+L[0]*f,y+L[1]*f,z+L[2]*f,ox,oy,oz,G,False)
                s=math.exp(-q*.075*9.)
            A[j,i,4]=s
            if dz>=-1e-3: continue
            a=(OB-KO[2])/dz; b=min(tief[j,i],(0.-KO[2])/dz)
            if b<=a: continue
            st=.030 if zoom<1.5 else .022; n=int((b-a)/st)+1; st=(b-a)/n; hs=math.sin(i*12.9898+j*78.233)*43758.5453; hs-=math.floor(hs); tr=1.; r=g=bl=0.
            for k in range(n):
                f=a+(k+hs)*st; x=KO[0]+dx*f; y=KO[1]+dy*f; z=KO[2]+dz*f
                if x<G[0] or x>G[1] or y<G[2] or y>G[3]: continue
                d=dichte(R,C,T,x,y,z,ox,oy,oz,G,True)
                if d>.004:
                    q=0.
                    for m in range(4): e=LS*(m+.6); q+=dichte(R,C,T,x+L[0]*e,y+L[1]*e,z+L[2]*e,ox,oy,oz,G,False)
                    li=math.exp(-q*LS*K*.80); pu=1.-.45*math.exp(-d*5.); hr=min(max((z-.36)/.34,0.),1.); am=.25+.36*hr; al=1-math.exp(-d*K*st); w=tr*al
                    r+=w*min(1.,am*.86+li*pu*.70); g+=w*min(1.,am*.92+li*pu*.665); bl+=w*min(1.,am*1.02+li*pu*.59); tr*=1-al
                else:
                    c=g2(RG,x,y,G[0],G[1],G[2],G[3])
                    if c>.02:
                        zb=max(.36,g2(T,x,y,G[0],G[1],G[2],G[3])+.05)
                        if z<zb+.05:
                            str_=r3(R,(x+z*.25)*6.,y*6.,z*.7+tz); al=1-math.exp(-c*max(str_-.22,0.)*20.*st); w=tr*al; r+=w*.47; g+=w*.56; bl+=w*.66; tr*=1-al
                if tr<.01: break
            A[j,i,0]=r; A[j,i,1]=g; A[j,i,2]=bl; A[j,i,3]=1-tr
    return A
SONNE=np.array([-9,-3.5,7.5]); SONNE=(SONNE/np.linalg.norm(SONNE)).astype(np.float64); GR=np.array([XA,XE,YV,YH],np.float64); gx,gy=np.meshgrid(np.linspace(XA,XE,160),np.linspace(YV,YH,150)); TK=gelaende(gx,gy).astype(np.float32); TK=np.maximum(gaussian_filter(TK,1.2),0)
def stufe(a,u,o): q=np.clip((a-u)/(o-u),0,1); return q*q*(3-2*q)
FLECK=gaussian_filter(np.random.default_rng(3).normal(0,1,(512,512)),(11,15),mode="wrap"); FLECK=(FLECK/FLECK.std()).astype(np.float32)
# ---------- Windfäden: Bahnen einmal für den ganzen Film rechnen
NW=620; LEBEN=2.3
def faeden():
    r=np.random.default_rng(9); n=int(DAUER*FPS)+1; P=np.zeros((n,NW,2),np.float32); A=np.zeros((n,NW),np.float32); x=r.uniform(XA,XE,NW); y=r.uniform(YV,YH,NW); al=r.uniform(0,LEBEN,NW)
    for i in range(n):
        M=monat(i/FPS); u,v=karte(zeit(WU,M),x[None],y[None])[0],karte(zeit(WV,M),x[None],y[None])[0]; x=x+u*.075/FPS; y=y+v*.075/FPS; al=al+1/FPS
        neu=(al>LEBEN)|(x<XA+.05)|(x>XE-.05)|(y<YV+.05)|(y>YH-.05); k=int(neu.sum()); x[neu]=r.uniform(XA+.06,XE-.06,k); y[neu]=r.uniform(YV+.06,YH-.06,k); al[neu]=0; P[i,:,0]=x; P[i,:,1]=y; A[i]=al
    return P,A
FP,FA=faeden()
def wind(t,z,mu,mv):
    i=int(round(t*FPS)); m=np.zeros((H,W),np.uint8); b=np.zeros((H,W),np.uint8); M=monat(t); L=16+int(14*gl(t,21,24))
    for k in range(NW):
        a=FA[i,k]; n=min(L,int(a*FPS),i)
        if n<4: continue
        p=FP[i-n:i+1,k]; g=gelaende(p[None,:,0],p[None,:,1])[0]; h=np.maximum(g,0)+.045; meer=g[-1]<0; v=float(np.hypot(*(p[-1]-p[0])))*FPS/n
        q=ort2d(np.column_stack([p,h])); q=((q-[mu,mv])*z+.5)*[W,H]
        if q[-1,0]<-60 or q[-1,0]>W+60 or q[-1,1]<-60 or q[-1,1]>H+60: continue
        f=min(1,a/.4)*min(1,(LEBEN-a)/.5)*(1. if meer else .62)*min(1.,v/.35); d=2 if z<1.5 else 3
        for s in range(n): cv2.line(m,tuple(np.int32(q[s]*8)),tuple(np.int32(q[s+1]*8)),int(255*f*((s+1)/n)**1.3),d,cv2.LINE_AA,3)
        e=q[-1]-q[-4]; l=np.hypot(*e)
        if l>2: e/=l; o=np.array([-e[1],e[0]]); c=(5.5+2.6*z); cv2.fillPoly(m,[np.int32([(q[-1]+e*c)*8,(q[-1]+o*c*.62)*8,(q[-1]-o*c*.62)*8])],int(255*f),cv2.LINE_AA,3)
    return m.astype(np.float32)/255
# ---------- Bilder
def lade(n): return cv2.imread(O+n)[...,::-1].copy()
def pyr(a): return [a,cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)]
TR=lade('trocken-platte.png'); GN=lade('gruen-platte.png') if os.path.exists(O+'gruen-platte.png') else TR; TR,GN=pyr(TR),pyr(GN)
ch=[q.channels for q in OpenEXR.File(O+'orte.exr').parts if 'Position' in q.name()][0]; ORT=np.stack([[v for k,v in ch.items() if k.endswith('.'+q)][0].pixels for q in 'XYZ'],-1).astype(np.float32)
BL=((ORT[...,2]>ZB+.004)&(ORT[...,0]>XA-.02)&(ORT[...,0]<XE+.02)&(ORT[...,1]>YV-.02)&(ORT[...,1]<YH+.02)&(np.abs(ORT).sum(-1)>0)).astype(np.float32); OBEN=BL*(ORT[...,1]>YV+.01)*(ORT[...,0]<XE-.01)
def hol(L,U,V,z,art=cv2.INTER_LINEAR):
    a=L[0 if z>1.25 or len(L)<2 else 1]; h,w=a.shape[:2]; return cv2.remap(a,(U*w-.5).astype(np.float32),(V*h-.5).astype(np.float32),art,borderMode=cv2.BORDER_REPLICATE)
def netz(w,h,z,mu,mv): u,v=np.meshgrid((np.arange(w)+.5)/w-.5,(np.arange(h)+.5)/h-.5); return (mu+u/z),(mv+v/z)
def frame(t):
    z,mu,mv=kamera(t); M=monat(t); U,V=netz(W,H,z,mu,mv); p=hol([ORT],U,V,2,cv2.INTER_NEAREST); ob=hol([OBEN],U,V,2); tr=hol(TR,U,V,z).astype(np.float32); k=(ob*(p[...,2]>.011))[...,None]; tr=tr*(1-k)+255*(tr/255)**np.array((1.45,1.55,1.75),np.float32)*k   # das trockene Land kräftiger
    gn=hol(GN,U,V,z).astype(np.float32)
    su=karte(zeit(SUM,min(M,11.7)),p[...,0],p[...,1]); g=stufe(su,25,330)*(1-gl(M-1.3*stufe(su,900,2600),9.9,14.6))*ob; g=g[...,None]; c=tr*(1-g)+gn*g
    # heißes Land im Mai
    he=(1-gl(M,4.9,5.8))*gl(t,.5,1.6)*(.75+.25*math.sin(t*3)); land=ob*(p[...,2]>.012)
    if he>.01: k=(land*he*np.exp(-((p[...,0]+.55)/1.25)**2-((p[...,1]-.95)/1.05)**2)*np.clip(1.25-p[...,2]*3.2,0,1)*.42)[...,None]; c=c*(1-k)+np.array((232,84,28),np.float32)*k
    # kühles Land im Winter
    ku=gl(M,11.2,12.1)*(1-gl(M,13.4,14.6))
    if ku>.01: k=(land*ku*np.exp(-((p[...,0]+.3)/1.6)**2-((p[...,1]-1.15)/.95)**2)*np.clip(1.25-p[...,2]*3.2,0,1)*.52)[...,None]; c=c*(1-k)+np.array((58,122,215),np.float32)*k
    # Wolken in halber Auflösung
    u,v=netz(WW,WH,z,mu,mv); pw=hol([ORT],u,v,2,cv2.INTER_NEAREST); bw=hol([BL],u,v,2,cv2.INTER_NEAREST)>.5; d=strahlen(u,v); ti=np.where(np.abs(pw).sum(-1)>0,np.sqrt(((pw-KO)**2).sum(-1)),99.).astype(np.float32)
    r=karte(zeit(RE,M),gx,gy); C=np.ascontiguousarray((.80*stufe(r,.8,17.)).astype(np.float32)); RG=np.ascontiguousarray(stufe(r,5.,20.).astype(np.float32))
    fl=float(gl(t,19.9,21.8))
    if fl>0: q=cv2.remap(FLECK,(((gx-.16*t)*48)%512).astype(np.float32),(((gy-.085*t)*48)%512).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); q=(1-fl+fl*np.clip(.85+.75*q,0,1.7)).astype(np.float32); C=np.ascontiguousarray(np.clip(C*q,0,.85)); RG=np.ascontiguousarray(RG*np.clip(q-.35*fl,0,1))      # lockere Wolken ungleich verteilen
    a=wolken(RA,C,RG,TK,KO,d,ti,pw,bw&(pw[...,1]>YV+.01),z,.16*t,.085*t,.02*t,1.1*t,GR,SONNE); a[...,:4]=cv2.GaussianBlur(a[...,:4],(0,0),.75); a[...,4]=cv2.GaussianBlur(a[...,4],(0,0),1.2); a=cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC)
    s=np.clip(a[...,4:],0,1); c*=(.46+.54*s)*(1-(1-s)*np.array((.10,.03,-.05),np.float32))
    w=(wind(t,z,mu,mv)*ob*.80)[...,None]; c=c*(1-w)+np.array((250,253,255),np.float32)*w
    al=np.clip(a[...,3:4],0,1); c=c*(1-al)+np.clip(a[...,:3],0,1)*252
    return cv2.resize(np.clip(c,0,255).astype(np.uint8),(AW,AH),interpolation=cv2.INTER_AREA)
def ort_im_film(P,t): z,mu,mv=kamera(t); q=ort2d(P); return ((q[0]-mu)*z+.5)*100,((q[1]-mv)*z+.5)*100
if __name__=='__main__':
    J=[int(round(float(x)*FPS)) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(int(sys.argv[1]),int(sys.argv[2]))
    for i in J: cv2.imwrite(O+f'b/{i:04d}.png',frame(i/FPS)[...,::-1])
