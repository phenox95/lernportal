"""Schritt 3: Riff-Foto zuschneiden, kleine Fische des Fotos entfernen, vorderes Riff als Maske.
Aufruf: python3 tools/aquarium-fische/riff.py <Arbeitsordner>  (braucht dort riff.jpg)"""
import os
import sys

import cv2
import numpy as np
from PIL import Image
im=cv2.imread(os.path.join(sys.argv[1], 'riff.jpg'))      # 2048x1536
im=im[60:60+1138]                              # 9:5
h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
# kleine orange Fahnenbarsche des Fotos entfernen, sie stünden sonst still
m=((h[...,0]<17)|(h[...,0]>172))&(h[...,1]>125)&(h[...,2]>90)
m=m.astype('uint8')*255
# dunkle Fischchen im freien Wasser oben rechts
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.int16)
diff=np.abs(g-cv2.medianBlur(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),51).astype(np.int16))
frei=np.zeros_like(m)
cv2.fillPoly(frei,[np.array([[330,0],[2048,0],[2048,690],[1560,690],[1130,640],[960,500],[640,440],[330,380]])],255)
m2=((diff>9)&(frei>0)).astype('uint8')*255
m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3)))
m=cv2.dilate(cv2.bitwise_or(m,m2),np.ones((15,15)))
z=cv2.resize(im,(1024,569),interpolation=cv2.INTER_AREA); zm=cv2.resize(m,(1024,569),interpolation=cv2.INTER_NEAREST)
f=cv2.inpaint(z,zm,7,cv2.INPAINT_TELEA)
f=cv2.resize(f,(2048,1138),interpolation=cv2.INTER_CUBIC)
a=cv2.GaussianBlur(m,(0,0),4)[...,None]/255.
o=im*(1-a)+f*a
# freies Wasser glätten (Schwarm in der Ferne) und Vordergrund-Riff als Maske, dahinter schwimmen Fische
o=o.clip(0,255).astype('uint8'); k=2048/1400
P=lambda L:np.array([[int(x*k),int(y*k)] for x,y in L])
s=cv2.resize(o,(1024,569),interpolation=cv2.INTER_AREA)
gc=np.full(s.shape[:2],cv2.GC_PR_BGD,'uint8')
q=lambda L:(P(L)/2).astype(int)
fg=[(0,778),(0,575),(110,585),(180,540),(165,430),(205,370),(255,310),(340,292),(425,370),(450,352),(520,372),(600,362),(690,392),(745,455),(800,470),(880,488),(950,520),(1010,480),(1100,462),(1170,490),(1200,540),(1290,555),(1400,610),(1400,778)]
cv2.fillPoly(gc,[q(fg)],cv2.GC_PR_FGD)
inn=np.zeros_like(gc); cv2.fillPoly(inn,[q(fg)],1); inn2=cv2.erode(inn,np.ones((45,45))); inn2[-60:]=inn[-60:]
gc[inn2>0]=cv2.GC_FGD; gc[cv2.dilate(inn,np.ones((31,31)))==0]=cv2.GC_BGD
b,f2=np.zeros((1,65)),np.zeros((1,65)); cv2.grabCut(s,gc,None,b,f2,6,cv2.GC_INIT_WITH_MASK)
v=((gc==1)|(gc==3)).astype('uint8')
n,l,st,_=cv2.connectedComponentsWithStats(v); v=(l==1+st[1:,4].argmax()).astype('uint8')
v=1-v; n,l,st,_=cv2.connectedComponentsWithStats(v); v=1-(l==1+st[1:,4].argmax()).astype('uint8')
V=cv2.GaussianBlur(cv2.resize(v*255,(2048,1138),interpolation=cv2.INTER_CUBIC),(0,0),1.5)
fern=np.zeros(o.shape[:2],'uint8'); cv2.fillPoly(fern,[P([(0,250),(60,250),(130,255),(190,300),(235,350),(235,560),(0,600)])],255)
w=((V<20)&(cv2.dilate(fern,np.ones((41,41)))==0)).astype('float32')
of=o.astype('float32'); gu=(w>0)&(np.abs(of-cv2.GaussianBlur(of,(0,0),40)).max(2)<14)&(of[...,0]>of[...,2]+70)
W=gu.astype('float32'); kl=lambda a:cv2.resize(cv2.GaussianBlur(cv2.resize(a,(512,285),interpolation=cv2.INTER_AREA),(0,0),9),(2048,1138),interpolation=cv2.INTER_CUBIC)
glatt=kl(of*W[...,None])/np.maximum(kl(W),1e-3)[...,None]
wb=cv2.GaussianBlur(cv2.erode(w,np.ones((5,5))),(0,0),3)[...,None]
rng=np.random.default_rng(1); glatt+=rng.normal(0,1.1,glatt.shape[:2])[...,None]
o=of*(1-wb)+glatt*wb
ORT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../assets/garden/bilder/aquarium")
R = Image.fromarray(o[..., ::-1].clip(0, 255).astype("uint8")).resize((1920, 1067), Image.LANCZOS)
R.save(os.path.join(ORT, "riff-echt.webp"), quality=80, method=6)
v = Image.fromarray(V).resize((1600, 889), Image.LANCZOS)
z = Image.new("L", v.size, 0)
Image.merge("RGBA", (z, z, z, v)).save(os.path.join(ORT, "riff-echt-vorn.webp"), lossless=True)
