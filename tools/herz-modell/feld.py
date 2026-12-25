# Lage der Schnittflaeche und Bewegung des Herzens (alles in mm)
import numpy as np, math
M=np.array((18,-38,478.)); AZ,EL=15,40
a,e=math.radians(AZ),math.radians(EL)
N=np.array((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e))); U=np.array((math.cos(a),math.sin(a),0)); V=np.cross(N,U)
def uvw(p): q=np.asarray(p)-M; return q@U,q@V,q@N
def xyz(u,v,w): return M+np.asarray(u)[...,None]*U+np.asarray(v)[...,None]*V+np.asarray(w)[...,None]*N
def hoehe(u,v): return -11+14*np.exp(-(((u+8)/13)**2+((v-28)/14)**2))
def weich(x): x=np.clip(x,0,1); return x*x*(3-2*x)
# Mittelpunkte in (u,v,w), gemessen an den Schnitten
KL=np.array((27,-8,-4.)); KLA=np.array((.42,-.9,0)); KR=np.array((-18,-38,2.)); VR=np.array((-32,6,-10.)); VL=np.array((8,34,-14.))
def blase(P,c,R,amp): d=P-c; f=np.exp(-((d/np.asarray(R))**2).sum(-1)); return -(amp*f)[...,None]*d
def bewege(p,A,K,klappe=None,auf=1.,sem=0.):
    """A: Vorhoefe ziehen sich zusammen, K: Kammern, 0 bis 1"""
    u,v,w=uvw(p); P=np.stack([u,v,w],-1); D=np.zeros_like(P)
    # linke Kammer: laenglich, Achse von der Klappe zur Spitze
    ax=KLA/np.linalg.norm(KLA); d=P-KL; l=d@ax; q=d-l[...,None]*ax; f=np.exp(-((q**2).sum(-1)/21**2+(l/38)**2)); D+=-(.84*K*f)[...,None]*q-(.30*K*f*l)[...,None]*ax
    D+=blase(P,KR,(24,24,26),.72*K)
    # Klappenebene geht zur Spitze
    s=np.exp(-(((u-0)/42)**2+((v-12)/26)**2)); D+=(8*K*s)[...,None]*np.array((.25,-.97,0))
    D+=blase(P,VR,(22,24,24),.30*A-.07*K)+blase(P,VL,(20,17,20),.32*A-.07*K)
    P=P+D
    return xyz(P[...,0],P[...,1],P[...,2])
