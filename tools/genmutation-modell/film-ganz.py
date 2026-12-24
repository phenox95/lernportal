from komp import *
import sys,os,glob
from concurrent.futures import ProcessPoolExecutor
P=Image.open('/tmp/w/gf/p/platte.png').convert('RGB'); os.makedirs('/tmp/w/gf/v',exist_ok=True)
def w(a,b,t): t=min(max((t-a)/(b-a),0),1); return t*t*(3-2*t)
def eins(n):
    f2=n-235
    if f2<0: b=Image.open(f'/tmp/w/gf/b/{n:04d}.png').convert('RGB')
    else:
        z=Image.open(f'/tmp/w/gf/z/{f2:04d}.png').convert('RGBA'); z.putalpha(z.getchannel('A').filter(ImageFilter.GaussianBlur(.7))); b=komp(f2,z,P,1440)
        if n<264: b=Image.blend(Image.open(f'/tmp/w/gf/b/{n:04d}.png').convert('RGB'),b,w(236,262,n))
    b.save(f'/tmp/w/gf/v/{n:04d}.png',compress_level=1)
if __name__=='__main__':
    with ProcessPoolExecutor(4) as e: list(e.map(eins,range(*map(int,sys.argv[1:3]))))
