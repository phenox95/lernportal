"""Feine Aufnahmen (16 nm) für viele Schnitte auf einmal: python3 schnitte.py 155 151 ...  ->  e2-<Schnitt + 34>.npy"""
import sys,lade,json,numpy as np,struct,gzip,itertools
from concurrent.futures import ThreadPoolExecutor
d='jrc_macrophage-2'; b=f"{d}/{d}.n5/em/fibsem-uint16/s2/"; a=json.loads(lade.hol(b+"attributes.json")); D,B=a["dimensions"],a["blockSize"]
Y={2*(int(c)+34):np.zeros((D[2],D[0]),'u2') for c in sys.argv[1:]}
def e(i):
    r=lade.hol(b+'/'.join(map(str,i)))
    if r is None: return
    q=struct.unpack(">3I",r[4:16]); v=np.frombuffer(gzip.decompress(r[16:]),'>u2').reshape(q[::-1])
    for y,o in Y.items():
        if y//B[1]==i[1]: t=v[:,y%B[1]][:D[2]-i[2]*B[2],:D[0]-i[0]*B[0]]; o[i[2]*B[2]:i[2]*B[2]+t.shape[0],i[0]*B[0]:i[0]*B[0]+t.shape[1]]=t
L=list(itertools.product(range(-(-D[0]//B[0])),sorted({y//B[1] for y in Y}),range(-(-D[2]//B[2])))); print(len(L),'Blöcke')
with ThreadPoolExecutor(32) as p: list(p.map(e,L))
for y,o in Y.items(): np.save('e2-%d.npy'%(y//2),o); print(y//2,o.mean(),flush=True)
