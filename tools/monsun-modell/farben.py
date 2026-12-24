"""Farben für den Block aus sat.npz: farbe-trocken.png (Ende der Trockenzeit) und farbe-gruen.png (Ende der Regenzeit). Vorher satellit.py und karte.py.
Wie sich die Farbe mit dem Pflanzenwert ändert, lernt das Skript aus den Bildern selbst: mittlere Farbe je NDVI-Stufe."""
import json; from hoehe import *; from PIL import ImageDraw
L0,B0=80.0,20.0; KM=(-1950,1750,-1950,1900); W=4200; s=W/(KM[1]-KM[0]); H=int((KM[3]-KM[2])*s); G=94; LO,LA=58,41
D=np.load('sat.npz'); rgb=D['rgb'].astype(np.float32); nd=D['nd'].astype(np.float32); gut=(rgb.sum(-1)>0)&(nd[...,0]>0)
xx,yy=np.meshgrid(KM[0]+(np.arange(W)+.5)/s,KM[3]-(np.arange(H)+.5)/s); lo,la=von(xx,yy,L0,B0); h=feld(xx,yy,L0,B0).astype(np.float32); u,v=(lo-LO)*G-.5,(LA-la)*G-.5
eck=lambda a:map_coordinates(a,[v,u],order=1,mode='nearest')
m=np.clip(eck(gut.astype(np.float32)),0,1); gr_=np.maximum(m,1e-3); R=np.stack([eck(rgb[...,k]*gut) for k in range(3)],-1)/gr_[...,None]; N=np.stack([eck(nd[...,k]*gut) for k in range(3)],-1)/gr_[...,None]
for k in (0,2): N[...,k]=np.where(N[...,k]<100,N[...,1],N[...,k])                 # Lücken und Wasser: Jahresmittel nehmen
hell=R.mean(-1); schnee=np.clip((hell-3300)/1800,0,1)
st=np.arange(110,250,5); f=np.zeros((len(st),3)); w=gut&(rgb.mean(-1)<3500)
for i,q in enumerate(st): k=w&(np.abs(nd[...,1]-q)<4); f[i]=np.median(rgb[k],0) if k.sum()>400 else np.nan
for c in range(3): j=~np.isnan(f[:,c]); f[:,c]=np.interp(st,st[j],gaussian_filter(f[j,c],1.2))
F=lambda n:np.stack([np.interp(n,st,f[:,c]) for c in range(3)],-1)
def malen(n,name,kraft):
    q=F(np.clip(n,110,245))/F(np.clip(N[...,1],110,245)); c=R*(1+(q-1)*kraft*(1-schnee)[...,None]); b=1-np.exp(-np.maximum(c-150,0)/1750); g=b.mean(-1,keepdims=True); b=np.clip(g+(b-g)*1.30,0,1)**.62; gr=np.clip((b[...,1]-b[...,0])*6,0,1); b[...,2]*=1-.24*gr; b[...,0]*=1+.10*gr; b[...,1]*=1+.04*gr; return np.clip(b,0,1)*255
def stufen(v,ks,fs): return np.stack([np.interp(v,ks,[f[i] for f in fs]) for i in range(3)],-1).astype(np.float32)
land=Image.open('land-maske.png').resize((W,H)); lm=np.asarray(land).astype(np.float32)/255*np.clip(m*1.5,0,1)
rng=np.random.default_rng(4); n_=gaussian_filter(rng.normal(0,1,(H,W)).astype(np.float32),2)*14+gaussian_filter(rng.normal(0,1,(H,W)).astype(np.float32),16)*70
meer=stufen(-h,[0,150,1000,2500,4000,5000],[(150,190,184),(118,168,178),(86,138,168),(62,112,150),(48,92,132),(42,82,122)])+n_[...,None]*.6
ersatz=malen(N[...,1],'',0)
for name,n,k in (('farbe-trocken.png',N[...,2],1.),('farbe-gruen.png',N[...,0],1.)): b=malen(n,name,k); a=lm[...,None]; Image.fromarray(np.clip(b*a+meer*(1-a),0,255).astype(np.uint8)).save(name)
