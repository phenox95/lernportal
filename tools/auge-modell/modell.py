"""Halbes Auge, waagerechter Schnitt. Aufruf: python3 modell.py SAMPLES BREITE AUSGABE [NAH AUSSCHNITT]
NAH 0 bis 1: 0 = Blick in die Ferne, 1 = Blick auf ein Buch (Ziliarmuskel angespannt, Linse runder, Pupille enger).
AUSSCHNITT x0,x1,y0,y1 (Anteile, y von unten): nur dieser Teil wird gerechnet."""
import bpy, sys, math, numpy as np
from mathutils import Vector
S,B,AUS=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
NAH=float(sys.argv[4]) if len(sys.argv)>4 else 0; TEIL=[float(q) for q in sys.argv[5].split(',')] if len(sys.argv)>5 else None
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; rng=np.random.default_rng(3); PI=math.pi
def netz(name,v,f,mats,mi=None,weich=True):
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.update()
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set('use_smooth',[bool(weich)]*len(f) if mi is None else [k==0 for k in mi])
    if mi is not None: me.polygons.foreach_set('material_index',mi)
    o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); return o
def dreh(name,prof,mats,n=256,stoer=None,phi=(0,PI),deckel=True):
    """geschlossenes Profil (x,r) um die x-Achse, Deckel in der Schnittebene (Material 1)"""
    P=np.array(prof); k=len(P); ph=np.linspace(phi[0],phi[1],n+1); v=[]
    for p in ph:
        for i,(x,r) in enumerate(P):
            if stoer: x,r=stoer(i,x,r,p)
            v.append((x,r*math.sin(p),r*math.cos(p)))
    f=[(a*k+i,a*k+(i+1)%k,(a+1)*k+(i+1)%k,(a+1)*k+i) for a in range(n) for i in range(k)]; mi=[0]*len(f)
    if deckel: f+=[tuple(range(k)),tuple(n*k+i for i in range(k))[::-1]]; mi+=[len(mats)-1]*2
    o=netz(name,v,f,mats,mi); o.data.validate()
    import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
def bogen(R,a,b,n=90,cx=0):  # Winkel von der Vorderseite (-x) aus, Grad
    return [(cx-R*math.cos(t),R*math.sin(t)) for t in np.radians(np.linspace(a,b,n))]
# ---------- Materialien
def mat(name,farbe,rau=.4,sss=0,srad=(1,.35,.2),coat=0,spec=.5):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n.get('Principled BSDF')
    if b is None:
        n.clear(); b=n.new('ShaderNodeBsdfPrincipled'); o=n.new('ShaderNodeOutputMaterial'); l.new(b.outputs[0],o.inputs[0])
    b.inputs['Base Color'].default_value=(*farbe,1); b.inputs['Roughness'].default_value=rau; b.inputs['Subsurface Weight'].default_value=sss
    b.inputs['Subsurface Radius'].default_value=srad; b.inputs['Subsurface Scale'].default_value=.05; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.2
    b.inputs['Specular IOR Level'].default_value=spec; return m,n,l,b
def rausch(n,l,vek,skala,det=6): 
    z=n.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=skala; z.inputs['Detail'].default_value=det
    if vek is not None: l.new(vek,z.inputs['Vector'])
    return z.outputs['Fac']
def faerben(n,l,b,fac,c1,c2,a=.35,e=.65):
    r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=a; r.color_ramp.elements[1].position=e
    r.color_ramp.elements[0].color=(*c1,1); r.color_ramp.elements[1].color=(*c2,1); l.new(fac,r.inputs[0]); l.new(r.outputs[0],b.inputs['Base Color'])
def beule(n,l,b,fac,st,d):
    q=n.new('ShaderNodeBump'); q.inputs['Strength'].default_value=st; q.inputs['Distance'].default_value=d; l.new(fac,q.inputs['Height']); l.new(q.outputs[0],b.inputs['Normal']); return q
