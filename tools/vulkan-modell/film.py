"""Ausbruch am Ätna: Bilder rechnen. Aufruf: film.py PLATTE BREITE ZIEL ERSTES LETZTES SCHRITT"""
import sys,os,math; sys.path.insert(0,'/tmp/w/vf'); os.chdir('/tmp/w/vf')
from lib import *; from scipy.ndimage import gaussian_filter
pl,BR,ZIEL,FA,FB,FS=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); HO=BR*10//16
K,R,P,N=lade(pl); LT=lut(pl); kz=np.load(pl+'kam.npz'); PM=kz['P'].astype(np.float64); AUGE=kz['o'].astype(np.float64); kd=np.load('karten.npz'); NO,GS,LA,LR,GR=[kd[k] for k in('NO','gs','LA','l','r')]; HP,WP=K.shape[:2]
PI_=np.linalg.inv(PM)
NX,NY,NZ=208,144,240; VS=.0145; VO=np.array([-70*VS,-72*VS,1.30]); 
KEY=kz['key']; sd=KEY-np.array([.3,0,2.4]); sd=sd/np.linalg.norm(sd); SX,SY=sd[0]/sd[2],sd[1]/sd[2]; SW=1/sd[2]
def w(a,b,t): t=min(max((t-a)/(b-a),0),1); return t*t*(3-2*t)
@njit(fastmath=True)
def zw(a,b,t): t=min(max((t-a)/(b-a),0.),1.); return t*t*(3-2*t)
@njit(fastmath=True)
def tri(A,x,y,z):
    if x<0 or y<0 or z<0 or x>=NX-1 or y>=NY-1 or z>=NZ-1: return 0.
    i,j,k=int(x),int(y),int(z); a,b,c=x-i,y-j,z-k
    return (((A[i,j,k]*(1-c)+A[i,j,k+1]*c)*(1-b)+(A[i,j+1,k]*(1-c)+A[i,j+1,k+1]*c)*b)*(1-a)+((A[i+1,j,k]*(1-c)+A[i+1,j,k+1]*c)*(1-b)+(A[i+1,j+1,k]*(1-c)+A[i+1,j+1,k+1]*c)*b)*a)
@njit(parallel=True,fastmath=True)
def licht(D,sx,sy,di):
    L=np.ones_like(D)
    for k in range(NZ-2,-1,-1):
        for i in prange(NX):
            for j in range(NY):
                x,y=i+sx,j+sy
                if x<0 or y<0 or x>NX-2 or y>NY-2: continue
                a,b=int(x),int(y); u,v=x-a,y-b
                o=(L[a,b,k+1]*(1-v)+L[a,b+1,k+1]*v)*(1-u)+(L[a+1,b,k+1]*(1-v)+L[a+1,b+1,k+1]*v)*u; d=(D[a,b,k+1]*(1-v)+D[a,b+1,k+1]*v)*(1-u)+(D[a+1,b,k+1]*(1-v)+D[a+1,b+1,k+1]*v)*u
                L[i,j,k]=o*math.exp(-d*di)
    return L
@njit(fastmath=True)
def rau(NO,u,v,c):
    u=(u%1.)*1024; v=(v%1.)*1024; i,j=int(u),int(v); a,b=u-i,v-j; i&=1023; j&=1023; I=(i+1)&1023; J=(j+1)&1023
    return (NO[j,i,c]*(1-a)+NO[j,I,c]*a)*(1-b)+(NO[J,i,c]*(1-a)+NO[J,I,c]*a)*b
@njit(fastmath=True)
def glut(T):
    T=min(max(T,0.),1.15); return .015+1.25*T**2.4, .004+.36*T**4.4, .002+.055*T**9.
@njit(fastmath=True)
def bil(A,x,y,c):
    H,W=A.shape[:2]; x=min(max(x,0.),W-1.001); y=min(max(y,0.),H-1.001); i,j=int(x),int(y); a,b=x-i,y-j; return (A[j,i,c]*(1-a)+A[j,i+1,c]*a)*(1-b)+(A[j+1,i,c]*(1-a)+A[j+1,i+1,c]*a)*b
