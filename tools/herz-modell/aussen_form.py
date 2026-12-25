"""Herz von aussen, naturnah: Kammern und Vorhoefe zu einer Form verschmelzen, Fettpolster in den Furchen, feine Aeste der Herzkranzgefaesse.
Schreibt aussen.npz. Aufruf: python3 aussen_form.py"""
import numpy as np, trimesh, lad
from scipy import ndimage as nd
from scipy.spatial import cKDTree as KD
from skimage.measure import marching_cubes
from feld import *
D=lad.lade(); rng=np.random.default_rng(3); h=.7
def punkte(namen,n): 
    P=[]
    for k in namen: m=D[k]; P.append(trimesh.sample.sample_surface(m,int(m.area*n)+50,seed=1)[0]); P.append(m.vertices.view(np.ndarray))
    return np.vstack(P)
KAM=['heart_left_ventricle','interventricular_septum','heart_right_ventricle']; VOR=['right_cardiac_atrium','left_cardiac_atrium']
art=[k for k in D if any(q in k for q in('coronary_artery','descending_artery','marginal','diagonal'))]; ven=[k for k in D if any(q in k for q in('cardiac_vein','posterior_vein','oblique','coronary_sinus'))]
Pk,Pv=punkte(KAM,9),punkte(VOR,9); lo=np.minimum(Pk.min(0),Pv.min(0))-14; hi=np.maximum(Pk.max(0),Pv.max(0))+14; n=np.ceil((hi-lo)/h).astype(int); print(n)
def fest(P,r=2):
    g=np.zeros(n,bool); i=((P-lo)/h).astype(int); g[tuple(i.T)]=1; k=nd.generate_binary_structure(3,1); d=nd.binary_dilation(g,k,r); lab,_=nd.label(~d); a=lab!=lab[0,0,0]; return nd.binary_erosion(a,k,r)|g
