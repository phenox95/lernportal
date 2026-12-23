"""Augenhintergrund als Textur, azimutal um den hinteren Pol. Achsen: Bild-x = y im Modell, Bild-y nach oben = z."""
import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter, zoom
N=4096; RAD=2.15; rng=np.random.default_rng(7)
def px(y,z): return (N/2+y/RAD*N/2, N/2-z/RAD*N/2)
def rausch(f,saat):
    r=np.random.default_rng(saat).random((f+3,f+3)); return zoom(r,N/f,order=3)[:N,:N]
DISC=(0.0,-0.30); FOV=(0.0,0.05)
arterie=Image.new('L',(N,N),0); vene=Image.new('L',(N,N),0)
def ast(bild,p,h,w,ziel,tiefe,seite):
    d=ImageDraw.Draw(bild); y,z=p; st=0.012; n=int(rng.uniform(26,60)*(1.6 if tiefe==0 else 1)); wo=0
    kr=rng.normal(0,.004)
    for i in range(n*3):
        dy,dz=y-FOV[0],z-FOV[1]; e=math.hypot(dy,dz)
        if tiefe==0 and ziel=='temp':
            soll=math.atan2(0.62*math.cos(min(i*.024,1.7))+.05, seite*math.cos(min(i*.024,1.75)))
            soll=math.atan2(math.sin(min(i*.019,1.45)), seite*math.cos(min(i*.019,1.45)))
            h+=.10*math.sin(soll-h)
        kr=.9*kr+rng.normal(0,.012); h+=kr
        if e<.30:
            weg=math.atan2(dz,dy); h+=.22*math.sin(weg-h)*(1 if e<.22 else .5)
        y2,z2=y+st*math.cos(h),z+st*math.sin(h)
        if math.hypot(y2,z2)>RAD*.98 or e<.09: return
        a,b=px(y,z),px(y2,z2); W=max(1.4,w)
        d.line([a,b],fill=255,width=max(2,int(round(W)))); r=W/2; d.ellipse([b[0]-r,b[1]-r,b[0]+r,b[1]+r],fill=255)
        y,z=y2,z2; w*=.9925; wo+=1
        if wo>rng.uniform(9,24) and w>2:
            wo=0; s=rng.choice([-1,1]); ast(bild,(y,z),h+s*rng.uniform(.45,1.0),w*rng.uniform(.42,.68),None,tiefe+1,seite); h-=s*rng.uniform(.05,.18); w*=.93
        if w<1.6: return
for seite in (1,-1):
    for bild,w,v in ((arterie,15,.0),(vene,21,.10)):
        ast(bild,(DISC[0]+seite*(.02+v*.2),DISC[1]),math.pi/2-seite*(math.pi/2-.45),w,'temp',0,seite)
        ast(bild,(DISC[0]+seite*(.02+v*.2),DISC[1]-.02),(-.9 if seite>0 else math.pi+.9)+rng.normal(0,.15)+v,w*.8,'nas',1,seite)
        ast(bild,(DISC[0]+seite*.02,DISC[1]),(-.15 if seite>0 else math.pi+.15)+v*2,w*.62,'nas',1,seite)
A=gaussian_filter(np.asarray(arterie,float)/255,1.3); V=gaussian_filter(np.asarray(vene,float)/255,1.6)
yy,xx=np.mgrid[0:N,0:N]; Y=(xx-N/2)/(N/2)*RAD; Z=-(yy-N/2)/(N/2)*RAD; e=np.hypot(Y,Z)
g=.5*rausch(14,1)+.3*rausch(60,2)+.2*rausch(240,3); fein=rausch(1000,4)
ader=np.abs(rausch(46,5)-.5)*2; ader=np.clip(1-ader*3.2,0,1)*np.clip((e-.35)/.8,0,1)     # Aderhaut schimmert durch
rgb=np.stack([.80+.10*(g-.5),.43+.13*(g-.5),.33+.09*(g-.5)],-1)
rgb*=(1-.16*np.clip((e-.7)/1.3,0,1))[...,None]; rgb*=(1+.05*(fein-.5))[...,None]
rgb=rgb*(1-.07*ader[...,None])+np.array([.62,.13,.07])*.07*ader[...,None]
fd=np.hypot(Y-FOV[0],Z-FOV[1]); m=np.exp(-(fd/.13)**2)[...,None]; rgb=rgb*(1-.50*m)+np.array([.56,.20,.05])*.50*m
rgb*=(1-.35*np.exp(-(fd/.035)**2))[...,None]
def leg(rgb,M,c,a): return rgb*(1-a*M[...,None])+np.array(c)*a*M[...,None]
sch=gaussian_filter(np.maximum(A,V),9); rgb*=(1-.16*np.clip(sch*1.4,0,1))[...,None]
rgb=leg(rgb,V,(.36,.035,.045),.90); rgb=leg(rgb,A,(.66,.075,.05),.88)
dd=np.hypot((Y-DISC[0])*1.08,Z-DISC[1]); t=1/(1+np.exp((dd-.105)/.006)); b=t*(1-.8*np.maximum(A,V)); rgb=leg(rgb,b,(.96,.72,.46),.94)
rgb=leg(rgb,np.exp(-(dd/.045)**2)*(1-np.maximum(A,V)),(1,.90,.74),.8)
Image.fromarray((np.clip(rgb,0,1)*255).astype('uint8')).save('fundus.png',compress_level=1)
h=.5+.33*gaussian_filter(np.maximum(A,V),2.5)+.05*(fein-.5)+.10*(g-.5); Image.fromarray((np.clip(h,0,1)*255).astype('uint8')).save('fundus-h.png',compress_level=1)
Image.open('fundus.png').resize((1000,1000)).save('f.jpg')
