"""Sichel-Hämoglobin verliert Sauerstoff, haftet aneinander und bildet Fasern (2HBS, jede Kugel ein Atom, in der Ferne Gruppen).  hb.py ORDNER ERSTES LETZTES SCHRITT BREITE"""
import sys,os,math,numpy as np
hier='/home/user/phenox95/lernportal/tools/'; ORT,FA,FB,FS,W=sys.argv[1],*map(int,sys.argv[2:6]); sys.path.insert(0,hier+'film-wald-atom'); import membran as M, gemmi
from scipy.spatial.transform import Rotation as Rt, Slerp
from scipy.ndimage import gaussian_filter1d
def w_(a,b,t): t=min(max((t-a)/(b-a),0),1); return t*t*(3-2*t)
H=W*10//16; K=2; s=gemmi.read_structure('/tmp/w/ge/2hbs.cif.gz'); mo=s[0]; at=[(c.name,r.name,r.seqid.num,a.name,a.element.name.upper(),*a.pos.tolist()) for c in mo for r in c if r.name not in('HOH','SO4') for a in r if a.element.name!='H']
P=np.array([a[5:] for a in at]); ch=np.array([a[0] for a in at]); m1,m2=[P[np.isin(ch,list(q))].mean(0) for q in('ABCD','EFGH')]; val6=np.array([a[2]==6 and a[1]=='VAL' and a[0] in 'BDFH' for a in at]); val=P[(ch=='H')&val6].mean(0)
ex=np.array([1.,0,0]); d=m2-m1; vers=d@ex; q=d-ex*vers; quer=np.linalg.norm(q); ey=q/quer; ez=np.cross(ex,ey)
if (val-(m1+m2)/2)@ez>0: ey,ez=-ey,-ez                                   # gelbe Stelle zur Kamera (kleines z)
B=np.stack([ex,ey,ez]); quer=(d@ey); print('Versatz',vers,'quer',quer,'Valin z',(val-(m1+m2)/2)@ez)
FA_=dict(A=(.80,.62,.47),C=(.74,.55,.41),B=(.70,.36,.27),D=(.64,.30,.23)); FA_.update(E=(.83,.67,.52),G=(.78,.60,.46),F=(.74,.41,.31),H=(.68,.34,.26)); RAD=dict(C=1.75,N=1.6,O=1.55,S=1.85,FE=1.6)
MO=[]
for q,m in(('ABCD',m1),('EFGH',m2)):
    ix=np.where(np.isin(ch,list(q)))[0]; X=(P[ix]-m)@B.T; F=np.empty((len(ix),3)); R=np.empty(len(ix)); N=np.empty(len(ix),int)
    for k,i in enumerate(ix):
        a=at[i]; f=np.array(FA_[a[0]])*(1+dict(O=-.05,N=-.03,S=.06).get(a[4],0)); r=RAD.get(a[4],1.7); n='ABCDEFGH'.index(a[0])%4
        if a[1]=='HEM': f=np.array((.42,.05,.07)); n=4
        if val6[i]: f=np.array((.98,.80,.16)); r*=1.55; n=5
        F[k],R[k],N[k]=f,r,n
    v=val6[ix]; c=np.floor(X/4.6).astype(int); key=np.unique(np.c_[c,N],axis=0,return_inverse=True)[1].ravel(); z=np.bincount(key); G=np.stack([np.bincount(key,X[:,j])/z for j in range(3)],1); GF=np.stack([np.bincount(key,F[:,j])/z for j in range(3)],1); GN=(np.bincount(key,N)/z).round().astype(int); GR=np.where(GN==5,4.2,3.05); hem=X[np.array([at[i][4]=='FE' for i in ix])]
    MO.append(((X,F,R,N),(G,GF,GR,GN),hem))
