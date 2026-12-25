"""Hoehen, Farben und Schnittflaeche fuer den Block Ostpazifik bis Anden. 1 Einheit = 80 km (rechte Haelfte masstabsgetreu, Ozean gekuerzt)"""
import numpy as np,cv2,math
from scipy.interpolate import PchipInterpolator as PI
from scipy.ndimage import map_coordinates,gaussian_filter
D=np.load('h.npz'); M,X0,Y0,Z=D['M'],int(D['X0']),int(D['Y0']),int(D['Z']); n=2**Z*256
XM,YM=15.,4.6; G=100; NX,NY=int(XM*G),int(YM*G); LAT0=-23.45; GR=111.3*math.cos(math.radians(22)); XT,XR,XV=7.4,2.4,7.4+(71.30-67.73)*GR/80   # Rinne, Ruecken, Vulkan
def hoch(lo,la,o=1): return map_coordinates(M,[(1-np.arcsinh(np.tan(np.radians(la)))/math.pi)/2*n-Y0*256,(np.asarray(lo)+180)/360*n-X0*256],order=o,mode='nearest')
x=(np.arange(NX)+.5)/G; y=(np.arange(NY)+.5)/G; XX,YY=np.meshgrid(x,y); lat=LAT0+YY*80/111.2
rin=np.interp(lat,(-24,-23,-22,-21,-20),(-71.35,-71.28,-71.2,-71.2,-71.25))
# Laenge: rechts echt, links gekuerzt
lon=np.where(XX>6.2,rin+(XX-XT)*80/GR,PI([0,2.4,4.6,6.2],[-119,-113.6,-90,-71.3-1.2*80/GR])(np.minimum(XX,6.2))+0*lat)
h=hoch(lon,lat); land=h>0
# Meeresboden: grosse Form fest, Einzelheiten wandern mit der Platte
gross=np.interp(x,[0,1.2,2.1,2.4,2.7,3.6,5,6.6,7.0,7.25,7.4],[-3.55,-3.35,-2.95,-2.72,-2.95,-3.4,-3.9,-4.2,-4.6,-6.6,-7.9])
gross=gaussian_filter(gross,9)
mE=map_coordinates(M,[np.linspace(300,1250,1100)[:,None]*np.ones(3300),np.ones(1100)[:,None]*np.linspace(120,2050,3300)],order=1); fein=mE-gaussian_filter(mE,16); fein=np.clip(fein,-900,2300)
np.savez('karte.npz',h=h,lon=lon,lat=lat,gross=gross,fein=fein.astype(np.float32),rin=rin)
S=np.load('sat.npz'); R=S['rgb']; LO,LA,g=S['LO'],S['LA'],int(S['G'])
R=R.astype(np.float32); loch=(R.sum(-1)<60)
for k in range(3): R[...,k]=np.where(loch,0,R[...,k])
w=(~loch).astype(np.float32); f=np.dstack([cv2.GaussianBlur(R,(0,0),7)/np.maximum(cv2.GaussianBlur(w,(0,0),7),1e-3)[...,None]]); R=np.where(loch[...,None],f,R)
u,v=((lon-LO[0])*g).astype(np.float32),((LA[1]-lat)*g).astype(np.float32); c=cv2.remap(cv2.GaussianBlur(R,(0,0),1.0),u,v,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); np.save('farbe.npy',np.clip(c/3300.,0,1.3).astype(np.float32))
print(h.min(),h.max(),land.mean(),'Vulkan x',XV)
q=np.clip(c/3300,0,1)**.55*255; q[~land]=(60,90,140); k=((h-h.min())/(h.max()-h.min())*255)
cv2.imwrite('v.png',np.vstack([q[::-1,:,::-1],np.dstack([k]*3)[::-1]]).astype(np.uint8))
