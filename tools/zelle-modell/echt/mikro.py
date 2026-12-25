"""Echte Schnitte der Fresszelle in Grau, wie im Elektronenmikroskop: python3 mikro.py ORDNER"""
import numpy as np, sys
from scipy import ndimage as N
from PIL import Image
for nr,cut in enumerate([round(154-i*4.18) for i in range(24)],1):
    e=np.load('e2-%d.npy'%(cut+34)).astype('f4'); g=N.median_filter(np.median(e[:,1950:2050],1),9); leer=e<500; print(np.percentile(e,[0,1,50])); e-=g[:,None]
    B=900; WE=32500; q=(np.arange(B)+.5-B/2)*WE/B; z,x=np.meshgrid(q/26.88+668,-q/32+585); v=N.map_coordinates(N.gaussian_filter(e,1.0),[(z+60)*2,(x+80)*2],order=1,mode='constant',cval=np.nan)
    p=np.load('f-zelle.npy',mmap_mode='r')[:,cut].astype('f4'); innen=N.map_coordinates(p,[z,x],order=1)>127; ok=np.isfinite(v); lo,md,hi=np.percentile(v[innen&ok],[2,50,98]); v=np.where(ok,v,lo)
    l=N.map_coordinates(N.binary_dilation(leer,iterations=6).astype('f4'),[(z+60)*2,(x+80)*2],order=1,mode='nearest'); weg=np.clip(N.gaussian_filter(l,3)*2,0,1); u=np.median(v[~innen&(l<.1)]); v=v*(1-weg)+weg*u
    o=np.clip(.62-(v-md)/(hi-lo)*.85,0,1); Image.fromarray((o*255).astype('u1')).save(f'{sys.argv[1]}/mikro-tier-{nr}.png'); print(nr,ok.mean())
