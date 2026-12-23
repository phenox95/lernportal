# N5-Volumen von OpenOrganelle in grober Stufe laden: lade.py DATENSATZ PFAD STUFE ZIEL
import sys,gzip,zlib,json,struct,urllib.request as u,numpy as np,itertools
from concurrent.futures import ThreadPoolExecutor
S="https://janelia-cosem-datasets.s3.amazonaws.com/"
def hol(p):
    for _ in range(4):
        try: return u.urlopen(S+p,timeout=60).read()
        except u.HTTPError as e:
            if e.code in(403,404): return None
        except Exception: pass
    raise SystemExit("fehlt "+p)
def lade(d,pfad,st):
    b=f"{d}/{d}.n5/{pfad}/{st}/"; a=json.loads(hol(b+"attributes.json"))
    D,B=a["dimensions"],a["blockSize"]; t=np.dtype(a["dataType"]).newbyteorder(">")
    aus=np.zeros(D[::-1],a["dataType"])
    def eins(i):
        r=hol(b+"/".join(map(str,i)))
        if r is None: return
        m,n=struct.unpack(">HH",r[:4]); s=struct.unpack(">"+"I"*n,r[4:4+4*n]); o=4+4*n+(4 if m==1 else 0)
        z=r[o:]; z=gzip.decompress(z) if z[:2]==b"\x1f\x8b" else zlib.decompress(z)
        q=np.frombuffer(z,t).reshape(s[::-1]); x,y,w=[i[k]*B[k] for k in range(3)]
        q=q[:D[2]-w,:D[1]-y,:D[0]-x]; aus[w:w+q.shape[0],y:y+q.shape[1],x:x+q.shape[2]]=q
    with ThreadPoolExecutor(24) as p: list(p.map(eins,itertools.product(*[range(-(-D[k]//B[k])) for k in range(3)])))
    return aus
if __name__=="__main__":
    v=lade(*sys.argv[1:4]); np.save(sys.argv[4],v); print(sys.argv[2],v.shape,v.dtype,v.max())
