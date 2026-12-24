import numpy as np,rasterio,concurrent.futures as cf,os
os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',CPL_VSIL_CURL_ALLOWED_EXTENSIONS='.tif',GDAL_HTTP_MAX_RETRY='4',GDAL_HTTP_RETRY_DELAY='1')
G=240; LO,LA=(-72,-61),(-28,-16)
def eins(a):
    lo,la=a; n=f"ESA_WorldCover_10m_2021_v200_S{-la:02d}W{-lo:03d}"
    try:
        with rasterio.open(f"/vsicurl/https://esa-worldcover-s2.s3.eu-central-1.amazonaws.com/rgbnir/2021/S{-la:02d}/{n}_S2RGBNIR.tif") as d: return a,d.read([1,2,3],out_shape=(3,G,G),resampling=rasterio.enums.Resampling.average)
    except rasterio.errors.RasterioIOError as e: return a,None
T=[(lo,la) for lo in range(*LO) for la in range(*LA)]; R=np.zeros(((LA[1]-LA[0])*G,(LO[1]-LO[0])*G,3),np.uint16); f=0
with cf.ThreadPoolExecutor(32) as e:
    for (lo,la),x in e.map(eins,T):
        if x is None: f+=1; continue
        R[(LA[1]-1-la)*G:(LA[1]-la)*G,(lo-LO[0])*G:(lo-LO[0]+1)*G]=np.moveaxis(x,0,-1)
np.savez('sat.npz',rgb=R,LO=LO,LA=LA,G=G); print(R.shape,'fehlen',f)
import cv2
cv2.imwrite('v.png',(np.clip(R[::3,::3,::-1]/3500.,0,1)**.6*255).astype(np.uint8))
