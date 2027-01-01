"""Graue Schnitte der Pflanzenzelle: python3 mikro.py  ->  m/mikro-pflanze-1..24.png"""
import sys,numpy as np,zelle as Z
from scipy import ndimage as N
from PIL import Image
B0=900; W=B0*2; PX=43./W; q=(np.arange(W)+.5-W/2)*PX; x,z=np.meshgrid(q,-q)
for nr in range(1,25):
    E=np.zeros(W*W); cut=round(5.9-(nr-1)*.478,3); E[:]=Z.malen(x.ravel().astype('f4'),np.full(W*W,cut,'f4'),z.ravel().astype('f4'),PX,True)[:,0]; E=E.reshape(W,W)
    E=N.gaussian_filter(E,.8); E+=N.gaussian_filter(np.random.default_rng(nr).normal(0,.09,(W,W)),.8); Image.fromarray((np.clip(E,0,1)**.8*255).astype('u1')).resize((B0,B0),Image.LANCZOS).save(f'm/mikro-pflanze-{nr}.png'); print(nr,flush=True)