print('Atome',len(MO[0][0][0]),'Gruppen',len(MO[0][1][0]))
# --- Plätze in den Fasern: 7 Doppelstränge, langsam verdrillt
r=np.random.default_rng(6); AA=63.344; REI=[(0,-104),(-58,-52),(58,-52),(0,0),(-58,52),(58,52),(0,104)]; FASER=[(0,170),(-330,420),(345,380),(-690,300),(700,330),(-1040,430),(1060,400),(170,760),(-180,800),(560,820),(-560,850),(-900,820),(930,860)]
PL=[]
for fi,(fy,fz) in enumerate(FASER):
    for st,(sy,sz) in enumerate(REI):
        if fz>600 and st>2: continue                                         # hinten reicht die Vorderseite
        for i in range(-34,35):
            for mol in(0,1):
                x=i*AA+(vers*(mol-.5))+(st*37%63 if st else 0); y=sy*1.0+quer*(mol-.5); z=sz; w=2*math.pi*x/2700+fi*1.3*(fi>0); c,sn=math.cos(w),math.sin(w); PL.append((x,fy+y*c-z*sn,fz+y*sn+z*c,w,mol,fi,st))
PL=np.array(PL); n=len(PL); mol=PL[:,4].astype(int); slot=PL[:,:3]; SR=Rt.from_rotvec(np.outer(PL[:,3],[1,0,0])).as_matrix()     # Zeilen: Weltachsen
tb=92+30*(PL[:,6]>0)+np.abs(PL[:,0])/9.5*(.55)+r.uniform(0,34,n)+np.where(PL[:,5]>0,24+14*(PL[:,5]%4),0)
p0=(np.abs(PL[:,0]-vers*(mol-.5))<1)&(PL[:,5]==0)&(PL[:,6]==0); tb[p0]=[74 if m==0 else 96 for m in mol[p0]]; nah=(PL[:,5]==0)&(PL[:,6]==0)&~p0; tb[nah]=100+np.abs(PL[nah,0])*.12+r.uniform(0,8,nah.sum()); print('Moleküle',n,'letztes',tb.max())
start=slot+np.stack([r.normal(0,55,n),r.normal(0,120,n),r.uniform(20,190,n)],1); start[p0&(mol==0)]=[-62,30,60]; start[p0&(mol==1)]=[74,-34,40]
for _ in range(60):                                                          # Gedränge am Anfang entzerren
    from scipy.spatial import cKDTree
    pa=cKDTree(start).query_pairs(66,output_type='ndarray'); dd=start[pa[:,0]]-start[pa[:,1]]; l=np.linalg.norm(dd,axis=1)[:,None]+1e-3; sh=dd/l*(66-l)*.3; np.add.at(start,pa[:,0],sh); np.add.at(start,pa[:,1],-sh); start[p0&(mol==0)]=[-62,30,60]; start[p0&(mol==1)]=[74,-34,40]
    zu=(np.hypot(start[:,0]*.8,start[:,1])<150)&(start[:,2]<150)&~p0; start[zu,2]=start[zu,2]+30
ph=r.uniform(0,6.28,(n,3)); om=r.uniform(.6,1.3,(n,3)); Q0=Rt.random(n,random_state=3); dre=r.normal(0,.55,(n,3)); Q0m=Q0.as_matrix(); g=np.where(p0)[0]; 
for i in g: Q0m[i]=SR[i]@Rt.from_rotvec([.5,(-.9 if mol[i]==0 else .8),.35]).as_matrix()
Q0=Rt.from_matrix(Q0m); dre[g]*=.35
def kam(f):
    br=math.exp(np.interp(f,[0,60,105,150,215,262],np.log([250,262,330,760,2050,3300]))); return br
