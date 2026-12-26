"""Film „Ein Jahr um die Sonne“: eigener Strahlenrechner, Erdoberflaeche aus den Monatsbildern der NASA.
Aufruf: python3 film.py (ganzer Film) oder python3 film.py 9.5 27 (Probebilder zu Sekunden)"""
import numpy as np,cv2,math,os,subprocess,sys
from numba import njit,prange
W,H,FPS=1440,810,24; DAUER=38.
R0=10.; RE=1.25; RS=1.65; TILT=math.radians(23.44); ACHSE=np.array((math.sin(TILT),0,math.cos(TILT)))
BREITE=math.radians(52.52); FOV=math.tan(math.radians(14)); LON0=math.radians(13.4)
A0=np.load(os.environ.get('KARTEN','karten.npy')); LUT=((np.arange(256)/255.)**2.2).astype(np.float32)
MIP=[A0]
for k in range(3): MIP.append(np.stack([cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA) for a in MIP[-1]]))
def st(a,c,x): t=min(1,max(0,(x-a)/(c-a))); return t*t*(3-2*t)
# --- Zeitplan: Jahresanteil q (0 = 20. Maerz), Naehe z (0 weit, 1 nah), Drehung der Erde
TQ=[(0,0),(1.4,0),(5.6,1),(14.2,1),(18.4,2),(19.6,2),(23.8,3),(32.4,3),(36,4),(38,4)]
def jahr(t):
    for (a,p),(b,q) in zip(TQ,TQ[1:]):
        if t<=b: return p+(q-p)*st(a,b,t)
    return 4.
def nah(t): return (st(5.7,7.4,t)-st(12.5,14.2,t)) if t<18 else (st(23.9,25.6,t)-st(30.7,32.4,t))
def drehung(t):
    """Drehwinkel so, dass Berlin zu Beginn der Nahaufnahme an der Lichtgrenze auftaucht"""
    return 2*math.pi*t*.36
MITTE=[(k+.5)*30.4375 for k in range(12)]
def monat(q):
    """Jahresanteil -> zwei Monatsbilder und Mischung"""
    tag=(79+q*91.31)%365.25; f=(tag/30.4375-.5)%12; a=int(f); return a,(a+1)%12,f-a
def ort(q): w=math.pi/2+q*math.pi/2; return np.array((R0*math.cos(w),R0*math.sin(w),0.))
def kamera(t):
    z=nah(t); e=math.radians(22.5); D=31.; P0=np.array((0,-D*math.cos(e),D*math.sin(e)-.45)); T0=np.array((0,0,-.45)); E=ort(jahr(t)); D1=6.9
    P1=E+np.array((0,-D1*math.cos(.38),D1*math.sin(.38))); T1=E
    s=z; dist=math.exp(math.log(D)*(1-s)+math.log(D1)*s); w=(D-dist)/(D-D1); T=T0*(1-w)+T1*w; d=(P0-T0)/D*(1-s)+(P1-T1)/D1*s; d/=np.linalg.norm(d); P=T+d*dist
    f=-d; r=np.cross(f,(0,0,1)); r/=np.linalg.norm(r); u=np.cross(r,f); return P,f,r,u
