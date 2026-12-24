"""Echte Farben des Landes aus Sentinel-2 (ESA WorldCover 2021, Jahresmittel und Pflanzenwert NDVI) nach sat.npz.
rgb = Farbe übers Jahr, nd = NDVI als Anteil 10 % (trockenste Zeit), 50 % und 90 % (grünste Zeit). Raster: G Bildpunkte je Grad."""
import numpy as np, rasterio, concurrent.futures as cf, os, sys
os.environ.update(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',CPL_VSIL_CURL_ALLOWED_EXTENSIONS='.tif',GDAL_HTTP_MAX_RETRY='4',GDAL_HTTP_RETRY_DELAY='1')
U='/vsicurl/https://esa-worldcover-s2.s3.eu-central-1.amazonaws.com/'; G=94; LO,LA=(58,104),(0,41)
def eins(a):
    lo,la=a; n=f"ESA_WorldCover_10m_2021_v200_N{la:02d}E{lo:03d}"; aus=[]
    for art,end in (('rgbnir','S2RGBNIR'),('ndvi','NDVI')):
        try:
            with rasterio.open(f"{U}{art}/2021/N{la:02d}/{n}_{end}.tif") as d: aus.append(d.read([1,2,3],out_shape=(3,G,G),resampling=rasterio.enums.Resampling.average))
        except rasterio.errors.RasterioIOError as e: return a,None,str(e)[:80]
    return a,aus,''
if __name__=='__main__':
    T=[(lo,la) for lo in range(*LO) for la in range(*LA)]; H,W=(LA[1]-LA[0])*G,(LO[1]-LO[0])*G; rgb=np.zeros((H,W,3),np.uint16); nd=np.zeros((H,W,3),np.uint8); fehl={}
    with cf.ThreadPoolExecutor(64) as e:
        for (lo,la),x,f in e.map(eins,T):
            if x is None: fehl[f[-40:]]=fehl.get(f[-40:],0)+1; continue
            s=(slice((LA[1]-1-la)*G,(LA[1]-la)*G),slice((lo-LO[0])*G,(lo-LO[0]+1)*G)); rgb[s]=np.moveaxis(x[0],0,-1); nd[s]=np.moveaxis(x[1],0,-1).astype(np.uint8)
    np.savez('sat.npz',rgb=rgb,nd=nd); print(len(T),'Kacheln, fehlend:',list(fehl.items())[:5],rgb.max(),nd.max())
