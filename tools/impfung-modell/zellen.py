"""Bilder für die Animation: echte weiße Blutzellen und Fresszelle (OpenOrganelle, CC BY 4.0) eingefärbt.  python3 zellen.py ORDNER"""
import numpy as np, sys
from scipy import ndimage as N
from PIL import Image
AUS=sys.argv[1]; EM='/tmp/w/em/'
lin=lambda h:(np.array([int(h[i:i+2],16) for i in(1,3,5)])/255.)**2.2
def fertig(name,v,zell,kern,pl,kn,mit=None,gr=300,strecken=1.):
    """v = Helligkeit 0..1 (Membranen dunkel), zell/kern/mit = weiche Masken 0..1"""
    F=lin(pl[1])*(1-v[...,None])+lin(pl[0])*v[...,None]; w=kern[...,None]; F=F*(1-w)+w*(lin(kn[1])*(1-v[...,None])+lin(kn[0])*v[...,None])
    if mit is not None: w=mit[...,None]; F=F*(1-w)+w*(lin('#8e3a22')*(1-v[...,None])+lin('#e2835c')*v[...,None])
    d=N.distance_transform_edt(zell>.5); s=max(zell.shape)/300; h=1-np.exp(-d/(9*s)); g=N.gaussian_filter(h,1.6*s); gy,gx=np.gradient(g); li=np.clip(1-(gx*-.6+gy*-.8)*9*s*-1,.55,1.45)
    F=F*(.80+.20*h[...,None])*li[...,None]; rand=np.exp(-((d-1.6*s)/(1.5*s))**2)*(zell>.4); F=F*(1-.72*rand[...,None])
    a=np.clip((zell-.35)/.3,0,1); o=np.dstack([np.clip(F,0,1)**(1/2.2),a]); im=Image.fromarray((o*255).astype('u1'),'RGBA')
    b=im.getbbox(); im=im.crop(b); q=max(im.width,im.height*strecken); im=im.resize((max(1,int(im.width*gr/q)),max(1,int(im.height*strecken*gr/q))),Image.LANCZOS); o=Image.new('RGBA',(gr+20,gr+20)); o.paste(im,((gr+20-im.width)//2,(gr+20-im.height)//2)); o.save(f'{AUS}/{name}.png')
J=np.load('j-372.npy').astype('f4'); lo,hi=np.percentile(J[J>0],[1,99.5]); J=1-np.clip((J-lo)/(hi-lo),0,1)
FARBEN={'fremd':(('#f4efe4','#7d7466'),('#cfc8ba','#5d564b')),'passt':(('#e4f0fa','#5f86ad'),('#a9cbea','#2c5b8e')),'ged':(('#bcdcf6','#2f6ba5'),('#6ea6dc','#123f73'))}
#           Mitte x,y  halbe Breite, halbe Höhe, Streckung (Koordinaten im 1250er Bild)
ZELLEN=[((955,515),165,215,.80),((318,672),108,185,.72),((587,672),142,255,.68)]; OVAL=[(131,177,.02),(78,160,.03),(108,222,.07)]   # Halbachsen und Neigung der Zelle
for k,((x,y),a,b,st) in enumerate(ZELLEN):
    v=J[2*(y-b):2*(y+b),2*(x-a):2*(x+a)]; bg=np.median(v[:,:8]) if k==0 else .33; vs=N.gaussian_filter(v,2.5); st_=np.sqrt(np.maximum(N.gaussian_filter((v-vs)**2,5),0)); hg=np.median(J[2*560:2*600,2*760:2*800]); hs=np.median(np.sqrt(N.gaussian_filter((J[1100:1240,1500:1620]-N.gaussian_filter(J[1100:1240,1500:1620],2.5))**2,5)))
    m=(st_>hs*1.7)|(np.abs(vs-hg)>.14); m=N.binary_closing(m,iterations=4,border_value=0); m=N.binary_fill_holes(m); m=N.binary_opening(m,iterations=9 if k==0 else 14); l,_=N.label(m); m=l==l[l.shape[0]//2,l.shape[1]//2]; m=N.binary_erosion(m,iterations=5)
    yy,xx=np.mgrid[-1:1:m.shape[0]*1j,-1:1:m.shape[1]*1j]
    A_,B_,ne=OVAL[k]; X_=xx*a; Y_=yy*b; X_,Y_=X_+Y_*ne,Y_-X_*ne; w=np.arctan2(Y_,X_); o_=(np.abs(X_/A_)**2.3+np.abs(Y_/B_)**2.3)**(1/2.3)<1+.012*np.sin(9*w+k)+.012*np.sin(14*w); m=(m&o_) if k==0 else o_
    z=N.gaussian_filter(m.astype('f4'),3 if k else 5); dunkel=N.gaussian_filter((v<.50).astype("f4"),9); kern=N.binary_fill_holes(N.binary_closing((dunkel>.24)&N.binary_erosion(m,iterations=8),iterations=26)); kern=N.binary_opening(kern,iterations=16)&m; l,n=N.label(kern); c=np.bincount(l.ravel()); c[0]=0; kern=N.gaussian_filter((l==c.argmax()).astype('f4'),3)
    print(k,m.mean(),kern.mean(),hs,hg); u=np.clip((N.gaussian_filter(v,1)-.22)/.55,0,1)
    for n,(p,q) in FARBEN.items(): fertig(f'{n}-{k}',u,z,kern,p,q,gr=260,strecken=st)
# Fresszelle von oben, Schnitt 118
cut=118 if len(sys.argv)<3 else int(sys.argv[2]); e=np.load(EM+f'e2-{cut+34}.npy').astype('f4'); g=N.median_filter(np.median(e[:,1950:2050],1),9); e-=g[:,None]; B=1000; q=(np.arange(B)+.5-B/2)*30000/B; z,x=np.meshgrid(q/26.88+640,-q/32+600)
H=lambda n:N.map_coordinates(np.load(EM+f'f-{n}.npy',mmap_mode='r')[:,cut].astype('f4')/255,[z,x],order=1)
v=N.map_coordinates(N.gaussian_filter(e,1.),[(z+60)*2,(x+80)*2],order=1); ze=H('zelle'); l,_=N.label(ze>.5); c=np.bincount(l.ravel()); c[0]=0; ze=N.gaussian_filter(N.binary_fill_holes(l==c.argmax()).astype('f4'),1.5); i=ze>.5; lo,md,hi=np.percentile(v[i],[3,50,97]); v=np.clip(.6-(v-md)/(hi-lo)*.75,0,1)
fertig('fress',v,ze,np.clip((H('nucleus')-.3)/.35,0,1),('#fff0dc','#8a5a3a'),('#c9b2ea','#4a3a80'),np.clip((H('mito')-.3)/.35,0,1),gr=520)
