"""Vorbereitung: Wege der Lava auf dem echten Gelände, Weg des Magmas im Schlot, Rauschen"""
import sys,os; sys.path.insert(0,'/tmp/w/vu'); os.chdir('/tmp/w/vu')
import numpy as np; from numba import njit
from PIL import Image
from flaechen import *
from scipy.ndimage import distance_transform_edt, map_coordinates
from scipy.spatial import cKDTree
D='/tmp/w/vf/'; rng=np.random.default_rng(4)
# periodisches Rauschen
def fbm(n,b,o,seed):
    k=np.fft.fftfreq(n)*n; kk=np.hypot(*np.meshgrid(k,k)); a=np.where((kk>=b)&(kk<b*2**o),1/np.maximum(kk,1)**1.45,0); r=np.fft.ifft2(np.fft.fft2(np.random.default_rng(seed).normal(0,1,(n,n)))*a).real; r/=r.std(); return r.astype(np.float32)
NO=np.stack([fbm(1024,5,6,1),fbm(1024,8,6,2),fbm(1024,20,5,3)],-1)
# Magma: Entfernung von der Kammer durch die Gänge
g=np.array(Image.open('glut.png'))[::2,::2]>0; H,W=g.shape; px=(XE-XA)/W
@njit
def weg(g,sy,sx):
    H,W=g.shape; d=np.full((H,W),1e9,np.float32); 
    for y in range(sy,H):
        for x in range(W):
            if g[y,x]: d[y,x]=0
    for it in range(14):
        a=0
        for (y0,y1,dy,x0,x1,dx) in((0,H,1,0,W,1),(H-1,-1,-1,W-1,-1,-1),(H-1,-1,-1,0,W,1),(0,H,1,W-1,-1,-1)):
            for y in range(y0,y1,dy):
                for x in range(x0,x1,dx):
                    if not g[y,x]: continue
                    m=d[y,x]
                    for j in(-1,0,1):
                        for i in(-1,0,1):
                            if 0<=y+j<H and 0<=x+i<W and g[y+j,x+i]: m=min(m,d[y+j,x+i]+(1.41421 if i and j else 1.))
                    if m<d[y,x]-1e-3: d[y,x]=m; a+=1
        if a==0: break
    return d
zk=-1.38; s=weg(g,int((ZO-zk)/(ZO-ZB)*H),0)*px; g=g&(s<1e3); inn=distance_transform_edt(g)*px; gs=np.stack([np.where(g,s,-1),inn,np.zeros_like(inn)],-1).astype(np.float32)
# Weg nach außen fortsetzen, damit die Kanten weich bleiben
i=distance_transform_edt(~g,return_distances=False,return_indices=True); gs[...,0]=gs[...,0][tuple(i)]; gs[...,2]=np.where(g,inn,-distance_transform_edt(~g)*px)
def bei(x,z): return gs[int((ZO-z)/(ZO-ZB)*H),int((x-XA)/(XE-XA)*W)]
print('Gipfel',bei(schlotweg(1.38),1.38),'Neben',bei(1.45,.62))
# Lava
q=.0035; x0,x1,y1=-.3,3.3,2.3; gx=np.arange(x0,x1,q); gy=np.arange(0,y1,q); Xg,Yg=np.meshgrid(gx,gy); Zg=gaussian_filter(z_(Xg,Yg,.8),3); Zf=gaussian_filter(Zg,9); dy,dx=np.gradient(Zf,q)
def f(A,x,y): return map_coordinates(A,[[y/q],[(x-x0)/q]],order=1,mode='nearest')[0]
def pfad(x,y,L,bias,seed,mis=.35):
    r=np.random.default_rng(seed); n=gaussian_filter(r.normal(0,1,2000),22); n/=n.std(); o=[(x,y)]; vx,vy=bias; st=.006
    for k in range(int(L/st)):
        a,b=-f(dx,x,y),-f(dy,x,y); l=np.hypot(a,b)+1e-6; a=a/l+bias[0]*.9; b=b/l+bias[1]*.9; 
        if y<.09: b+=(.09-y)*22
        l=np.hypot(a,b)+1e-6; a/=l; b/=l; w=n[k]*mis; a,b=a*np.cos(w)-b*np.sin(w),a*np.sin(w)+b*np.cos(w); vx=.86*vx+.14*a; vy=.86*vy+.14*b; l=np.hypot(vx,vy); x+=vx/l*st; y+=vy/l*st; o.append((x,y))
    return np.array(o)
A=pfad(.10,.10,2.0,(.75,.55),3); B0=pfad(*A[70],1.1,(.3,1.0),8); C=pfad(*A[150],.85,(1.0,.0),12); E_=pfad(1.50,.05,1.15,(.95,.45),21); F_=pfad(*E_[60],.55,(1.,-.1),5)
S=[(A,0,.030,0),(B0,70*.006,.022,0),(C,150*.006,.021,0),(E_,0,.024,1),(F_,60*.006,.016,1)]
LA=np.full(Xg.shape+(4,),-1.,np.float32); LA[...,1]=9; pts=np.stack([Xg.ravel(),Yg.ravel()],-1)
for p,s0,w,k in S:
    d,i=cKDTree(p).query(pts,distance_upper_bound=.20); ok=np.isfinite(d); i=np.minimum(i,len(p)-1); t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True); v=pts-p[i]; n=v[:,1]*t[i,0]-v[:,0]*t[i,1]; along=(v*t[i]).sum(1); sl=i*.006+along
    r=np.random.default_rng(int(w*1e4)); N=len(p); wo=1+.30*(lambda a:a/a.std())(gaussian_filter(r.normal(0,1,N),9))*1.+.12*(lambda a:a/a.std())(gaussian_filter(r.normal(0,1,N),3)); wi=w*np.clip(wo,.5,1.9)*(.75+.5*np.arange(N)/N); wi*=np.clip((N-np.arange(N))/14,0,1)**.5+1e-3
    Q=np.where(ok,np.abs(d)/wi[i],9).reshape(Xg.shape); besser=Q<LA[...,1]
    for c,val in enumerate((sl+s0,None,n,np.full(len(n),float(k)))):
        LA[...,c]=np.where(besser,Q if val is None else val.reshape(Xg.shape),LA[...,c])
    print(k,p[-1],flush=True)
np.savez(D+'karten.npz',NO=NO,gs=gs,LA=LA,l=np.array([x0,0,q]),r=np.array([XA,XE,ZB,ZO]))
sh=np.gradient(Zg,q); b=np.clip(.55-.4*sh[1]+.3*sh[0],0,1); c=np.stack([b]*3,-1); m=LA[...,1]<1; c[m]=np.stack([np.ones(m.sum()),LA[m][:,0]/2,LA[m][:,3]*.8],-1); Image.fromarray((c[::-1]*255).astype(np.uint8)).save(D+'karten.png')
