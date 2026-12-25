import numpy as np
from feld import weich
def st(p,a,b): return weich((p-a)/(b-a))
def takt(p):
    """Herzschlag, p von 0 bis 1: Vorhoefe, dann Kammern, dann Pause"""
    p=p%1; A=st(p,.0,.11)*(1-st(p,.13,.25)); ZU=st(p,.15,.20)*(1-st(p,.60,.67)); TA=st(p,.225,.275)*(1-st(p,.53,.58)); K=.12*st(p,.17,.23)+.88*st(p,.23,.46); K*=1-st(p,.55,.74); return A,K,ZU,TA
N=192
def liste():
    L=[]
    for i in range(N):
        t=takt(i/N)
        if not L or i==0: L.append((i,t)); continue
        if max(abs(np.array(t)-L[-1][1]))>.001 and (i-L[-1][0]>=2): L.append((i,t))
    return L
if __name__=='__main__':
    L=liste(); print(len(L),[i for i,_ in L][-3:])
