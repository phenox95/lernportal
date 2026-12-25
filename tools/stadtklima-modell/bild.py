"""Satellitenbild von Berlin aus s2.npy (Sentinel-2-Mosaik): Farben wie fuer das Auge, Wasser etwas aufgehellt. python3 bild.py"""
import numpy as np,cv2,re
x=np.load('s2.npy').transpose(1,2,0); H,W=x.shape[:2]
x=np.clip((x-np.array([150,230,110]))/np.array([1900,1620,1650]),0,1)**.56
g=x.mean(-1,keepdims=True); x=np.clip(g+(x-g)*1.35,0,1)
d=re.search(r'd:"(\w+)"',open('daten.js').read()).group(1); d=np.array([int(c,16) for c in d]).reshape(188,228,3)/15
gross=lambda k:np.clip(cv2.resize(d[...,k].astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC),0,1)[...,None]
dunkel=np.clip((.30-g)/.18,0,1); wa=gross(2)*0+dunkel*(x[...,2:3]>=x[...,1:2])           # dunkel und blau: Wasser
wa=cv2.GaussianBlur(wa.astype(np.float32),(0,0),.8)[...,None]; x=x*(1-wa)+wa*np.array((.17,.36,.50))
wald=gross(0)*(1-wa)*.35; x=x*(1-wald)+wald*(x*np.array((.75,1.12,.72))+np.array((.03,.06,.02)))
b=(np.clip(x,0,1)[...,::-1]*255).astype('u1'); b=cv2.addWeighted(b,1.35,cv2.GaussianBlur(b,(0,0),1.6),-.35,0)
cv2.imwrite('berlin.png',b); cv2.imwrite('berlin.webp',b,[cv2.IMWRITE_WEBP_QUALITY,64])
