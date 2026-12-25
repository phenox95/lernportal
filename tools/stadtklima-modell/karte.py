"""Berlin: Landbedeckung als Anteile je 200-Meter-Feld und Satellitenbild.
Quellen: ESA WorldCover 10 m (2021, v200) und Sentinel-2-Mosaik von ESA WorldCover (2021), beide CC BY 4.0.
python3 karte.py ZIEL.js s2.npy   danach: python3 bild.py"""
import sys,numpy as np,rasterio,cv2
from rasterio.windows import from_bounds
from rasterio.enums import Resampling as R
W,S,E,N=13.088,52.338,13.761,52.676; B,H=228,188; BX,HX=1824,1504
U='https://esa-worldcover.s3.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_N51E012_Map.tif'
def lies(u,b,w,h,r):
    with rasterio.open(u) as q: return q.read(b,window=from_bounds(W,S,E,N,q.transform),out_shape=((len(b),h,w) if isinstance(b,list) else (h,w)),resampling=r)
a=lies(U,1,B*20,H*20,R.nearest); G=np.full(256,2,'u1')
for k,v in {10:1,20:1,30:2,40:2,50:3,60:3,70:2,80:5,90:1,95:1,100:2}.items(): G[k]=v
g=G[a].reshape(H,20,B,20); ant=lambda k:np.round((g==k).mean((1,3))*15).astype(int)
wa,ba,wt=ant(1),ant(3),ant(5); hx='0123456789abcdef'
open(sys.argv[1],'w').write('/* Berlin in Feldern von 200 mal 200 Metern, je Feld drei Ziffern (0 bis f): Anteil Baeume, bebaut, Wasser; Rest Wiese.\n   Quelle: ESA WorldCover 10 m, 2021, v200 (CC BY 4.0). Rechenweg: tools/stadtklima-modell/karte.py */\nvar STADTKLIMA_BERLIN={b:%d,h:%d,rand:[%s],d:"%s"};\n'%(B,H,','.join(map(str,(W,S,E,N))),''.join(hx[x]+hx[y]+hx[z] for x,y,z in zip(wa.ravel(),ba.ravel(),wt.ravel()))))
print('Anteile',wa.mean()/15,ba.mean()/15,wt.mean()/15)
if len(sys.argv)>2:                                  # Rohdaten fuer bild.py
    S2='https://esa-worldcover-s2.s3.eu-central-1.amazonaws.com/rgbnir/2021/N52/ESA_WorldCover_10m_2021_v200_N52E013_S2RGBNIR.tif'
    np.save(sys.argv[2],lies(S2,[1,2,3],BX,HX,R.average).astype(np.float32))