@njit(parallel=True,fastmath=True)
def flaeche(K,R,P,N,GS,LA,LR,GR,NO,BLA,L0,crop,BR,HO,p,o,tief,AU):
    t,front,feuer,ende,asche,dampf,glutk=p; HP,WP=K.shape[:2]; cx,cy,cw=crop; SS=2
    for Y in prange(HO):
        for X in range(BR):
            r=g=b=0.; td=0.
            for s in range(SS*SS):
                fx=(X+(s%2+.5)/2)/BR-.5; fy=((Y+(s//2+.5)/2)/HO-.5)*HO/BR; px=(cx+fx*cw)*WP; py=cy*HP+fy*cw*WP; qx,qy=px-.5,py-.5; ix=min(max(int(px),0),WP-1); iy=min(max(int(py),0),HP-1)
                kr,kg,kb=bil(K,qx,qy,0),bil(K,qx,qy,1),bil(K,qx,qy,2); rr,rg,rb=bil(R,qx,qy,0),bil(R,qx,qy,1),bil(R,qx,qy,2)
                x,y,z=P[iy,ix]; jx,jy=int(min(max(qx,0),WP-2)),int(min(max(qy,0),HP-2)); glat=abs(P[jy,jx,1])<.004 and abs(P[jy+1,jx+1,1])<.004 and abs(P[jy,jx+1,1])<.004 and abs(P[jy+1,jx,1])<.004
                if glat: x,z=bil(P,qx,qy,0),bil(P,qx,qy,2)
                er=eg=eb=0.; td+=math.sqrt((x-AU[0])**2+(y-AU[1])**2+(z-AU[2])**2) if K[iy,ix].sum()+R[iy,ix].sum()>0 else 1e3
                # Schatten der Wolke
                hz=1.30; q=max(0.,(hz-z)/VS); vx=(x-VO[0])/VS+SX*q; vy=(y-VO[1])/VS+SY*q; 
                if 1<vx<NX-2 and 1<vy<NY-2:
                    i,j=int(vx),int(vy); u,v=vx-i,vy-j; l=(L0[i,j]*(1-v)+L0[i,j+1]*v)*(1-u)+(L0[i+1,j]*(1-v)+L0[i+1,j+1]*v)*u; l=.12+.88*l; kr*=l;kg*=l;kb*=l
                if y<.004 and N[iy,ix,1]<-.35 and -4<x<5.7 and z<1.5:       # Schnittwand
                    gx=(x-GR[0])/(GR[1]-GR[0])*GS.shape[1]; gz=(GR[3]-z)/(GR[3]-GR[2])*GS.shape[0]; inn=bil(GS,gx,gz,2); s_=bil(GS,gx,gz,0)
                    if inn>-.10:
                        ka=s_<=.001 
                        n1=rau(NO,x*.20+.03*math.sin(z*5+t*.5)+t*.006,z*.27-t*.018,0); n2=rau(NO,x*.34-t*.010+n1*.022,z*.42-t*.026+n1*.022,0); fl=rau(NO,x*2.2+.3,s_*.55-t*.30,1); f2=rau(NO,x*4.,s_*1.1-t*.42,2)
                        T=.77+.085*n1+.045*n2 if ka else .78+.08*fl+.03*f2
                        rand=zw(0.,.055 if ka else .020,inn); T*=.50+.50*rand; an=1. if ka else 1-zw(front-.03+.012*fl,front+.012*fl,s_); T*=glutk if not ka else .9+.1*glutk
                        if not ka: T+=.16*zw(front-.16,front,s_)*(1. if front<3.1 else 0.)
                        a=an*zw(-.004,.003,inn)
                        if a>0:
                            bu=0.; bi=(x-(-.14))/.002; bj=(1.44-z)/.002
                            if 0<=bi<139 and 0<=bj<1599: bu=bil(BLA,bi,bj,0); T+=bil(BLA,bi,bj,1)
                            e0,e1,e2=glut(T); f=1-a; kr*=f;kg*=f;kb*=f;rr*=f;rg*=f;rb*=f; er+=a*(e0*(1-.55*bu)+.02); eg+=a*e1*(1-.62*bu); eb+=a*e2*(1-.6*bu)
                        if a<1:                                              # Schein auf dem Gestein
                            h=max(0.,-inn); f=math.exp(-h/.022)*(an if not ka else 1.)*(1-a)*.75*glutk; er+=f*(kr+rr)*3.0; eg+=f*(kg+rg)*.55
                elif y>=-.002 and z>.0:                                        # Gelände
                    rad=math.hypot(x-.75*zw(0.,2.5,x)*0,y); de=asche*math.exp(-((y-.25)/(.42+.28*max(x,0.)))**2)*zw(-.55,.05,x)*(1-zw(1.2,3.2,x))
                    if de>0:
                        de=min(1.,max(0.,de*1.5+.22*rau(NO,x*1.3,y*1.3,1)*de)); m=(kr+kg+kb)/3; m2=(rr+rg+rb)/3; f=.80*de; mm=min(1.,.13/max(m+m2,.02))*.9; kr=kr*(1-f)+m*mm*f*1.04; kg=kg*(1-f)+m*mm*f; kb=kb*(1-f)+m*mm*f*.95; rr=rr*(1-f)+m2*mm*f*1.04; rg=rg*(1-f)+m2*mm*f; rb=rb*(1-f)+m2*mm*f*.95
                    lx=(x-LR[0])/LR[2]; ly=y/LR[2]
                    if 1<lx<LA.shape[1]-2 and ly<LA.shape[0]-2 and feuer>0:
                        q=bil(LA,lx,ly,1); ii,jj=int(lx+.5),int(ly+.5)
                        if q<4:
                            s_,_q,n_,k_=LA[jj,ii]; s_=bil(LA,lx,ly,0) if abs(bil(LA,lx,ly,0)-s_)<.02 else s_
                            sf=feuer if k_<.5 else (feuer-1.05)*.62; mx=2.05 if k_<.5 else 1.2; sf=mx*(1-math.exp(-max(sf,0.)/mx*1.25)); r1=rau(NO,x*2.6,y*2.6,1); sf2=sf+.022*r1
                            sp=zw(0.,.10,sf2-s_); qq=q/max(.25+.75*sp,.05)+.07*r1
                            if s_<sf2 and q<3:
                                a=1-zw(.90,1.06,qq); v=.33*(1-.75*s_/2.2); kn=rau(NO,s_*1.9-t*v*1.9*.55*(1-ende),n_*3.2+s_*.1,1); k2=rau(NO,s_*4.6-t*v*4.6*.55*(1-ende),n_*7.5,2); al=max(0.,sf2-s_)
                                T=(.93-.20*s_/2.-.10*zw(0.,1.4,al))*(1-.42*qq*qq); kr_=zw(-.35,.75,kn*.75+k2*.42+1.05*qq*qq-.55+.55*s_/2.+1.35*ende); T=T*(1-.72*kr_)*(1-.80*ende); T+=.20*(1-zw(0.,.05,al))*(1-ende)
                                e0,e1,e2=glut(T); pr=math.sqrt(max(0.,1-qq*qq)); lam=.65+.75*(-math.copysign(min(qq,1.),n_))*.5*0+.28*k2+.18*kn; ks=.030*max(.2,lam); 
                                li=.055; f=1-a; kr*=f;kg*=f;kb*=f;rr*=f;rg*=f;rb*=f; er+=a*(e0*.85+li*max(.25,lam)*.75); eg+=a*(e1*.85+li*max(.25,lam)*.68); eb+=a*(e2*.85+li*max(.25,lam)*.64)
                                f=(1-a)*.8*(1-ende)
                            else: f=.8*(1-ende)*math.exp(-max(0.,s_-sf2)/.03)
                            f*=math.exp(-max(q-1,0.)*1.7)*(1-zw(2.2,4.,q)); er+=f*(kr+rr)*2.4; eg+=f*(kg+rg)*.42
                    # Glut des Kraters
                    h=math.sqrt(x*x+y*y+(z-1.45)**2); f=dampf*math.exp(-h/.14)*.55; er+=f*(kr+rr+.01)*2.2; eg+=f*(kg+rg+.005)*.30; f=min(f*1.1,.7); kr*=1-f;kg*=1-f;kb*=1-f;rr*=1-f;rg*=1-f;rb*=1-f
                r+=kr+rr+er; g+=kg+rg+eg; b+=kb+rb+eb
            o[Y,X,0]=r/4;o[Y,X,1]=g/4;o[Y,X,2]=b/4; tief[Y,X]=td/4
@njit(parallel=True,fastmath=True)
def rauch(o,tief,TR,D,T,L,A,NO,crop,WP,HP,PI_,AU,glk,t,hell):
    HO,BR=tief.shape; cx,cy,cw=crop
    for Y in prange(HO):
        for X in range(BR):
            fx=(X+.5)/BR-.5; fy=((Y+.5)/HO-.5)*HO/BR; nx=(cx+fx*cw)*2-1; ny=1-2*(cy*HP+fy*cw*WP)/HP
            q=np.empty(4); 
            for i in range(4): q[i]=PI_[i,0]*nx+PI_[i,1]*ny+PI_[i,2]*.5+PI_[i,3]
            dx,dy,dz=q[0]/q[3]-AU[0],q[1]/q[3]-AU[1],q[2]/q[3]-AU[2]; l=math.sqrt(dx*dx+dy*dy+dz*dz); dx/=l;dy/=l;dz/=l
            t0,t1=0.,1e9
            for (a,d,lo,hi) in((AU[0],dx,VO[0],VO[0]+(NX-1)*VS),(AU[1],dy,VO[1],VO[1]+(NY-1)*VS),(AU[2],dz,VO[2],VO[2]+(NZ-1)*VS)):
                d=d if abs(d)>1e-9 else 1e-9; u,v=(lo-a)/d,(hi-a)/d; t0=max(t0,min(u,v)); t1=min(t1,max(u,v))
            TR[Y,X]=1.; t1=min(t1,tief[Y,X])
            if t1<=t0: continue
            st=VS*.75; tr=1.; r=g=b=0.; s=t0+st*((X*7+Y*13)%8)/8.
            while s<t1:
                x,y,z=(AU[0]+dx*s-VO[0])/VS,(AU[1]+dy*s-VO[1])/VS,(AU[2]+dz*s-VO[2])/VS; d=tri(D,x,y,z)
                if d<.006: s+=st*(1.6 if d<=0 else 1.); continue
                # feine Ballen: Rauschen, das mit der Wolke steigt
                n=rau(NO,x*.0052+y*.0031-t*.02,(z*.0056-t*.055)+y*.0024,2)*.6+rau(NO,x*.011-y*.007,(z*.0105-t*.10)+x*.004,1)*.4; d2=d*(1+.55*n*(1-min(d,.9)))-.02
                fa=min(1.,min(x,NX-1-x)/14)*min(1.,min(y,NY-1-y)/12)*min(1.,(NZ-1-z)/26); d2=max(d2,0.)*fa
                a=1-math.exp(-d2*.62); li=tri(L,x,y,z); am=tri(A,x,y,z); he=tri(T,x,y,z)
                e=(.62*li+.30*li**.28)*(1+.10*n); h=math.sqrt((x-70)**2+(y-72)**2+(z-4)**2)*VS; gl=glk*(.7*math.exp(-h/.16)+.22*math.exp(-h/.5))+glk*max(0.,he-.45)**1.6*2.2
                al=.17+.5*hell; r+=tr*a*(al*(e*.60+am*.225)+gl*.42); g+=tr*a*(al*(e*.555+am*.222)*.965+gl*.075); b+=tr*a*(al*(e*.49+am*.225)*.93+gl*.006); tr*=1-a
                if tr<.012: break
                s+=st
            o[Y,X,0]=o[Y,X,0]*tr+r;o[Y,X,1]=o[Y,X,1]*tr+g;o[Y,X,2]=o[Y,X,2]*tr+b; TR[Y,X]=tr
@njit(fastmath=True)
def strich(o,tief,TR,x0,y0,x1,y1,di,br,r,g,b):
    H,W=tief.shape; n=int(max(abs(x1-x0),abs(y1-y0))*2)+2; R_=int(br*2+2)
    xa,xb=int(max(0,min(x0,x1)-R_)),int(min(W-1,max(x0,x1)+R_)); ya,yb=int(max(0,min(y0,y1)-R_)),int(min(H-1,max(y0,y1)+R_)); vx,vy=x1-x0,y1-y0; l=vx*vx+vy*vy+1e-6
    for y in range(ya,yb+1):
        for x in range(xa,xb+1):
            if tief[y,x]<di-.03: continue
            u=min(max(((x+.5-x0)*vx+(y+.5-y0)*vy)/l,0.),1.); h=math.hypot(x+.5-x0-u*vx,y+.5-y0-u*vy)/br; a=math.exp(-h*h*1.3)*(.25+.75*u)
            if a<.01: continue
            f=a*(.15+.85*TR[y,x]**.6); f=min(f*1.25,1.); o[y,x,0]=o[y,x,0]*(1-f)+f*r;o[y,x,1]=o[y,x,1]*(1-f)+f*g;o[y,x,2]=o[y,x,2]*(1-f)+f*b
def nach(q,crop,):
    h=PM@np.append(q,1.); u,v=(h[0]/h[3]+1)/2,(1-h[1]/h[3])/2; return ((u-crop[0])/crop[2]+.5)*BR,(v*HP-crop[1]*HP)/(crop[2]*WP)*BR+HO/2
# Bahn der Kamera: Mitte x, Mitte y, Breite (Anteile der Platte)
BAHN=[(0,.50,.555,.99),(12,.50,.555,.99),(48,.425,.735,.45),(62,.425,.70,.45),(104,.445,.385,.36),(150,.460,.362,.36),(238,.480,.350,.41),(300,.50,.535,.96),(384,.50,.545,.99)]
def kam(f):
    from scipy.interpolate import PchipInterpolator as I
    a=np.array(BAHN,float); return tuple(float(I(a[:,0],a[:,i])(f)) for i in(1,2,3))
# Lavafetzen
rng=np.random.default_rng(9); NB=1500; bt=np.sort(rng.uniform(106,292,NB)); bw=rng.normal(0,.17,(NB,2)); bv=rng.uniform(.45,1.5,NB); bg=rng.random(NB); 
def puls(f): return (1+.30*math.sin(f*.31)+.22*math.sin(f*.73+1)+.15*math.sin(f*1.27))/1.67
bv*=np.array([.62+.5*puls(f) for f in bt])
Hg=np.load('lava.npz'); Zl,hx,hd=Hg['Z'],float(Hg['x0']),float(Hg['d'])
def grund(x,y):
    if y<0: return -9.
    i,j=int((x-hx)/hd),int(y/hd); return float(Zl[j,i]) if 0<=i<Zl.shape[1] and j<Zl.shape[0] else -9.
G=1.9; bt1=np.empty(NB); bort=np.empty((NB,3))
for i in range(NB):
    for n in range(1,90):
        a=n/24*.75; q=np.array([bw[i,0]*a*1.4+.02*bw[i,0],.02+abs(bw[i,1])*a*1.4,1.40+bv[i]*a-G*a*a/2])
        if (a>.25 and q[2]<grund(q[0],q[1])) : break
    bt1[i]=n; bort[i]=q
br=np.random.default_rng(3); BN=150; b0=br.random(BN); bx=br.uniform(-1,1,BN); bgr=br.uniform(.4,1,BN)
def blasen(f,front):
    A=np.zeros((1600,140,2),np.float32); st=w(40,60,f)*(1-w(300,330,f)); 
    if st<=0: return A
    yy,xx=np.mgrid[:1600,:140]
    for i in range(BN):
        u=(b0[i]+f/24*.22*(.8+.4*bgr[i]))%1; z=-1.38+2.80*u**1.25; s=z+1.38
        if s>front-.03 or z>1.40: continue
        rd=(.0035+.0115*u)*bgr[i]*st; cx=(.035*math.sin(z*3.1+.4)+.02*math.sin(z*7)+bx[i]*(.030-rd)+.14)/.002; cy=(1.44-z)/.002; r=rd/.002; a,b=slice(int(max(cy-r-2,0)),int(cy+r+3)),slice(int(max(cx-r-2,0)),int(cx+r+3)); h=np.hypot(xx[a,b]-cx,yy[a,b]-cy)/r; k=np.clip((1-h)*r/1.2,0,1); A[a,b,0]=np.maximum(A[a,b,0],k*(.35+.65*np.clip(1-h,0,1)**.5)); gl=np.hypot(xx[a,b]-cx+r*.35,yy[a,b]-cy+r*.4)/r; A[a,b,1]=np.maximum(A[a,b,1],k*(.42*np.exp(-(gl/.28)**2)+.16*np.clip((h-.72)/.28,0,1)))
    return A
os.makedirs(ZIEL,exist_ok=True); AUw=AUGE
for f in range(FA,FB,FS):
    t=f/24; crop=kam(f); front=.02+3.6*w(34,128,f)**1.0*1.0; front=.0+2.9*max(0,(w(36,112,f)*.75+.25*max(0,min(1,(f-36)/76))))+max(0,f-112)*.03
    feuer=max(0,(f-116)/24*.30); ende=w(268,350,f); asche=w(135,300,f); an=w(104,114,f)*(1-w(262,300,f)); glk=an*(.55+.5*puls(f)); gk=1-.38*w(275,350,f)
    try: q=np.load('s/%04d.npz'%f); D=q['D'].astype(np.float32)*(1.3/255); T=q['T'].astype(np.float32)/255
    except FileNotFoundError: D=T=None
    if D is not None: L=licht(D,SX,SY,.30*SW*.62); A=np.exp(-gaussian_filter(D,6)*2.3).astype(np.float32); L0=gaussian_filter(L[:,:,0],4)
    else: L0=np.ones((NX,NY),np.float32)
    o=np.empty((HO,BR,3),np.float32); tief=np.empty((HO,BR),np.float32); TR=np.ones((HO,BR),np.float32)
    flaeche(K,R,P,N,GS,LA,LR,GR,NO,blasen(f,front),L0,crop,BR,HO,(t,front,feuer,ende,asche,glk,gk),o,tief,AUw)
    if D is not None: rauch(o,tief,TR,D,T,L,A,NO,crop,WP,HP,PI_,AUw,glk,t,1-w(100,125,f))
    m=BR/1440*(.55/crop[2])**.8
    for i in range(NB):
        a=f-bt[i]
        if a<0 or a>bt1[i]+40: continue
        def pos(n):
            n=max(n,0)/24*.75; return np.array([bw[i,0]*n*1.4+.02*bw[i,0],.02+abs(bw[i,1])*n*1.4,1.40+bv[i]*n-G*n*n/2])
        if a<bt1[i]: q,q0=pos(a),pos(a-.9); h=1
        else: q=q0=bort[i]; h=(1-(a-bt1[i])/40)**2*.55
        T_=(1.05-.35*min(a/50,1)-.1*bg[i])*(.4+.6*h); e=glut(T_); x1,y1=nach(q,crop); x0,y0=nach(q0,crop); strich(o,tief,TR,x0,y0,x1,y1,float(np.linalg.norm(q-AUGE)),(1.0+1.5*bg[i]**2)*m,*[v*h*k for v,k in zip(e,(1.5,.9,.35))])
    # Überstrahlen wie im Kameraobjektiv, sehr sparsam
    he=np.clip(o-1.0,0,3)[::4,::4]; ble=sum(gaussian_filter(he,(s*BR/1440,s*BR/1440,0)) for s in(2,7))*.10; o+=ble.repeat(4,0).repeat(4,1)[:HO,:BR]
    Image.fromarray(agx(o,LT)).save('%s/%04d.png'%(ZIEL,f),compress_level=1); print(f,flush=True)
