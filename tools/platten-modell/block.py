"""Film Plattentektonik: Block vom Ostpazifischen Ruecken bis zu den Anden, eigener Strahlenrechner (numba)"""
import numpy as np,cv2,math,numba as nb,sys
from scipy.ndimage import gaussian_filter,map_coordinates
K=np.load('karte.npz'); h0,gross,fein,rin,lat=K['h'],K['gross'],K['fein'],K['rin'],K['lat']; XM,YM,G=15.,4.6,100; NY,NX=h0.shape; XT,XR=7.4,2.4; XV=12.005; YV=.115
ZS=.105; BOD=-4.0; W,H=1440,810
x=(np.arange(NX)+.5)/G; y=(np.arange(NY)+.5)/G; XX,YY=np.meshgrid(x,y)
farbe=np.load('farbe.npy'); f2=np.dstack([cv2.medianBlur(farbe[...,k].astype(np.float32),5) for k in range(3)]); mag=(farbe[...,0]>farbe[...,1]*1.45)&(farbe[...,2]>farbe[...,1]*1.05); mag=cv2.dilate(mag.astype(np.uint8),np.ones((3,3)))>0; farbe=np.where(mag[...,None],cv2.GaussianBlur(f2,(0,0),5),farbe)
farbe=np.clip(farbe,0,1.1)**1.35*np.array((.80,.74,.66))
# fester Teil der Hoehe: rechts vom Hang der Rinne
fest=np.clip((XX-(XT-.02))/.10,0,1); fest=fest*fest*(3-2*fest)
kegel=np.exp(-np.hypot(XX-XV,YY-YV)/.17)*3.6-np.exp(-(np.hypot(XX-XV,YY-YV)/.045)**2)*1.5   # Vulkan zum Erkennen vergroessert
def hoehe(weg):
    """weg: Strecke, die sich die Platten bewegt haben"""
    a=np.abs(XX-XR); s=np.where(XX>XR,300+(XX-XR)*0+ (a-weg)*66+900,1500+(a-weg)*66+300)   # Lage im wandernden Meeresboden
    r=map_coordinates(fein,[(YY*1.15*66+90+np.where(XX>XR,0,420)),s],order=1,mode='mirror')/1000.; r*=np.clip(a/.35,.25,1)
    lin=np.exp(-(a/.10)**2)*.28*np.sin(YY*9+1.1*np.sin(YY*4))                        # Ruecken ist nicht glatt
    z=gross[None]+r*.75+lin-np.exp(-(a/.045)**2)*.35; z=z*(1-fest)+(h0/1000.)*fest; z=np.where(XX>XT-.4,np.minimum(z,np.where(fest>.5,99,h0/1000.*0+z)),z)
    return ((z+kegel)*ZS).astype(np.float32)
# ---- abtauchende Platte: Oberkante als Kurve, dazu Abstand d (nach unten) und Weg s fuer jeden Punkt der Schnittflaeche
def kurve():
    xs=np.arange(5.8,7.22,.01); zs=gaussian_filter(np.interp(xs,x,np.maximum(gross,-5.6)),26,mode='nearest')*ZS; P=[(a,b) for a,b in zip(xs,zs)]; s=[5.8]; ds=.01; w0=math.degrees(math.atan2(zs[-6]-zs[-1],.05))
    for i in range(1,len(P)): s.append(s[-1]+math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]))
    for i in range(900):
        q=s[-1]; w=np.radians(np.interp(q,[7.2,7.6,8.4,9.8,11.2,13],[w0,17,15,24,33,42])); P.append((P[-1][0]+ds*math.cos(w),P[-1][1]-ds*math.sin(w))); s.append(q+ds)
    return np.array(P),np.array(s)
PK,SK=kurve(); GX,GZ=1500,520; gx=np.linspace(0,XM,GX); gz=np.linspace(BOD-.2,1.0,GZ)
@nb.njit(parallel=True,cache=True)
def abstand(gx,gz,P,S):
    D=np.empty((len(gz),len(gx)),np.float32); L=np.empty_like(D)
    for i in nb.prange(len(gz)):
        for j in range(len(gx)):
            b=1e9; k0=0
            for k in range(0,len(P)):
                d=(gx[j]-P[k,0])**2+(gz[i]-P[k,1])**2
                if d<b: b=d; k0=k
            k=min(max(k0,1),len(P)-2); tx,tz=P[k+1,0]-P[k-1,0],P[k+1,1]-P[k-1,1]; vz=tx*(gz[i]-P[k,1])-tz*(gx[j]-P[k,0]); D[i,j]=-math.sqrt(b) if vz>0 else math.sqrt(b); L[i,j]=S[k0]
    return D,L
