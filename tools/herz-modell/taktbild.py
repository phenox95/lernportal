import cv2,numpy as np,film
from takt import *
# Ausschnitt um das Herz, 12 Bilder je Schlag
O=np.zeros((1320,1680,4),np.float32)
for n in range(12):
    a=film.platte(n/12.); g=film.glas(*[takt(n/12.)[i] for i in(0,1,3)]); r=a*(1-g[...,3:]/255); r[...,:3]+=g[...,:3]; r[...,3]=a[...,3]*(1-g[...,3]/255)+g[...,3]
    c=r[0:810,390:1163]; c=cv2.resize(c,(420,440),interpolation=cv2.INTER_AREA); c[:46]*=(np.linspace(0,1,46)**1.2)[:,None,None]; al=c[...,3:]/255; c[...,:3]/=np.maximum(al,1e-3); O[n//4*440:n//4*440+440,n%4*420:n%4*420+420]=c
cv2.imwrite('/home/user/lernportal/assets/garden/bilder/herz/takt.webp',O.clip(0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,82])
