"""Gesteinsschnitt für die Vorder- und die rechte Seite des Blocks, als Bild gerechnet."""
from hoehe import *; from PIL import Image
L0,B0=140.0,37.05; UE=.0095                      # Überhöhung des Reliefs: Einheiten (100 km) je 100 m
XA,XE,YV,YH,ZB=-4.0,4.2,-1.78,4.05,-2.3
def ober(x,y): h=gaussian_filter(feld(np.asarray(x)*100.,np.asarray(y)*100.,L0,B0).astype(float),1.5); return np.where(h>0,h*.0082/100,h*UE/100)
rng=np.random.default_rng(8)
def rau(H,W,s,a=1): g=gaussian_filter(rng.normal(0,1,(H,W)).astype(np.float32),s); return g/g.std()*a
def iface(x,xr,zr):                              # Oberkante der abtauchenden Platte
    d=np.maximum(xr-x,0); return zr-(.10*d+.155*d**1.62)
def bild(xs,surf,trog,name,herd=None):
    W=len(xs); H=int(W*(.62-ZB)/(xs[-1]-xs[0])); z=.62-(np.arange(H)+.5)/H*(.62-ZB); X,Zz=np.meshgrid(xs,z); S_=np.broadcast_to(surf,(H,W))
    wob=rau(H,W,40,.012)+rau(H,W,9,.004); t=S_-Zz; tg=np.broadcast_to(gaussian_filter(surf.astype(float),260,mode='nearest')*.6+gaussian_filter(surf.astype(float),70,mode='nearest')*.4,(H,W))-Zz
    if trog is None: top=S_
    else: top=np.where(X>=trog[0],S_,np.minimum(iface(X,*trog),S_-.02))
    u=top-Zz                                                             # Tiefe unter Oberkante der ozeanischen Platte
    korn=rau(H,W,1.2,1)*.5+rau(H,W,4,1)*.5; gross=rau(H,W,30,1)
    def farb(a,b,k): return np.array(a,np.float32)+(np.array(b,np.float32)-np.array(a,np.float32))*np.clip(k,0,1)[...,None]
    # Erdmantel
    tief=np.clip((-Zz-.7)/1.6,0,1); c=farb((158,88,62),(190,108,58),tief+.18*gross)
    st=.5+.5*np.sin((Zz*16+.8*np.sin(X*1.1)+wob*60)); c=c*(1-.07*st[...,None])
    def leg(m,f): c[m]=f[m]
    # kontinentale Platte
    kont=(Zz>top)&(t>0) if trog is not None else np.zeros((H,W),bool)
    band=(tg+wob*2.2)/.62; lag=.5+.5*np.sin(band*46+2*gross*.5)
    f=farb((206,178,132),(150,118,86),band*1.5); f=f*(1-.13*(lag>.62)[...,None]); unt=band>.62; g=farb((128,122,104),(104,106,96),(band-.62)*2+.3*gross); f=np.where(unt[...,None],g,f)
    kd=.84; leg(kont&(tg<kd),f)
    leg(kont&(tg>=kd),farb((170,98,68),(158,88,62),(tg-kd)*3+.3*gross))
    # ozeanische Platte
    dick=.40; oz=(u>=0)&(u<dick)&(t>0); lag=.5+.5*np.sin((u+wob)*70)
    f=farb((92,106,118),(122,132,134),u/dick+.15*gross); f=f*(1-.10*(lag>.7)[...,None]); f=np.where((u<.035)[...,None],np.array((168,152,116),np.float32),f); f=np.where(((u>=.035)&(u<.10))[...,None],np.array((58,68,80),np.float32)+gross[...,None]*3,f); leg(oz,f)
    c*=(1+.055*korn+.03*gross)[...,None]
    def strich(d,b,s=1.): c[:]=c*(1-(np.clip(1.4-np.abs(d)/b,0,1)*.75*s)[...,None])
    px=(xs[-1]-xs[0])/W
    if trog is not None: strich(np.where(kont|(u>=0),u,9),px*2.2); strich(np.where(kont,tg-kd,9),px*1.3,.6)
    strich(np.where(t>0,u-dick,9),px*1.6,.8)
    if herd:                                                            # Erdbebenherd mit Wellen
        r=np.hypot(X-herd[0],Zz-herd[1])
        for k,a in enumerate((.16,.30,.45,.61)): m=np.clip(1.5-np.abs(r-a)/.0065,0,1)*(.95-.2*k); c[:]=c*(1-m[...,None])+np.array((255,246,214),np.float32)*m[...,None]
        w=np.arctan2(Zz-herd[1],X-herd[0]); stern=.066+.036*np.cos(8*w); m=np.clip((stern-r)/px/2,0,1); m2=np.clip((stern+.014-r)/px/2,0,1); c[:]=c*(1-m2[...,None])+np.array((60,14,8),np.float32)*m2[...,None]; c[:]=c*(1-m[...,None])+np.array((232,60,28),np.float32)*m[...,None]
    Image.fromarray(np.clip(c,0,255).astype(np.uint8)).save(name)
xs=np.linspace(XA,XE,4100); y=np.full_like(xs,YV); sv=ober(xs,y); i=np.argmin(np.where((xs>1.2)&(xs<3.6),sv,9)); tr=(xs[i],sv[i]); print('Rinne',tr)
hx=1.02; bild(xs,sv,tr,'vorn.png',(hx,float(iface(np.array(hx),*tr))+.0)); rng=np.random.default_rng(8); bild(xs,sv,tr,'vorn-film.png')
ys=np.linspace(YV,YH,2900); bild(ys,ober(np.full_like(ys,XE),ys),None,'rechts.png'); np.savez('profil.npz',xs=xs,sv=sv,tr=tr)
