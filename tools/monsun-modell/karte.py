"""Karte von Südasien in Trocken- und Regenzeit, gezeichnet aus echten Höhen- und Tiefendaten. Aufruf: python3 karte.py -> trocken.png, gruen.png, farbe.png, orte.json"""
import json, sys; from hoehe import *; from PIL import ImageDraw, ImageFilter
L0,B0=80.0,20.0; KM=(-1950,1750,-1950,1900); W=2400; s=W/(KM[1]-KM[0]); H=int((KM[3]-KM[2])*s)
xx,yy=np.meshgrid(KM[0]+(np.arange(W)+.5)/s,KM[3]-(np.arange(H)+.5)/s); rng=np.random.default_rng(4); h=feld(xx,yy,L0,B0).astype(np.float32)
P=lambda lon,lat:[(float((x-KM[0])*s),float((KM[3]-y)*s)) for x,y in zip(*zu(lon,lat,L0,B0))]
def kappen(r):                                 # große Landmasse auf den Ausschnitt beschneiden (Sutherland-Hodgman)
    for ax,g,vz in ((0,48,1),(0,112,-1),(1,-12,1),(1,46,-1)):
        a,b=r,np.roll(r,-1,0); ia,ib=(a[:,ax]-g)*vz>=0,(b[:,ax]-g)*vz>=0; out=[]
        for p,q,i,j in zip(a,b,ia,ib):
            if i: out.append(p)
            if i!=j: out.append(p+(q-p)*(g-p[ax])/(q[ax]-p[ax]))
        r=np.array(out)
    return r
land=Image.new('L',(W,H),0); d=ImageDraw.Draw(land); ringe=[]
for f in json.load(open('land.json'))['features']:
    g=f['geometry']; 
    for poly in (g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]):
        for i,r in enumerate(poly):
            r=np.array(r)[:,:2]
            if r[:,0].max()<55 or r[:,0].min()>105 or r[:,1].max()<-2 or r[:,1].min()>42: continue
            if len(r)>60000: r=kappen(r)
            p=P(r[:,0],r[:,1]); d.polygon(p,fill=255 if i==0 else 0); ringe.append(p)
land.save('land-maske.png'); la=np.asarray(land)>127
def stufen(v,ks,fs): return np.stack([np.interp(v,ks,[f[i] for f in fs]) for i in range(3)],-1).astype(np.float32)
hl=gaussian_filter(h,1.6); gy,gx=np.gradient(hl); q=1/np.sqrt(1+(gx*.0045)**2+(gy*.0045)**2); schatt=np.clip((.62+.55*(-gx*.0045*-1*-.6-gy*.0045*-.75))*q+.18,0.25,1.25)
gy2,gx2=np.gradient(gaussian_filter(h,3)); sm=np.clip(1+(gx2*.0004+gy2*.0005)*1.6,.80,1.14)
breite=20+yy/111.; kont=gaussian_filter(rng.normal(0,1,(H//8+1,W//8+1)),9); kont=np.kron(kont/kont.std(),np.ones((8,8)))[:H,:W]; kont=gaussian_filter(kont,8)
wueste=np.clip((np.clip(1-np.hypot((xx+870)/480,(yy-840)/520),0,1)+np.clip((-1150-xx)/300,0,1)*(yy>300))*1.6+.12*kont,0,1)
ks=[0,60,300,900,2000,3800,5200,7000]
tr=stufen(np.maximum(h,0),ks,[(226,212,164),(224,206,154),(219,196,144),(204,176,128),(176,146,108),(198,182,152),(216,206,184),(250,250,250)])
gr=stufen(np.maximum(h,0),ks,[(186,208,148),(178,203,138),(170,195,130),(150,180,116),(132,158,106),(198,186,152),(216,206,184),(250,250,250)])
gr=gr*(1-.85*wueste[...,None])+tr*.85*wueste[...,None]
nass=np.clip(np.exp(-((xx-80)/330)**2-((yy+1280)/420)**2)*1.5+np.clip((xx-1050)/500,0,.6)*(yy<900),0,.85)   # Süden, Sri Lanka und der Osten bleiben auch im Winter grün
tr=tr*(1-nass[...,None])+gr*nass[...,None]
def land_(f): return f*np.clip(schatt,.5,1.15)[...,None]
fs=stufen(-h,[0,150,800,2500,5000,7000,9000],[(214,233,236),(196,223,229),(170,207,219),(140,186,206),(108,160,188),(70,122,158),(52,98,136)])*sm[...,None]
from scipy.ndimage import distance_transform_edt
def malen(f,name):
    b=np.where(la[...,None],land_(f),fs); im=Image.fromarray(np.clip(b,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
    # feine Wasserlinien an der Küste wie in alten Atlanten
    ab=distance_transform_edt(~la); lin=np.zeros((H,W),np.float32)
    for k,r in enumerate((9,20,34)): lin=np.maximum(lin,np.clip(1.1-np.abs(ab-r)/1.0,0,1)*(.55-.15*k))
    a=np.asarray(im).astype(np.float32); a=a*(1-lin[...,None])+np.array((44,92,122))*lin[...,None]; im=Image.fromarray(a.astype(np.uint8)); d=ImageDraw.Draw(im)
    for p in ringe:
        if len(p)>8: d.line(p+[p[0]],fill=(29,36,32),width=4,joint='curve')
    im=Image.blend(im,Image.new('RGB',(W,H),(250,250,240)),.16); im.save(name); print(name,W,H)
malen(tr,'trocken.png'); malen(gr,'gruen.png')
O=dict(mumbai=(72.88,19.07),delhi=(77.21,28.61),kolkata=(88.36,22.57))
json.dump(dict(W=W,H=H,s=s,orte={k:[round(v,1) for v in P([a],[b])[0]] for k,(a,b) in O.items()}),open('orte.json','w'))
n=gaussian_filter(rng.normal(0,1,(H,W)).astype(np.float32),1.6)*16+gaussian_filter(rng.normal(0,1,(H,W)).astype(np.float32),10)*60
lb=stufen(np.maximum(h,0),ks,[(126,132,84),(126,128,82),(118,118,74),(98,100,66),(78,84,58),(140,124,100),(164,148,122),(236,238,242)]); sand=np.array((186,160,116),np.float32); lb=lb*(1-wueste[...,None]*.9*(h<2500)[...,None])+sand*wueste[...,None]*.9*(h<2500)[...,None]
sc_=np.clip((h-5300)/500+n*.02,0,1)[...,None]; lb=lb*(1-sc_)+np.array((236,240,244))*sc_
f0=np.where(la[...,None],lb,stufen(-h,[0,150,1000,2500,4000,5000],[(150,190,184),(118,168,178),(86,138,168),(62,112,150),(48,92,132),(42,82,122)]))
Image.fromarray(np.clip(f0+n[...,None],0,255).astype(np.uint8)).save('farbe.png')
