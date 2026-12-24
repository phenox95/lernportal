"""Film „Ein Beben läuft auf Tokio zu“: bewegt Gestein, Wellen und Stadt über den Blender-Bildern.
Aufruf: python3 film.py ERSTES LETZTES [einzelne,Bilder]. Vorher block.py (platte, paesse, nah, nahpaesse, stadt, stadtpaesse), siehe FILM.md.
Einheit im Modell: 1 = 100 km. Bildorte sind Anteile am ganzen Bild (0 bis 1, von links oben)."""
import sys, math, os, numpy as np, cv2, OpenEXR, numba as nb
from scipy.ndimage import distance_transform_edt, gaussian_filter1d
O='/tmp/tok/'; W,H=2160,1215; AW,AH=1440,810; FPS=24; DAUER=20.0; os.makedirs(O+'b',exist_ok=True); cv2.setNumThreads(1)
Z=np.load(O+'orte.npz'); PM=Z['PM']; ST=Z['ST']; TOK=Z['tokio']; NAH=Z['NAH']; YV,ZB,XA,XE,YH=(float(Z[k]) for k in ('YV','ZB','XA','XE','YH'))
TR=np.load(O+'profil.npz')['tr']; NR=(NAH[0],1-NAH[3],NAH[1],1-NAH[2])      # Ausschnitt: links, oben, rechts, unten
def iface(x): d=np.maximum(TR[0]-x,0); return TR[1]-(.10*d+.155*d**1.62)
HERD=np.array([1.02,YV,float(iface(1.02))]); r_=lambda P:np.sqrt(((P-HERD)**2).sum(-1))
VP,VS=.07,.04; BRUCH=5.3; TEMPO=5.0                                            # 100 km je Sekunde; der Film läuft 5-mal so schnell
tau=lambda t:max(0.,(t-BRUCH)*TEMPO)
STT=np.sort(r_(ST))/VP; ALARM=STT[1]+5; film=lambda s:BRUCH+s/TEMPO
T_ALARM,T_P,T_S=film(ALARM),film(r_(TOK)/VP),film(r_(TOK)/VS)
def gl(t,a,b): q=np.clip((t-a)/(b-a),0,1); return q*q*(3-2*q)
def ort2d(P):
    q=np.stack([P[...,0],P[...,1],P[...,2]],-1).astype(np.float32); m=PM.astype(np.float32); w=q@m[3,:3]+m[3,3]; return np.stack([.5+.5*(q@m[0,:3]+m[0,3])/w,.5-.5*(q@m[1,:3]+m[1,3])/w],-1)
# ---------- Kamera: Zeit, Vergrößerung, Mitte
KAM=[(0,1,.5,.5),(.8,1,.5,.5),(2.7,2.25,.60,.70),(5.6,2.25,.60,.70),(7.3,1.75,.50,.60),(9.9,1.75,.50,.60),(11.5,9.3,.430,.5165),(16.2,9.3,.430,.5165),(18.6,1,.5,.5),(20,1,.5,.5)]
def kamera(t):
    for a,b in zip(KAM,KAM[1:]):
        if t<=b[0]:
            q=gl(t,a[0],b[0]); z=math.exp(math.log(a[1])*(1-q)+math.log(b[1])*q)
            if abs(a[1]-b[1])<1e-6: k=q
            else: k=(1/z-1/a[1])/(1/b[1]-1/a[1])                                # Mitte so führen, dass der Zoom auf einen Punkt zuläuft
            return z,a[2]+(b[2]-a[2])*k,a[3]+(b[3]-a[3])*k
    return KAM[-1][1:]
