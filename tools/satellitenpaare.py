#!/usr/bin/env python3
"""Rechnet die Bildpaare für werkzeuge/vergleich/ aus Landsat-Szenen (USGS/NASA, gemeinfrei).

Beide Bilder eines Paares haben genau denselben Ausschnitt und dieselbe Helligkeitsskala (Echtfarben, Reflexion am Oberrand der Atmosphäre).
Szenen: Google Cloud Public Dataset gcp-public-data-landsat, Collection 1, Tier 1. Mehrere Szenen werden weich ineinander geblendet.
Benötigt: numpy, scipy, rasterio, pillow. Aufruf: python3 tools/satellitenpaare.py dubai tagebau regenwald aralsee
Ausgabe: assets/garden/bilder/vergleich/<ort>-alt.webp und -neu.webp
"""
import pathlib
from scipy.ndimage import distance_transform_edt
import numpy as np, rasterio, re, sys, urllib.request
from rasterio.vrt import WarpedVRT
from rasterio.transform import from_origin
from rasterio.enums import Resampling
from rasterio.warp import transform
from concurrent.futures import ThreadPoolExecutor as T
from PIL import Image
W,H=1400,1050
ZIEL=pathlib.Path(__file__).resolve().parent.parent/'assets/garden/bilder/vergleich'
# Hellster Wert je Ort
S={'dubai':.40,'tagebau':.24,'regenwald':.115,'aralsee':.36}
P={'dubai':(32640,55.12,25.10,62,['LT05_L1TP_160042_19870812_20170211_01_T1','LT05_L1TP_160043_19870524_20170212_01_T1'],['LC08_L1TP_160042_20200907_20200918_01_T1','LC08_L1TP_160043_20200518_20200527_01_T1']),
'tagebau':(32632,6.47,50.96,44,['LT05_L1TP_197024_19840619_20171214_01_T1','LT05_L1TP_197025_19840619_20171214_01_T1'],['LC08_L1TP_197024_20200521_20200527_01_T1','LC08_L1TP_197025_20200521_20200527_01_T1']),
'regenwald':(32720,-63.62,-10.35,100,['LT05_L1TP_232067_19860716_20170217_01_T1'],['LC08_L1TP_232067_20200729_20200807_01_T1']),
'aralsee':(32641,59.62,45.2,345,['LT05_L1TP_162028_19890730_20170202_01_T1','LT05_L1TP_162029_19890730_20170202_01_T1','LT05_L1TP_161028_19890909_20171214_01_T1','LT05_L1TP_161029_19890909_20171214_01_T1','LT05_L1TP_160028_19870913_20170211_01_T1','LT05_L1TP_160029_19890902_20180612_01_T1'],['LC08_L1TP_162028_20210807_20210811_01_T1','LC08_L1TP_162029_20210807_20210811_01_T1','LC08_L1TP_161028_20210816_20210826_01_T1','LC08_L1TP_161029_20210816_20210826_01_T1','LC08_L1TP_160028_20210809_20210818_01_T1','LC08_L1TP_160029_20210809_20210818_01_T1'])}
B='https://storage.googleapis.com/gcp-public-data-landsat'
def pfad(n): s,_,pr=n.split('_')[:3];return f'{B}/{s}/01/{pr[:3]}/{pr[3:]}/{n}/{n}'
def band(a):
    n,b,crs,tr=a;m=urllib.request.urlopen(pfad(n)+'_MTL.txt').read().decode()
    g=lambda k:float(re.search(k+r'_BAND_%d = (\S+)'%b,m)[1]);sun=np.sin(np.radians(float(re.search(r'SUN_ELEVATION = (\S+)',m)[1])))
    with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',GDAL_HTTP_MAX_RETRY=4,GDAL_HTTP_RETRY_DELAY=1,VSI_CACHE=True):
        with rasterio.open(pfad(n)+f'_B{b}.TIF') as s, WarpedVRT(s,crs=f'EPSG:{crs}',transform=tr,width=W,height=H,resampling=Resampling.average if tr.a>45 else Resampling.cubic,src_nodata=0,nodata=0) as v: d=v.read(1).astype(np.float32)
    r=(d*g('REFLECTANCE_MULT')+g('REFLECTANCE_ADD'))/sun;r[d==0]=np.nan;return r
for k in sys.argv[1:]:
    crs,lon,lat,km,a,n=P[k];x,y=transform('EPSG:4326',f'EPSG:{crs}',[lon],[lat]);px=km*1000/W;tr=from_origin(x[0]-W/2*px,y[0]+H/2*px,px,px)
    for name,sz,bd in (('alt',a,(3,2,1)),('neu',n,(4,3,2))):
        with T(6) as e: R=list(e.map(band,[(s,b,crs,tr) for s in sz for b in bd]))
        q=np.stack(R[:3],-1)
        for i in range(1,len(sz)):
            z=np.stack(R[i*3:i*3+3],-1);m=~np.isnan(q).any(-1);n2=~np.isnan(z).any(-1);u=m&n2
            if u.sum()>500: z=z+np.median(q[u]-z[u],axis=0)
            g=np.minimum(distance_transform_edt(np.pad(m,1,constant_values=1))[1:-1,1:-1]/60,1)[...,None]
            q=np.where(m[...,None],np.where(n2[...,None],q*g+z*(1-g),q),z)
        o=[q[...,c] for c in range(3)]
        o=np.stack(o,-1)
        o-=np.nanpercentile(o,.7,axis=(0,1))-np.array([.008,.012,.018],np.float32)
        v=np.clip(o/S[k],0,None)**.62;g=v.mean(-1,keepdims=True);v=g+(v-g)*(1.05 if k=='regenwald' else 1.25)
        v=np.where(v>.8,.8+.2*np.tanh((v-.8)/.2),v);v=np.nan_to_num(np.clip(v,0,1))
        Image.fromarray((v*255).astype(np.uint8)).save(ZIEL/f'{k}-{name}.webp',quality=82)
