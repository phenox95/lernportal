import numpy as np, sys, os, glob
from scipy import ndimage as N
from PIL import Image
AUS=os.environ.get('AUS','sicht'); D=np.load(AUS+'.npz');T,K,P,NO,SCH=[D[k] for k in('T','K','P','NO','SCH')];PX=float(D['PX']);CUT,CUT2,ALLES=[float(D[k]) for k in('CUT','CUT2','ALLES')];H,W=T.shape
lin=lambda h:(np.array([int(h[i:i+2],16) for i in(1,3,5)])/255.)**2.2
C={0:'#7a72a8',1:'#c4664a',2:'#d9a441',4:'#a5517f',5:'#7fb06a',6:'#ecd873',7:'#cdb29b'}
NAM=['nucleus','mito','golgi','er','lyso','endo','ld']
A=np.zeros((H,W,3))
for q,c in C.items(): A[K==q]=lin(c)
def flaeche(cut,datei,m,tint):
    e=np.load(datei).astype('f4'); z=(P[...,0]+60)*2;x=(P[...,2]+80)*2
    # Zeilenweise Grundhelligkeit angleichen
    g=np.median(e[:,1950:2050],1); g=N.median_filter(g,9); e=e-g[:,None]
    v=N.map_coordinates(N.gaussian_filter(e,.35*max(1,PX/16)),[z[m],x[m]],order=1)
    p=np.load('f-nucleus.npy',mmap_mode='r')[:,int(cut)]; pl=(N.map_coordinates(p.astype('f4'),[P[...,0][m],P[...,2][m]],order=1)<60)
    lo,md,hi=np.percentile(v[pl],[4,50,96]); v=np.clip(.60-(v-md)/(hi-lo)*.75,0,1)
    basis=lin('#4a2f2a')*(1-v[:,None])+lin('#fff0dc')*v[:,None]
    for q,c,s in tint:
        w=N.map_coordinates(np.load(f'f-{NAM[q]}.npy',mmap_mode='r')[:,int(cut)].astype('f4')/255,[P[...,0][m],P[...,2][m]],order=1)
        w=np.clip((w-.3)/.35,0,1)[:,None]*s; l=lin(c); basis=basis*(1-w)+w*(l*(.35+1.25*v[:,None])+.05*v[:,None])
    A[m]=basis
ALLE=[(0,'#8076bd',.7),(3,'#3f8f98',.75),(1,'#d2694a',.85),(2,'#e3a93c',.85),(4,'#a5517f',.85),(5,'#7fb06a',.85),(6,'#ecd873',.9)]
eb=lambda k:'e2-%d.npy'%round(k+34)
if (K==8).any(): flaeche(CUT,eb(CUT),K==8,ALLE if ALLES>.5 else [(0,'#8076bd',.72),(1,'#d2694a',.9)])
if (K==9).any(): flaeche(CUT2,eb(CUT2),K==9,[(0,'#8076bd',.62)])
# Oberfläche: feine Körnung aus der Aufnahme
L=np.array([-.45,.78,-.43]);L/=np.linalg.norm(L); n=NO
diff=np.clip((n*L).sum(2),0,1); him=.5+.5*n[...,1]
da=np.isfinite(T); t=np.where(da,T,np.nanmax(T[da])+3000)
ao=np.zeros((H,W)); g=0
for r,w in((90,.8),(260,1.),(800,1.),(2000,.7)):
    s=r/PX; b=N.gaussian_filter(t,s); ao+=w*np.clip((t-b)/(r*1.1),0,1.0); g+=w
ao=1-.95*np.clip(ao/g*1.5,0,.85)
S=N.gaussian_filter(SCH.astype(float),1.0*W/2000)
bl=np.array([0,-np.sin(np.radians(48)),np.cos(np.radians(48))])
rand=np.clip(1+(n*bl).sum(2),0,1)**3
h=L-bl;h/=np.linalg.norm(h); gl=np.clip((n*h).sum(2),0,1)**28
sonne=np.array([1.12,1.03,.9]);blau=np.array([.80,.92,1.05])
licht=(diff*S)[...,None]*1.15*sonne+(him*ao)[...,None]*.62*blau
B=A*licht+A*.05
o=~np.isin(K,[8,9]); B+=(gl*S*o*.10)[...,None]+(rand*ao*o*.18)[...,None]*np.array([.9,.95,1.])*(.4+A)
# Hintergrund: helles Papier, weicher Schatten
bg=np.ones((H,W,3))*lin('#EEF1E2')
sh=N.gaussian_filter(N.shift((da&(P[...,1]>0)).astype(float),(int(H*.02),int(W*.012)),order=0),W*.012); bg*=(1-.38*sh)[...,None]
B=np.where(da[...,None],B,bg)
B=np.clip(B,0,None);B=np.where(da[...,None],B/(1+.16*B)*1.05,B)
o=np.clip(B,0,1)**(1/2.2)*255
im=Image.fromarray(o.astype('u1')); im=im.resize((int(sys.argv[1]),int(sys.argv[1])*H//W),Image.LANCZOS) if len(sys.argv)>1 else im
im.save(AUS+'.png'); print(im.size)