# ---------- Bilder und Orte laden
def pyr(a,n):
    L=[a]
    for _ in range(n): L.append(cv2.resize(L[-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
    return L
def lade(n): a=cv2.imread(O+n,cv2.IMREAD_UNCHANGED); return a[...,[2,1,0]+([3] if a.shape[2]==4 else [])]
def orte(n):
    c=[q.channels for q in OpenEXR.File(O+n).parts if 'Position' in q.name()][0]; p=np.stack([[v for k,v in c.items() if k.endswith('.'+q)][0].pixels for q in 'XYZ'],-1)
    p=p[...,:3].astype(np.float32); return p
def fuellen(p,m,weite):                                                         # Orte über den Rand hinaus fortsetzen, damit Kanten mitwandern
    d,(i,j)=distance_transform_edt(~m,return_indices=True); return p[i,j],np.exp(-(d/weite)**2).astype(np.float32)
def block(p): return (p[...,2]>ZB+.004)&(p[...,0]>XA-.02)&(p[...,0]<XE+.02)&(p[...,1]>YV-.02)&(p[...,1]<YH+.02)&(np.abs(p).sum(-1)>0)
def stationen(p):
    s=np.zeros(p.shape[:2],np.int16)
    for i,(x,y,z) in enumerate(ST): h=p[...,2]-z; s[(h>.003)&(np.hypot(p[...,0]-x,p[...,1]-y)<.044*(1-h/.1)+.004)]=i+1
    return s
def ebene(bild,ort,n,rahmen,weite):
    p=orte(ort); m=block(p); q,g=fuellen(p,m,weite); return dict(b=pyr(lade(bild)[...,:3],n),p=q,g=g,m=m.astype(np.float32),s=stationen(p),r=rahmen)
VOLL=(0,0,1,1); G=ebene('platte.png','orte.exr',1,VOLL,45); N=ebene('nah.png','nahorte.exr',3,NR,60)
q=N['b'][0]; dunkel=cv2.dilate((q.max(-1)<52).astype(np.uint8),np.ones((5,5),np.uint8)); N['b']=pyr(cv2.inpaint(q,dunkel,3,cv2.INPAINT_TELEA),3)   # Boden unter den Häusern ist schwarz, weil dort kein Licht hinkommt
sp=orte('stadtorte.exr'); sq,_=fuellen(sp,np.abs(sp).sum(-1)>0,1); sa=lade('stadt.png').astype(np.float32); sa[...,:3]*=sa[...,3:]/255; SM=np.abs(sp).sum(-1)>0; S=dict(b=pyr(sa.astype(np.uint8),3),p=sq,r=NR); STIEF=(sq@PM[3,:3]+PM[3,3]).astype(np.float32)
qt=np.where(SM,STIEF,99).astype(np.float32); SM&=~(cv2.erode(qt,np.ones((5,5),np.uint8))<STIEF-.03)          # Mischfarben hinter einer Hauskante nicht mitnehmen
# Rinne je Breite, für die Grenze der Platten an der Oberfläche
xs,ys,ZZ=Z['xs'],Z['ys'],Z['Z']; k=xs>1.2; XR=gaussian_filter1d(xs[k][np.argmin(np.where(k[k][None],cv2.GaussianBlur(ZZ[:,k].astype(np.float32),(0,0),14),9),1)],70)
# ---------- Bewegung im Gestein
def spannung(t):
    if t<BRUCH: return float(gl(t,1.4,5.2))
    a=t-BRUCH; return -.28*math.exp(-a*5)*math.sin(a*22) if a>.12 else 1-a/.12
def huelle(a,steigt,dauer): return np.where(a>0,np.clip(a/steigt,0,1)*np.exp(-np.maximum(a,0)/dauer),0)
RT=float(r_(TOK)); KAPPA=lambda t:1-.85*float(gl(kamera(t)[0],2.5,6))                 # ganz nah: lange Wellen, damit die Stadt als Ganzes schwingt
def bewegung(p,t):
    x,y,z=p[...,0],p[...,1],p[...,2]; u=np.zeros(p.shape,np.float32); s=spannung(t)
    if abs(s)>1e-3:
        xr=np.interp(y,ys,XR).astype(np.float32); d=xr-x; kont=(z>iface(x)-.002)&(d>-.02); k=.075*s*np.exp(-np.maximum(d,0)/.75)*np.clip((d+.02)/.05,0,1)*kont; u[...,0]-=.93*k; u[...,2]-=.36*k
    if t>BRUCH:
        r=r_(p)+1e-4; e=(p-HERD)/r[...,None]; ab=np.clip(1.15-.16*r,.3,1); aus=1-gl(t,16.4,18.2)
        ap=t-film(r/VP); as_=t-film(r/VS); w0=(RT-r)*(1-KAPPA(t))/TEMPO; a=.0055*ab*aus*huelle(ap,.12,.9)*np.sin((ap-w0/VP)*19); u+=e*a[...,None]
        b=.013*ab*aus*huelle(as_,.15,1.5)*np.sin((as_-w0/VS)*14.5); q=-e*e[...,2:]; q[...,2]+=1; q/=np.sqrt((q*q).sum(-1))[...,None]+1e-3; u+=q*b[...,None]; u[...,0]+=.6*b
    return u
def schwanken(p,t):                                                             # Häuser biegen sich, oben am meisten
    h=np.clip(p[...,2]-.006,0,.2); r=r_(p); ap=t-film(r/VP); as_=t-film(r/VS); f=1-gl(t,16.4,18.2); w0=(RT-r)*.85/TEMPO; w=np.sin((as_-w0/VS)*10.5)*huelle(as_,.25,1.9)*.27*f+np.sin((ap-w0/VP)*21)*huelle(ap,.1,1.0)*.035*f
    u=np.zeros(p.shape,np.float32); k=h*(.55+4.5*h); u[...,0]=k*w*1.3; u[...,2]=-k*np.abs(w)*.15; return u
@nb.njit
def vorwaerts(dx,dy,tief,da,aus):                                                # Verschiebung je Ziel-Bildpunkt; das vordere Haus gewinnt
    H_,W_=tief.shape; zb=np.full((H_,W_),1e9,np.float32)
    for j in range(H_):
        for i in range(W_):
            if not da[j,i]: continue
            x=int(round(i+dx[j,i])); y=int(round(j+dy[j,i]))
            for b in range(max(0,y-1),min(H_,y+2)):
                for a in range(max(0,x-1),min(W_,x+2)):
                    if tief[j,i]<zb[b,a]-.004 or (a==x and b==y and tief[j,i]<zb[b,a]+.002): zb[b,a]=min(zb[b,a],tief[j,i]); aus[b,a,0]=dx[j,i]; aus[b,a,1]=dy[j,i]
def stadtweg(t):
    p=S['p']; h,w=p.shape[:2]; d=ort2d(p+bewegung(p,t)+schwanken(p,t))-ort2d(p); s=np.array([w/(NR[2]-NR[0]),h/(NR[3]-NR[1])],np.float32); d=(d*s).astype(np.float32)
    aus=np.full_like(d,9e4); vorwaerts(d[...,0],d[...,1],STIEF,SM,aus); return aus/s
# ---------- ein Bild
u0,v0=np.meshgrid((np.arange(W)+.5)/W-.5,(np.arange(H)+.5)/H-.5); u0=u0.astype(np.float32); v0=v0.astype(np.float32)
def hol(L,r,U,V,z,rand=cv2.BORDER_REPLICATE):
    br=L[0].shape[1]/(r[2]-r[0])/(z*W); k=min(len(L)-1,max(0,int(math.floor(math.log2(max(br,1))+.35)))); a=L[k]; h,w=a.shape[:2]
    return cv2.remap(a,((U-r[0])/(r[2]-r[0])*w-.5).astype(np.float32),((V-r[1])/(r[3]-r[1])*h-.5).astype(np.float32),cv2.INTER_LINEAR,borderMode=rand)
def naechst(a,r,U,V,rand=cv2.BORDER_REPLICATE,art=cv2.INTER_NEAREST): h,w=a.shape[:2]; return cv2.remap(a,((U-r[0])/(r[2]-r[0])*w-.5).astype(np.float32),((V-r[1])/(r[3]-r[1])*h-.5).astype(np.float32),art,borderMode=rand)
def misch(c,f,a): c+=(np.array(f,np.float32)-c)*a[...,None]
def ring(r,R,b,z): px=.0048/z; return np.clip((b-np.abs(r-R))/px+.5,0,1)
def malen(E,U,V,z,t,b=None):
    p=naechst(E['p'],E['r'],U,V,art=cv2.INTER_LINEAR if z>2.5 else cv2.INTER_NEAREST); g=naechst(E['g'],E['r'],U,V); m=naechst(E['m'],E['r'],U,V); d=(ort2d(p+bewegung(p,t))-ort2d(p))*g[...,None]
    U2,V2=U-d[...,0],V-d[...,1]; c=hol(E['b'],E['r'],U2,V2,z).astype(np.float32); x,y,h=p[...,0],p[...,1],p[...,2]
    vorn=m*(y<YV+.004); r=r_(p); fein=(1.75/max(z,1.))**.55
    # abtauchende Platte: Risse wandern mit, an der Grenze steigt die Spannung
    if vorn.any() and t<19.9:
        u=iface(x)-h; q=np.where(x<TR[0],np.hypot(1,.10+.25*np.maximum(TR[0]-x,0)**.62),1.); s=(TR[0]-x)*q+u*.55; ad=.10*(spannung(t) if t<BRUCH else 1.0)
        n=.012*np.sin(u*70)+.008*np.sin(u*173+1); k=np.abs(((s-ad+n)/.42)%1-.5)*.42; pl=vorn*(u>.03)*(u<.40); c*=(1-.42*pl*np.clip(1.4-k/.0045,0,1))[...,None]
        sg=spannung(t) if t<BRUCH else math.exp(-(t-BRUCH)*3); 
        if sg>.01: gl_=np.exp(-(u/.035)**2)*np.exp(-((x-1.02)/.52)**4)*vorn*sg; misch(c,(255,96,30),np.clip(gl_*.85,0,1)); misch(c,(255,226,150),np.clip(np.exp(-(u/.010)**2)*np.exp(-((x-1.02)/.46)**4)*vorn*sg*.8,0,1))
    # Messstationen werden gelb, sobald die schnelle Welle da ist
    st=naechst(E['s'],E['r'],U2,V2)
    if t>BRUCH and t<18.9:
        an=np.array([0]+[float(gl(t,film(q),film(q)+.12)) for q in r_(ST)/VP])*(1-gl(t,17.6,18.8)); k=an[st].astype(np.float32); hell=c.mean(-1,keepdims=True)/215; c+=(np.array((255,196,0),np.float32)*np.clip(hell,.35,1.1)-c)*k[...,None]*.92
        for (sx,sy,_),q in zip(ST,r_(ST)/VP):
            a=t-film(q)
            if 0<a<.7: R=np.hypot(x-sx,y-sy); misch(c,(255,214,60),ring(R,.05+.13*a,.007*fein,z)*m*(h>-.3)*(st==0)*(1-a/.7))
    if t>BRUCH:
        a=t-BRUCH; RP,RS=VP*tau(t),VS*tau(t); aus=1-gl(t,16.6,18.0); fl=np.clip((RS-r)/.02,0,1)*np.exp(-np.maximum(RS-r,0)/.55)*m; misch(c,(214,58,30),fl*.15*aus)
        k=aus*np.clip(1.25-.17*RP,.25,1); misch(c,(255,255,255),ring(r,RP,.013*fein,z)*m*.75*k); misch(c,(18,63,130),ring(r,RP,.0062*fein,z)*m*k)
        k=aus*np.clip(1.25-.17*RS,.35,1); misch(c,(255,255,255),ring(r,RS,.024*fein,z)*m*.75*k); misch(c,(196,38,18),ring(r,RS,.015*fein,z)*m*k)
        # Herd
        w=np.arctan2(h-HERD[2],x-HERD[0]); gr=1+1.4*math.exp(-a*5); sr=(.062+.032*np.cos(8*w))*gr; px=.0048/z
        misch(c,(255,240,200),np.exp(-(r/(.05+.5*min(a,.5)))**2)*vorn*math.exp(-a*3.2)); misch(c,(60,14,8),np.clip((sr+.013-r)/px,0,1)*vorn); misch(c,(236,62,28),np.clip((sr-r)/px,0,1)*vorn)
    # Alarm: Ringe um Tokio
    if T_ALARM<t<T_S+.6:
        R=np.hypot(x-TOK[0],(y-TOK[1])*1.0); a=t-T_ALARM
        for j in range(3):
            q=(a/1.5+j/3)%1
            if a/1.5+j/3>=j/3+0 and a>j*.5: misch(c,(255,150,0),ring(R,.13+.16*q,.0085*(1.75/z)**.35,z)*m*(h>-.02)*(y>YV+.004)*math.sin(math.pi*min(1,q*1.15+.05))*.95)
    return c
def frame(t):
    z,mu,mv=kamera(t)
    if T_S<t<17: a=t-T_S; k=.0016*math.exp(-a/1.4)/z*gl(z,4,9)*min(a*4,1); mu+=k*math.sin(a*31); mv+=k*math.cos(a*27)*.7*1.78
    U=mu+u0/z; V=mv+v0/z; nah=U[0,0]>NR[0] and U[0,-1]<NR[2] and V[0,0]>NR[1] and V[-1,0]<NR[3]
    if not nah: c=malen(G,U,V,z,t)
    a,b=max(NR[0],U[0,0]),min(NR[2],U[0,-1]); i0,i1=int((a-U[0,0])*z*W),int(math.ceil((b-U[0,0])*z*W)); a,b=max(NR[1],V[0,0]),min(NR[3],V[-1,0]); j0,j1=int((a-V[0,0])*z*H),int(math.ceil((b-V[0,0])*z*H)); f=(slice(j0,j1),slice(i0,i1)); u,v=U[f],V[f]
    n=malen(N,u,v,z,t); d=naechst(stadtweg(t),NR,u,v); s=hol(S['b'],NR,u-d[...,0],v-d[...,1],z,cv2.BORDER_CONSTANT).astype(np.float32); al=s[...,3:]/255
    rot=0
    if T_S<t<16.8: rot=.05*math.exp(-(t-T_S)/1.6)
    n=n*(1-al)+s[...,:3]*(1-rot)+np.array((214,58,30),np.float32)*rot*al
    if nah: c=n
    else: k=np.clip(np.minimum(np.minimum(u-NR[0],NR[2]-u),np.minimum(v-NR[1],NR[3]-v))/.010,0,1)[...,None]; c[f]=c[f]*(1-k)+n*k
    return cv2.resize(np.clip(c,0,255).astype(np.uint8),(AW,AH),interpolation=cv2.INTER_AREA)
def ort_im_film(P,t): z,mu,mv=kamera(t); q=ort2d(np.asarray(P,np.float32)); return ((q[0]-mu)*z+.5)*100,((q[1]-mv)*z+.5)*100
if __name__=='__main__':
    print('Alarm',round(ALARM,1),'P',round(float(r_(TOK)/VP),1),'S',round(float(r_(TOK)/VS),1),'im Film',round(T_ALARM,2),round(float(T_P),2),round(float(T_S),2))
    J=[int(round(float(x)*FPS)) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(int(sys.argv[1]),int(sys.argv[2]))
    for i in J: cv2.imwrite(O+f'b/{i:04d}.png',frame(i/FPS)[...,::-1])
