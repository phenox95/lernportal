"""Hand freistellen, Daumen und Zeigefinger in 3 Bildern schließen (hand-0..2.png, daumen-0..2.png), Lineal zeichnen (lineal.png)"""
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
im=cv2.imread('roh/0171c3853e2a033a.jpg'); H,W=im.shape[:2]
lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(int)
d=(lab[...,1]-128)+(lab[...,2]-128)  # Haut warm, Hintergrund kühl
m=np.full((H,W),cv2.GC_PR_BGD,np.uint8); m[d>10]=cv2.GC_PR_FGD; m[d>22]=cv2.GC_FGD; m[d<-4]=cv2.GC_BGD
b=np.zeros((1,65));f=np.zeros((1,65)); cv2.grabCut(im,m,None,b,f,5,cv2.GC_INIT_WITH_MASK)
a=np.where((m==1)|(m==3),255,0).astype(np.uint8)
hell=(im.min(axis=2)>118)&(d<14); hell=cv2.dilate(hell.astype(np.uint8),np.ones((3,3),np.uint8)); a[hell>0]=0
n,l,s,_=cv2.connectedComponentsWithStats(a); a=np.where(l==1+s[1:,4].argmax(),255,0).astype(np.uint8)
inv=255-a; n,l,s,_=cv2.connectedComponentsWithStats(inv)
for i in range(1,n):
    if d[l==i].mean()>5: a[l==i]=255
a=cv2.erode(a,np.ones((3,3),np.uint8)); a=cv2.GaussianBlur(a,(0,0),1.1)
# Randfarbe: Hintergrundfarbe aus dem Rand ziehen
innen=cv2.erode((a>250).astype(np.uint8),np.ones((5,5),np.uint8)); 
fe=im.copy(); mask=(innen==0).astype(np.uint8); fe2=cv2.inpaint(im,cv2.bitwise_and(mask,(a>0).astype(np.uint8)),4,cv2.INPAINT_TELEA)
aus=np.dstack([fe2,a]); 
# drehen um 45 Grad gegen den Uhrzeigersinn, Leinwand 1000x1100
win=42; M=cv2.getRotationMatrix2D((430,420),win,1.25); M[:,2]+=(500-430,520-420)
pre=aus.astype(np.float32); pre[...,:3]*=pre[...,3:]/255
r=cv2.warpAffine(pre,M,(1000,1300),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); r=np.clip(r,0,255)

# ---- schließen
r=r[:1070]; H,W=r.shape[:2]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def maske(poly,weich=1.2):
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array(poly)],255); return cv2.GaussianBlur(m,(0,0),weich)[...,None]/255.
D=[(150,200),(330,200),(352,380),(374,482),(384,560),(384,700),(150,700)]
Z=[(376,489),(384,380),(430,200),(560,110),(640,150),(622,235),(532,362),(527,385),(505,455),(440,455),(400,460)]
def drehen(lay,c,grad,y0,y1):
    w=np.clip((y0-yy)/(y0-y1),0,1); w=w*w*(3-2*w); a=np.deg2rad(grad)*w   # grad>0 = im Uhrzeigersinn
    dx,dy=xx-c[0],yy-c[1]; co,s=np.cos(a),np.sin(a)
    return cv2.remap(lay,(c[0]+dx*co+dy*s).astype(np.float32),(c[1]-dx*s+dy*co).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
def ueber(a,b): return b*(1-a[...,3:]/255)+a
md,mz=maske(D),maske(Z)
# Daumen oberhalb y 500 aus der Hand nehmen, darunter bleibt er als Ballen stehen
oben=np.clip((655-yy)/8,0,1)[...,None]
V=[(150,200),(330,200),(352,380),(374,482),(362,530),(342,585),(330,610),(150,640)]
mv=maske(V)
rest=r*(1-md*oben)*(1-mz)
def bild(t):
    f=drehen(r*mz,(440,470),-9*t,480,400); dm=drehen(r*md,(318,640),24*t,650,430); dv=drehen(r*mv,(318,640),24*t,650,430)
    return np.clip(ueber(dm,ueber(f,rest)),0,255), np.clip(dv,0,255)
def speichern(n,x):
    a=x[...,3:]; o=np.where(a>1,x[...,:3]*255/np.maximum(a,1),0).clip(0,255); cv2.imwrite(n,np.dstack([o,a]).astype(np.uint8))
for i,t in enumerate((0,.5,1)):
    h,d=bild(t); speichern(f'hand-{i}.png',h); speichern(f'daumen-{i}.png',d)

# ---- Lineal
CM,S,BR=36,3,88   # Einheiten je cm, Überabtastung, Breite
L=30*CM+14
w,h=BR*S,L*S
t=cv2.imread('holz.jpg'); 
t=t if t.shape[0]>=t.shape[1] else t
t=cv2.resize(t[:, 200:200+t.shape[1]//5],(w,h),interpolation=cv2.INTER_CUBIC).astype(float)
gelb=np.array([118,178,214.]); g=t.mean(axis=2,keepdims=True); t=gelb*(g/g.mean())**.8
x=np.arange(w)/S; sh=np.ones(w); sh*=1-.0*x; sh+=.10*np.exp(-((x-26)/5)**2)-.22*np.exp(-(x/2.2)**2)-.30*np.exp(-((BR-x)/2.5)**2); sh[x<26]*=1.05
t=(t*sh[None,:,None]).clip(0,255).astype(np.uint8)
im=Image.fromarray(t[...,::-1]); d=ImageDraw.Draw(im); f=ImageFont.truetype('andika.ttf',int(25*S))
for mm in range(301):
    y=(L-7-mm*CM/10)*S; l=26 if mm%10==0 else 19 if mm%5==0 else 12
    d.line([(0,y),(l*S,y)],fill=(48,32,18),width=int(1.5*S if mm%5==0 else .9*S))
    if mm%10==0 and 0<mm<300: d.text((57*S,y),str(mm//10),font=f,fill=(48,32,18),anchor='mm')
a=Image.new('L',(w,h),0); ImageDraw.Draw(a).rounded_rectangle([0,0,w-1,h-1],4*S,fill=255); im.putalpha(a)
im=im.resize((BR,L),Image.LANCZOS); im.save('lineal.png')