def ort(n): return n.new('ShaderNodeNewGeometry').outputs['Position']
def schicht(n,l,fr=70,fa=5):
    """Vektor, der Rauschen entlang der Augenwand streckt (Faserlagen im Schnitt)"""
    p=ort(n); le=n.new('ShaderNodeVectorMath'); le.operation='LENGTH'; l.new(p,le.inputs[0]); s=n.new('ShaderNodeSeparateXYZ'); l.new(p,s.inputs[0])
    at=n.new('ShaderNodeMath'); at.operation='ARCTAN2'; l.new(s.outputs[2],at.inputs[0]); l.new(s.outputs[0],at.inputs[1])
    mu=n.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=fr; l.new(le.outputs['Value'],mu.inputs[0])
    ma=n.new('ShaderNodeMath'); ma.operation='MULTIPLY'; ma.inputs[1].default_value=fa; l.new(at.outputs[0],ma.inputs[0])
    c=n.new('ShaderNodeCombineXYZ'); l.new(mu.outputs[0],c.inputs[0]); l.new(ma.outputs[0],c.inputs[1]); l.new(s.outputs[1],c.inputs[2]); return c.outputs[0]
sk,n,l,b=mat('Lederhaut',(.86,.80,.70),.38,.35,coat=.25); faerben(n,l,b,rausch(n,l,ort(n),5),(.72,.62,.52),(.86,.80,.70)); beule(n,l,b,rausch(n,l,ort(n),38),.25,.01)
skS,n,l,b=mat('LederhautSchnitt',(.9,.84,.72),.42,.4,coat=.35); f=rausch(n,l,schicht(n,l),1.0,8); faerben(n,l,b,f,(.62,.49,.36),(.92,.85,.73),.3,.62); beule(n,l,b,f,.55,.012)
ch,n,l,b=mat('Aderhaut',(.20,.03,.025),.35,.2,coat=.4)
chS,n,l,b=mat('AderhautSchnitt',(.25,.03,.03),.35,.2,coat=.5); f=rausch(n,l,schicht(n,l,90,16),1.0,4); faerben(n,l,b,f,(.10,.012,.012),(.42,.05,.04),.35,.65); beule(n,l,b,f,.6,.01)
re,n,l,b=mat('Netzhaut',(.8,.4,.25),.5,.25,(1,.4,.25),coat=.22); t=n.new('ShaderNodeTexImage'); t.image=bpy.data.images.load('/tmp/auge/fundus.png'); l.new(t.outputs[0],b.inputs['Base Color'])
h=n.new('ShaderNodeTexImage'); h.image=bpy.data.images.load('/tmp/auge/fundus-h.png'); h.image.colorspace_settings.name='Non-Color'; q=beule(n,l,b,h.outputs[0],.5,.012)
reS,n,l,b=mat('NetzhautSchnitt',(.93,.62,.42),.35,.4,coat=.5); f=rausch(n,l,schicht(n,l,160,9),1.0,4); faerben(n,l,b,f,(.80,.40,.24),(.98,.74,.52),.35,.62)
nv,n,l,b=mat('NervHuelle',(.85,.77,.64),.4,.4,coat=.3); beule(n,l,b,rausch(n,l,ort(n),30),.4,.012)
nvS,n,l,b=mat('NervSchnitt',(.92,.78,.52),.42,.4,coat=.35)
nvS_n=(n,l,b)
mu,n,l,b=mat('Muskel',(.5,.09,.07),.4,.3,coat=.3); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.6,60,60); l.new(ort(n),mp.inputs[0]); f=rausch(n,l,mp.outputs[0],1.0,6); faerben(n,l,b,f,(.26,.03,.03),(.68,.20,.15),.3,.68); beule(n,l,b,f,.8,.02)
zi,n,l,b=mat('Ziliar',(.1,.05,.04),.38,.2,coat=.4); f=rausch(n,l,ort(n),45); faerben(n,l,b,f,(.045,.018,.014),(.20,.095,.07)); beule(n,l,b,f,.5,.01)
ziS,n,l,b=mat('ZiliarSchnitt',(.62,.24,.17),.4,.4,coat=.4); f=rausch(n,l,schicht(n,l,46,7),1.0,8); faerben(n,l,b,f,(.46,.13,.10),(.80,.42,.32),.35,.65); beule(n,l,b,f,.6,.012)
fa,n,l,b=mat('Faser',(.93,.90,.84),.3,.3); b.inputs['Alpha'].default_value=.8
def glas(name,farbe,ior,rau=.0):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear()
    g=n.new('ShaderNodeBsdfGlass'); g.inputs['Color'].default_value=(*farbe,1); g.inputs['IOR'].default_value=ior; g.inputs['Roughness'].default_value=rau
    t=n.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(*farbe,1); lp=n.new('ShaderNodeLightPath'); mx=n.new('ShaderNodeMixShader'); o=n.new('ShaderNodeOutputMaterial')
    l.new(lp.outputs['Is Shadow Ray'],mx.inputs[0]); l.new(g.outputs[0],mx.inputs[1]); l.new(t.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],o.inputs[0]); return m
