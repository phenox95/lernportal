import numpy as np,cv2,math,subprocess,sys
import block as b
from numba import njit,prange
FPS=24; DAUER=21.
def st(a,c,x): t=np.clip((x-a)/(c-a),0,1); return t*t*(3-2*t)
NW=cv2.GaussianBlur(b.R2,(0,0),2.2); NW=(NW/NW.std()).astype(np.float32); rng=np.random.default_rng(5); NP=620; PT=np.sort(rng.uniform(0,1,NP)); PA=rng.uniform(0,2*np.pi,NP); PR=np.sqrt(rng.uniform(0,1,NP)); PS=rng.uniform(.75,1.3,NP); PO=rng.uniform(0,1,(NP,2))
@njit(cache=True)
def wolke(B,X,Y,R,A,OX,OY,GL,N):
    H,W=B.shape[:2]; n=N.shape[0]
    for k in range(len(X)):
        r=R[k]
        for y in range(max(0,int(Y[k]-r*1.3)),min(H,int(Y[k]+r*1.3)+1)):
            for x in range(max(0,int(X[k]-r*1.3)),min(W,int(X[k]+r*1.3)+1)):
                dx,dy=(x-X[k])/r,(y-Y[k])/r; q=N[int((OY[k]+dy*.11)*n)%n,int((OX[k]+dx*.11)*n)%n]; q2=N[int((OY[k]*3+dy*.045)*n)%n,int((OX[k]*3+dx*.045)*n)%n]
                d=math.sqrt(dx*dx+dy*dy)+.11*q+.14*q2
                if d>1: continue
                z=math.sqrt(1-d*d); a=A[k]*min(1.,z*z*1.7); gx=N[int((OY[k]+dy*.11)*n)%n,int((OX[k]+dx*.11)*n+6)%n]-q; gy=N[int((OY[k]+dy*.11)*n+6)%n,int((OX[k]+dx*.11)*n)%n]-q
                li=max(0.,-.55*(dx-gx*1.2)-.60*(dy-gy*1.2)+.55*z); v=.075+.33*li+.05*z
                for c in range(3): B[y,x,c]=B[y,x,c]*(1-a)+a*(v*(1.02,.97,.95)[c]+GL[k]*(1.4,.42,.05)[c])
def asche(B,t):
    """Aschewolke ueber dem Vulkan, t: Sekunden seit dem Ausbruch"""
    ox,oy=b.bildort((b.XV,b.YV,(b.hv+.0))); T=7.2; alter=t-PT*T; g=(alter>0); a=alter[g]; 
    if not g.any(): return
    h=125*(1-np.exp(-a/1.6))+3.5*a; aus=6+h*.18+np.maximum(h-85,0)*.75; X=ox+np.cos(PA[g]+a*.25)*PR[g]*aus+np.maximum(a-1.2,0)**1.2*13; Y=oy-h+np.sin(PA[g]+a*.25)*PR[g]*aus*.45; R=(6+aus*.50)*PS[g]; A=.80*np.clip(a/.12,0,1)*(1-st(5.5,9,a)); o=np.argsort(-a); GL=np.exp(-a/.22)*1.
    wolke(B,X[o],Y[o],R[o],A[o],PO[g,0][o],PO[g,1][o],GL[o],NW)
def pfeil(I,p,q,al):
    """breiter Pfeil auf der Schnittflaeche von p nach q (x,z)"""
    p,q=np.array(p,float),np.array(q,float); d=(q-p)/np.linalg.norm(q-p); n=np.array((-d[1],d[0])); k=q-d*.30
    P=[p+n*.055,k+n*.055,k+n*.15,q,k-n*.15,k-n*.055,p-n*.055]; P=np.array([b.bildort((a[0],0,a[1])) for a in P]); L=I.copy(); cv2.fillPoly(L,[np.round(P*16).astype(np.int32)],(245,250,250),cv2.LINE_AA,4); cv2.polylines(L,[np.round(P*16).astype(np.int32)],True,(35,30,25),2,cv2.LINE_AA,4); return cv2.addWeighted(L,al,I,1-al,0)
def kurvenort(s,tief): i=int(np.argmin(np.abs(b.SK-s))); t=b.PK[i+1]-b.PK[i-1]; t/=np.linalg.norm(t); return b.PK[i]+np.array((t[1],-t[0]))*tief
b.hv=float(b.hoehe(0.)[int(b.YV*b.G),int(b.XV*b.G)])
def einbild(n):
    t=n/FPS; mag=float(st(9.8,14.2,t)); beb=max(0.,t-7.4) if t<11.5 else 0.; lava=float(st(14.4,18,t)); B=b.bild(t,mag,beb,lava)
    v=B[...,3:]; c=B[...,:3]*v+b.HG*(1-v)
    c=c.astype(np.float32).copy()
    if t>14.0: asche(c,t-14.0)
    I=(b.ton(c)[...,::-1]*255).astype(np.uint8); al=float(st(.5,1.2,t))*.95
    if al>0:
        w=.10*(t%2.4)/2.4; f=al*float(min(1,(t%2.4)/.3,(2.4-t%2.4)/.3))*.9+.0
        I=pfeil(I,(1.75-w*4,-.62),(.95-w*4,-.68),f); I=pfeil(I,(3.7+w*4,-.72),(4.5+w*4,-.76),f); s=8.7+w*4; I=pfeil(I,kurvenort(s,.42),kurvenort(s+.8,.42),f)
    return I
if __name__=='__main__':
    if len(sys.argv)>1:
        for a in sys.argv[1:]: cv2.imwrite(f'f{a}.png',einbild(int(float(a)*24)))
    else:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1440x810','-r','24','-i','-','-c:v','libx264','-preset','slow','-crf','25','-g','16','-pix_fmt','yuv420p','-movflags','+faststart','platten.mp4'],stdin=subprocess.PIPE)
        for n in range(int(DAUER*FPS)): p.stdin.write(einbild(n).tobytes())
        p.stdin.close(); p.wait()
