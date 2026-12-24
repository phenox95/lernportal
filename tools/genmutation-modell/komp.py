"""Zellen und Ader übereinanderlegen, mit Schatten und leichter Unschärfe hinten.   komp(f, zellbild, platte, breite)"""
import numpy as np
from PIL import Image, ImageFilter
def ausschnitt(f): u=min(1,max(0,f/85)); u=u*u*(3-2*u); return 2.55+2.45*u,.0,5.0+4.7*u
def komp(f,z,P,B):
    H=B*10//16; x,zz,br=ausschnitt(f); s=P.width/10; w=br*s; h=w*10/16; cx=x*s; cy=P.height/2; b=P.resize((B,H),Image.LANCZOS,box=(cx-w/2,cy-h/2,cx+w/2,cy+h/2)).convert('RGB'); z=z.convert('RGBA').resize((B,H)); a=z.getchannel('A'); m=B/br
    k=max(1,B//360); q=a.resize((B//k,H//k)).filter(ImageFilter.GaussianBlur(.11*m/k)).resize((B,H),Image.BICUBIC); dx,dy=int(.10*m),int(.17*m); t=Image.fromarray(np.pad(np.asarray(q),((dy,0),(dx,0)),'edge')[:H,:B]); t=t.point(lambda v:int(v*.52)); b.paste((92,30,20),(0,0),t); b.paste(z,(0,0),z); return b
