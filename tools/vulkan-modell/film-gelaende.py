import sys,os; sys.path.insert(0,'/tmp/w/vu'); os.chdir('/tmp/w/vu')
import numpy as np; from numba import njit
from flaechen import *
rng=np.random.default_rng(3); nx,ny=1600,620; X,Y=np.meshgrid(np.linspace(XA,XE,nx),np.linspace(YV,YH,ny)); Zz=z_(X,Y,.8); r=np.hypot(X,Y); Zz-=.11*np.clip(1-r/.17,0,1)**.6
Zz+=np.where(Zz>.02,(gaussian_filter(rng.normal(0,1,X.shape),1.4)*.006+gaussian_filter(rng.normal(0,1,X.shape),4)*.012)*np.clip(Zz*2,.3,1),0)
i0=int((-.35-XA)/(XE-XA)*(nx-1)); i1=i0+630; j1=420; Z=Zz[:j1,i0:i1].astype(np.float64); d=(XE-XA)/(nx-1); x0=X[0,i0]
Zs=gaussian_filter(Z,1.3)
@njit(fastmath=True)
def schritt(Z,h,E,dt,d,K,UX,UY):
    H,W=h.shape; qx=np.zeros((H,W)); qy=np.zeros((H,W)); ex=np.zeros((H,W)); ey=np.zeros((H,W)); 
    for j in range(H):
        for i in range(W):
            for a,b,q,e,U in((j,i+1,qx,ex,UX),(j+1,i,qy,ey,UY)):
                if a>=H or b>=W: continue
                s=(Z[j,i]+h[j,i]-Z[a,b]-h[a,b])/d
                (J,I)=(j,i) if s>0 else (a,b); hu=h[J,I]
                U[j,i]=0
                if hu<1e-5: continue
                T=E[J,I]/hu; vis=.35+9*(1-min(T,1.))**2; f=max(abs(s)-.05-.25*(1-min(T,1.)),0.)
                u=min(K*hu*hu*f/vis,.22*d/dt); u=u if s>0 else -u; U[j,i]=u; q[j,i]=u*hu; e[j,i]=u*E[J,I]
    k=dt/d
    for j in range(H):
        for i in range(W):
            h[j,i]-=k*(qx[j,i]+qy[j,i]); E[j,i]-=k*(ex[j,i]+ey[j,i])
            if i>0: h[j,i]+=k*qx[j,i-1]; E[j,i]+=k*ex[j,i-1]
            if j>0: h[j,i]+=k*qy[j-1,i]; E[j,i]+=k*ey[j-1,i]
            if h[j,i]>1e-6:
                t=E[j,i]/h[j,i]; t-=dt*(.05*t**2+.0005/max(h[j,i],.004)*t); E[j,i]=max(t,0)*h[j,i]
h=np.zeros_like(Z); E=np.zeros_like(Z); yy,xx=np.mgrid[:j1,:i1-i0]; xx=x0+xx*d; yy=yy*d
def r_(a,b,t): t=min(max((t-a)/(b-a),0),1); return t*t*(3-2*t)
src=[(.13,.13,.026,109,300,.012),(1.55,.06,.020,168,300,.008)]
GG={a:np.exp(-((xx-a)**2+(yy-b)**2)/c**2) for a,b,c,*_ in src}
K=float(sys.argv[1]) if len(sys.argv)>1 else 60000.; SUB=14; o=[]
for f in range(112,384):
    UX=np.zeros_like(h); UY=np.zeros_like(h)
    for n in range(SUB):
        for sx,sy,sr,a,b,m in src:
            q=GG[sx]*m*r_(a,a+14,f)*(1-r_(b-30,b,f))*(1+.25*np.sin(f*.4))/24/SUB*80; h+=q*.12; E+=q*.12
        M=np.argwhere(h[::4,::4]>1e-6); a0,b0=np.maximum(M.min(0)*4-8,0); a1,b1=M.max(0)*4+12; w=(slice(a0,a1),slice(b0,b1)); schritt(Zs[w],h[w],E[w],1/24/SUB,d,K,UX[w],UY[w])
    if f%2==0: o.append((h.astype(np.float16),np.where(h>1e-5,E/np.maximum(h,1e-9),0).astype(np.float16),UX.astype(np.float16),UY.astype(np.float16)))
    if f%30==0: print(f,h.max(),h.sum()*d*d,xx[h>.002].max() if (h>.002).any() else 0,flush=True)
np.savez('/tmp/w/vf/lava.npz',a=np.array(o),x0=x0,d=d,Z=Z.astype(np.float32),Zs=Zs.astype(np.float32))
from PIL import Image
sh=np.gradient(gaussian_filter(Z,1),d); b=np.clip(.55-.5*sh[1]+.3*sh[0],0,1)
S=[]
for k in(20,60,-1):
    hh,T=o[k][0].astype(float),o[k][1].astype(float); al=np.clip(hh/.004,0,1)[...,None]; c=np.stack([b]*3,-1)*(1-al)+np.stack([.2+.8*T,T**2*.8,T*0],-1)*al; S.append(c[::-1])
Image.fromarray((np.clip(np.hstack(S),0,1)*255).astype(np.uint8)).save('/tmp/w/vf/lava.png')
