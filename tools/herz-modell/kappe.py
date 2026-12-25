# Schnittflaeche: welches Gewebe liegt an welcher Stelle?
import numpy as np,igl,lad
from feld import *
D=lad.lade(); s=.125; u=np.arange(-70,75,s); v=np.arange(80,-65,-s); UU,VV=np.meshgrid(u,v); P=xyz(UU,VV,hoehe(UU,VV)); T=np.zeros(UU.shape,np.uint8)
K=[(1,'heart_left_ventricle'),(1,'interventricular_septum'),(2,'heart_right_ventricle'),(3,'right_cardiac_atrium'),(4,'left_cardiac_atrium'),(5,'papillary'),(6,'mitral'),(7,'tricuspid'),(8,'aortic_valve'),(9,'pulmonary_vein'),(10,'vena_cava')]
for nr,q in K:
    for k,m in D.items():
        if q not in k: continue
        lo,hi=m.bounds; w=np.all((P>lo)&(P<hi),-1)
        if not w.any(): continue
        x=igl.fast_winding_number(np.asfortranarray(m.vertices),np.asfortranarray(m.faces.astype(np.int64)),np.asfortranarray(P[w])); g=np.zeros(UU.shape,bool); g[w]=np.abs(x)>.5; T[g]=nr
np.savez_compressed('kappe.npz',T=T,u=u,v=v); from PIL import Image
F=np.array([(25,25,25),(200,60,50),(140,90,160),(120,120,200),(240,130,110),(255,170,150),(255,230,0),(0,200,90),(255,255,255),(255,90,120),(20,30,140)],np.uint8)
B=F[T]; B[::160]=B[::160]//2+60; B[:,::160]=B[:,::160]//2+60; Image.fromarray(B).save('v.png'); print(B.shape)
