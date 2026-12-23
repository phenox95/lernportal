import sys,json
s=open('hb.py').read().split("if __name__=='__main__'")[0]; sys.argv=['hb.py','x','0','1','1','1440']; exec(s)
i0,i1=g[0],g[1]
def pj(c,f): br=math.exp(float(KB(f))); D=br*1.9; q=D/(D+c[2]-60)/br; return (.5+c[0]*q)*100,(.5-c[1]*q*1.6)*100
def pose(i,f):
    t=f/24; e=min(1,max(0,(f-(tb[i]-30))/30)); e=e*e*(3-2*e); zit=(np.sin(ph+t*2.2*om)*np.array([13,13,9])+np.sin(ph[:,::-1]*2+t*.9*om)*np.array([20,20,10]))[i]*(.35 if p0[i] else 1)
    p=(start[i]+zit)*(1-e)+slot[i]*e; qa,qb=(Rt.from_rotvec(dre[i]*t)*Q0[i]).as_quat(),Rt.from_matrix(SR[i]).as_quat(); qb=qb*np.sign((qa*qb).sum()); return p,Rt.from_quat(qa*(1-e)+qb*e).as_matrix()
def o2(i,h,f):
    p,R_=pose(i,f); q=MO[mol[i]][2][h]; ab=8+42*((i*7+h*11)%13)/13; u=max(0,(f-ab)/24); ri=R_@(q/np.linalg.norm(q)); c=p+ri*(31+70*u*u/(1+.5*u)); return c+np.sin(ph[i]+u*5)*6*u,ab
for i in(i0,i1):
    print(i,[tuple(np.round(pj(pose(i,f)[0],f),1)) for f in(0,24,60,90)])
    for h in range(4): print(' ',h,round(o2(i,h,0)[1]),[tuple(np.round(pj(o2(i,h,f)[0],f),0))+(round(o2(i,h,f)[0][2]),) for f in(10,24,40,60)])
R={}
R['hb']=[(f/24,)+pj(pose(i0,f)[0],f) for f in range(6,44,5)]
import pickle; 
def y(f): u=(f-24)/36; return 85-11.5*u,68.5-5.5*u
R={'Hämoglobin':[(f/24,)+pj(pose(i0,f)[0],f) for f in range(18,61,6)],'Sauerstoff':[(f/24,)+pj(o2(i0,2,f)[0],f) for f in range(10,43,4)],'Valin':[(f/24,)+y(f) for f in range(28,63,6)]}
A=np.load('sim.npy')
def au(f): u=min(1,max(0,f/85)); u=u*u*(3-2*u); return 2.55+2.45*u,5.0+4.7*u
def z(i,f): x,br=au(f); return ((A[f,i,0]*.01-x)/br+.5)*100,(.5-A[f,i,1]*.01/br*1.6)*100
R['rote Blutzelle']=[((235+f)/24,)+z(14,f) for f in range(24,51,5)]; R['Sichelzelle']=[((235+f)/24,)+z(14,f) for f in range(84,125,5)]; R['enge Stelle']=[((235+f)/24,)+z(21,f) for f in range(126,170,6)]
json.dump({k:[[float(q) for q in p] for p in v] for k,v in R.items()},open('namen.json','w'))
