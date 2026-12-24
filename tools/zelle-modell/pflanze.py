"""Pflanzenzelle als räumliches Modell: Formen als Abstandsfelder, Schnittfläche gemalt nach echten Aufnahmen vom Tabakblatt (EMPIAR-11831).
    python3 pflanze.py ORDNER [BREITE] [SCHNITTE]   ->  pflanze-0..6.png und mikro-pflanze-1..6.png     Maße in Mikrometern"""
import sys, os, math, numpy as np
from numba import njit, prange
from scipy import ndimage as N
from PIL import Image
G=.1; HX,HY,HZ=19.,7.6,10.5; WAND,MEM,PLA=.62,.16,.75; SCHNITTE=[99.,5.6,3.2,1.9,-.2,-2.4,-4.9]
r=np.random.default_rng(11)
ax=[np.arange(-h-1.5,h+1.5,G,dtype='f4') for h in(HX,HY,HZ)]; X,Y,Z=np.meshgrid(*ax,indexing='ij',sparse=True); O=np.array([a[0] for a in ax]); FORM=tuple(len(a) for a in ax)
def aussen(x,y,z):
    x=x+.55*np.sin(y*.21+.6)+.45*np.sin(z*.27+2); y=y+.35*np.sin(x*.17+1.1)+.22*np.sin(z*.31); z=z+.55*np.sin(x*.15+.2)+.25*np.sin(y*.3+1)
    R=4.2; a,b,c=np.abs(x)-HX+R,np.abs(y)-HY+R,np.abs(z)-HZ+R
    return np.sqrt(np.maximum(a,0)**2+np.maximum(b,0)**2+np.maximum(c,0)**2)+np.minimum(np.maximum(a,np.maximum(b,c)),0)-R
A=aussen(X,Y,Z).astype('f4')
def nach_innen(p):
    e=.05; g=np.array([aussen(*(p+e*v))-aussen(*(p-e*v)) for v in np.eye(3)]); return -g/np.linalg.norm(g)
def rahmen(n,w):
    a=np.cross(n,[.3,.9,.2]); a/=np.linalg.norm(a); b=np.cross(n,a); return np.stack([a*math.cos(w)+b*math.sin(w),-a*math.sin(w)+b*math.cos(w),n])
KM=np.array([-14.2,-1.0,1.0]); KG=np.array([3.0,3.5,3.8])
# Chloroplasten liegen flach an der Wand, Mitochondrien in den Lücken
def punkte(zahl,abst,tiefe,rest=(),ra=0):
    L=[]
    for _ in range(zahl):
        p=r.uniform([-HX,-HY,-HZ],[HX,HY,HZ])
        for _ in range(12):
            d=aussen(*p); n=nach_innen(p); p=p+n*(d+tiefe)
        if abs(aussen(*p)+tiefe)>.1 or np.linalg.norm((p-KM)/(KG+1.6))<1: continue
        if all(np.linalg.norm(p-q[0])>abst for q in L) and all(np.linalg.norm(p-q[0])>ra for q in rest): L.append((p,nach_innen(p)))
    return L
CHL=[]
for p,n in punkte(5000,4.45,WAND+MEM+.2+1.05):
    g=np.array([r.uniform(2.15,2.75),r.uniform(1.8,2.2),r.uniform(.9,1.15)]); D=rahmen(n,r.uniform(0,6.3)); q=np.random.default_rng(len(CHL)+50)
    st=[]
    for _ in range(120):
        c=q.uniform(-1,1,3)*g*[.85,.85,.62]
        if np.linalg.norm(c/g)<.83: st.append((*c,q.uniform(.22,.42),q.uniform(.10,.26)))
    sk=[(q.uniform(-.9,.9),q.uniform(-.7,.7),q.uniform(-.2,.2),q.uniform(.5,.85),q.uniform(.4,.6),q.uniform(.22,.36)) for _ in range(q.choice([0,0,0,1,1,2]))]
    CHL.append((p,g,D,np.array(st),sk))
MIT=[]
for p,n in punkte(2500,2.1,WAND+MEM+.62,CHL,2.8):
    D=rahmen(n,r.uniform(0,6.3)); MIT.append((p,r.uniform(.34,.44),r.uniform(.5,1.1),D))
print(len(CHL),'Chloroplasten',len(MIT),'Mitochondrien',flush=True)
def kasten(p,R):
    s=[]
    for i in range(3): a=max(0,int((p[i]-R-O[i])/G)); b=min(FORM[i],int((p[i]+R-O[i])/G)+2); s.append(slice(a,b))
    return tuple(s)
