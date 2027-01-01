"""Gelaendekarte der Spree: Satellitenfarben (Sentinel-2-Mosaik ESA WorldCover 2021) mit Relief aus Copernicus DEM GLO-30. python3 karte.py ZIEL.webp"""
import numpy as np,rasterio,cv2,sys,os
from concurrent.futures import ThreadPoolExecutor as T
os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR'); L0,L1,B0,B1=13.0,15.0,51.0,53.0; G=600
C='/tmp/lp-spree-cache/cop_%d_%03d.tif'
def s2(a):
    b,l=a; u=f'https://esa-worldcover-s2.s3.eu-central-1.amazonaws.com/rgbnir/2021/N{b}/ESA_WorldCover_10m_2021_v200_N{b}E{l:03d}_S2RGBNIR.tif'
    with rasterio.open(u) as d: x=d.read([1,2,3],out_shape=(3,G,G),resampling=rasterio.enums.Resampling.average)
    with rasterio.open(C%a) as d: h=d.read(1,out_shape=(G,G),resampling=rasterio.enums.Resampling.average)
    return a,x,h
R=np.zeros((2*G,2*G,3),np.float32); H=np.zeros((2*G,2*G),np.float32)
with T(4) as e:
    for (b,l),x,h in e.map(s2,[(b,l) for b in(51,52) for l in(13,14)]): s=(slice((52-b)*G,(53-b)*G),slice((l-13)*G,(l-12)*G)); R[s]=x.transpose(1,2,0); H[s]=h
print(H.min(),H.max()); x=np.clip((R-np.array([150,230,110]))/np.array([1900,1620,1650]),0,1)**.55; g=x.mean(-1,keepdims=True); x=np.clip(g+(x-g)*1.25,0,1)
h=cv2.GaussianBlur(H,(0,0),1.2); gx=cv2.Sobel(h,cv2.CV_32F,1,0)/8/(111320*.618/G); gy=cv2.Sobel(h,cv2.CV_32F,0,1)/8/(111320/G); z=9.; n=np.dstack([-gx*z,-gy*z,np.ones_like(gx)]); n/=np.linalg.norm(n,axis=-1,keepdims=True); s=n@(np.array((-.55,-.6,.58))/np.linalg.norm((-.55,-.6,.58)))
x=x*np.clip(.35+.92*s,.3,1.5)[...,None]; x=.80*x+.20*np.array((.93,.93,.84))
a=13.15,15.08; a=(13.15,15.0); b=(51.02,52.66); x=x[int((53-b[1])*G):int((53-b[0])*G),int((a[0]-13)*G):int((a[1]-13)*G)]; h_,w_=x.shape[:2]; x=cv2.resize(x.astype(np.float32),(760,int(760*h_/w_/.6184)),interpolation=cv2.INTER_AREA); print(x.shape,a,b)
cv2.imwrite(sys.argv[1],(np.clip(x,0,1)[...,::-1]*255).astype('u1'),[cv2.IMWRITE_WEBP_QUALITY,76])
