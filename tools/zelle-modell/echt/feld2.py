import numpy as np, sys
from scipy import ndimage as N
from concurrent.futures import ThreadPoolExecutor as T
Z,X=slice(60,1385),slice(80,1250); K=slice(34,232)
def L(n): return np.array(np.load(f'm3-{n}.npy',mmap_mode='r')[Z,K,X])
def weich(m,s): return N.gaussian_filter(m.astype('f4')*255,s).astype('u1')
def zelle():
    e=L('em').astype('f4'); r=np.concatenate([e[:,120:190,245:270],e[:,120:190,-60:-30]],2)
    g=np.median(r,(1,2)); s=np.median(np.abs(r-g[:,None,None])); e-=g[:,None,None]; e/=s
    np.save('f-em.npy',np.clip(e*8+128,0,255).astype('u1'))
    t=N.uniform_filter(e,3); q=N.uniform_filter(np.abs(e-t),5); del e
    g0=L('em')<2000; g0=N.binary_dilation(g0[:,60],iterations=14); m=(q>.5)|((t<-4)&(t>-25)); m[(t<-28)]=0; m[:,:4]&=q[:,:4]<3
    m&=~g0[:,None,:]
    zz=np.abs(q[:,150:190,-200:-80]).mean((1,2)); j=np.where(zz>.5)[0]; j=j[(j>380)&(j<420)]
    a,b=j.min()-6,j.max()+7
    for i in range(a,b): m[i]=m[a-1]if i<(a+b)//2 else m[b]
    ez,ex=np.ogrid[:m.shape[0],:m.shape[2]]; m&=((abs(ez-690)/620.)**3+(abs(ex-590)/440.)**3<1)[:,None,:]
    m=N.binary_closing(m,iterations=2); m=N.binary_erosion(m,iterations=1)
    for k in range(m.shape[1]): m[:,k]=N.binary_fill_holes(m[:,k])
    l,_=N.label(m); c=np.bincount(l.ravel()); c[0]=0
    # nur die eine Zelle (und ihre Fortsaetze), Nachbarzellen weg
    mitte=l[640,60,620]; print('Teile',np.sort(c)[::-1][:5],'Mitte',c[mitte]); m=l==mitte
    np.save('f-zelle.npy',weich(m,1.2)); print('zelle',m.mean())
def org(a):
    n,s=a; m=L(n)>0
    if n=='nucleus': m|=(L('ne')>0)|(L('nucleolus')>0); m=N.binary_closing(m,iterations=3); m=N.binary_fill_holes(m); l,_=N.label(m); c=np.bincount(l.ravel()); c[0]=0; m=l==c.argmax()
    np.save(f'f-{n}.npy',weich(m,s)); print(n,m.mean())
with T(4) as p:
    f=[p.submit(zelle)]+[p.submit(org,a) for a in [][:0] and [('nucleus',1.5),('mito',1.),('golgi',.8),('er',.7),('lyso',.9),('endo',.9),('ld',.9)]]
    [x.result() for x in f]