def lokal(p,D,s): d=[X[s[0]]-p[0],Y[:,s[1]]-p[1],Z[:,:,s[2]]-p[2]]; return [D[k,0]*d[0]+D[k,1]*d[1]+D[k,2]*d[2] for k in range(3)]
def ellipse(l,g): a=np.sqrt(sum((l[i]/g[i])**2 for i in range(3))); b=np.sqrt(sum((l[i]/g[i]**2)**2 for i in range(3)))+1e-6; return a*(a-1)/b
C=np.full(FORM,9.,'f4'); M=np.full(FORM,9.,'f4')
for p,g,D,_,_ in CHL: s=kasten(p,4.3); C[s]=np.minimum(C[s],ellipse(lokal(p,D,s),g))
for p,ra,le,D in MIT:
    s=kasten(p,2.4); l=lokal(p,D,s); l[1]=l[1]-.25*l[0]**2*.6; t=np.clip(l[0],-le,le); M[s]=np.minimum(M[s],np.sqrt((l[0]-t)**2+l[1]**2+l[2]**2)-ra*(1+.10*np.sin(l[0]*6)))
s=kasten(KM,7); K=np.full(FORM,9.,'f4'); K[s]=ellipse(lokal(KM,np.eye(3),s),KG).astype('f4'); K+=.16*np.sin(X*1.1)*np.sin(Y*1.2+1)*np.sin(Z*.9)
# Vakuole: alles, was Plasma und Organellen frei lassen, mit weichen Übergängen
k=1.0; sm=lambda a,b: np.minimum(a,b)-np.maximum(k-np.abs(a-b),0)**2/(4*k)
V=-(A+WAND+MEM+PLA*(1+.25*np.sin(X*.8)*np.sin(Z*.7+1))); V=sm(sm(V,C-.32),sm(K-.45,M-.10)); V=N.gaussian_filter(V,1.6); V=(-V).astype('f4')      # <0: in der Vakuole
@njit(inline='always')
def tri(F,x,y,z):
    i=int(x);j=int(y);l=int(z)
    if x<0 or y<0 or z<0 or i>=F.shape[0]-1 or j>=F.shape[1]-1 or l>=F.shape[2]-1: return 1.
    a=x-i;b=y-j;c=z-l
    return ((F[i,j,l]*(1-c)+F[i,j,l+1]*c)*(1-b)+(F[i,j+1,l]*(1-c)+F[i,j+1,l+1]*c)*b)*(1-a)+((F[i+1,j,l]*(1-c)+F[i+1,j,l+1]*c)*(1-b)+(F[i+1,j+1,l]*(1-c)+F[i+1,j+1,l+1]*c)*b)*a
@njit(inline='always')
def feld(A,V,M,x,y,z,cy):       # Abstand zur Oberfläche und Klasse: 0 Wand außen, 1 Haut der Vakuole, 2 Mitochondrium, 3 Schnittfläche
    a=tri(A,x,y,z); v=-tri(V,x,y,z); b=a;q=0
    if v>b: b=v;q=1
    s=(y-cy)*.1
    if s>b: b=s;q=3
    if s>0 and s<.75:
        m=tri(M,x,y,z)
        if m<b: b=m;q=2
    return b,q
@njit(parallel=True)
def strahl(A,V,M,W,H,PX,u,d,L,O,cy,unten,oben,mitte):
    T=np.full((H,W),np.nan);Q=np.full((H,W),-1,np.int8);P=np.zeros((H,W,3),np.float32);NO=np.zeros((H,W,3),np.float32);SC=np.ones((H,W),np.float32)
    for j in prange(H):
        for i in range(W):
            a=(i+.5-W/2)*PX;b=(H/2-j-.5)*PX; ox=a+mitte[0];oy=b*u[1]+mitte[1];oz=b*u[2]+mitte[2]
            t=(oben-oy)/d[1];te=(unten-oy)/d[1]
            while t<te:
                x=(ox-O[0])/.1;y=(oy+t*d[1]-O[1])/.1;z=(oz+t*d[2]-O[2])/.1
                f,q=feld(A,V,M,x,y,z,cy)
                if f<.006:
                    T[j,i]=t;Q[j,i]=q;P[j,i,0]=x*.1+O[0];P[j,i,1]=y*.1+O[1];P[j,i,2]=z*.1+O[2];h=.8
                    if q==3: n0=0.;n1=1.;n2=0.
                    else:
                        n0=feld(A,V,M,x+h,y,z,1e9)[0]-feld(A,V,M,x-h,y,z,1e9)[0] if q!=2 else tri(M,x+h,y,z)-tri(M,x-h,y,z)
                        n1=feld(A,V,M,x,y+h,z,1e9)[0]-feld(A,V,M,x,y-h,z,1e9)[0] if q!=2 else tri(M,x,y+h,z)-tri(M,x,y-h,z)
                        n2=feld(A,V,M,x,y,z+h,1e9)[0]-feld(A,V,M,x,y,z-h,1e9)[0] if q!=2 else tri(M,x,y,z+h)-tri(M,x,y,z-h)
                    s=math.sqrt(n0*n0+n1*n1+n2*n2)+1e-9;n0/=s;n1/=s;n2/=s;NO[j,i,0]=n0;NO[j,i,1]=n1;NO[j,i,2]=n2
                    e=.25;g=1.
                    while e<22:
                        f,_=feld(A,V,M,x+(n0*.12+L[0]*e)*10,y+(n1*.12+L[1]*e)*10,z+(n2*.12+L[2]*e)*10,cy)
                        g=min(g,9*f/e+.35)
                        if g<=.0: g=0.;break
                        e+=max(.08,f*.8)
                        if y*.1+O[1]+L[1]*e>min(oben,cy+1.5): break
                    SC[j,i]=max(0.,min(1.,g));break
                t+=max(.02,f*.75)
    return T,Q,P,NO,SC