DP,LP=abstand(gx,gz,PK,SK)
# ---- Rauschen, periodisch
def rauschen(n,okt,seed,grund=8):
    r=np.random.default_rng(seed); a=np.zeros((n,n),np.float32); g=1.
    for o in range(okt):
        m=grund*2**o
        if m>n: break
        q=r.standard_normal((m,m)).astype(np.float32); u=np.arange(n)*m/n; a+=g*map_coordinates(q,np.meshgrid(u,u,indexing='ij'),order=3,mode='grid-wrap').astype(np.float32); g*=.56
    return (a-a.mean())/a.std()
R1=rauschen(1024,7,1); R2=rauschen(1024,7,2); R3=rauschen(1024,6,3,16)
AZ,EL=math.radians(-13),math.radians(25); fw=np.array((math.sin(AZ)*-1*math.cos(EL),math.cos(AZ)*math.cos(EL),-math.sin(EL))); re=np.array((math.cos(AZ),math.sin(AZ),0.)); ho=np.cross(re,fw); PX=88.; MI=np.array((7.12,0,-.72))+0*fw; SO=np.array((-.55,-.45,.62)); SO/=np.linalg.norm(SO)
def bildort(p): d=np.asarray(p,float)-MI; return W/2+d@re*PX,H/2-d@ho*PX
@nb.njit(cache=True)
def tex(R,u,v):
    n=R.shape[0]; u=(u*n)%n; v=(v*n)%n; i,j=int(v)%n,int(u)%n; fu,fv=u-int(u),v-int(v); i2,j2=(i+1)%n,(j+1)%n; return (R[i,j]*(1-fu)+R[i,j2]*fu)*(1-fv)+(R[i2,j]*(1-fu)+R[i2,j2]*fu)*fv
@nb.njit(cache=True)
def lin(Z,x,y,G):
    ny,nx=Z.shape; u=min(max(x*G-.5,0.),nx-1.001); v=min(max(y*G-.5,0.),ny-1.001); i,j=int(v),int(u); fu,fv=u-j,v-i; return (Z[i,j]*(1-fu)+Z[i,j+1]*fu)*(1-fv)+(Z[i+1,j]*(1-fu)+Z[i+1,j+1]*fu)*fv
@nb.njit(cache=True)
def st(a,b,x): t=min(max((x-a)/(b-a),0.),1.); return t*t*(3-2*t)
@nb.njit(parallel=True,cache=True)
def schatten(Z,SO,G):
    ny,nx=Z.shape; S=np.ones((ny,nx),np.float32)
    for i in nb.prange(ny):
        for j in range(nx):
            z=Z[i,j]+.004; m=0.
            for k in range(1,70):
                t=k*1.3/G; x=(j+.5)/G+SO[0]*t; y=(i+.5)/G+SO[1]*t
                if x<0 or y<0 or x>nx/G or y>ny/G: break
                q=lin(Z,x,y,G)-(z+SO[2]*t)
                if q>m: m=q
            S[i,j]=1-min(m/.012,1.)*.72
    return S
