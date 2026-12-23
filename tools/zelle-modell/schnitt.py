"""Dünner Schnitt durch dieselbe Zelle, wie im Lichtmikroskop (Durchlicht). Tierzelle blau angefärbt. python3 schnitt.py ORDNER"""
import sys; from form import *; from PIL import Image; from scipy.ndimage import gaussian_filter
AUS=sys.argv[1]; W,H=1000,640; B=4.0
def eins(art,nr):
    Z=Zelle(art); c=SCHNITTE[nr]; P=art=='pflanze'; r=np.random.default_rng(3); xx,zz=np.meshgrid((np.arange(W)-W/2)/W*B,(H/2-np.arange(H))/W*B); p=np.stack([xx,np.full_like(xx,c),zz],-1); mh=Z.h.min()
    ra=lambda s: (lambda g:g/g.std())(gaussian_filter(r.normal(0,1,(H,W)),s)); f=lambda d,w: np.clip(.5-d/w,0,1); px=B/W
    d=Z.innen(p)*mh; n1,n2,n4=ra(1.2),ra(3),ra(14); ab=np.zeros((H,W,3)); add=lambda m,a: ab.__iadd__(np.asarray(m)[...,None]*np.array(a))
    inn=f(d+(.085 if P else 0),2*px)
    if P:
        add(f(d,3*px)*(1-inn),(.20,.16,.30)); add(np.exp(-(d/(1.3*px))**2)+np.exp(-((d+.085)/(1.6*px))**2),(.42,.40,.40)); v=Z.vakuole(p); vi=f(v,2*px); pl=inn*(1-vi); add(np.exp(-(v/(1.4*px))**2)*inn,(.22,.22,.20)); add(vi,(.015,.012,.02))
        add(pl*(1+.25*n2+.2*n1),(.10,.075,.16))
    else: pl=inn; add(np.exp(-(d/(1.7*px))**2),(.42,.36,.24)); add(pl*(1+.22*n2+.2*n1+.15*n4),(.20,.11,.05))
    k,g=Z.kern; q=p-k; u=q/np.maximum(np.linalg.norm(q,axis=-1,keepdims=True),1e-9); dk=(np.linalg.norm(q/g,axis=-1)/wellen(u,1.7,.03)-1)*g.min(); ki=f(dk,2.5*px)
    if ki.max()>0:
        fa=(.26,.22,.26) if P else (1.05,.62,.14); ab*=(1-.6*ki)[...,None]; add(ki*(1+.28*n2+.18*n1),fa); add(np.exp(-(dk/(1.6*px))**2),np.array(fa)*.8); n0=k+np.array([.10,.02,.07])*(1 if not P else .7); dn=np.linalg.norm(p-n0,axis=-1)-(.135 if not P else .10); add(f(dn,4*px),np.array(fa)*.9)
    # Körnchen
    for q in Z.koerner:
        if abs(q[1]-c)<.10: i,j=int(H/2-q[2]/B*W),int(W/2+q[0]/B*W); s=r.uniform(1,2.4); a,b=np.ogrid[-6:7,-6:7]; m=np.exp(-(a*a+b*b)/(2*s*s))*.30
        else: continue
        if 8<i<H-8 and 8<j<W-8 and pl[i,j]>.9 and ki[i,j]<.1: ab[i-6:i+7,j-6:j+7]+=m[...,None]*(np.array((1,1,1.)) if P else np.array((1,.75,.45)))
    # Mitochondrien: kaum zu sehen
    def koerper(L,far,kontrast,muster):
        for q,g_,ax,w in L:
            if abs(q[1]-c)>g_.max()+.05: continue
            D=drehung(ax,w); l=(p-q)@D.T; gg=g_ if muster else np.array([g_[1],g_[2],g_[0]]); e=(np.linalg.norm(l/gg,axis=-1)-1)*gg.min(); m=f(e,2.2*px)*(ki<.5)
            if m.max()<=0: continue
            t=1.
            if muster: t=.72+.75*(gaussian_filter(r.random((H,W)),2.0)>.515)
            ab.__iadd__((m*t)[...,None]*np.array(far)); add(np.exp(-(e/(1.5*px))**2)*(ki<.5),np.array(far)*kontrast)
    koerper(Z.mit,(.07,.06,.06) if P else (.10,.07,.04),.5,False); koerper(Z.chl,(.72,.30,1.15),.35,True)
    ab=np.stack([gaussian_filter(ab[...,i],1.0) for i in range(3)],-1); yy,xx2=np.mgrid[0:H,0:W]; R=np.hypot(xx2-W/2,(yy-H/2)*1.0)/(W/2)
    im=np.array((.945,.945,.90))*np.exp(-ab)*(1-.10*R**2)[...,None]; im+=gaussian_filter(r.normal(0,.02,(H,W)),.8)[...,None]
    Image.fromarray(np.clip(im*255,0,255).astype('u1')).save(f'{AUS}/mikro-{art}-{nr}.webp',quality=84,method=6)
for a in ('pflanze','tier'):
    for n in range(1,7): eins(a,n)
