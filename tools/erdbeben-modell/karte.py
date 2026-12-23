"""Karte von Japan, gezeichnet aus echten Höhen- und Tiefendaten. Aufruf: python3 karte.py -> karte.png, orte.json"""
import json; from hoehe import *; from PIL import ImageDraw, ImageFilter
L0,B0=140.0,37.05; KM=(-470,430,-395,415); W=2700; s=W/(KM[1]-KM[0]); H=int((KM[3]-KM[2])*s)
xx,yy=np.meshgrid(KM[0]+(np.arange(W)+.5)/s,KM[3]-(np.arange(H)+.5)/s); h=feld(xx,yy,L0,B0).astype(np.float32)
P=lambda lon,lat:[(float((x-KM[0])*s),float((KM[3]-y)*s)) for x,y in zip(*zu(lon,lat,L0,B0))]
land=Image.new('L',(W,H),0); d=ImageDraw.Draw(land); ringe=[]
for f in json.load(open('land.json'))['features']:
    g=f['geometry']; 
    for poly in (g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]):
        for i,r in enumerate(poly):
            r=np.array(r)[:,:2]
            if r[:,0].max()<131 or r[:,0].min()>149 or r[:,1].max()<31 or r[:,1].min()>43: continue
            if len(r)>60000: r=r[(r[:,0]>120)&(r[:,0]<155)&(r[:,1]>25)&(r[:,1]<50)]
            p=P(r[:,0],r[:,1]); d.polygon(p,fill=255 if i==0 else 0); ringe.append(p)
la=np.asarray(land)>127
def stufen(v,ks,fs): return np.stack([np.interp(v,ks,[f[i] for f in fs]) for i in range(3)],-1).astype(np.float32)
hl=gaussian_filter(h,1.6); gy,gx=np.gradient(hl); q=1/np.sqrt(1+(gx*.012)**2+(gy*.012)**2); schatt=np.clip((.62+.55*(-gx*.012*-1*-.6-gy*.012*-.75))*q+.18,0.25,1.25)
gy2,gx2=np.gradient(gaussian_filter(h,3)); sm=np.clip(1+(gx2*.0012+gy2*.0014)*1.6,.80,1.14)
fl=stufen(np.maximum(h,0),[0,60,300,900,1700,3000],[(222,229,190),(212,222,176),(219,215,168),(212,190,142),(190,158,117),(240,234,222)])*np.clip(schatt,.5,1.15)[...,None]
fs=stufen(-h,[0,150,800,2500,5000,7000,9000],[(214,233,236),(196,223,229),(170,207,219),(140,186,206),(108,160,188),(70,122,158),(52,98,136)])*sm[...,None]
b=np.where(la[...,None],fl,fs); im=Image.fromarray(np.clip(b,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
rng=np.random.default_rng(4)
# feine Wasserlinien an der Küste wie in alten Atlanten
from scipy.ndimage import distance_transform_edt
ab=distance_transform_edt(~la); lin=np.zeros((H,W),np.float32)
for k,r in enumerate((9,20,34)): lin=np.maximum(lin,np.clip(1.1-np.abs(ab-r)/1.0,0,1)*(.55-.15*k))
a=np.asarray(im).astype(np.float32); a=a*(1-lin[...,None])+np.array((44,92,122))*lin[...,None]; im=Image.fromarray(a.astype(np.uint8)); d=ImageDraw.Draw(im)
for p in ringe:
    if len(p)>8: d.line(p+[p[0]],fill=(29,36,32),width=4,joint='curve')
im=Image.blend(im,Image.new('RGB',(W,H),(250,250,240)),.16); im.save('karte.png'); print(W,H,round(s,3))
O=dict(tokio=(139.767,35.681),sendai=(140.87,38.268),osaka=(135.502,34.694),niigata=(139.04,37.916),nagoya=(136.906,35.18),b2011=(142.373,38.297),b1923=(139.084,35.405),b2024=(137.271,37.488))
out={k:[round(v,1) for v in P([a],[b])[0]] for k,(a,b) in O.items()}; print(out)
# Messstationen: gleichmäßig auf dem Land (Schema)
st=[]; 
for y in np.arange(KM[2]+20,KM[3]-10,52):
    for x in np.arange(KM[0]+20,KM[1]-10,52):
        px,py=(x+rng.uniform(-13,13)-KM[0])*s,(KM[3]-y-rng.uniform(-13,13))*s; i,j=int(py),int(px)
        if 14<i<H-14 and 14<j<W-14 and la[i-12:i+12,j-12:j+12].all(): st.append([round(px,1),round(py,1)])
json.dump(dict(W=W,H=H,s=s,orte=out,st=st),open('orte.json','w')); print(len(st))
# Farbe ohne Schatten für das Blockbild
n=gaussian_filter(rng.normal(0,1,(H,W)).astype(np.float32),2.2)*7+gaussian_filter(rng.normal(0,1,(H,W)).astype(np.float32),14)*60
f0=np.where(la[...,None],stufen(np.maximum(h,0),[0,60,300,900,1700,2600],[(134,144,98),(118,132,84),(84,104,62),(88,98,64),(122,106,86),(214,210,204)]),stufen(-h,[0,150,800,2500,5000,7000],[(176,196,180),(142,182,182),(112,160,178),(88,136,166),(66,112,150),(50,90,132)]))
Image.fromarray(np.clip(f0+n[...,None],0,255).astype(np.uint8)).save('farbe.png'); np.save('h.npy',h[::2,::2])