from scipy.interpolate import PchipInterpolator
KB=PchipInterpolator([0,62,108,150,215,262],np.log([255,268,350,800,2050,3200]))
def bild(f):
    t=f/24; br=math.exp(float(KB(f))); D=br*1.9; e=np.clip((f-(tb-30))/30,0,1); e=e*e*(3-2*e); fest=np.clip((f-tb)/10,0,1)
    zit=np.sin(ph+t*2.2*om)*np.array([13,13,9])+np.sin(ph[:,::-1]*2+t*.9*om)*np.array([20,20,10]); zit[p0]*=.35; pos=(start+zit)*(1-e[:,None])+slot*e[:,None]+np.sin(ph+t*3)*(.8*e[:,None])
    m=np.array([0,0,60*0+0.],'f'); m[2]=60.; z=pos[:,2]-m[2]; halb=br*.5*(1+z/D)+60; si=(np.abs(pos[:,0])<halb)&(np.abs(pos[:,1])<halb*.625+30)&(z<br*.55+420); si&=np.abs(pos[:,0])<2150
    ix=np.where(si)[0]; Rf=(Rt.from_rotvec(dre[ix]*t*1.0)*Q0[ix]); qa,qb=Rf.as_quat(),Rt.from_matrix(SR[ix]).as_quat(); qb*=np.sign((qa*qb).sum(1))[:,None]; ee=e[ix][:,None]; Rm=Rt.from_quat(qa*(1-ee)+qb*ee).as_matrix()
    def zeichne(fein):
        xs,fs,rs,ns=[],[],[],[]
        for mm in(0,1):
            for lod in((0,1) if fein else (1,)):
                k=np.where((mol[ix]==mm)&((pos[ix,2]<330)==(lod==0) if fein else True))[0]
                if not len(k): continue
                X,F,R,N=MO[mm][lod]; Y=np.einsum('kij,nj->kni',Rm[k],X)+pos[ix[k]][:,None]
                hell=1+.05*np.sin(ix[k]*2.4)[:,None,None]; xs.append(Y.reshape(-1,3)); fs.append((F[None]*hell).reshape(-1,3)); rs.append(np.tile(R,len(k))); ns.append((ix[k][:,None]*8+N[None]+8).ravel())
        # Sauerstoff
        o=[];
        for k,i in enumerate(ix):
            if pos[i,2]>420 or br>900: continue
            for h,q in enumerate(MO[mol[i]][2]):
                ab=8+42*((i*7+h*11)%13)/13; u=max(0,(f-ab)/24); 
                if u>2.2: continue
                ri=Rm[k]@(q/np.linalg.norm(q)); c=pos[i]+ri*(31+70*u*u/(1+.5*u)); 
                if u>0: c=c+np.array([0,0,-0.])+np.sin(ph[i]+u*5)*6*u
                a=np.array([math.cos(i+u*4),math.sin(i+u*4),.3]); o+=[c+a*2.6,c-a*2.6]
        if o: o=np.array(o); xs.append(o); fs.append(np.tile([.16,.42,.74],(len(o),1))); rs.append(np.full(len(o),4.2)); ns.append(np.repeat(np.arange(len(o)//2),2)+10**6)
        X,F,R,N=np.concatenate(xs).astype('f'),np.concatenate(fs).astype('f'),np.concatenate(rs).astype('f'),np.concatenate(ns).astype('i4'); w,h=W*K,H*K; b=np.tile(M.PAPIER,(h,w,1)).astype('f'); ti=np.full((h,w),1e4,'f'); tn=np.zeros((h,w),'i4')
        M.kugeln(X,F,R,N,m,D,w/br,b,ti,tn,80+br*.05,430+br*.30,M.PAPIER,np.ones(len(X),bool)); return M.tusche(b,ti,tn,min(br,1500),2 if br<500 else 1,1.).reshape(H,K,W,K,3).mean((1,3))
    u=w_(640,900,br); b=zeichne(True) if u<1 else 0; b=b*(1-u)+zeichne(False)*u if u>0 else b
    return M.koernung(b,1,.006)
if __name__=='__main__':
    os.makedirs(ORT,exist_ok=True)
    for f in range(FA,FB,FS): bild(f).save('%s/%04d.png'%(ORT,f),compress_level=1); print(f,flush=True)
