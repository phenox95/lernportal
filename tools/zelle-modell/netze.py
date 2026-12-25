"""Oberflächen der Pflanzenzelle als Netze mit Farbmerkmalen je Punkt: python3 netze.py -> wand.npz haut.npz"""
import numpy as np, zelle as Z
from skimage.measure import marching_cubes
from scipy import ndimage as N
P=Z.probe
def gitter(F,iso=0.):
    v,f,_,_=marching_cubes(F,iso); return v*Z.G+Z.O,f.astype('i4')
def norm(F,v):
    e=.12; g=np.stack([P(F,*(v+e*q).T)-P(F,*(v-e*q).T) for q in np.eye(3)],1); return g/(np.linalg.norm(g,axis=1,keepdims=True)+1e-9)
def grana(v):
    """0..1: dunkle Stapel, wie man sie durch die Hülle eines Chloroplasten sieht"""
    g=np.zeros(len(v),'f4')
    for p,gr,D,st,sk in Z.CHL:
        s=np.nonzero((np.abs(v-p)<3.1).all(1))[0]
        if not len(s): continue
        l=(v[s]-p)@D.T; m=np.zeros(len(s))
        for a1,a2,a3,ro,ho in st: m=np.maximum(m,np.clip(1.6-np.hypot(l[:,0]-a1,l[:,1]-a2)/(ro*.62),0,1)*(.55+.45*np.sign(a3*l[:,2])*min(1,abs(a3)*2)))
        g[s]=np.maximum(g[s],m*np.clip(2.4-np.linalg.norm(l/gr,axis=1)*1.1,0,1))
    return g
if __name__=='__main__':
    v,f=gitter(Z.A); n=norm(Z.A,v); q=v-n*(Z.WAND+.75); np.savez('wand.npz',v=v.astype('f4'),f=f,chl=np.clip(.5-P(Z.C,*q.T)/.9,0,1).astype('f4'),kern=np.clip(.5-P(Z.K,*q.T)/1.4,0,1).astype('f4'),gr=grana(q)); print(len(v))
    v,f=gitter(Z.V); chl=np.clip(2.1-P(Z.C,*v.T)/.36,0,1); np.savez('haut.npz',v=v.astype('f4'),f=f,chl=chl.astype('f4'),kern=np.clip(2.1-P(Z.K,*v.T)/.5,0,1).astype('f4'),mit=np.clip(1.7-P(Z.M,*v.T)/.2,0,1).astype('f4'),gr=grana(v)); print(len(v))
