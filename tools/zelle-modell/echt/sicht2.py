# Aufgeschnittene Zelle: echte Mikroskopaufnahme auf der Schnittfläche, Organellen räumlich
import numpy as np, sys, math, os
from numba import njit,prange
from scipy import ndimage as N
from PIL import Image
S=float(sys.argv[1]) if len(sys.argv)>1 else .5
# CUT: Schnitthöhe, STEH: so weit ragen Mitochondrien heraus, KERN: Schnitthöhe im Kern, ALLES: 1 = alle Organellen zeigen
CUT,CUT2,BASIS,STEH,ALLES=[float(os.environ.get(k,v)) for k,v in(('CUT',66),('KERN',100),('BASIS',33),('STEH',500),('ALLES',1))]
NAM=['nucleus','mito','golgi','er','lyso','endo','ld']
zel=np.load('f-zelle.npy')
# Naht der Aufnahme bei Schicht 400 überbrücken
for i in range(393,408): zel[i]=(zel[392].astype('f4')*(408-i)+zel[408].astype('f4')*(i-392))/16
zel=N.gaussian_filter1d(zel.astype('f4'),1.5,axis=1).astype('u1')   # Stufen der Schichten glätten
F=np.stack([np.load(f'f-{n}.npy') for n in NAM])
for i in range(1,len(NAM)): F[i][zel<100]=0
F=np.moveaxis(F,0,-1).copy()            # z,k,x,klasse
VX,VY,VZ=32.,32.,26.88                    # nm
# Bild: rechts = z, tief = x ; Kamera schräg von oben
W,H=int(2000*S),int(2000*S*float(os.environ.get('FORM',.625))); PX=float(os.environ.get('WEIT',30500))/W     # nm je Pixel... Breite 36 um
neig=math.radians(48); zm,xm,km=668.,585.,70.
r=np.array([1.,0,0]); d=np.array([0,-math.sin(neig),math.cos(neig)]) # (z, k(oben), x) in nm ; Blick
u=np.array([0,math.cos(neig),math.sin(neig)])
licht=np.array([-.45,.78,-.43]); licht/=np.linalg.norm(licht)
@njit(inline='always')
def tri(A,z,k,x):
    i=int(z);j=int(k);l=int(x)
    if i<0 or j<0 or l<0 or i>=A.shape[0]-1 or j>=A.shape[1]-1 or l>=A.shape[2]-1: return 0.
    a=z-i;b=k-j;c=x-l
    return ((A[i,j,l]*(1-c)+A[i,j,l+1]*c)*(1-b)+(A[i,j+1,l]*(1-c)+A[i,j+1,l+1]*c)*b)*(1-a)+((A[i+1,j,l]*(1-c)+A[i+1,j,l+1]*c)*(1-b)+(A[i+1,j+1,l]*(1-c)+A[i+1,j+1,l+1]*c)*b)*a
@njit(inline='always')
def trc(A,z,k,x,q):
    i=int(z);j=int(k);l=int(x)
    if i<0 or j<0 or l<0 or i>=A.shape[0]-1 or j>=A.shape[1]-1 or l>=A.shape[2]-1: return 0.
    a=z-i;b=k-j;c=x-l
    return ((A[i,j,l,q]*(1-c)+A[i,j,l+1,q]*c)*(1-b)+(A[i,j+1,l,q]*(1-c)+A[i,j+1,l+1,q]*c)*b)*(1-a)+((A[i+1,j,l,q]*(1-c)+A[i+1,j,l+1,q]*c)*(1-b)+(A[i+1,j+1,l,q]*(1-c)+A[i+1,j+1,l+1,q]*c)*b)*a
@njit(inline='always')
def dichte(zel,F,z,k,x,frei):
    # liefert (Wert, Klasse); Klasse 0..6 Organell, 7 Zellkörper
    if k<BASIS: return 0.,-1
    if k<=CUT: return tri(zel,z,k,x),7
    best=0.;q=-1
    for c in range(7):
        if c==3 or (c>1 and ALLES<.5) or (c>0 and k>CUT+STEH): continue
        if c==0 and k>CUT2: continue
        i=int(z);j=int(k);l=int(x)
        if i<0 or l<0 or i>=F.shape[0]-1 or j>=F.shape[1]-1 or l>=F.shape[2]-1: return 0.,-1
        if F[i,j,l,c]==0 and F[i+1,j+1,l+1,c]==0: continue
        v=trc(F,z,k,x,c)
        if v>best: best=v;q=c
    return best,q
