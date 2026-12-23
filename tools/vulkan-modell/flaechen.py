"""Ätna: Farbbild der Oberfläche und Gesteinsschnitt durch den Gipfel. Aufruf: python3 flaechen.py -> farbe.png, vorn.png, rechts.png"""
from hoehe import *; from PIL import Image
from scipy.ndimage import distance_transform_edt
L0,B0=14.9955,37.7515; E=4.; UE=1.75                       # 1 Einheit = 4 km, Relief 1,75-fach überhöht
XA,XE,YV,YH,ZB,ZO=-4.0,5.7,0.,3.7,-2.75,1.75
def z_(x,y,s=1.2):
    h=gaussian_filter(feld(np.asarray(x)*E,np.asarray(y)*E,L0,B0).astype(float),s); return np.where(h>0,h/1000/E*UE,-.02+h/1000/E*UE*.9)
rng=np.random.default_rng(5)
def rau(H,W,s,a=1.): g=gaussian_filter(rng.normal(0,1,(H,W)).astype(np.float32),s); return g/g.std()*a
def misch(a,b,k): k=np.clip(k,0,1)[...,None]; return np.array(a,np.float32)*(1-k)+np.array(b,np.float32)*k
def schlotweg(z): return .035*np.sin(z*3.1+.4)+.02*np.sin(z*7)       # Mittellinie des Schlots
LG=11                                                     # Zahl der Lagen (vereinfacht)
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
    # Untergrund: gefaltete Sedimente, darunter Kruste
    basis=.10+.05*np.sin(X*1.1+.4)-.045*np.abs(X)+.02*g                      # Boden, auf dem der Vulkan steht
    t=basis-Z_; lag=.5+.5*np.sin((t+.05*np.sin(X*2.3)+.012*g)*42); c=misch((196,170,126),(160,134,100),t*1.4+.12*g); c*=(1-.12*(lag>.66))[...,None]
    d=.62+.05*np.sin(X*1.7)+.03*gg; kr=t>d; c[kr]=misch((132,124,112),(104,98,94),(t-d)*.8+.25*g)[kr]
    fl=np.clip(1.4-np.abs(np.sin(X*5.2+Z_*1.6+.7*gg))/.035,0,1)*(t>d)*.25; c*=(1-fl)[...,None]
    c*= (1-.55*np.clip(1.5-np.abs(t-d)/.006,0,1))[...,None]
    # Kegel: abwechselnd Lava (dunkel, dünn) und Asche (hell, braunrot), Lagen parallel zum Hang
    kegel=(Z_>basis)&(Z_<S); u=np.clip((Z_-basis)/np.maximum(glatt-basis,1e-3),0,1.02)
    dicke=np.maximum(glatt-basis,0); v=u*LG+.30*g*u+.2*np.sin(X*5)*(1-u); n=np.floor(v); f=v-n; r=np.array([rng.random() for _ in range(40)],np.float32)[np.clip(n,0,39).astype(int)]
    lav=(f<.36+.22*r); fa=misch((178,132,92),(150,104,78),r+.15*g); fl_=misch((82,74,72),(60,56,58),r+.2*g); kc=np.where(lav[...,None],fl_,fa)
    spr=np.clip(1.5-np.abs(np.sin(X*46+n*2.1+.8*g))/.10,0,1)*lav*.30; kc*=(1-spr)[...,None]                      # Klüfte in der Lava
    aus=(rau(H,W,2.2)>1.55)&~lav; kc[aus]=kc[aus]*.62                                                               # Brocken in der Asche
    rd=np.minimum(f,1-f)*dicke/LG; kc*=(1-.45*np.clip(1.4-np.minimum(np.abs(f-(.36+.22*r)),rd*LG/np.maximum(dicke,.05))*np.maximum(dicke,.05)/LG/.004,0,1))[...,None]
    c[kegel]=kc[kegel]; c*=(1-.6*np.clip(1.5-np.abs(Z_-basis)/.007,0,1)*(Z_<S))[...,None]
    c*=(1+.055*korn+.035*g)[...,None]; glut=np.zeros((H,W),np.float32)
    if vorn:
        gip=float(quer[np.argmin(abs(a))]); wob=.018*g+.010*k4*.5; dist=np.full((H,W),9.,np.float32)
        kx,kz,ka,kb=KAM; q=np.sqrt(((X-kx)/ka)**2+((Z_-kz)/kb)**2)+.05*np.sin(np.arctan2(Z_-kz,X-kx)*5+1)+.03*g; dist=np.minimum(dist,(q-1)*kb)
        halb=.050+.035*np.clip((Z_-gip+.18)/.18,0,1)+.05*np.clip((-1.0-Z_)/.5,0,1); m=(Z_>kz)&(Z_<gip+.1); dist=np.where(m,np.minimum(dist,np.abs(X-schlotweg(Z_))-halb+wob*.5),dist)
        # Nebenschlot nach Osten zu einem Nebenkrater am Hang, dazu Gänge
        def gang(x0,z0,x1,z1,b,krumm,spitz=True):
            nonlocal dist
            vx,vz=x1-x0,z1-z0; L=np.hypot(vx,vz); s_=((X-x0)*vx+(Z_-z0)*vz)/L/L; q_=((X-x0)*vz-(Z_-z0)*vx)/L-krumm*np.sin(np.clip(s_,0,1)*np.pi); w=np.where((s_>0)&(s_<1),np.abs(q_)-b*(1-.3*s_)*(np.clip((1-s_)/.12,0,1)**.5 if spitz else 1)+wob*.35,9); dist=np.minimum(dist,w)
        zn=float(np.interp(1.52,a,quer)); gang(.0,.02,1.52,zn+.03,.034,-.16,False); gang(-.02,-.35,-1.0,.30,.020,.08); gang(.0,-.70,.85,-.18,.018,-.05)
        hof=np.clip(1-dist/.10,0,1)*(dist>0); c*=(1-.38*hof)[...,None]; c[...,0]+=46*hof
        inn=dist<0; tief=np.clip(-dist/.30,0,1); zell=rau(H,W,7)*.5+rau(H,W,20)*.6
        mg=np.stack([np.interp(tief+.10*zell,[0,.10,.30,.6,1],f) for f in ((168,214,236,250,255),(38,74,112,158,190),(20,22,28,46,80))],-1).astype(np.float32); c[inn]=mg[inn]; glut[inn]=np.clip(.35+.65*tief,0,1)[inn]
        ri=np.clip(1.5-np.abs(dist)/.008,0,1)*.7; c*=(1-ri)[...,None]
        print('Gipfel',gip,'Neben',zn)
    Image.fromarray(np.clip(c,0,255).astype(np.uint8)).save(name)
    if vorn: Image.fromarray((glut*255).astype(np.uint8)).save('glut.png')
if __name__=='__main__':
    import threading
    a=np.linspace(XA,XE,3600); q=z_(a,np.zeros_like(a)); b=np.linspace(YV,YH,2200)
    oberflaeche(); schnitt(a,q,'vorn.png',True); schnitt(b,z_(np.full_like(b,XE),b),'rechts.png',False)