hh=glas('Hornhaut',(.95,.975,.985),1.22); li=glas('Linse',(1,.965,.86),1.16)
hhS,n,l,b=mat('HornhautSchnitt',(.80,.87,.90),.25,.5,(.6,.7,.8),coat=.6); b.inputs['Alpha'].default_value=.72
# ---------- Augapfel
LIM=28.9
dreh('Lederhaut',bogen(1.2,LIM,180,140)+bogen(1.11,180,LIM+3,140),[sk,skS])
dreh('Aderhaut',bogen(1.112,66,180,120)+bogen(1.072,180,66,120),[ch,chS])
o=dreh('Netzhaut',bogen(1.074,66,180,150)+bogen(1.036,180,67.5,150),[re,reS],n=300)
uv=o.data.uv_layers.new(name='UV'); V=np.array([v.co for v in o.data.vertices]); th=np.arccos(np.clip(V[:,0]/np.linalg.norm(V,axis=1),-1,1)); r=np.hypot(V[:,1],V[:,2])+1e-9; R=2.15
U=np.stack([.5+th*V[:,1]/r/R/2,.5+th*V[:,2]/r/R/2],1); idx=np.zeros(len(o.data.loops),int); o.data.loops.foreach_get('vertex_index',idx); uv.data.foreach_set('uv',U[idx].ravel())
c0=-1.05+math.sqrt(.8**2-.58**2); w=math.degrees(math.asin(.58/.8)); wi=math.degrees(math.asin(.57/.735))
dreh('Hornhaut',bogen(.80,0.01,w,60,c0)+bogen(.735,wi,.01,60,c0),[hh,hhS],n=200)
# Strahlenkörper mit Falten
zp=[(-.832,.66),(-.829,.62),(-.822,.59),(-.81,.572),(-.79,.560),(-.75,.565),(-.71,.585),(-.68,.625),(-.655,.70),(-.62,.785),(-.575,.865),(-.52,.935),(-.455,.985),(-.445,1.0)]
zp=[(x-.012*NAH*g,r-.062*NAH*g) for (x,r) in zp for g in [math.exp(-((x+.775)/.085)**2)]]; hinter=bogen(1.108,66,41.5,24); FA=72
def falte(i,x,r,p):
    if i<13:
        k=.5+.5*math.cos(p*FA+.5*math.sin(p*9)); s=math.exp(-((i-5)/3.6)**2); r+=.085*s*(1-k**.7)-.012*s*math.sin(p*23+i*.8); x+=.010*s*math.sin(p*31+i)
    return x,r
dreh('Strahlenkoerper',zp+hinter,[zi,ziS],n=1500,stoer=falte)
dreh('Fuellung',[(-.905,.655),(-.80,.655),(-.80,.775),(-.86,.71),(-.905,.66)],[ziS,ziS],phi=(.008,PI-.008))
# Linse und Haltefasern
lx=-.635+.012*NAH; lp=[]; LR=.425-.036*NAH; LV,LH=.235+.045*NAH,.185+.058*NAH
for t in np.linspace(0.0005,PI-.0005,110):
    d=LH if math.cos(t)>0 else LV; lp.append((lx-d*math.copysign(abs(math.cos(t))**.93,math.cos(t)),LR*math.sin(t)**.86))
