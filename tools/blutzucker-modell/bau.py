"""Liest die gemessenen Strukturen ein, richtet sie aus und speichert teile.npz.  python3 -I bau.py ORDNER_CIF ZIEL"""
import sys,numpy as np
D=sys.argv[1]
def lies(i):
    s=open(f'{D}/{i}.cif').read().split('\n'); k=[l.strip().split('.')[1] for l in s if l.startswith('_atom_site.')]; j={n:k.index(n) for n in ('auth_asym_id','auth_seq_id','Cartn_x','Cartn_y','Cartn_z','label_atom_id','type_symbol')}
    A=[l.split() for l in s if l.startswith('ATOM')]; g=lambda n:np.array([a[j[n]] for a in A])
    return dict(X=np.array([[float(a[j[c]]) for c in ('Cartn_x','Cartn_y','Cartn_z')] for a in A]),K=g('auth_asym_id'),R=g('auth_seq_id').astype(int),N=g('label_atom_id'))
def teil(d,m): return {k:v[m] for k,v in d.items()}
def kabsch(P,Q):
    """R,t mit P@R+t = Q"""
    a,b=P.mean(0),Q.mean(0); U,S,V=np.linalg.svd((P-a).T@(Q-b)); d=np.diag([1,1,np.sign(np.linalg.det(U@V))]); R=U@d@V; return R,b-a@R
def ca(d): m=d['N']=='CA'; return dict(zip(d['R'][m],d['X'][m]))
def passe(p,q,von,bis):
    a,b=ca(p),ca(q); r=[i for i in a if i in b and von<=i<=bis]; return kabsch(np.array([a[i] for i in r]),np.array([b[i] for i in r]))+(len(r),)
O={}
t=lies('6pxv'); T=[teil(t,t['K']==k) for k in 'AC']; I=[teil(t,t['K']==k) for k in 'DEFG']
a=lies('4zxb'); a=teil(a,a['K']=='E'); s=open(f'{D}/4zxb.cif').read(); z=[float(l.split()[1]) for l in s.split('\n') if l.startswith('_cell.length_')]; b=dict(a); b['X']=a['X']*[-1,1,-1]+[0,0,z[2]/2]; Ap=[a,b]
def rahmen(S,C):
    """Achse der Zweizähligkeit nach oben (y), Beine unten, Abstand der Beine entlang x"""
    A,B=ca(S[0]),ca(S[1]); r=[i for i in A if i in B]; P=np.array([A[i] for i in r]); Q=np.array([B[i] for i in r]); M=(P+Q)/2; m=M.mean(0); u,s_,v=np.linalg.svd(M-m); y=v[0]
    f=[i for i in r if i>880]; k=[i for i in r if i<450]; f1=np.mean([A[i] for i in f],0); f2=np.mean([B[i] for i in f],0); kopf=np.mean([(A[i]+B[i])/2 for i in k],0)
    if y@(kopf-(f1+f2)/2)<0: y=-y
    x=f1-f2; x-=y*(x@y); x/=np.linalg.norm(x); return np.stack([x,y,np.cross(x,y)],1),(f1+f2)/2,np.linalg.norm(f1-f2)
for n,S,extra in (('T',T,I),('A',Ap,[])):
    R,m,d=rahmen(S,None); print(n,'Abstand der Beine',round(d),'A')
    for q in S+extra: q['X']=(q['X']-m)@R
DOM=[(1,157),(158,310),(311,470),(471,595),(596,815),(816,910)]
X=[];F=[]
for k in range(2):
    d=T[k]; g=np.array([next((i for i,(p,q) in enumerate(DOM) if p<=r<=q),5) for r in d['R']]); O[f'rez{k}']=d['X']; O[f'dom{k}']=g
    kand=[]
    for j in range(2):
        W=[passe(d,Ap[j],p,q) for p,q in DOM]; w=sum(np.linalg.norm(((d['X'][g==i]).mean(0)@W[i][0]+W[i][1])-d['X'][g==i].mean(0)) for i in range(6)); kand.append((w,W))
    kand=min(kand,key=lambda a:a[0]) if k==0 else kand[1-wahl]; 
    if k==0: wahl=[0,1][int(kand is not None and np.argmin([1 if False else 0]))]
    if k==0:
        l=[]
        for j in range(2):
            W=[passe(d,Ap[j],p,q) for p,q in DOM]; l.append(sum(np.linalg.norm((d['X'][g==i].mean(0)@W[i][0]+W[i][1])-d['X'][g==i].mean(0)) for i in range(6)))
        wahl=int(np.argmin(l)); kand=(l[wahl],[passe(d,Ap[wahl],p,q) for p,q in DOM])
    print('Kette',k,round(kand[0]),[w[2] for w in kand[1]]); O[f'R{k}']=np.array([w[0] for w in kand[1]]); O[f't{k}']=np.array([w[1] for w in kand[1]]); print('Fuss T',d['X'][d['R']>900].mean(0).round(),'Fuss A',(d['X'][d['R']>900].mean(0)@kand[1][5][0]+kand[1][5][1]).round())
for i,q in enumerate(I): O[f'ins{i}']=q['X']; print('Insulin',i,len(q['X']),q['X'].mean(0).round())
g=lies('7wsm'); c=np.array(list(ca(g).values())); 
# Achse der Membran: Mittel der Helixrichtungen
C=ca(g); H=[(i,i+18) for i in list(C) if all(j in C for j in range(i,i+19)) and abs(np.linalg.norm(C[i+18]-C[i])-27)<2.5]; v=np.array([C[b]-C[a] for a,b in H]); u,s_,w=np.linalg.svd(v/np.linalg.norm(v,axis=1)[:,None]); y=w[0]; m=np.mean([(C[a]+C[b])/2 for a,b in H],0)
innen=np.mean([C[i] for i in C if 225<=i<=265],0); y=-y if (innen-m)@y>0 else y
n=np.mean([C[i] for i in C if i<222],0)-np.mean([C[i] for i in C if i>285],0); x=n-y*(n@y); x/=np.linalg.norm(x); R=np.stack([x,y,np.cross(x,y)],1); O['tor']=(g['X']-m)@R; O['torN']=(g['R']<240).astype(int); print('GLUT4',O['tor'].min(0).round(),O['tor'].max(0).round(),len(H))
hx=[(a,b) for a,b in H]; a0=hx[0][0]; q=(g['R']>=a0-2)&(g['R']<=a0+22); P=g['X'][q]; p=P-P.mean(0); w=np.linalg.svd(p,full_matrices=False)[2]; O['helix']=np.stack([p@w[1],p@w[0],p@w[2]],1); print('helix',np.ptp(O['helix'],0))
k=lies('1ir3'); k=teil(k,k['K']=='A'); O['kin']=k['X']-k['X'].mean(0)
L=open(f'{D}/glc.sdf').read().split('\n') if 'V2000' in open(f'{D}/glc.sdf').read() else None
if L:
    na=int(L[3][:3]); q=[l.split() for l in L[4:4+na]]; O['glc']=np.array([[float(v) for v in a[:3]] for a in q]); O['glcE']=np.array([a[3] for a in q])
np.savez(sys.argv[2],**O)