@njit(parallel=True)
def strahlen(zel,F,W,H,PX,r,u,d,L):
    T=np.full((H,W),np.nan); K=np.full((H,W),-1,np.int8); P=np.zeros((H,W,3),np.float32); NO=np.zeros((H,W,3),np.float32); SCH=np.ones((H,W),np.float32)
    st=24.
    for y in prange(H):
        for x in range(W):
            a=(x-W/2)*PX; b=(H*.50-y)*PX
            o0=a*r[0]+b*u[0];o1=a*r[1]+b*u[1];o2=a*r[2]+b*u[2]
            # Start: Ebene k oben
            ob=(196-km)*VY; un=(BASIS-km)*VY
            t=(ob-o1)/d[1]; te=(un-o1)/d[1]
            vor=0.
            while t<te:
                z=zm+(o0+t*d[0])/VZ;k=km+(o1+t*d[1])/VY;l=xm+(o2+t*d[2])/VX
                v,q=dichte(zel,F,z,k,l,0)
                if v>=127:
                    lo=t-st;hi=t
                    for _ in range(7):
                        m=(lo+hi)/2
                        w,q2=dichte(zel,F,zm+(o0+m*d[0])/VZ,km+(o1+m*d[1])/VY,xm+(o2+m*d[2])/VX,0)
                        if w>=127: hi=m;q=q2
                        else: lo=m
                    t=hi;z=zm+(o0+t*d[0])/VZ;k=km+(o1+t*d[1])/VY;l=xm+(o2+t*d[2])/VX
                    T[y,x]=t;P[y,x,0]=z;P[y,x,1]=k;P[y,x,2]=l
                    if q==7 and k>CUT-.6: K[y,x]=8; n0=0.;n1=1.;n2=0.
                    elif q==0 and k>CUT2-.6: K[y,x]=9; n0=0.;n1=1.;n2=0.
                    else:
                        K[y,x]=q; h=1.3
                        if q==7:
                            n0=tri(zel,z-h,k,l)-tri(zel,z+h,k,l);n1=tri(zel,z,k-h,l)-tri(zel,z,k+h,l);n2=tri(zel,z,k,l-h)-tri(zel,z,k,l+h)
                        else:
                            n0=trc(F,z-h,k,l,q)-trc(F,z+h,k,l,q);n1=trc(F,z,k-h,l,q)-trc(F,z,k+h,l,q);n2=trc(F,z,k,l-h,q)-trc(F,z,k,l+h,q)
                        n0/=VZ;n1/=VY;n2/=VX
                    s=math.sqrt(n0*n0+n1*n1+n2*n2)+1e-9
                    NO[y,x,0]=n0/s;NO[y,x,1]=n1/s;NO[y,x,2]=n2/s
                    # Schatten, mit weichem Rand
                    e=70.;g=0.
                    while e<4200:
                        w,q3=dichte(zel,F,z+(n0/s*50+L[0]*e)/VZ,k+(n1/s*50+L[1]*e)/VY,l+(n2/s*50+L[2]*e)/VX,0)
                        if w>90: g=max(g,(1-e/5200)*min(1,(w-90)/80)); 
                        if g>.9: break
                        e+=40
                    SCH[y,x]=1-g
                    break
                t+=st
    return T,K,P,NO,SCH
T,K,P,NO,SCH=strahlen(zel,F,W,H,PX,r,u,d,licht)
np.savez(os.environ.get('AUS','sicht')+'.npz',CUT=CUT,CUT2=CUT2,ALLES=ALLES,T=T,K=K,P=P,NO=NO,SCH=SCH,PX=PX)
print({k:int((K==k).sum()) for k in range(-1,10)})