fk,fv=fest(Pk),fest(Pv,7)
def sd(b): return (nd.distance_transform_edt(~b)-nd.distance_transform_edt(b)).astype(np.float32)*h
sk,sv=sd(fk),sd(fv)
def glattmin(a,b,k): q=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-q)+a*q-k*q*(1-q)
S=glattmin(sk,sv,3.); c=S<3.2; S2=sd(c)+3.2                      # Schliessen: Spalten zwischen den Teilen verschwinden
S=nd.gaussian_filter(np.minimum(S,S2),1.6)
co=np.stack(np.meshgrid(*[np.arange(x) for x in n],indexing='ij'),-1).reshape(-1,3)*h+lo; nah=np.abs(S.ravel())<8
def abst(P): d=np.full(len(co),99.,np.float32); d[nah]=KD(P).query(co[nah],workers=4)[0]; return d.reshape(n)
Pg=punkte(art+ven,14); dg=abst(Pg); Pw=punkte(['pulmonary_trunk','ascending_aorta'],3); dw=abst(Pw)
def rausch(s,seed): r=np.random.default_rng(seed).standard_normal(np.maximum((n/s).astype(int)+3,2)); r=nd.zoom(r,[ (x+1)/y for x,y in zip(n,r.shape)],order=3)[:n[0],:n[1],:n[2]]; return (r/r.std()).astype(np.float32)
klump=rausch(8,1); gross=rausch(16,2); fein=rausch(4,3)
nut=np.exp(-(np.maximum(np.abs(sk),np.abs(sv))/5.5)**2)                 # Furche zwischen Vorhof und Kammer
bas=np.exp(-(np.maximum(dw-1,0)/5.5)**2)
ge=np.exp(-(dg/6.0)**2)
F=np.clip(1.25*np.maximum(np.maximum(ge,.95*nut),bas)+.20*gross*(.3+ge)+.13*klump-.36,0,1); F=F*F*(3-2*F)
dick=F*np.clip(1.7+.38*klump+.12*fein,.6,3)*np.clip(.25+dg/6,.25,1)
T=nd.gaussian_filter(S-np.maximum(dick,0),1.0)
v,f,_,_=marching_cubes(T,0,spacing=(h,)*3); m=trimesh.Trimesh(v+lo,f[:,::-1],process=True); t=m.split(only_watertight=False); m=max(t,key=lambda q:len(q.faces)); trimesh.smoothing.filter_taubin(m,iterations=8); m.fix_normals(); print(len(m.faces),m.is_watertight,m.volume/1000)
V_=m.vertices.view(np.ndarray); ix=((V_-lo)/h).T; ab=lambda a:nd.map_coordinates(a,ix,order=1)
fett=ab(F); vor=weich(ab(sk-sv)/6+.5); dgv=ab(dg)
# Faserkoordinaten: Spirale um die Achse von der Basis zur Spitze
ax=xyz(KLA[0]*1.,KLA[1]*1.,0.)-xyz(0.,0.,0.); ax/=np.linalg.norm(ax); mi=np.array(V_[vor<.3].mean(0)); q=V_-mi; l=q@ax; e1=np.cross(ax,(0,0,1.)); e1/=np.linalg.norm(e1); e2=np.cross(ax,e1); th=np.arctan2(q@e2,q@e1); r=np.linalg.norm(q-l[:,None]*ax,axis=1); w=np.radians(38); b=th*30
fas=np.stack([(b*np.cos(w)+l*np.sin(w))*.07,(-b*np.sin(w)+l*np.cos(w))*.62,r*.12],-1)
# feine Aeste: laufen auf der Oberflaeche vom grossen Gefaess weg, Richtung Spitze
B=KD(V_); NO=m.vertex_normals.view(np.ndarray); spitze=mi+ax*60; AE=[]
def ast(p,ri,L,r0,tiefe,art_):
    P=[p]; R=[r0]; s=.9; k=int(L/s); dreh=rng.normal(0,.006)
    for i in range(k):
        j=B.query(P[-1])[1]; no=NO[j]; ri=ri+rng.normal(0,.11,3)+dreh*np.cross(no,ri)*4+.03*(spitze-P[-1])/np.linalg.norm(spitze-P[-1]); ri-=no*(ri@no); ri/=np.linalg.norm(ri); x=P[-1]+s*ri; j=B.query(x)[1]; no=NO[j]; x=x-no*((x-V_[j])@no)+no*R[-1]*.25; P.append(x); R.append(r0*(1-.8*(i+1)/k))
        if tiefe and rng.random()<.055 and i>3: sgn=rng.choice((-1,1)); ast(x,ri*.75+sgn*np.cross(no,ri)*.65,L*(1-i/k)*rng.uniform(.5,.85)+4,R[-1]*.75,tiefe-1,art_)
    AE.append((np.array(P),np.array(R),art_))
for namen,a,d0 in((art,0,11.),(ven,1,14.)):
    for k in namen:
        if k in("coronary_sinus","anterior_cardiac_vein"): continue
        Q=D[k].vertices.view(np.ndarray); Q=Q[rng.permutation(len(Q))]; W=[]
        for p in Q:
            if all(np.linalg.norm(p-w)>d0 for w in W) and (p@N>-1e9): W.append(p)
        for i,p in enumerate(W):
            j=B.query(p)[1]
            if vor[j]>.55: continue
            no=NO[j]; ri=np.cross(no,ax)*(1 if i%2 else -1)+.8*ax; ast(V_[j],ri,rng.uniform(24,50),rng.uniform(.5,.85),2,a)
def rohr(P,R,g=7):
    t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9; a=np.cross(t,(.3,.5,.8)); a/=np.linalg.norm(a,axis=1,keepdims=True); b=np.cross(t,a); w=np.arange(g)/g*2*np.pi; v=P[:,None]+R[:,None,None]*(np.cos(w)[None,:,None]*a[:,None]+np.sin(w)[None,:,None]*b[:,None]); n_=len(P); i=np.arange(n_*g).reshape(n_,g); j=np.roll(i,-1,1); return v.reshape(-1,3),np.stack([i[:-1],j[:-1],j[1:],i[1:]],-1).reshape(-1,4)
OUT={}
for a in(0,1):
    VV,FF,o=[],[],0
    for P,R,b in AE:
        if b==a and len(P)>4: x,y=rohr(P,R); VV.append(x); FF.append(y+o); o+=len(x)
    OUT['av%d'%a]=np.vstack(VV); OUT['af%d'%a]=np.vstack(FF)
print(len(AE)); np.savez('aussen.npz',v=V_,f=m.faces,fett=fett,vor=vor,fas=fas,**OUT)
