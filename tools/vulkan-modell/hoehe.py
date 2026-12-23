"""Höhendaten (Terrain Tiles) zu einem Feld zusammensetzen und in eine abstandstreue Karte umrechnen."""
import numpy as np, math
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter
Z=12; X0,X1,Y0,Y1=2215,2221,1580,1585; N=2**Z*256
M=np.zeros(((Y1-Y0+1)*256,(X1-X0+1)*256),np.float32)
for x in range(X0,X1+1):
    for y in range(Y0,Y1+1):
        a=np.asarray(Image.open(f't/{x}_{y}.png').convert('RGB')).astype(np.float32); M[(y-Y0)*256:(y-Y0+1)*256,(x-X0)*256:(x-X0+1)*256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
def pix(lon,lat): return (lon+180)/360*N-X0*256,(1-np.arcsinh(np.tan(np.radians(lat)))/math.pi)/2*N-Y0*256
R=6371.
def zu(lon,lat,l0,b0):                       # -> km Ost, km Nord (azimutal abstandstreu)
    la,ph,a,b=map(np.radians,(np.asarray(lon,float),np.asarray(lat,float),l0,b0)); c=np.arccos(np.clip(np.sin(b)*np.sin(ph)+np.cos(b)*np.cos(ph)*np.cos(la-a),-1,1)); k=np.where(c<1e-9,1,c/np.maximum(np.sin(c),1e-12))
    return R*k*np.cos(ph)*np.sin(la-a),R*k*(np.cos(b)*np.sin(ph)-np.sin(b)*np.cos(ph)*np.cos(la-a))
def von(x,y,l0,b0):
    r=np.hypot(x,y); c=r/R; a,b=math.radians(l0),math.radians(b0); r=np.maximum(r,1e-9)
    ph=np.arcsin(np.cos(c)*math.sin(b)+y*np.sin(c)*math.cos(b)/r); la=a+np.arctan2(x*np.sin(c),r*math.cos(b)*np.cos(c)-y*math.sin(b)*np.sin(c)); return np.degrees(la),np.degrees(ph)
def feld(x,y,l0,b0): lo,la=von(x,y,l0,b0); u,v=pix(lo,la); return map_coordinates(M,[v,u],order=1,mode='nearest')