@nb.njit(parallel=True,cache=True)
def schnitt(gx,gz,DP,LP,top,R1,R2,R3,weg,zeit,mag,XT,XR,XV,beben,BZ):
    """Farbe der vorderen Schnittflaeche (linear, 0..1) auf dem Gitter gz x gx"""
    F=np.zeros((len(gz),len(gx),3),np.float32)
    for i in nb.prange(len(gz)):
        for j in range(len(gx)):
            x,z=gx[j],gz[i]; tp=top[j]; tie=tp-z; rechts=x>XT+ .0; d=DP[i,j]; s=LP[i,j]; sl=False
            a=abs(x-XR); mat=0
            if x<=5.85: d=tie; s=x
            elif x<7.0: m_=st(5.85,6.95,x); d=d*m_+tie*(1-m_); s=s*m_+x*(1-m_)
            if x<7.0 and d<0 and tie>=0: d=0.
            dick=.10+.92*math.sqrt(min(a,4.6)/4.6)   # die Platte wird vom Ruecken weg dicker
            if x>5.85: dick=.10+.92*math.sqrt(min(max(s-XR,0.),4.6)/4.6)
            if d>=0 and d<dick and (x<=5.85 or z<=tp+.001): sl=True
            ri=(s-XR) if s>XR else -(XR-s); lauf=s-weg if s>XR else s+weg
            # heisser Mantel als Grund: Farbe nach Tiefe, Schlieren fliessen langsam mit
            tf=min(max((-z)/4.1,0.),1.); zug=math.exp(-max(d-dick,0.)*1.1) if d>0 else 0.; n1=tex(R1,(x-weg*math.tanh((x-XR)/.7)*zug*.8)*.055,z*.16+.02*tex(R2,x*.05,z*.06)); n2=tex(R2,(x-weg*math.tanh((x-XR)/.7)*zug*.8)*.21,z*.45)
            g=.50+.42*tf+.10*n1+.05*n2; r_,g_,b_=.62*g+.12,.17*g*g+.035,.035*g+.012
            if sl:
                kr=.135; n3=tex(R3,lauf*.30,d*.75); n4=tex(R1,lauf*.11,d*.55); kl=tex(R2,lauf*.9,d*.35)
                if d<kr:  # Kruste aus Basalt
                    v=.105+.022*n3+.018*(1. if kl>1.15 else 0.); r_,g_,b_=v*.95,v*1.0,v*1.08
                    if d<.028: r_,g_,b_=.36+.03*n3,.31+.03*n3,.22   # Sediment
                    f=st(.0,.9,abs(ri)); 
                    if d<.028 and f<1: r_=r_*f+v*(1-f); g_=g_*f+v*(1-f); b_=b_*f+v*1.05*(1-f)
                else:
                    v=.20+.028*n3+.03*n4; r_,g_,b_=v*.98,v*.90,v*.66   # fester Mantel, gruenliches Gestein
                    if abs(kl)<.035: r_*=.8; g_*=.8; b_*=.8
                w=st(dick-.16,dick,d); hei=.42*w*w; r_=r_*(1-w*.6)+.42*w*.6; g_=g_*(1-w*.7)+.10*w*.7; b_=b_*(1-w*.8)+.02*w*.8
                if x>XT and d<.02: r_*=.55; g_*=.55; b_*=.55
                hb=st(2.2,5.6,s-XT)*(0.35+.65*st(.0,.6,min(d,dick-d)*-1+.6)); r_+=.16*hb; g_+=.03*hb   # wird unten warm
            elif x>7.0 and d<0 and tie>=0:
                # Kontinent: obere und untere Kruste, fester Mantel, darunter heisser Mantelkeil
                kd=.34+.50*st(8.,11.5,x)-.10*st(13.6,15.,x); ld=kd+.12+.55*st(12.6,14.6,x)+.18*(1-st(8.8,10.6,x)); wel=.03*tex(R1,x*.07,.3)
                fa=tex(R3,x*.13+.35*z,z*.9+.10*tex(R2,x*.10,z*.1)); fl=tex(R1,x*.10+.2*z,z*.55); ko=tex(R2,x*.8,z*.8)
                if tie<ld+wel:
                    if tie<kd*.5+wel: v=.36+.035*fa+.03*fl+.012*ko; r_,g_,b_=v*1.06,v*.86,v*.70
                    elif tie<kd+wel: v=.27+.03*fa+.03*fl+.012*ko; r_,g_,b_=v*1.04,v*.86,v*.76
                    else: v=.21+.028*fa+.02*ko; r_,g_,b_=v*.98,v*.90,v*.66
                    for q in (kd*.5,kd):
                        if abs(tie-q-wel)<.009: r_*=.72; g_*=.72; b_*=.72
                    if tie<.05: r_*=.86; g_*=.84; b_*=.80
                    # Faltung und Stoerungen
                    if abs(math.sin(x*6.2+z*7.+.5*fl))<.035 and tie<kd: r_*=.78; g_*=.78; b_*=.78
            # ---- Magma
            hell=0.
            q=st(1.25,.10,tie)*0.+max(0.,1-a/(.05+.42*st(.10,1.5,tie)))  # Keil unter dem Ruecken
            if tie>0 and tie<1.7:
                n5=tex(R1,x*.32,(z-zeit*.16)*.32); hell+=st(.15,.75,q*(1.05-.35*st(.9,1.7,tie))+.16*n5*min(1.,q*3))*(1-st(1.1,1.7,tie))
                if a<.022+.006*n5 and tie<.3: hell+=1.
            if mag>0 and x>XV-1.3 and x<XV+1.3:
                # Kammer unter dem Vulkan und Schlot
                kz=-.46; ex=(x-XV)/(.34+.05*math.sin(9*z)); ez=(z-kz)/.12; e=math.sqrt(ex*ex+ez*ez)+.10*tex(R2,x*.5,z*.5); hell+=st(1.0,.72,e)*st(.45,.7,mag)
                sw=.016+.007*tex(R1,.2,z*.9-zeit*.12)
                if z>kz and abs(x-XV-.012*math.sin(11*z))<sw and z<kz+(1.35)*st(.62,.95,mag): hell+=1.
                # aufsteigende Tropfen vom Rand der Platte zur Kammer
                for k in range(9):
                    ph=(zeit*.115+k/9.)%1.; zz=-1.62+1.12*ph; xx=XV+.16*math.sin(k*2.4+ph*3)*(1-ph)+.10*(1-ph)
                    if k/9.>mag*1.9+.0: continue
                    ra=.050+.030*math.sin(k*5.1); dd=math.sqrt(((x-xx)/ra)**2+((z-zz)/(ra*1.75))**2)+.12*tex(R2,x*.7+k*.1,z*.7-ph); hell+=st(1.05,.6,dd)*st(0.,.12,ph)*(1-st(.93,1.,ph))*st(.0,.35,mag)
                # hier schmilzt das Gestein: kleine Schmelzflecken
                if d<0 and d>-.30: n6=tex(R3,x*.6,z*.6-zeit*.03); hell+=.75*st(1.0,1.9,n6)*st(.30,.05,-d)*st(.75,.25,abs(x-XV-.05))*st(0.,.3,mag)
            hell=min(hell,1.15)
            if hell>0:
                n7=tex(R3,x*.5,(z-zeit*.14)*.5); mr,mg,mb=1.0,.40+.13*n7+.18*hell,.05+.05*n7; k=min(hell,1.); r_=r_*(1-k)+mr*k*1.12; g_=g_*(1-k)+max(mg,.16)*k; b_=b_*(1-k)+max(mb,.01)*k
            # ---- Erdbeben: Wellen laufen als Ringe vom Herd
            if beben>0 and tie>0:
                bx,bz=9.35,BZ; dd=math.sqrt((x-bx)**2+(z-bz)**2)
                for k in range(4):
                    rr=beben*1.55-k*.34
                    if rr>0: w=math.exp(-((dd-rr)/.045)**2)*math.exp(-rr*.55)*.75; r_=r_*(1-w)+w*1.; g_=g_*(1-w)+w*.97; b_=b_*(1-w)+w*.80
                w=math.exp(-(dd/.075)**2)*math.exp(-beben*.6)*(1-st(2.8,3.6,beben)); r_=r_*(1-w)+1.3*w; g_=g_*(1-w)+1.2*w; b_=b_*(1-w)+.95*w
            F[i,j,0]=max(r_,0.); F[i,j,1]=max(g_,0.); F[i,j,2]=max(b_,0.)
    return F
