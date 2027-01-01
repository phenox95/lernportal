"""Pflanzenzelle als räumliches Modell: Formen als Abstandsfelder, Schnittfläche gemalt nach echten Aufnahmen vom Tabakblatt (EMPIAR-11831).
    Wird von netze.py, szene.py und mikro.py geladen. Maße in Mikrometern"""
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
    sk=[(q.uniform(-.9,.9),q.uniform(-.7,.7),q.uniform(-.2,.2),q.uniform(.6,1.15),q.uniform(.45,.75),q.uniform(.3,.5)) for _ in range(q.choice([0,0,1,1,1,2]))]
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
V=-(A+WAND+MEM+PLA*(1+.25*np.sin(X*.8)*np.sin(Z*.7+1))); V=sm(sm(V,C-.32),sm(K-.45,M-.10)); 
# Plasmastränge: dünne Fäden vom Zellkern quer durch die Vakuole zur Wand
for a,m_,b,ra_ in (((-11.6,-.4,1.5),(-4,-.2,3.2),(3.5,-1.2,9.4),.34),((-11.4,.6,0.2),(-5,1.3,-1.5),(6,.6,-9.4),.30),((-11.8,-2.6,.4),(-3,-4.2,.6),(6.5,-6.9,1.6),.36),((-12.4,1.9,2.2),(-8,4.6,3.5),(-3,7.2,4.6),.30),((3.5,-1.2,9.4),(10,-1.0,5),(18.2,-.4,1.2),.24)):
    t=np.linspace(0,1,34)[:,None]; w=(1-t)**2*np.array(a)+2*t*(1-t)*np.array(m_)+t*t*np.array(b); w=w+.22*np.stack([np.sin(t[:,0]*9+ra_*50),np.sin(t[:,0]*7+1),np.cos(t[:,0]*8)],1)*np.sin(np.pi*t)
    S=np.full(FORM,9.,'f4')
    for q,(p1,p2) in enumerate(zip(w[:-1],w[1:])):
        s=kasten((p1+p2)/2,2.2); d=p2-p1; e=[X[s[0]]-p1[0],Y[:,s[1]]-p1[1],Z[:,:,s[2]]-p1[2]]; h=np.clip((e[0]*d[0]+e[1]*d[1]+e[2]*d[2])/(d@d),0,1); S[s]=np.minimum(S[s],np.sqrt((e[0]-h*d[0])**2+(e[1]-h*d[1])**2+(e[2]-h*d[2])**2)-ra_*(1+.35*math.sin(q*.9)**2*(q%5==0)))
    V=sm(V,S)
V=N.gaussian_filter(V,1.3); V=(-V).astype('f4')      # <0: in der Vakuole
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
    schicht=.5+.5*np.sin((a+.05*n9)*2*np.pi/.135); B=ueber(B,hart(-(a+WAND),w),(F('#b9c78a',.66)*(1-schicht[:,None])+F('#d0d8a2',.80)*schicht[:,None])*np.clip(1+.05*n3,.7,1.3)[:,None])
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
