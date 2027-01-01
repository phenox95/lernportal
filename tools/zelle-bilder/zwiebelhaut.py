"""Bilder für den Mikroskop-Trainer: drei Vergrößerungen der Zwiebelhaut aus einem Foto.
40x ist ein Ausschnitt des Fotos, 10x und 4x setzen das verkleinerte Foto zusammen (Image Quilting). Schreibt assets/garden/bilder/zelle/zwiebelhaut-*.webp"""
import os
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import numpy as np
from PIL import Image
rng=np.random.default_rng(4)
foto=Image.open(REPO + '/assets/garden/bilder/zwiebelhaut-rot.webp').convert('RGB')
foto=foto.crop((0,0,1680,1005)) # ohne Balken
def naht(e):  # minimaler Weg senkrecht
    h,w=e.shape;c=e.copy()
    for i in range(1,h):
        l=np.r_[np.inf,c[i-1,:-1]];r=np.r_[c[i-1,1:],np.inf];c[i]+=np.minimum(np.minimum(l,c[i-1]),r)
    p=np.zeros(h,int);p[-1]=c[-1].argmin()
    for i in range(h-2,-1,-1):
        a=max(0,p[i+1]-1);p[i]=a+c[i,a:p[i+1]+2].argmin()
    return p
from scipy.ndimage import uniform_filter
def blur(m):
    return uniform_filter(m,3) if m.min()<1 else m
def quilt(src,N,P,O,vor=None,n=700):
    H,W=src.shape[:2];S=P-O;out=np.zeros((N+P,N+P,3),'f4');da=np.zeros((N+P,N+P),bool)
    if vor is not None:
        k=vor.shape[0];a=(N-k)//2;out[a:a+k,a:a+k]=vor
    pos=[(y,x) for y in range(0,N,S) for x in range(0,N,S)]
    for y,x in pos:
        best=None
        Y=rng.integers(0,H-P+1,n);X=rng.integers(0,W-P+1,n)
        z=out[y:y+P,x:x+P]
        for a,b in zip(Y,X):
            q=src[a:a+P,b:b+P];e=0
            if x:e+=((q[::3,:O:3]-z[::3,:O:3])**2).sum()
            if y:e+=((q[:O:3,::3]-z[:O:3,::3])**2).sum()
            if best is None or e<best[0]:best=(e,a,b)
            if not x and not y:break
        q=src[best[1]:best[1]+P,best[2]:best[2]+P].copy();m=np.ones((P,P),'f4')
        if x:
            p=naht(((q[:,:O]-z[:,:O])**2).sum(2))
            for i in range(P):m[i,:p[i]]=0
        if y:
            p=naht(((q[:O]-z[:O])**2).sum(2).T)
            for j in range(P):m[:p[j],j]=0
        m=blur(m)
        out[y:y+P,x:x+P]=q*m[...,None]+z*(1-m[...,None])
    return out[:N,:N]
def einsetzen(out,vor):
    N=out.shape[0];k=vor.shape[0];a=(N-k)//2;O=max(12,k//6);z=out[a:a+k,a:a+k].copy();m=np.ones((k,k),'f4');d=((vor-z)**2).sum(2)
    p=naht(d[:,:O])
    for i in range(k):m[i,:p[i]]=0
    p=naht(d[:,-O:])
    for i in range(k):m[i,k-O+p[i]:]=0
    p=naht(d[:O].T)
    for j in range(k):m[:p[j],j]=0
    p=naht(d[-O:].T)
    for j in range(k):m[k-O+p[j]:,j]=0
    m=blur(m)
    out[a:a+k,a:a+k]=vor*m[...,None]+z*(1-m[...,None]);return out
A=lambda im:np.asarray(im).astype('f4')
N=1000
# Feld 450 µm = 1000 px -> 2.222 px/µm ; Foto 3 px/µm
def skal(f):return A(foto.resize((round(1680*f),round(1005*f)),Image.LANCZOS))
o40=A(Image.open(REPO + '/assets/garden/bilder/zwiebelhaut-rot.webp').convert('RGB').crop((0,0,1175,1175)).resize((1000,1000),Image.LANCZOS))
o40k=o40[70:870,70:870]
def runter(a,k):return A(Image.fromarray(a.clip(0,255).astype('u1')).resize((k,k),Image.LANCZOS))
g=skal(.5555/3);o10=einsetzen(quilt(g,N,170,60,n=2500),runter(o40k,int(200*.87)))
g=skal(.2222/3);o4=einsetzen(quilt(g,N,64,24,n=700),runter(o10,400))
from PIL import ImageDraw
for n, a in (('4', o4), ('10', o10), ('40', o40)):
    im = Image.fromarray(a.clip(0, 255).astype('u1'))
    if n == '40':  # Rest des Maßstabsbalkens am Rand, liegt außerhalb des runden Sichtfelds
        ImageDraw.Draw(im).rectangle((860, 855, 1000, 1000), fill=im.getpixel((840, 900)))
    im.resize((900, 900), Image.LANCZOS).save(REPO + '/assets/garden/bilder/zelle/zwiebelhaut-%sx.webp' % n, quality=78, method=6)