_k=np.argmin(np.abs(PK[:,0]-9.35)); PKZ=float(PK[_k,1])
@nb.njit(parallel=True,cache=True)
def strahl(Z,SCH,AO,FA,NO,F,gx,gz,fw,re,ho,MI,PX,W,H,XM,YM,BOD,G,SO,zeit,R1,R2,XT):
    B=np.zeros((H,W,4),np.float32); L=30.
    dz=gz[1]-gz[0]; dx=gx[1]-gx[0]
    for iy in nb.prange(H):
        for ix in range(W):
            X=(ix+.5-W/2)/PX; Y=(H/2-iy-.5)/PX; o=MI+X*re+Y*ho-fw*L; t0,t1=0.,1e9; seite=-1
            lo=(0.,0.,BOD); hi=(XM,YM,1.0)
            for k in range(3):
                a=(lo[k]-o[k])/fw[k]; b=(hi[k]-o[k])/fw[k]
                if a>b: a,b=b,a
                if a>t0: t0=a; seite=k
                if b<t1: t1=b
            if t0>=t1: continue
            px,py,pz=o[0]+fw[0]*t0,o[1]+fw[1]*t0,o[2]+fw[2]*t0; wasser=0.; c0=c1=c2=0.; tr=False; wt=-1.
            tp=lin(Z,px,py,G)
            def_=False
            if seite<2:
                if pz<=tp:
                    if seite==1:
                        u=(px-gx[0])/dx; v=(pz-gz[0])/dz; i,j=min(max(int(v),0),F.shape[0]-2),min(max(int(u),0),F.shape[1]-2); fu,fv=u-j,v-i
                        c0=(F[i,j,0]*(1-fu)+F[i,j+1,0]*fu)*(1-fv)+(F[i+1,j,0]*(1-fu)+F[i+1,j+1,0]*fu)*fv; c1=(F[i,j,1]*(1-fu)+F[i,j+1,1]*fu)*(1-fv)+(F[i+1,j,1]*(1-fu)+F[i+1,j+1,1]*fu)*fv; c2=(F[i,j,2]*(1-fu)+F[i,j+1,2]*fu)*(1-fv)+(F[i+1,j,2]*(1-fu)+F[i+1,j+1,2]*fu)*fv
                        kante=st(.0,.03,tp-pz); c0*=.75+.25*kante; c1*=.75+.25*kante; c2*=.75+.25*kante
                    else:
                        j=0 if px<XM/2 else F.shape[1]-1; v=(pz-tp+lin(Z,px,.006,G)-.004-gz[0])/dz; i=min(max(int(v),0),F.shape[0]-1); n=.92+.05*tex(R1,py*.13,pz*.6); c0,c1,c2=F[i,j,0]*.62*n,F[i,j,1]*.62*n,F[i,j,2]*.62*n
                    B[iy,ix,0]=c0; B[iy,ix,1]=c1; B[iy,ix,2]=c2; B[iy,ix,3]=1; continue
                if pz<0 and px<XT+2.6: wt=t0    # Strahl beginnt im Wasser
            # ueber der Oberflaeche weiterlaufen
            t=t0; sch=.012; tref=-1.; vor=pz-tp
            while t<t1:
                t+=sch; qx,qy,qz=o[0]+fw[0]*t,o[1]+fw[1]*t,o[2]+fw[2]*t
                q=qz-lin(Z,qx,qy,G)
                if wt<0 and qz<0 and q>0 and qx<XT+2.6: wt=t-(0-qz)/(-fw[2])
                if q<=0: tref=t-sch*(-q)/(vor-q+1e-9); break
                vor=q
            if tref<0:
                if wt<0: continue
                tref=t1; c0,c1,c2=.02,.07,.13
            else:
                qx,qy=o[0]+fw[0]*tref,o[1]+fw[1]*tref; s_=lin(SCH,qx,qy,G); ao=lin(AO,qx,qy,G); nx,ny,nz=lin(NO[0],qx,qy,G),lin(NO[1],qx,qy,G),lin(NO[2],qx,qy,G); di=max(0.,nx*SO[0]+ny*SO[1]+nz*SO[2]); li=(1.38*di*s_); hi_=(.42+.16*nz)*ao
                c0=lin(FA[0],qx,qy,G)*(li*1.05+hi_*.92); c1=lin(FA[1],qx,qy,G)*(li*1.0+hi_*1.); c2=lin(FA[2],qx,qy,G)*(li*.90+hi_*1.15)
            if wt>=0:
                l=max(tref-wt,0.); e0,e1,e2=math.exp(-l*3.4),math.exp(-l*1.25),math.exp(-l*.80); c0=c0*e0+.010*(1-e0); c1=c1*e1+.115*(1-e1); c2=c2*e2+.24*(1-e2)
                wx,wy=o[0]+fw[0]*wt,o[1]+fw[1]*wt
                if wt>t0+1e-6 or seite==2:   # Blick durch die Wasseroberflaeche: feine Wellen spiegeln den Himmel
                    w=tex(R2,wx*.35+zeit*.012,wy*.55-zeit*.008)+.6*tex(R1,wx*.8-zeit*.02,wy*1.2); sp=.075+.022*w; uf=math.exp(-l*26.)*.35; c0=c0*(1-sp)+.72*sp+uf*.5; c1=c1*(1-sp)+.86*sp+uf*.55; c2=c2*(1-sp)+.98*sp+uf*.55
                else: c0=c0*.55+.012; c1=c1*.62+.055; c2=c2*.66+.11
            B[iy,ix,0]=c0; B[iy,ix,1]=c1; B[iy,ix,2]=c2; B[iy,ix,3]=1
    return B
