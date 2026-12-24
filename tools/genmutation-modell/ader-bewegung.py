# Bewegung der Blutzellen wie in genmutation.js, nur vorab gerechnet
import numpy as np,math
r=np.random.default_rng(11); n=44
halb=lambda x:212-142*math.exp(-((x-420)/105)**2)
Z=[dict(x=-90+i*32.,y=(r.random()-.5)*240,vx=0.,vy=0.,w=r.random()*6.28,vw=(r.random()-.5)*.5,s=r.random()*6.28,vs=(r.random()-.5)*.9,q=0.,tr=.5+r.random(),z=(r.random()-.5)*90,k=r.random()*6.28) for i in range(n)]
uhr=0; aus=[]
def schritt(dt,ist):
    global uhr; uhr+=dt
    for z in Z:
        z['q']+=max(-dt*.6,min(dt*.6,ist-z['q']))*z['tr']; z['q']=min(1,max(0,z['q'])); h=halb(z['x']); y=z['y']/h; q=52*(212/h)*(1-.75*y*y)*(1-.55*z['q'])
        if z['q']>.5: x=math.exp(-((z['x']-385)/62)**2); q*=1-x*(.92+.08*math.sin(uhr*.7+z['tr']*9))
        z['vx']+=(q-z['vx'])*dt*2.6; z['vy']+=r.normal()*7*math.sqrt(dt); z['vy']*=math.exp(-dt*1.4); l=36*(1-.10*z['q']); m=max(12,h-l)
        if abs(z['y'])>m: z['vy']-=(abs(z['y'])-m)*np.sign(z['y'])*9*dt
        z['x']+=z['vx']*dt; z['y']+=z['vy']*dt; z['w']+=(z['vw']*(1-.7*z['q'])-y*.25)*dt; z['s']+=z['vs']*(1-.7*z['q'])*dt
        if z['x']>1080:
            y=(r.random()-.5)*290
            if all((o['x']+100)**2+(o['y']-y)**2>74**2 for o in Z if o is not z): z['x']=-100.; z['y']=y; z['vx']=50
    for i in range(n):
        for j in range(i):
            a,b=Z[i],Z[j]; x,y,zz=a['x']-b['x'],a['y']-b['y'],(a['z']-b['z'])*.45; q=math.sqrt(x*x+y*y+zz*zz)+.1
            if q<74: q=(74-q)/q*5*dt; a['vx']+=x*q;a['vy']+=y*q;b['vx']-=x*q;b['vy']-=y*q; a['x']+=x*q*.1;a['y']+=y*q*.16;b['x']-=x*q*.1;b['y']-=y*q*.16
for k in range(1500): schritt(.03,0)
def w_(a,b,t): t=min(max((t-a)/(b-a),0),1); return t*t*(3-2*t)
for f in range(170):
    ist=w_(28,92,f)
    for _ in range(4): schritt(1/24/4*1.35,ist)
    aus.append([[z[k] for k in('x','y','z','w','s','q','k')] for z in Z])
np.save('sim.npy',np.array(aus)); a=np.array(aus); print(a[0,:,0].round(),a[-1,:,0].round(),a[-1,:,5].round(1))
