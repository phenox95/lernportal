import numpy as np
from feld import *
class Segel:
    """Segelklappe: jedes Stueck dreht sich um den Klappenring, bis sich die Raender treffen"""
    def __init__(s,vert,h1,h2,ax,c,tief):
        s.d=np.append((np.array(h2)-h1)/np.hypot(*(np.array(h2)-h1)),0.); s.n=np.array((0,0,1.)); s.ax=np.append(ax,0)/np.hypot(*ax); s.c=np.array(c,float); s.tief=tief
        th,r,t=s.lok(vert); W=np.linspace(-np.pi,np.pi,73)[:-1]; R=[];T=[]
        for w in W:
            g=np.abs((th-w+np.pi)%(2*np.pi)-np.pi)<.14; o=t[g].min(); q=g&(t<o+1.6); R.append(r[q].mean()); T.append(o+.6)
        k=np.exp(-(np.arange(-6,7)/2.4)**2); k/=k.sum(); gl=lambda a:np.convolve(np.r_[a[-6:],a,a[:6]],k,'valid')
        s.W,s.R,s.T=W,gl(np.array(R)),gl(np.array(T)); X=[]
        for w,R0,T0 in zip(W,s.R,s.T):
            g=np.abs((th-w+np.pi)%(2*np.pi)-np.pi)<.12; X.append(np.percentile(np.hypot(R0-r[g],t[g]-T0),97))
        s.X=gl(np.array(X))
    def lok(s,p): q=np.stack(uvw(p),-1)-s.c; x,y,t=q@s.d,q@s.n,q@s.ax; return np.arctan2(y,x),np.hypot(x,y),t
    def zu(s,p,z):
        th,r,t=s.lok(p); R=np.interp(th,s.W,s.R,period=2*np.pi); T=np.interp(th,s.W,s.T,period=2*np.pi)
        a,b=R-r,t-T; l=np.hypot(a,b); w=np.arctan2(b,a); wz=np.arctan2(s.tief-T,R)+.10*np.sin(np.pi*np.clip(l/np.maximum(R,1),0,1)); L=np.hypot(R,s.tief-T)*.97
        l=l*(1+np.maximum(L*1.06/np.interp(th,s.W,s.X,period=2*np.pi)-1,0)*z); f=weich(l/3.); w2=w+(wz-w)*z*f; ueber=np.maximum(l-L,0)*z; l2=l-ueber; a2,b2=l2*np.cos(w2),l2*np.sin(w2)+ueber*.8
        r2,t2=np.maximum(R-a2,.15),T+b2; q=s.c+(r2*np.cos(th))[...,None]*s.d+(r2*np.sin(th))[...,None]*s.n+t2[...,None]*s.ax
        return xyz(q[...,0],q[...,1],q[...,2])
def ring(s,dick=1.9,k=10):
    n=len(s.W); a=np.linspace(0,2*np.pi,k,endpoint=False); th=s.W[:,None]; r=s.R[:,None]+.6+dick*np.cos(a); t=s.T[:,None]+dick*np.sin(a); q=s.c+(r*np.cos(th))[...,None]*s.d+(r*np.sin(th))[...,None]*s.n+t[...,None]*s.ax
    i=np.arange(n*k).reshape(n,k); f=np.stack([i,np.roll(i,-1,1),np.roll(np.roll(i,-1,1),-1,0),np.roll(i,-1,0)],-1).reshape(-1,4); return xyz(q[...,0],q[...,1],q[...,2]).reshape(-1,3),f
def taschen(mitte,achse,R,H,auf,dreh=0.,n=28,m=14):
    """Taschenklappe: drei Taschen, auf 0 (zu) bis 1 (offen)"""
    z=np.array(achse,float); z/=np.linalg.norm(z); x=np.cross(z,(0,1,0.)); x/=np.linalg.norm(x); y=np.cross(z,x); P=[];Fl=[]
    a,b=np.meshgrid(np.linspace(-1,1,n),np.linspace(0,1,m))
    for k in range(3):
        th=dreh+k*2*np.pi/3; w=np.pi/3*a
        A=np.stack([R*np.cos(w),R*np.sin(w),H*a**2*.95],-1)
        e=np.sign(a)*np.pi/3; g=np.abs(a)**.9; Z=np.stack([R*g*np.cos(e)+.05*R*(1-g),R*g*np.sin(e),H*(.72+.23*a**2)],-1); O=np.stack([R*.86*np.cos(w),R*.86*np.sin(w),H*(1.0-.05*(1-a**2))],-1); O[np.abs(a)>.999]=np.stack([R*np.cos(w),R*np.sin(w),H*.95+0*w],-1)[np.abs(a)>.999]
        E=Z+(O-Z)*auf; q=A+(E-A)*b[...,None]; bauch=np.sin(np.pi*b)*(1-a**2)*R*.30*(1-auf); q[...,2]-=bauch*.7; q[...,0]+=bauch*.35
        c,s=np.cos(th),np.sin(th); q=np.stack([q[...,0]*c-q[...,1]*s,q[...,0]*s+q[...,1]*c,q[...,2]],-1); base=k*n*m; P.append(np.array(mitte)+q[...,0:1]*x+q[...,1:2]*y+q[...,2:3]*z)
        i=np.arange(n*m).reshape(m,n); f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)+base; Fl.append(f)
    return np.concatenate([p.reshape(-1,3) for p in P]),np.concatenate(Fl)