land=(h0>0)
def bild(zeit,mag=0.,beben=0.,lava=0.,SS=1):
    weg=.16*zeit; Z=hoehe(weg)
    if beben>0:
        r=np.hypot(XX-9.35,(YY)*1.0); 
        for k in range(3):
            q=beben*1.55-.55-k*.34
            if q>0: Z=Z+(.035*math.exp(-q*.6)*np.exp(-((r-q)/.06)**2)).astype(np.float32)*(XX>XT)
    gyy,gxx=np.gradient(Z,1/G); n=1/np.sqrt(1+(gxx*.8)**2+(gyy*.8)**2); NO=(( -gxx*.8*n).astype(np.float32),(-gyy*.8*n).astype(np.float32),n.astype(np.float32)); SCH=cv2.GaussianBlur(schatten(Z,SO,float(G)),(0,0),.8); AO=np.clip(1-6*np.maximum(cv2.GaussianBlur(Z,(0,0),7)-Z,0)-1.2*np.maximum(cv2.GaussianBlur(Z,(0,0),25)-Z,0),.35,1).astype(np.float32)
    a=np.abs(XX-XR); lauf=np.where(XX>XR,a-weg,a-weg+9); ti=map_coordinates(R3,[(YY*.22*1024)%1024,(lauf*.22*1024)%1024],order=1,mode='grid-wrap'); jung=np.exp(-a/.5); mb=np.stack([.33-.20*jung+.03*ti,.30-.17*jung+.03*ti,.24-.12*jung+.025*ti],0)
    fe=(XX>XT)[None]; hang=np.stack([.34+.03*ti,.30+.03*ti,.23+.02*ti],0); FA=np.where(land&(XX>XT),np.moveaxis(farbe,-1,0),np.where(fe,hang,mb))
    gl=np.exp(-(a/.030)**2)*(.75+.35*np.sin(YY*13+zeit*1.2)*np.sin(YY*31)); FA=FA+np.stack([2.2*gl,.75*gl,.10*gl],0)
    rv=np.hypot(XX-XV,YY-YV); asche=np.exp(-(rv/.26)**2); sch=np.array((.20,.17,.16))[:,None,None]; FA=FA*(1-asche)+sch*asche
    if lava>0:
        w=np.arctan2(YY-YV,XX-XV); zun=np.maximum(0,np.cos(w*5+1.3*np.sin(rv*30)))**6; l=zun*np.clip((lava*.34-rv)/.05,0,1)*(rv>.03)+np.exp(-(rv/.035)**2); FA=FA*(1-np.clip(l,0,1))+np.array((3.0,.95,.10))[:,None,None]*np.clip(l,0,1)
    FA=tuple(FA.astype(np.float32)); F=schnitt(gx,gz,DP,LP,np.interp(gx,x,Z[0]).astype(np.float32),R1,R2,R3,weg,zeit,mag,XT,XR,XV,beben,PKZ)
    return strahl(Z,SCH,AO,FA,NO,F,gx,gz,fw,re,ho,MI,PX,W,H,XM,YM,BOD,float(G),SO,zeit,R1,R2,XT)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); HG=np.stack([.80-.14*(yy/H),.85-.11*(yy/H),.88-.08*(yy/H)],-1)
def ton(c): c=np.maximum(c,0); c=np.where(c<.7,c,.7+.3*np.tanh((c-.7)/.3)); return np.clip(np.where(c<=.0031308,c*12.92,1.055*np.power(np.maximum(c,1e-6),1/2.4)-.055),0,1)
def fertig(B):   # weicher Schatten unter dem Block
    s=np.exp(-(((xx-740)/720)**2)**4)*np.exp(-((yy-H+38)/26)**2)*0; bg=HG*(1-.3*s[...,None]); c=B[...,:3]*B[...,3:]+bg*(1-B[...,3:]); return (ton(c)[...,::-1]*255).astype(np.uint8)
if __name__=='__main__':
    import time
    for a in sys.argv[1:]:
        z,m,b,l=map(float,a.split(',')); t=time.time(); cv2.imwrite(f'b{z:g}.png',fertig(bild(z,m,b,l))); print(a,time.time()-t)
