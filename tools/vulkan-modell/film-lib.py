import numpy as np,OpenEXR
from numba import njit,prange
from PIL import Image
def lade(p):
    a=OpenEXR.File(p+'key.exr').parts[0:]; r=OpenEXR.File(p+'rest.exr').parts
    g=lambda ps,n:next(q for q in ps if n in q.name())
    K=list(g(a,'Combined').channels.values())[0].pixels[...,:3]; R=list(g(r,'Combined').channels.values())[0].pixels[...,:3]
    f=lambda n:np.stack([g(a,n).channels['ViewLayer.%s.%s'%(n,c)].pixels for c in 'XYZ'],-1)
    return K.astype(np.float32),R.astype(np.float32),f('Position').astype(np.float32),f('Normal').astype(np.float32)
def lut(p):
    import cv2
    l=cv2.imread(p+'lut.png',cv2.IMREAD_UNCHANGED)[...,::-1][::-1]   # bpy: unterste Zeile zuerst
    return (l.reshape(48,48,48,3)/65535.).astype(np.float32)
@njit(parallel=True)
def agx(I,L):
    H,W,_=I.shape; o=np.empty((H,W,3),np.uint8); N=48
    for y in prange(H):
        for x in range(W):
            i=[0,0,0]; f=[0.,0.,0.]
            for c in range(3):
                v=(np.log2(max(I[y,x,c],1e-6))+10)/16*(N-1); v=min(max(v,0.),N-1.001); i[c]=int(v); f[c]=v-i[c]
            for c in range(3):
                s=0.
                for a in range(2):
                    for b in range(2):
                        for d in range(2): s+=(f[0] if a else 1-f[0])*(f[1] if b else 1-f[1])*(f[2] if d else 1-f[2])*L[i[0]+a,i[1]+b,i[2]+d,c]
                o[y,x,c]=int(min(max(s*255+.5,0),255))
    return o