P=np.array(lp); k=len(P); m=160; v=[(x,r*math.sin(a),r*math.cos(a)) for a in np.linspace(0,2*PI,m,endpoint=False) for x,r in P]
f=[(a*k+i,a*k+i+1,((a+1)%m)*k+i+1,((a+1)%m)*k+i) for a in range(m) for i in range(k-1)]; o=netz('Linse',v,f,[li])
cu=bpy.data.curves.new('Fasern','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.0017; cu.materials.append(fa)
for a in np.linspace(.01,PI-.01,210):
    for vorn in (0,1):
        a2=a+rng.normal(0,.012); x0=lx+(-.05 if vorn else .05)+rng.normal(0,.008); s=cu.splines.new('POLY'); s.points.add(5); r1=.575-.050*NAH+rng.normal(0,.008); x1=-.80+.07*(1-vorn)+rng.normal(0,.012)
        for i,q in enumerate(np.linspace(0,1,6)):
            r=LR-.013+(r1-LR+.013)*q; x=x0+(x1-x0)*q+(.006+.010*NAH)*math.sin(q*PI); ap=a+(a2-a)*q; s.points[i].co=(x,r*math.sin(ap),r*math.cos(ap),1)
o=bpy.data.objects.new('Fasern',cu); sc.collection.objects.link(o)
# ---------- Iris: echtes Relief
NP,NR=1500,260; ph=np.linspace(0,PI,NP+1); s=np.linspace(0,1,NR); 
def vr(u,fu,saat,w=None):
    g=np.random.default_rng(saat).random((fu+4,(w or 1)+4)); return g,fu
def rau(fu,fv,saat):
    from scipy.ndimage import map_coordinates
    g=np.random.default_rng(saat).random((fu+4,fv+4)); uu,vv=np.meshgrid(np.linspace(0,fu,NP+1),np.linspace(0,fv,NR),indexing='ij'); return map_coordinates(g,[uu+1+.0*vv,vv+1],order=3)
def rau_d(fu,fv,saat,dreh):
    from scipy.ndimage import map_coordinates
    g=np.random.default_rng(saat).random((fu+40,fv+4)); uu,vv=np.meshgrid(np.linspace(0,fu,NP+1),np.linspace(0,fv,NR),indexing='ij'); return map_coordinates(g,[np.clip(uu+15+dreh*fu/100,0,fu+38),vv+1],order=3)
wel=(rau(22,4,1)-.5)*2.2; fasern=np.clip(1-np.abs(rau_d(170,5,2,wel)-.5)*2,0,1); fein=np.clip(1-np.abs(rau_d(420,7,3,wel)-.5)*2,0,1); ss=np.broadcast_to(s,fasern.shape)
kr=.34+.05*(rau(26,1,4)-.5); krause=np.exp(-((ss-kr)/.045)**2); kry=np.clip(rau(46,5,5)-.60,0,1)*3*np.exp(-((ss-.45)/.16)**2)
furche=sum(np.exp(-((ss-c-.02*(rau(14,1,8+i)-.5))/.010)**2) for i,c in enumerate((.68,.78,.88)))
H=.020*fasern**1.6+.007*fein+.032*krause*(.6+.4*fasern)-.030*np.clip(kry,0,1)-.008*furche; H*=np.clip(ss/.05,0,1)*.8+.2
ri,ra=.205-.035*NAH,.672; rad=ri+(ra-ri)*s; X=-.872-.035*np.sin(ss*PI*.55)-H+.02
farb=np.array([.085,.20,.25])*(1-fasern[...,None])*.75+np.array([.36,.56,.58])*(fasern[...,None]**1.8)
gelb=np.exp(-((ss-.24)/.17)**2)[...,None]*(.55+.45*fasern[...,None]); farb=farb*(1-.72*gelb)+np.array([.50,.27,.075])*.72*gelb
farb*=(1-.72*np.clip(kry,0,1))[...,None]*(1-.62*np.clip((ss-.86)/.14,0,1)**1.5)[...,None]*(.82+.36*fein)[...,None]; farb*=np.clip(ss/.045,.06,1)[...,None]
v=np.stack([X,rad*np.sin(ph)[:,None],rad*np.cos(ph)[:,None]],-1).reshape(-1,3); hv=v.copy(); hv[:,0]=(-.840+.012*(rau(60,9,31)-.5)+.007*np.sin(ss*18)*(1-ss)).ravel()
nn=len(v); q=np.arange(NP)[:,None]*NR+np.arange(NR-1)[None]; F=np.stack([q,q+1,q+NR+1,q+NR],-1).reshape(-1,4); F2=F[:,::-1]+nn
def saum(a): return np.stack([a[:-1],a[1:],a[1:]+nn,a[:-1]+nn],-1)
F=np.concatenate([F,F2,saum(np.arange(NP+1)*NR),saum(np.arange(NR)),saum(np.arange(NR)+NP*NR)]); MI=[0]*(len(F)-2*NR+2)+[1]*(2*NR-2)
irS,n,l,b=mat('IrisSchnitt',(.4,.22,.15),.45,.35,coat=.3); f=rausch(n,l,ort(n),85,8); faerben(n,l,b,f,(.16,.07,.05),(.62,.38,.28),.34,.66); beule(n,l,b,f,.6,.008)
ir,n,l,b=mat('Iris',(.3,.4,.4),.42,.12,coat=.25); at=n.new('ShaderNodeAttribute'); at.attribute_name='Farbe'; l.new(at.outputs['Color'],b.inputs['Base Color'])
o=netz('Iris',np.concatenate([v,hv]).tolist(),F.tolist(),[ir,irS],MI); col=o.data.color_attributes.new('Farbe','FLOAT_COLOR','POINT')
C=np.concatenate([farb.reshape(-1,3),np.full((nn,3),(.05,.025,.02))]); col.data.foreach_set('color',np.concatenate([C,np.ones((2*nn,1))],1).ravel().astype('f'))
# ---------- Sehnerv (halb, Schnittfläche knapp vor der Augenwand)
A=math.radians(17); 
def nerv(name,r0,ma,ta,y0,von,bis,flach=0):
    n_,m_=60,48; v=[];
    for i in range(n_+1):
        q=i/n_; L=von+(bis-von)*q; a=A+.16*max(0,L-1.2); cx=math.cos(A)*L; cz=-math.sin(A)*L-.10*max(0,L-1.2)**2; tx,tz=math.cos(a),-math.sin(a); nx,nz=-tz,tx
        r=r0*(1+.22*math.exp(-((L-1.2)/.09)**2)) if L>1.1 else r0*(.80+.42*(max(0,L-1.03)/.07))
        for j in range(m_+1):
            t=PI*j/m_; k=r*(1+.03*math.sin(7*t+L*9)*(1 if L>1.2 else 0)); v.append((cx+nx*k*math.cos(t),y0+k*math.sin(t),cz+nz*k*math.cos(t)))
    k=m_+1; f=[(i*k+j,i*k+j+1,(i+1)*k+j+1,(i+1)*k+j) for i in range(n_) for j in range(m_)]; mi=[0]*len(f)
    f+=[(i*k,i*k+m_,(i+1)*k+m_,(i+1)*k) for i in range(n_)]; mi+=[1]*n_
    f+=[tuple(range(k)),tuple(n_*k+j for j in range(k))]; mi+=[1,1]
    o=netz(name,v,f,[ma,ta],mi); import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o
n,l,b=nvS_n; mp=n.new('ShaderNodeMapping'); mp.vector_type='TEXTURE'; mp.inputs['Rotation'].default_value=(0,A*1.12,0); mp.inputs['Scale'].default_value=(1/2.2,1/40,1/62); l.new(ort(n),mp.inputs[0]); f=rausch(n,l,mp.outputs[0],1.0,7); faerben(n,l,b,f,(.62,.40,.20),(.98,.88,.66),.32,.62); beule(n,l,b,f,.7,.014)
nerv('Nervenhuelle',.195,nv,skS,-.003,1.17,1.98); nerv('Nerv',.150,nvS,nvS,-.010,1.042,2.04)
# ---------- Augenmuskeln
for sg in (1,-1):
    pts=[(-.52,1.19),(-.38,1.215),(-.15,1.25),(.10,1.262),(.35,1.255),(.62,1.215),(.9,1.18),(1.2,1.08),(1.5,.98)]; K=40; prof=np.array(pts); tt=np.linspace(0,len(pts)-1,90); from scipy.interpolate import CubicSpline
    cs=CubicSpline(range(len(pts)),prof); v=[]
    for i,t in enumerate(tt):
        x,z=cs(t); dx,dz=cs(t,1); L=math.hypot(dx,dz); nx,nz=-dz/L,dx/L; q=i/89; D=.006+.074*min(1,q*2.6)*(1-.15*q); W=.40
        for j in range(K):
            a=PI*j/(K-1); yy=W*math.sin(a)**.75; zz=D*math.cos(a)*(1+.10*math.sin(j*2.1+q*3)); v.append((x+nx*zz,yy-.002,sg*(z+nz*zz)))
    f=[(i*K+j,i*K+j+1,(i+1)*K+j+1,(i+1)*K+j) for i in range(89) for j in range(K-1)]+[(i*K,i*K+K-1,(i+1)*K+K-1,(i+1)*K) for i in range(89)]+[tuple(89*K+j for j in range(K)),tuple(range(K))]
    o=netz('Muskel',v,f,[mu]); import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free()
# ---------- Buehne
bg,n,l,b=mat('Grund',(.55,.60,.52),.9,0,spec=.1)
v=[];Q=[(-14,-9),(-14,2.2)]; 
o=netz('Wand',[(-30,2.6,-20),(30,2.6,-20),(30,2.6,20),(-30,2.6,20)],[(0,1,2,3)],[bg])
bg.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(.93,.93,.86,1); bg.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=0
wo=bpy.data.worlds.new('W'); sc.world=wo; wo.use_nodes=True; n=wo.node_tree.nodes; l=wo.node_tree.links; e=n.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load('/tmp/auge/studio.hdr'); g=n.get('Background') or n.new('ShaderNodeBackground'); l.new(e.outputs[0],g.inputs[0]); g.inputs[1].default_value=.55
if not n.get('World Output'): wout=n.new('ShaderNodeOutputWorld'); l.new(g.outputs[0],wout.inputs[0])
def licht(ort_,ziel,gr,en,farbe=(1,1,1)):
    d=bpy.data.lights.new('L','AREA'); d.size=gr; d.energy=en; d.color=farbe; o=bpy.data.objects.new('L',d); sc.collection.objects.link(o); o.location=ort_; o.rotation_euler=(Vector(ziel)-Vector(ort_)).to_track_quat('-Z','Y').to_euler()
licht((-3.6,-4.2,4.2),(0,.3,0),1.5,330,(1,.965,.91)); licht((4.5,-3.5,.5),(0,.4,0),3,70,(.88,.94,1)); 
ca=bpy.data.cameras.new('K'); k=bpy.data.objects.new('K',ca); sc.collection.objects.link(k); sc.camera=k
ziel=Vector((.32,.2,-.06)); k.location=ziel+Vector((-4.6,-8.0,1.75)); k.rotation_euler=(ziel-k.location).to_track_quat('-Z','Y').to_euler(); ca.lens=66
ca.dof.use_dof=True; ca.dof.focus_distance=9.25; ca.dof.aperture_fstop=1.1
sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=S; c.use_adaptive_sampling=True; c.adaptive_threshold=.012; c.use_denoising=True; c.denoising_prefilter='ACCURATE'; c.max_bounces=12; c.transmission_bounces=10; c.transparent_max_bounces=16; c.sample_clamp_indirect=6
sc.render.resolution_x=B; sc.render.resolution_y=B*9//16; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.12
if TEIL: sc.render.use_border=True; sc.render.use_crop_to_border=False; sc.render.border_min_x,sc.render.border_max_x,sc.render.border_min_y,sc.render.border_max_y=TEIL
sc.render.image_settings.file_format='PNG'; sc.render.filepath=AUS; bpy.ops.render.render(write_still=True)