lin=lambda h:(np.array([int(h[i:i+2],16) for i in(1,3,5)])/255.)**2.2
def rausch(s,saat): g=N.gaussian_filter(np.random.default_rng(saat).normal(0,1,(1024,1024)),s,mode='wrap'); return (g/g.std()).astype('f4')
R1,R3,R9=rausch(1,1),rausch(3.2,2),rausch(10,3)
def ra(R,x,z,m): return N.map_coordinates(R,[(x*m)%1024,(z*m)%1024],order=1,mode='grid-wrap')
hart=lambda d,w: np.clip(.5-d/w,0,1)
def probe(F,x,y,z): return N.map_coordinates(F,[(x-O[0])/G,(y-O[1])/G,(z-O[2])/G],order=1,mode='nearest')
def malen(x,y,z,px,grau=False):
    """Farbe der Schnittfläche an den Punkten; grau=True: Dichte wie im Elektronenmikroskop"""
    F=(lambda a,b:np.full(3,b)) if grau else (lambda a,b:lin(a)); w=1.4*px
    a,v,m,c,kk=[probe(q,x,y,z) for q in(A,V,M,C,K)]; n1,n3,n9=ra(R1,x,z,34),ra(R3,x,z,34),ra(R9,x,z,34)
    def ueber(B,al,f): return B*(1-al[:,None])+al[:,None]*f
    B=F('#f1e3bd',.66)*np.clip(1+.09*n1+.07*n3+.05*n9,.4,1.4)[:,None]                                   # Plasma
    B=ueber(B,.55*hart(1.35-n3,.5)*hart(.2-n9,.8),F('#a98d5e',.34))                                     # Körnchen
    er=np.abs(ra(R9,x+31,z+7,20)+.25*n9); B=ueber(B,.5*hart(er-.045,.06),F('#8f7a55',.30))                 # feine Häutchen im Plasma
    schicht=.5+.5*np.sin((a+.05*n9)*2*np.pi/.135); B=ueber(B,hart(-(a+WAND),w),(F('#9db56c',.60)*(1-schicht[:,None])+F('#d3dda4',.82)*schicht[:,None])*np.clip(1+.05*n3,.7,1.3)[:,None])
    B=ueber(B,np.exp(-((a+WAND+MEM/2)/(MEM*.42))**2),F('#a8402f',.12))                                 # Zellmembran
    for p,g,D,st,sk in CHL:                                                                              # Chloroplasten
        s=np.nonzero((np.abs(x-p[0])<3.2)&(np.abs(z-p[2])<3.2)&(c<.1)&(np.abs(y-p[1])<3.2))[0]
        if not len(s): continue
        d=np.stack([x[s]-p[0],y[s]-p[1],z[s]-p[2]]); l=D@d; e=ellipse(l,g); q=e<.12
        if not q.any(): continue
        s=s[q];l=l[:,q];e=e[q]; f=F('#a5cc6d',.50)*np.clip(1+.06*n1[s]+.05*n3[s],.5,1.5)[:,None]; W_=.05*n9[s]+.12*(l[0]/g[0])**2*np.sign(p[1]+.1)
        l3=l[2]+W_; blatt=.5+.5*np.cos(l3*2*np.pi/.115)
        for h in(-.55,-.2,.12,.46): f=ueber(f,.75*hart(np.abs(l3-h*g[2]*(1+.1*n9[s]))-.022,w)*hart(e+.18,.15),F('#3f7d2c',.12))
        for a1,a2,a3,ro,ho in st:
            i=np.maximum(np.hypot(l[0]-a1,l[1]-a2)-ro,np.abs(l3-a3)-ho); f=ueber(f,hart(i,w)*hart(e+.1,.1),F('#1f5a1b',.06)*(1-.0)+(F('#5c9a3c',.24)-F('#1f5a1b',.06))*(blatt**2)[:,None])
        for a1,a2,a3,g1,g2,g3 in sk:
            i=(np.sqrt(((l[0]-a1)/g1)**2+((l[1]-a2)/g2)**2+((l3-a3)/g3)**2)-1)*g3; f=ueber(f,hart(i-.05,w)*hart(e+.1,.1),F('#eef3d2',.95)); f=ueber(f,hart(i,w)*hart(e+.1,.1),F('#dfe3bd',.72))
        f=ueber(f,np.exp(-((e+.035)/.035)**2)*.9,F('#2f6a24',.14)); B[s]=B[s]*(1-hart(e,w))[:,None]+hart(e,w)[:,None]*f
    ch=hart(.15-(n9*.8+n3*.35)+.0,.35)*.75; rn=np.clip(np.exp(-((kk+.18)/.14)**2)*(.6+.4*n9),0,1); f=F('#c5b6ea',.70)*np.clip(1+.07*n1,.6,1.4)[:,None]; f=ueber(f,np.clip(ch+rn,0,1),F('#6a5aa8',.36))
    nu=np.sqrt((x-KM[0]-.4)**2+(y-KM[1]-1.2)**2+(z-KM[2]-.6)**2)-1.15+.08*n9; f=ueber(f,hart(nu,.1),F('#4b3b86',.22)*np.clip(1+.12*n3,.5,1.5)[:,None]); f=ueber(f,np.exp(-((kk+.03)/.045)**2),F('#40336f',.10))
    B=B*(1-hart(kk,w))[:,None]+hart(kk,w)[:,None]*f                                                       # Zellkern
    f=F('#e08a63',.42)*np.clip(1+.05*n1,.6,1.4)[:,None]; f=ueber(f,hart(np.abs(np.sin((x*.8+z*.6)*21+n9*.8))-.10,.35)*.8*hart(m+.07,.05),F('#a94f30',.20)); f=ueber(f,np.exp(-((m+.03)/.035)**2),F('#a04427',.10)); B=B*(1-hart(m,w))[:,None]+hart(m,w)[:,None]*f
    B=ueber(B,np.exp(-(v/.055)**2)*(a<-WAND),F('#3f7f97',.10))                                             # Haut der Vakuole
    if grau: B=ueber(B,hart(v,w)*(a<-WAND),np.full(3,.93)); B=ueber(B,hart(-a,w),np.full(3,.96))
    return B
