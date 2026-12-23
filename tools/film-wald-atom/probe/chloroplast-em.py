# Chloroplast im Schnitt, gezeichnet nach echten Elektronenmikroskop-Bildern. 1 px = 3,1 nm bei 1920 px.
import numpy as np,random,math,sys
from PIL import Image,ImageDraw,ImageFilter,ImageChops
from scipy.ndimage import gaussian_filter,zoom,map_coordinates
random.seed(8); rng=np.random.default_rng(8); W,H,K=1920,1080,2; S=lambda p:[(x*K,y*K) for x,y in p]
def ln(seed,freq):                                 # weiches 1D-Rauschen
    a=np.random.default_rng(seed).normal(size=400); a=gaussian_filter(a,1.2); a/=a.std(); return lambda x:float(np.interp((x+3000)*freq%399,range(400),a))
def fl(sig,seed):
    q=8; a=np.random.default_rng(seed).normal(size=(H//q+2,W//q+2)); a=gaussian_filter(a,sig/q); a/=a.std(); return np.asarray(Image.fromarray(a.astype('f')).resize((W,H),3))
im=Image.new('L',(W*K,H*K),203); d=ImageDraw.Draw(im); tint=Image.new('L',(W*K,H*K),0); td=ImageDraw.Draw(tint)
n1,n2,n3,n4=ln(1,.0035),ln(2,.004),ln(3,.006),ln(4,.012)
CX,L,HM=965,800,335
def c(x): u=(x-CX)/L; return 505+70*u*u-28*u+7*n1(x)
def h(x): u=min(1,abs(x-CX)/L); return HM*(1-u**2.5)**.62*(1+.03*n2(x))
def rand_(off,N=700):
    p=[]
    for i in range(N):
        w=6.28318*i/N; ux=math.copysign(abs(math.cos(w))**.9,math.cos(w)); x=CX+L*ux; s=math.copysign(1,math.sin(w)); y=c(x)+s*h(x); p.append((x,y+5*n3(x*1.4+s*900)*min(1,abs(math.sin(w))*3)))
    m=np.array(p); t=np.roll(m,-1,0)-np.roll(m,1,0); t/=np.linalg.norm(t,axis=1)[:,None]+1e-9; m=m+np.stack([t[:,1],-t[:,0]],1)*-off; return [tuple(q) for q in m]
def blase(x,y,r,f,g,wd=2.2,st=1):
    n=ln(int(x*7+y),.9); p=[(x+r*(1+.16*n(i*.6))*math.cos(i*.2618)*st,y+r*(1+.16*n(i*.6))*math.sin(i*.2618)) for i in range(24)]; d.polygon(S(p),fill=f); d.line(S(p+p[:2]),fill=g,width=int(wd*K),joint='curve')
# Umgebung: Vakuole oben, Zellwand unten, Zellplasma dazwischen
d.polygon(S([(0,0)]+[(x,62+30*n1(x+700)+6*n4(x)) for x in range(0,W+20,12)]+[(W,0)]),fill=224); d.line(S([(x,62+30*n1(x+700)+6*n4(x)) for x in range(0,W+20,12)]),fill=95,width=3*K)
wa=lambda x:985+16*n1(x+1500)-30*((x-960)/960)**2
for i in range(26): d.line(S([(x,wa(x)+i*5+2*n4(x+i*60)) for x in range(-10,W+20,14)]),fill=134+random.randint(-9,9),width=6*K)
d.line(S([(x,wa(x)-9+3*n4(x+99)) for x in range(-10,W+20,10)]),fill=70,width=int(2.4*K))
for i in range(7000):
    x,y=random.uniform(0,W),random.uniform(60,975); r=random.uniform(1.4,2.7); g=random.randint(95,140); d.ellipse([(x-r)*K,(y-r)*K,(x+r)*K,(y+r)*K],fill=g)
for i in range(70):
    x,y=random.choice([(random.uniform(0,330),random.uniform(90,300)),(random.uniform(0,300),random.uniform(740,900)),(random.uniform(1640,1920),random.uniform(100,330)),(random.uniform(1650,1920),random.uniform(780,895))]); blase(x,y,random.uniform(7,21),random.randint(196,218),random.randint(80,115),st=random.uniform(.8,1.5))
# Mitochondrium als Nachbar
mp=[(1795+150*math.cos(w)*(1+.06*n3(w*200)),560+92*math.sin(w)*(1+.05*n3(w*170))) for w in np.linspace(0,6.283,90)]
# Huelle: zwei Membranen, innen das Stroma
d.polygon(S(rand_(0)),fill=205); d.polygon(S(rand_(7)),fill=163); a=rand_(0); a=a[2:-2]+a[2:4]; d.line(S(a),fill=58,width=int(2.6*K),joint='curve'); a=rand_(8); a=a[3:-3]+a[3:5]; d.line(S(a),fill=62,width=int(2.6*K),joint='curve')
drin=lambda x,y,r=16:abs(x-CX)<L-20 and abs(y-c(x))<h(x)-r
for i in range(5200):
    x,y=random.uniform(170,1760),random.uniform(130,900); r=random.uniform(1.2,2.9)
    if drin(x,y): d.ellipse([(x-r)*K,(y-r)*K,(x+r)*K,(y+r)*K],fill=random.randint(118,150))
# Staerkekorn
def korn(x,y,a,b,t):
    n=ln(int(x),.5); p=[(x+a*math.cos(w)*(1+.03*n(w*9))*math.cos(t)-b*math.sin(w)*math.sin(t),y+a*math.cos(w)*math.sin(t)+b*math.sin(w)*(1+.05*n(w*7))*math.cos(t)) for w in np.linspace(0,6.283,80)]
    d.polygon(S(p),fill=207); d.line(S(p+p[:2]),fill=142,width=3*K,joint='curve')
KO=[(640,585,138,58,.04),(1330,410,105,43,.05)]
frei=lambda x,y,m=1.12:all(((x-k[0])/k[2])**2+((y-k[1])/k[3])**2>m*m for k in KO)
# Stapel und Verbindungen: Lage t in [-1,1] ueber die Dicke
ST=[]; HELD=None; P=5.6
ebenen=np.linspace(-.80,.80,10)
def yv(x,t): return c(x)+t*h(x)*.98+3.2*n3(x+t*2000)
for j,t in enumerate(ebenen):
    x=CX-L*.93+random.uniform(0,150)
    while x<CX+L*.9:
        b=random.uniform(75,175); n=random.randint(5,13)
        if h(x)*(1-abs(t))>n*P/2+13 and h(x+b)*(1-abs(t))>n*P/2+13 and all(frei(x+b*q,yv(x+b*q,t)+w,1.12) for w in (-n*P/2,0,n*P/2) for q in (0,.5,1)):
            if all(x>q[1]+14 or x+b<q[0]-14 or abs(yv(x+b/2,t)-yv(x+b/2,q[2]))>(n+q[3])*P/2+7 for q in ST): ST.append((x,x+b,t,n))
        x+=b+random.uniform(35,150)
HELD=min(ST,key=lambda q:abs((q[0]+q[1])/2-1030)+abs(yv(q[0],q[2])-520)-22*q[3])
def zug(x0,x1,t,off=0,f=60,wd=1.9,tilt=0):
    p=[]
    for x in np.arange(x0,x1,7):
        y=yv(x,t)+off
        if not drin(x,y,13) or not frei(x,y):
            if len(p)>1: d.line(S(p),fill=f,width=int(wd*K),joint='curve')
            p=[]; continue
        p.append((x,y))
    if len(p)>1: d.line(S(p),fill=f,width=int(wd*K),joint='curve')
for t in ebenen:                                  # einzelne Membranpaare zwischen den Stapeln
    for o in (random.uniform(-16,-7),random.uniform(6,17)):
        a=CX-L*random.uniform(.8,.97)
        while a<CX+L*.9:
            e=a+random.uniform(260,720); zug(a,e,t,o,82); zug(a,e,t,o+4.4,86); a=e+random.uniform(10,90)
for x0,x1,t,n in ST:
    grund=[(x,yv(x,t)-n*P/2) for x in np.arange(x0,x1,6)]+[(x,yv(x,t)+n*P/2) for x in np.arange(x1,x0,-6)]; d.polygon(S(grund),fill=140)
    sch=random.uniform(-45,45)
    for k in range(n+1):
        q=k/n-.5; a,e=x0+sch*q+22*q*q*4+random.uniform(-13,13),x1+sch*q-22*q*q*4+random.uniform(-13,13); o=(k-n/2)*P; p=[(x,yv(x,t)+o) for x in np.linspace(a,e,max(4,int((e-a)/7)))]
        if (x0,x1,t,n)==HELD: td.line(S(p),fill=255,width=int(P*K+2))
        d.line(S(p),fill=random.randint(36,52),width=int(2.7*K),joint='curve')
        if k<n: d.line([(x*K,(y+P/2)*K) for x,y in p],fill=random.randint(118,146),width=int(2.6*K))
for k in KO: korn(*k)
for i in range(26):                               # Fetttroepfchen
    x=random.uniform(260,1680); t=random.uniform(-.8,.8); y=yv(x,t)
    if drin(x,y,24) and frei(x,y,1.2) and not any(q[0]-14<x<q[1]+14 and abs(y-yv(x,q[2]))<q[3]*P/2+12 for q in ST):
        for _ in range(random.randint(1,3)): r=random.uniform(6,12); u,v=x+random.uniform(-15,15),y+random.uniform(-9,9); d.ellipse([(u-r)*K,(v-r*.88)*K,(u+r)*K,(v+r*.88)*K],fill=random.randint(24,44))
a=np.asarray(im.resize((W,H),Image.LANCZOS)).astype('f'); g=np.asarray(tint.resize((W,H),Image.LANCZOS)).astype('f')/255
# Schnittdicke, wechselnde Faerbung, Schaerfe, Rauschen wie im Geraet
un=np.clip(fl(170,3)*.35+.35,0,1); a=gaussian_filter(a,.75)*(1-un)+gaussian_filter(a,1.9)*un
a=a*(1+.045*fl(150,4))+5*fl(40,5)+3.5*fl(12,6)
yy,xx=np.mgrid[0:H,0:W]; dy=(yy-540)*.955+540+15*fl(130,21)+3.5*fl(40,22); dx=(xx-960)*.955+960+15*fl(130,23)+3.5*fl(40,24)
a=map_coordinates(a,[dy,dx],order=1,mode='nearest'); g=map_coordinates(g,[dy,dx],order=1,mode='nearest'); a+=gaussian_filter(rng.normal(size=(H,W)),.9)*22+rng.normal(size=(H,W))*3.5
a=(a-120)*1.12+122; a*=1-.20*(((xx-W/2)/W*2)**2+((yy-H/2)/H*2)**2)/2
g=gaussian_filter(g,1.6)[...,None]*float(sys.argv[2]); rgb=np.repeat(np.clip(a,0,255)[...,None],3,2)*np.array([.985,.99,1.0]); gr=rgb*np.array([.62,1.13,.45])+np.array([4,26,2])
Image.fromarray(np.clip(rgb*(1-g)+gr*g,0,255).astype('u1')).save(sys.argv[1])
