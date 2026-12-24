"""Ätna: Farbbild der Oberfläche und Gesteinsschnitt durch den Gipfel. Aufruf: python3 flaechen.py -> farbe.png, vorn.png, rechts.png"""
from hoehe import *; from PIL import Image
from gestein import holen as fotos_holen, foto, nimm, lagen, sediment, kalk, kluefte, ton
L0,B0=14.9955,37.7515; E=4.; UE=1.75                       # 1 Einheit = 4 km, Relief 1,75-fach überhöht
XA,XE,YV,YH,ZB,ZO=-4.0,5.7,0.,3.7,-2.75,1.75
def z_(x,y,s=1.2):
    h=gaussian_filter(feld(np.asarray(x)*E,np.asarray(y)*E,L0,B0).astype(float),s); return np.where(h>0,h/1000/E*UE,-.02+h/1000/E*UE*.9)
rng=np.random.default_rng(5)
def rau(H,W,s,a=1.): g=gaussian_filter(rng.normal(0,1,(H,W)).astype(np.float32),s); return g/g.std()*a
def misch(a,b,k): k=np.clip(k,0,1)[...,None]; return np.array(a,np.float32)*(1-k)+np.array(b,np.float32)*k
def schlotweg(z): return .035*np.sin(z*3.1+.4)+.02*np.sin(z*7)       # Mittellinie des Schlots
KAM=(.10,-1.72,.92,.40)                                    # Magmakammer: Mitte x,z, Halbachsen
def oberflaeche():
    W,H=2800,1068; X,Y=np.meshgrid(np.linspace(XA,XE,W),np.linspace(YH,YV,H)); h=gaussian_filter(feld(X*E,Y*E,L0,B0).astype(np.float32),1)
    n=rau(H,W,2.5); g=rau(H,W,16); gg=rau(H,W,50); hh=h+g*90+gg*110+n*25
    ks=[0,300,900,1500,1950,2500,3300]; fs=[(150,142,106),(126,126,86),(92,102,64),(76,88,56),(88,86,70),(70,64,60),(58,54,54)]
    c=np.stack([np.interp(hh,ks,[f[i] for f in fs]) for i in range(3)],-1).astype(np.float32)
    # alte Lavaströme: dunkle Zungen, die dem Gefälle folgen
    s=gaussian_filter(h,5); gy,gx=np.gradient(s); lava=np.zeros((H,W),np.float32)
    for k in range(110):
        w=rng.uniform(0,2*np.pi); alt=rng.random(); r=rng.uniform(.25,1.9); x=(r*np.cos(w)-XA)/(XE-XA)*W; y=H-1-abs(r*np.sin(w))/(YH-YV)*(H-1); b=rng.uniform(3,17)
        for q in range(rng.integers(120,420)):
            i,j=int(y),int(x)
            if not(22<i<H-22 and 22<j<W-22) or s[i,j]<250: break
            a,bb=gx[i,j],gy[i,j]; l=np.hypot(a,bb)+1e-6; x-=a/l*1.6-rng.normal(0,.9); y-=bb/l*1.6-rng.normal(0,.9); B=int(b*(1-.5*q/420)*(.7+.3*np.sin(q*.05+k)))+1
            lava[i-B:i+B+1,j-B:j+B+1]=np.maximum(lava[i-B:i+B+1,j-B:j+B+1],np.where(np.add.outer(np.arange(-B,B+1)**2,np.arange(-B,B+1)**2)<=B*B,.35+.45*alt,0))
    lava=gaussian_filter(lava,2.2)*(1+.30*n+.25*g); c=c*(1-np.clip(lava,0,.8)[...,None])+np.array((56,50,48))*np.clip(lava,0,.8)[...,None]
    schnee=np.clip((hh-2700)/260+gg*.5-.3,0,1)*np.clip(1-lava*1.4,0,1); c=c*(1-.8*schnee[...,None])+np.array((226,228,228))*.8*schnee[...,None]
    # Felder und Orte unten: feines Mosaik
    f=(rng.random((H//9+1,W//11+1))*26-13).repeat(9,0).repeat(11,1)[:H,:W]; m=np.clip((900-h)/500,0,1)*(h>0); c+= (f*1.2*m)[...,None]
    me=h<=0; tief=np.interp(-h,[0,60,400,1200],[0,.35,.75,1]); c[me]=misch((126,170,176),(46,92,126),tief)[me]
    c+= (n*6+g*5)[...,None]; Image.fromarray(np.clip(c,0,255).astype(np.uint8)).save('farbe.png')
def schnitt(a,quer,name,vorn):
    W=len(a); H=int(W*(ZO-ZB)/(a[-1]-a[0])); z=ZO-(np.arange(H)+.5)/H*(ZO-ZB); X,Z_=np.meshgrid(a.astype(np.float32),z.astype(np.float32)); S=np.broadcast_to(quer.astype(np.float32),(H,W))
    k1,k4=rau(H,W,1.1),rau(H,W,4); g=rau(H,W,30); gg=rau(H,W,90); korn=.5*k1+.5*k4
    glatt=gaussian_filter(quer,60,mode='nearest'); 
    # Aufbau des Ätna, vereinfacht nach geologischen Profilen: gefaltete Meeresablagerungen auf Kalkstein, darauf 3 Vulkane übereinander
    P=W/(a[-1]-a[0]); U=(X-a[0])*P; x1=X[0]
    um=lambda v:np.broadcast_to(v.astype(np.float32),(H,W))
    wl=lambda s_,k:gaussian_filter(np.random.default_rng(k).normal(0,1,W),s_,mode='nearest')*np.sqrt(s_)*1.9
    if vorn:
        ba=.30*np.exp(-((x1+1.1)/2.3)**2)-.05-.10*np.clip((x1-2.2)/3,0,1)+.012*wl(70,1); ba=np.minimum(ba,glatt-.10-.10*np.clip(1-abs(x1)/3,0,1))
        s1=np.maximum(ba+.02,ba+.86*np.exp(-np.abs((x1-1.05)/1.02)**1.25)-.02+.010*wl(40,2)); s1=np.minimum(s1,1.0-.55*np.clip((x1-.95)/.9,0,1)); s1=np.minimum(s1,glatt-.09)
        s2=np.maximum(s1+.004,ba+1.18*np.exp(-np.abs(x1/1.15)**1.15)+.008*wl(30,3)); s2=np.minimum(s2,.98+.02*np.sin(x1*9)); s2=np.minimum(np.maximum(s2,s1+.004),glatt-.05)
    else: ba=glatt*.35-.12+.012*wl(70,1); s1=ba+(glatt-ba)*.38+.02*wl(60,2); s2=ba+(glatt-ba)*.7+.01*wl(50,3)
    ba,s1,s2=[um(gaussian_filter(v,5)) for v in(ba,s1,s2)]; Sg=um(np.maximum(quer,0) if not vorn else quer)
    basis=ba; t=(basis-Z_)*P
    c=sediment(rng,U,np.maximum(t,0),U,P*5.5)
    lehm=um((.07+.05*np.clip((x1-a[0])/(a[-1]-a[0]),0,1))*np.ones(W))*P+6*g; le=t<lehm; tl=ton((150,152,146),(120,124,122),.5+.3*g+.25*np.sin(t/4.)); c=np.where(le[...,None],tl*(1+.05*nimm('grus',U,t,1.4)+.05*korn)[...,None],c); c*=(1-.5*np.clip(1.6-np.abs(t-lehm)/1.2,0,1)*(t>0))[...,None]
    kt=um(1.52+.10*np.sin(x1*.9)+.10*(x1-a[0])/(a[-1]-a[0])+.02*wl(50,5))*P+5*g; kr=t>kt; c=np.where(kr[...,None],kalk(rng,U,np.maximum(t-kt,0),U),c); c*=(1-.55*np.clip(1.8-np.abs(t-kt)/1.4,0,1))[...,None]
    ri=kluefte(rng,H,W,260,150); c*=(1-.38*ri*(t>lehm))[...,None]
    c*=(1-.5*np.clip(1.6-np.abs(t)/1.4,0,1)*(Z_<S))[...,None]
    def koerper(u,o,N,maske,alt,as_):
        nonlocal c
        d=np.maximum(o-u,1e-3); f,_=lagen(rng,np.clip((Z_-u)/d,0,1),d*P,N,U,as_,alt); m=maske&(Z_>=u)&(Z_<o+1e-6); c[m]=f[m]; c*=(1-.6*np.clip(1.8-np.abs(Z_-u)*P/1.6,0,1)*maske*(Z_<S))[...,None]
    im=Z_<S; nah=np.clip(1-np.abs(X)/2.2,0,1) if vorn else 0.
    koerper(ba,s1,16,im,.55,.50+.12*nah); koerper(s1,s2,17,im,.25,.44+.14*nah); koerper(s2,np.maximum(Sg,s2+.01),15,im,-.15,.40+.22*nah)
    c*= (1-.18*np.clip(1-(S-Z_)*P/40,0,1)*im)[...,None]
    c*=(1+.055*korn+.035*g)[...,None]; glut=np.zeros((H,W),np.float32)
    if vorn:
        gip=float(quer[np.argmin(abs(a))]); wob=.018*g+.010*k4*.5; dist=np.full((H,W),9.,np.float32)
        kx,kz,ka,kb=KAM; q=np.sqrt(((X-kx)/ka)**2+((Z_-kz)/kb)**2)+.05*np.sin(np.arctan2(Z_-kz,X-kx)*5+1)+.03*g; dist=np.minimum(dist,(q-1)*kb)
        halb=.036+.035*np.clip((Z_-gip+.18)/.18,0,1)+.05*np.clip((-1.0-Z_)/.5,0,1); m=(Z_>kz)&(Z_<gip+.1); dist=np.where(m,np.minimum(dist,np.abs(X-schlotweg(Z_))-halb+wob*.5),dist)
        # Nebenschlot nach Osten zu einem Nebenkrater am Hang, dazu Gänge
        def gang(x0,z0,x1,z1,b,krumm,spitz=True):
            nonlocal dist
            vx,vz=x1-x0,z1-z0; L=np.hypot(vx,vz); s_=((X-x0)*vx+(Z_-z0)*vz)/L/L; q_=((X-x0)*vz-(Z_-z0)*vx)/L-krumm*np.sin(np.clip(s_,0,1)*np.pi); w=np.where((s_>0)&(s_<1),np.abs(q_)-b*(1-.3*s_)*(np.clip((1-s_)/.12,0,1)**.5 if spitz else 1)+wob*.35,9); dist=np.minimum(dist,w)
        zn=float(np.interp(1.52,a,quer)); gang(.0,.02,1.52,zn+.03,.034,-.16,False); gang(-.02,-.35,-1.0,.30,.020,.08); gang(.0,-.70,.85,-.18,.018,-.05)
        hof=np.clip(1-dist/.085,0,1)*(dist>0); c*=(1-.42*hof)[...,None]; c[...,0]+=26*hof
        inn=dist<0; tief=np.clip(-dist/.30,0,1); zell=rau(H,W,7)*.5+rau(H,W,20)*.6
        mg=np.stack([np.interp(tief+.10*zell,[0,.10,.30,.6,1],f) for f in ((112,190,224,240,250),(28,58,92,134,166),(20,20,26,42,66))],-1).astype(np.float32); mg*=(1+.10*(1-tief)*nimm('fels',U,(ZO-Z_)*P,1.2)+.05*nimm('kluft',U,(ZO-Z_)*P,1.))[...,None]; c[inn]=mg[inn]; glut[inn]=np.clip(.35+.65*tief,0,1)[inn]
        ri=np.clip(1.5-np.abs(dist)/.008,0,1)*.7; c*=(1-ri)[...,None]
        print('Gipfel',gip,'Neben',zn)
    Image.fromarray(np.clip(c,0,255).astype(np.uint8)).save(name)
    if vorn: Image.fromarray((glut*255).astype(np.uint8)).save('glut.png')
if __name__=='__main__':
    import threading
    a=np.linspace(XA,XE,3600); q=z_(a,np.zeros_like(a)); b=np.linspace(YV,YH,2200)
    fotos_holen(); oberflaeche(); schnitt(a,q,'vorn.png',True); schnitt(b,z_(np.full_like(b,XE),b),'rechts.png',False)