def proj(K,X): P,f,r,u=K; v=np.asarray(X)-P; d=v@f; k=H/2/FOV; return W/2+v@r/d*k,H/2-v@u/d*k,d
rng=np.random.default_rng(3)
def rauschen(n,o):
    s=0
    for k in range(o):
        g=4*2**k; a=rng.normal(size=(g,g)).astype(np.float32); a=np.pad(a,2,mode='wrap'); s=s+cv2.resize(a,(n+4*n//g,)*2,interpolation=cv2.INTER_CUBIC)[2*n//g:2*n//g+n,2*n//g:2*n//g+n]*.62**k
    return ((s-s.mean())/s.std()).astype(np.float32)
N1=rauschen(1024,8); 
def feinkorn():
    a=rng.normal(size=(1024,1024)).astype(np.float32); a=np.fft.fft2(a); f=np.hypot(*np.meshgrid(np.fft.fftfreq(1024),np.fft.fftfreq(1024))); a=np.real(np.fft.ifft2(a*np.exp(-((f-.035)/.018)**2))); return (a/a.std()).astype(np.float32)
N2=feinkorn()
@njit(cache=True,fastmath=True)
def tex(M,m,u,v,o):
    h,w=M.shape[1:3]; x=u*w-.5; y=min(max(v*h-.5,0.),h-1.001); xi=int(math.floor(x)); yi=int(y); fx=np.float32(x-xi); fy=np.float32(y-yi); a=xi%w; b=(xi+1)%w
    for c in range(3): o[c]=(M[m,yi,a,c]*(1-fx)+M[m,yi,b,c]*fx)*(1-fy)+(M[m,yi+1,a,c]*(1-fx)+M[m,yi+1,b,c]*fx)*fy
@njit(cache=True,parallel=True,fastmath=True)
def erde(B,P,f,r,u,C,ax,ex,ey,M,m0,m1,mix,LUT,k,x0,x1,y0,y1,lin,breite,al,RE,S):
    H,W=B.shape[:2]; sl=math.sin(breite)
    for y in prange(max(0,y0),min(H,y1)):
        o0=np.zeros(3); o1=np.zeros(3); n=np.zeros(3); d=np.zeros(3); q=np.zeros(3); L=np.zeros(3); col=np.zeros(3)
        for x in range(max(0,x0),min(W,x1)):
            col[:]=0; cov=0.; ha=0.; 
            for s in range(S*S):
                px=(x+(s%S+.5)/S-W/2)/k; py=-(y+(s//S+.5)/S-H/2)/k; nn=0.
                for c in range(3): d[c]=f[c]+px*r[c]+py*u[c]; nn+=d[c]*d[c]
                nn=math.sqrt(nn); b=0.
                for c in range(3): d[c]/=nn; b+=d[c]*(C[c]-P[c])
                h2=0.
                for c in range(3): q[c]=P[c]+d[c]*b-C[c]; h2+=q[c]*q[c]
                ll=math.sqrt(C[0]**2+C[1]**2+C[2]**2)
                for c in range(3): L[c]=-C[c]/ll
                e2=RE*RE-h2
                if e2<=0:
                    h=math.sqrt(h2); li=(q[0]*L[0]+q[1]*L[1]+q[2]*L[2])/h; g=math.exp(-(h/RE-1)/.014)*min(1.,max(0.,li*1.3+.32))
                    col[0]+=.10*g; col[1]+=.27*g; col[2]+=.62*g; continue
                cov+=1; e=math.sqrt(e2); mu=e/RE
                for c in range(3): n[c]=(q[c]-d[c]*e)/RE
                nl=n[0]*L[0]+n[1]*L[1]+n[2]*L[2]; z=n[0]*ax[0]+n[1]*ax[1]+n[2]*ax[2]; X=n[0]*ex[0]+n[1]*ex[1]+n[2]*ex[2]; Y=n[0]*ey[0]+n[1]*ey[1]+n[2]*ey[2]
                U=math.atan2(Y,X)/(2*math.pi)+.5; V=.5-math.asin(min(1.,max(-1.,z)))/math.pi
                tex(M,m0,U,V,o0); tex(M,m1,U,V,o1)
                li=max(0.,nl+.02); li=li**.82; dm=1/(1+math.exp(-(nl+.01)/.018)); sp=0.
                wa=o0[2]*(1-mix)+o1[2]*mix-(o0[0]*(1-mix)+o1[0]*mix)
                hv=0.; hh=0.
                for c in range(3): hv+=n[c]*(L[c]-d[c]); hh+=(L[c]-d[c])**2
                if wa>25: sp=max(0.,hv/math.sqrt(hh))**28*.10*min(1.,(wa-25)/60)
                rim=(1-mu)**2.6
                for c in range(3):
                    a=o0[c]*(1-mix)+o1[c]*mix; t0=LUT[int(a)]+(LUT[min(255,int(a)+1)]-LUT[int(a)])*(a-int(a))
                    v=t0*(2.25*li*dm+(.050,.064,.098)[c])+(.0030,.0045,.0085)[c]+dm*(sp*(1.,.93,.8)[c]+(.05,.15,.36)[c]*(.05+rim)*min(1.,li*1.6+.12))
                    col[c]+=v
                if lin>0:
                    w=.0052; g=abs(z); a=max(0.,1-(g/w)**4)*.42*lin
                    for c in range(3): col[c]=col[c]+a*((.95,.97,1.)[c]*(.25+.6*dm)-0.*col[c])
                    g=abs(z-.9175); w=.0042; a=max(0.,1-(g/w)**4)*.42*lin
                    for c in range(3): col[c]+=a*(.7,.85,1.)[c]*(.25+.6*dm)
                    g=abs(z-sl); w=.0095; a=max(0.,1-(g/w)**6)*lin
                    if a>0:
                        for c in range(3): col[c]+=a*((1.05,.60,.02)[c]*dm+(.10,.17,.36)[c]*(1-dm)-col[c]*0)
            co=cov/(S*S)*al
            for c in range(3): B[y,x,c]=B[y,x,c]*(1-co)+col[c]/(S*S)*al
@njit(cache=True,parallel=True,fastmath=True)
def sonne(B,P,f,r,u,k,RS,N1,N2,t):
    H,W=B.shape[:2]; ng=N1.shape[0]
    b0=-(P[0]*f[0]+P[1]*f[1]+P[2]*f[2])
    for y in prange(H):
        d=np.zeros(3); q=np.zeros(3)
        for x in range(W):
            px=(x+.5-W/2)/k; py=-(y+.5-H/2)/k; nn=0.; b=0.; h2=0.
            for c in range(3): d[c]=f[c]+px*r[c]+py*u[c]; nn+=d[c]*d[c]
            nn=math.sqrt(nn)
            for c in range(3): d[c]/=nn; b-=d[c]*P[c]
            for c in range(3): q[c]=P[c]+d[c]*b; h2+=q[c]*q[c]
            h=math.sqrt(h2)/RS; an=math.atan2(q[2],q[0]); st=N1[int((an/6.2832*1.+.5)*ng)%ng,int(h*40+t*3)%ng]
            g=.95*math.exp(-(max(h,1)-1)/.10)+.20*math.exp(-(max(h,1)-1)/.50)*(1+.13*st)+.030*math.exp(-(max(h,1)-1)/2.2); gc=(1.,.52,.16)
            cov=min(1.,max(0.,(1-h)*RS*k/b0+.5))
            for c in range(3): B[y,x,c]+=g*gc[c]*(1-cov)
            if cov>0:
                e=math.sqrt(max(0.,RS*RS-h2)); mu=e/RS; nx=(q[0]-d[0]*e)/RS; ny=(q[1]-d[1]*e)/RS; nz=(q[2]-d[2]*e)/RS
                lo=math.atan2(ny,nx)/6.2832+t*.004; la=math.asin(min(1.,max(-1.,nz)))/3.1416+.5
                a=N1[int(la*ng*.9)%ng,int(lo*ng*1.8)%ng]; wx=N1[int(la*ng*2+t*4)%ng,int(lo*ng*3)%ng]*5; ko=N2[int(la*ng*2.4+wx)%ng,int(lo*ng*4.8+wx+t*5)%ng]; ko2=N2[int(la*ng*2.4+wx+t*4)%ng,int(lo*ng*4.8-wx+300)%ng]
                v=(.50+.50*mu)*(1+.08*(ko+ko2)*.7*min(1.,mu*1.6)+.17*a); fl=max(0.,a-1.5)*max(0.,1-abs(la-.5)*4)
                for c in range(3): B[y,x,c]=B[y,x,c]*(1-cov)+cov*((2.1,.98*(.60+.40*mu),.24*(.35+.65*mu))[c]*v**1.5+fl*.8*(1.,.8,.5)[c])
# Sterne: feste Richtungen
ns=2600; SR=rng.normal(size=(ns,3)); SR/=np.linalg.norm(SR,axis=1)[:,None]; SM=rng.pareto(1.7,ns)*.05+.03; SM=np.minimum(SM,1.1); SF=np.stack((1+.15*rng.normal(size=ns),np.ones(ns),1+.2*rng.normal(size=ns)),1)
def sterne(B,K):
    P,f,r,u=K; d=SR@f; o=d>.3; k=H/2/FOV; X=W/2+(SR[o]@r)/d[o]*k; Y=H/2-(SR[o]@u)/d[o]*k; M=SM[o]; F=SF[o]
    g=(X>2)&(X<W-3)&(Y>2)&(Y<H-3)
    for x,y,m,c in zip(X[g],Y[g],M[g],F[g]):
        i,j=int(x),int(y); a,b=x-i,y-j
        for dy,wy in ((0,1-b),(1,b)):
            for dx,wx in ((0,1-a),(1,a)): B[j+dy,i+dx]+=(m*wx*wy*c)
def rahmen():
    z=ACHSE; h=np.array((0.,-1.,0.)); ex=h; ey=np.cross(z,ex); return z,ex,ey
AX,EX0,EY0=rahmen()
def erdachsen(dreh):
    c,s=math.cos(dreh),math.sin(dreh); return EX0*c+EY0*s,-EX0*s+EY0*c
def linie(L,p,q,w): cv2.line(L,tuple(int(round(a*16)) for a in p[:2]),tuple(int(round(a*16)) for a in q[:2]),255,w,cv2.LINE_AA,4)
def malerde(B,K,q,dreh,al,z,achse):
    C=ort(q); X,Y,d=proj(K,C); k=H/2/FOV; rad=RE/d*k*1.12+4; tpp=4096/(2*math.pi*max(rad,1)); lv=int(np.clip(round(math.log2(max(tpp,1))-.6),0,3)); a,b,m=monat(q); ex,ey=erdachsen(dreh)
    if X+rad<0 or X-rad>W or Y-rad>H or Y+rad<0: return
    n=C+AX*RE; s=C-AX*RE
    def st_(p,q_,al_):
        g=np.zeros((H,W),np.uint8); linie(g,proj(K,p),proj(K,q_),max(2,int(round(.028/d*k)))); g=(g/255.*al_)[...,None].astype(np.float32); B[:]=B*(1-g)+g*np.array((.95,.16,.10),np.float32)
    st_(s,s-AX*RE*.33,al*achse)
    erde(B,*K,C,AX,ex,ey,MIP[lv],a,b,m,LUT,k,int(X-rad),int(X+rad)+1,int(Y-rad),int(Y+rad)+1,z*al,BREITE,al,RE,3 if rad<120 else 2)
    st_(n,n+AX*RE*.33,al*achse)
    if z>.05:
        lon=LON0; p=C+RE*1.004*(math.sin(BREITE)*AX+math.cos(BREITE)*(math.cos(lon)*ex+math.sin(lon)*ey)); nrm=(p-C); 
        if nrm@(K[0]-p)>0:
            x,y,_=proj(K,p); hell=nrm@(-C)>0; g=np.zeros((H,W),np.uint8); cv2.circle(g,(int(x*16),int(y*16)),int(9.5*16),255,-1,cv2.LINE_AA,4); g2=np.zeros((H,W),np.uint8); cv2.circle(g2,(int(x*16),int(y*16)),int(6.5*16),255,-1,cv2.LINE_AA,4)
            for gg,c in ((g,(1.,1.,1.)),(g2,(1.,.33,.02) if hell else (.03,.10,.38))): gg=(gg/255.*z*al)[...,None].astype(np.float32); B[:]=B*(1-gg)+gg*np.array(c,np.float32)
BAHN=np.array([ort(a) for a in np.linspace(0,4,361)])
def bahn(B,K,seite,q,v):
    g=np.zeros((H,W),np.uint8); M=[proj(K,p) for p in BAHN]
    for i in range(360):
        if (BAHN[i][1]>0)!=seite or i%4>1: continue
        if M[i][2]>.5 and M[i+1][2]>.5 and abs(M[i][0])<5000: linie(g,M[i],M[i+1],2)
    B+=(g/255.*v)[...,None].astype(np.float32)*np.array((.30,.36,.50),np.float32)
def strahlen(B,K,q,z,t):
    """parallele Sonnenstrahlen, die auf die Tagseite treffen"""
    if z<=0: return
    C=ort(q); L=-C/R0; g=np.zeros((H,W),np.uint8)
    for h in (-.92,-.46,0,.46,.92):
        ende=C+K[3]*h*RE+L*(math.sqrt(1-h*h)*RE+.10); a=proj(K,ende); b=proj(K,ende+L*(3.2-math.sqrt(1-h*h)*RE)); s=np.sign(b[0]-a[0]); y=a[1]; linie(g,(a[0]+s*13,y),(b[0]+s*200,y),2)
        cv2.fillPoly(g,[np.round(np.array(((a[0],y),(a[0]+s*19,y-8),(a[0]+s*19,y+8)))*16).astype(np.int32)],255,cv2.LINE_AA,4)
    f=(g/255.).astype(np.float32); x=np.arange(W,dtype=np.float32); s=1 if L[0]>0 else -1; f*=.55+.45*np.cos(2*np.pi*(x*s/150+t*.8))[None]; B+=(f*z)[...,None]*np.array((1.,.72,.25),np.float32)
def ton(B): B=np.maximum(B,0); x=B*1.05; y=np.where(x<.6,x,.6+.4*(1-np.exp(-(x-.6)/.4))); return np.clip(y,0,1)**(1/2.2)
KORN=(rng.uniform(-.5,.5,(H,W,1))+rng.uniform(-.5,.5,(H,W,1))).astype(np.float32)
GEIST=[(0,1.4,3.2),(1,14.2,15.6),(2,19.6,21),(3,32.4,33.8)]
def einbild(n):
    t=n/FPS; K=kamera(t); q=jahr(t); z=nah(t); B=np.zeros((H,W,3),np.float32); B[:]=(.0016,.0024,.0052); sterne(B,K); w=1-z
    O=[]
    for k,a,b in GEIST:
        al=st(a,b,t)*.62
        if k==0 and t>34: al*=1-st(34.2,35.4,t)
        if t>36: al=al/.62*(.62+.38*st(36,37,t))
        if al>0: O.append((k,.36*2*math.pi*{0:1.4,1:14.2,2:19.6,3:32.4}[k],al,0,1))
    O.append((q,drehung(t),1.,z,1)); 
    bahn(B,K,True,q,w)
    vorn=[o for o in O if ort(o[0])[1]<=.01]; hint=[o for o in O if ort(o[0])[1]>.01]
    for o in hint: malerde(B,K,*o)
    sonne(B,*K,H/2/FOV,RS,N1,N2,t); bahn(B,K,False,q,w)
    strahlen(B,K,q,st(.75,1,z),t)
    for o in sorted(vorn,key=lambda o:-ort(o[0])[1]): malerde(B,K,*o)
    return np.clip(ton(B)*255+KORN+.5,0,255).astype(np.uint8)
if __name__=='__main__':
    if len(sys.argv)>1:
        for a in sys.argv[1:]: cv2.imwrite(f'f{a}.png',einbild(int(float(a)*24))[...,::-1])
    else:
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','slow','-crf','24','-g','16','-pix_fmt','yuv420p','-movflags','+faststart','jahreszeiten.mp4'],stdin=subprocess.PIPE)
        for n in range(int(DAUER*FPS)): p.stdin.write(einbild(n).tobytes())
        p.stdin.close(); p.wait()