LI=np.array([-.45,.78,-.43]); LI/=np.linalg.norm(LI); ne=math.radians(48); u=np.array([0,math.cos(ne),math.sin(ne)]); d=np.array([0,-math.sin(ne),math.cos(ne)])
def modell(nr,aus,B0):
    W=int(B0*1.5)//2*2; H=W*9//16; PX=47./W; cut=SCHNITTE[nr]; cy=(cut-O[1])/G;  unten=-HY-.9; MI=np.array([0,-.3,-.2])
    T,Q,P,NO,SC=strahl(A,V,M,W,H,PX,u,d,LI,O,cy,unten,HY+1.4,MI); da=np.isfinite(T)&~((Q==0)&(P[...,1]>cut-.15)&((NO*d).sum(2)>-.35)); Q[~da]=-1; T=np.where(da,T,np.nan); x,y,z=[P[...,i] for i in range(3)]; F=np.zeros((H,W,3)); m=Q==3
    if m.any(): F[m]=malen(x[m],np.full(m.sum(),cut),z[m],PX)
    m=Q==2; F[m]=lin('#cf6a45')
    m=Q==0; f1=ra(R3,x[m]*2+z[m],y[m]*2.5+z[m],9); f2=ra(R9,x[m]+y[m],z[m]+y[m]*.4,14); F[m]=lin('#b4c98c')*(1+.05*f1+.09*f2)[:,None]
    m=Q==1; c=probe(C,x[m],y[m],z[m]); kn=probe(K,x[m],y[m],z[m]); b=lin('#a9cdd0')*np.ones((m.sum(),1)); g=np.clip(1-(c-.25)/.35,0,1)[:,None]*.95; b=b*(1-g)+g*(lin('#5f9c38')*(1+.16*np.clip(ra(R3,x[m]+y[m]*.7,z[m]+y[m]*.7,30),-1.5,1.5)[:,None])-.10*lin('#3d6f2a')*np.clip(ra(R1,x[m]+y[m]*.7,z[m]+y[m]*.7,16),0,2)[:,None]); g=np.clip(1-(kn-.3)/.6,0,1)[:,None]*.8; b=b*(1-g)+g*(lin('#8a7fc4')*(1+.14*np.clip(ra(R9,x[m]+y[m]*.7,z[m]+y[m]*.7,26),-1.6,1.6)[:,None]-.10*np.clip(ra(R1,x[m]+y[m]*.7,z[m]+y[m]*.7,14)-.4,0,2)[:,None]))
    t=np.clip((cut-y[m])/16,0,1)[:,None]; F[m]=b*(1-.45*t)+.45*t*lin('#3f86a6')
    n=NO.copy(); m=Q==0; X_=np.nan_to_num(x);Y_=np.nan_to_num(y+.6*z); fa1=ra(R1,X_*3+Y_*4,Y_*26-X_*19,1.6); fa2=ra(R1,X_*3-Y_*4+300,Y_*26+X_*19,1.6); h=.35*ra(R3,x*2.2+z,y*2.6+z,8)+.3*ra(R9,x+z,y*1.4+z,12)+.55*(fa1+fa2); n[...,0]+=m*np.gradient(h,axis=1)*1.3; n[...,1]-=m*np.gradient(h,axis=0)*1.3; n/=np.linalg.norm(n,axis=2,keepdims=True)+1e-9
    diff=np.clip((n*LI).sum(2),0,1); him=.5+.5*n[...,1]; t=np.where(da,T,np.nanmax(T[da])+3); ao=np.zeros((H,W)); gs=0
    for q,w in((.15,.7),(.5,1.),(1.6,1.),(4.,.6)): ao+=w*np.clip((t-N.gaussian_filter(t,q/PX))/(q*1.1),0,1); gs+=w
    ao=1-.95*np.clip(ao/gs*1.5,0,.85); S=N.gaussian_filter(SC.astype(float),1.2); S=np.where(Q==1,.35+.65*S,S)
    bl=d; rand=np.clip(1+(n*bl).sum(2),0,1)**3; h=LI-bl; h/=np.linalg.norm(h); gl=np.clip((n*h).sum(2),0,1); gl=np.where(Q==1,gl**60*.35,np.where(Q==2,gl**30*.12,gl**20*.04))
    li=(diff*S)[...,None]*1.15*np.array([1.12,1.03,.9])+(him*ao)[...,None]*.62*np.array([.80,.92,1.05]); E=F*li+F*.05+((gl*S+rand*ao*.12*(Q!=3))*(Q!=3))[...,None]
    bg=np.ones((H,W,3))*lin('#EEF1E2'); sh=N.gaussian_filter(N.shift(da.astype(float),(int(H*.02),int(W*.012)),order=0),W*.012); bg*=(1-.38*sh)[...,None]
    E=np.where(da[...,None],E/(1+.16*E)*1.05,bg); im=Image.fromarray((np.clip(E,0,1)**(1/2.2)*255).astype('u1')).resize((B0,B0*9//16),Image.LANCZOS); im.save(f'{aus}/pflanze-{nr}.png')
def mikro(nr,aus,B0=900):
    W=B0*2; PX=43./W; q=(np.arange(W)+.5-W/2)*PX; x,z=np.meshgrid(q,-q); E=malen(x.ravel().astype('f4'),np.full(W*W,SCHNITTE[nr],'f4'),z.ravel().astype('f4'),PX,True)[:,0].reshape(W,W)
    E=N.gaussian_filter(E,.8); E+=N.gaussian_filter(np.random.default_rng(nr).normal(0,.09,(W,W)),.8); Image.fromarray((np.clip(E,0,1)**.8*255).astype('u1')).resize((B0,B0),Image.LANCZOS).save(f'{aus}/mikro-pflanze-{nr}.png')
if __name__=='__main__':
    aus=sys.argv[1]; b=int(sys.argv[2]) if len(sys.argv)>2 else 1600
    for nr in ([int(q) for q in sys.argv[3].split(',')] if len(sys.argv)>3 else range(7)):
        modell(nr,aus,b)
        if nr: mikro(nr,aus)
        print(nr,flush=True)
