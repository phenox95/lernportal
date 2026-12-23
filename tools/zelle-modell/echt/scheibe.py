# eine Schnittebene in feiner Stufe (16 nm)
import sys,lade,json,numpy as np,struct,gzip,itertools
from concurrent.futures import ThreadPoolExecutor
def s(d,y,st='s2',ziel='x'):
    b=f"{d}/{d}.n5/em/fibsem-uint16/{st}/"; a=json.loads(lade.hol(b+"attributes.json")); D,B=a["dimensions"],a["blockSize"]
    o=np.zeros((D[2],D[0]),'u2')
    def e(i):
        r=lade.hol(f"{b}{i[0]}/{y//B[1]}/{i[1]}")
        if r is None:return
        q=struct.unpack(">3I",r[4:16]); v=np.frombuffer(gzip.decompress(r[16:]),'>u2').reshape(q[::-1])[:,y%B[1]]
        v=v[:D[2]-i[1]*B[2],:D[0]-i[0]*B[0]]
        o[i[1]*B[2]:i[1]*B[2]+v.shape[0],i[0]*B[0]:i[0]*B[0]+v.shape[1]]=v
    with ThreadPoolExecutor(24) as p: list(p.map(e,itertools.product(range(-(-D[0]//B[0])),range(-(-D[2]//B[2])))))
    np.save(ziel,o); print(o.shape)
if __name__=='__main__': s(sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4])
