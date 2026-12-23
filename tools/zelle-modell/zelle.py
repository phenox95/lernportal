"""Tier- oder Pflanzenzelle als Modell, an einer Ebene aufgeschnitten (Geometrie in form.py).
    python3 zelle.py ART SCHNITT(0-6) SAMPLES BREITE AUSGABE"""
import sys
ART,NR=sys.argv[1],int(sys.argv[2]); sys.argv=[sys.argv[0]]+sys.argv[3:]

import bpy, sys, bmesh, math, numpy as np
from mathutils import Vector
S,B,AUS=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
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
def glas(name,farbe,ior,rau=.0):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear()
    g=n.new('ShaderNodeBsdfGlass'); g.inputs['Color'].default_value=(*farbe,1); g.inputs['IOR'].default_value=ior; g.inputs['Roughness'].default_value=rau
    t=n.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(*farbe,1); lp=n.new('ShaderNodeLightPath'); mx=n.new('ShaderNodeMixShader'); o=n.new('ShaderNodeOutputMaterial')
    l.new(lp.outputs['Is Shadow Ray'],mx.inputs[0]); l.new(g.outputs[0],mx.inputs[1]); l.new(t.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],o.inputs[0]); return m
sys.path.insert(0,'.'); from form import *
Z=Zelle(ART); C=SCHNITTE[NR]; PFL=ART=='pflanze'
def kugelnetz(n=200,m=120):
    a,b=np.meshgrid(np.linspace(0,2*PI,n,endpoint=False),np.linspace(0,PI,m)[1:-1]); u=np.stack([np.sin(b)*np.cos(a),np.sin(b)*np.sin(a),np.cos(b)],-1).reshape(-1,3); u=np.concatenate([u,[[0,0,1],[0,0,-1]]]); k=m-2; f=[]
    for j in range(k-1):
        for i in range(n): f.append((j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n))
    for i in range(n): f.append((k*n,i,(i+1)%n)); f.append((k*n+1,(k-1)*n+(i+1)%n,(k-1)*n+i))
    return u,f
U,FL=kugelnetz()
def schale(name,flaechen,mats,vor=0.,c=C,deckel=True):
    """Hohlkörper aus Hüllflächen (außen, innen ...), bei y=c abgeschnitten, Schnittfläche als eigenes Material (letztes)"""
    bm=bmesh.new()
    for k,(P,umk) in enumerate(flaechen):
        vs=[bm.verts.new(p) for p in P]
        for f in FL: q=bm.faces.new([vs[i] for i in (f[::-1] if umk else f)]); q.smooth=True; q.material_index=k
    if c>-1.5:
        g=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,c+vor,0),plane_no=(0,-1,0),clear_outer=True)
        ka=[x for x in g['geom_cut'] if isinstance(x,bmesh.types.BMEdge)]
        if deckel and ka:
            t=bmesh.ops.triangle_fill(bm,edges=ka,use_beauty=True,use_dissolve=False)
            for x in t['geom']:
                if isinstance(x,bmesh.types.BMFace): x.material_index=len(mats)-1; x.smooth=False
                    
    me=bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for m in mats: me.materials.append(m)
    o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); return o
def stoff(name,f1,f2,sk,rau_=.7,bst=.35,bd=.02,sss=.12,srad=(.6,.35,.2),bsk=None):
    m,n,l,b=mat(name,f1,rau_,sss,srad,spec=.28); o=ort(n); faerben(n,l,b,rausch(n,l,o,sk,8),f1,f2,.38,.62); beule(n,l,b,rausch(n,l,o,bsk or sk*3,8),bst,bd); return m
def koernig(name,f1,f2,punkt,sk=9,vsk=26,gr=.22):           # Zellplasma: feinkörnige Masse mit Pünktchen
    m,n,l,b=mat(name,f1,.75,.15,(.6,.4,.3),spec=.25); o=ort(n); r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.36; r.color_ramp.elements[1].position=.64; r.color_ramp.elements[0].color=(*f1,1); r.color_ramp.elements[1].color=(*f2,1); l.new(rausch(n,l,o,sk,10),r.inputs[0])
    v=n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=vsk; v.inputs['Randomness'].default_value=1; l.new(o,v.inputs['Vector']); k=n.new('ShaderNodeValToRGB'); k.color_ramp.elements[0].position=gr*.7; k.color_ramp.elements[1].position=gr; k.color_ramp.elements[0].color=(1,1,1,1); k.color_ramp.elements[1].color=(0,0,0,1); l.new(v.outputs['Distance'],k.inputs[0])
    mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; ma=n.new('ShaderNodeMath'); ma.operation='MULTIPLY'; ma.inputs[1].default_value=.55; l.new(k.outputs[0],ma.inputs[0]); l.new(ma.outputs[0],mx.inputs[0]); l.new(r.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(*punkt,1); l.new(mx.outputs[2],b.inputs['Base Color'])
    ad=n.new('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; l.new(k.outputs[0],ad.inputs[0]); ad.inputs[1].default_value=.5; l.new(rausch(n,l,o,22,8),ad.inputs[2]); beule(n,l,b,ad.outputs[0],.55,.022); return m
WA=stoff('WandAussen',(.30,.42,.16),(.42,.50,.22),3.2,.8,.5,.03,bsk=26); WS=stoff('WandSchnitt',(.26,.38,.09),(.40,.50,.17),14,.8,.6,.02,bsk=40)
MA=stoff('MembranAussen',(.62,.30,.24),(.74,.42,.33),2.6,.6,.45,.03,.25,bsk=15); MS=stoff('MembranSchnitt',(.52,.12,.12),(.62,.18,.16),10,.6)
PL=koernig('Plasma',(.60,.43,.24),(.76,.60,.38),(.36,.20,.10)) if not PFL else koernig('Plasma',(.50,.52,.25),(.67,.67,.38),(.26,.28,.08)); VI=stoff('Vakuole',(.22,.46,.62),(.36,.60,.72),1.6,.45,.25,.03,.3,(.3,.5,.6),7)
KA=stoff('KernHuelle',(.30,.17,.38),(.42,.27,.48),7,.6,.5,.02,.2,bsk=30); KS=koernig('KernSchnitt',(.30,.16,.40),(.44,.28,.52),(.22,.09,.30),7,17,.30); NU=koernig('Nukleolus',(.20,.07,.26),(.30,.13,.36),(.12,.03,.16),12,40)
CH=[stoff('Chl%d'%i,f,g,9,.6,.9,.03,.15,(.2,.5,.1),30) for i,(f,g) in enumerate([((.06,.20,.035),(.13,.32,.06)),((.09,.25,.04),(.17,.37,.08)),((.045,.17,.04),(.10,.28,.06))])]
MI=[stoff('Mit%d'%i,f,g,10,.55,.6,.02,.2,bsk=40) for i,(f,g) in enumerate([((.62,.24,.07),(.78,.38,.13)),((.55,.18,.06),(.72,.31,.10))])]
d0=.0
if PFL: schale('Wand',[(Z.rand(U,0),False),(Z.rand(U,.085),True)],[WA,WS,WS]); d0=.085
schale('Membran',[(Z.rand(U,d0+.002),False),(Z.rand(U,d0+.03 if PFL else .042),True)],[MA,MS,MS],-.004); d1=d0+.032 if PFL else .044
inn=[(Z.rand(U,d1),False)]+([(Z.vakrand(U),True)] if PFL else []); schale('Plasma',inn,[PL]+([VI] if PFL else [])+[PL],.055)
if PFL:                                                     # Haut der Vakuole als dünner Saum
    HA=stoff('Tonoplast',(.20,.40,.52),(.28,.50,.62),9,.5); c0=Z.vak[0]; Pa=Z.vakrand(U); schale('Tono',[(Pa,False),(c0+(Pa-c0)*.978,True)],[VI,VI,HA],.03)
def koerper(me_f,ort_,B,gr,m,name):
    P=me_f(U)*gr; return P@B+ort_
def geschnitten(name,P,mats,vor):                           # Körper, den die Ebene trifft, bekommt eine Schnittfläche
    lo,hi=P[:,1].min(),P[:,1].max()
    if hi<C+.02: return
    schale(name,[(P,False)],mats,vor,C if lo<C else -2.)
k0,kg=Z.kern; r_=lambda s,st: (lambda u: u*wellen(u,s,st)[:,None])
geschnitten('Kern',r_(1.7,.03)(U)*kg+k0,[KA,KS],.012); n0=k0+np.array([.10,.02,.07])*(1 if not PFL else .7); geschnitten('Nuk',r_(.4,.05)(U)*(.135 if not PFL else .10)+n0,[NU,NU],.004)
sicht=lambda p,r: p[1]>C-.15*r or C<-1.5                     # Organellen bleiben ganz und ragen aus der Schnittfläche heraus
for i,(p,g,ax,w) in enumerate(Z.chl):
    if sicht(p,g[0]): koe=r_(i*1.3,.05)(U); koe=koe*g; schale('Chl',[(koe@drehung(ax,w)+p,False)],[CH[i%3]],0,-2.)
for i,(p,g,ax,w) in enumerate(Z.mit):
    if sicht(p,g[1]):
        u=U.copy(); koe=r_(i*2.1,.05)(u)*np.array([g[1],g[2],g[0]]); koe*= (1+.05*np.sin(koe[:,2:3]*95))*np.array([1,1,0])+np.array([0,0,1]); koe[:,0]+=.35*koe[:,2]**2/g[0]*(1 if i%2 else -1); schale('Mit',[(koe@drehung(ax,w)+p,False)],[MI[i%2]],0,-2.)
KO=[stoff('Korn%d'%i,f,g,12,.6,sss=.2) for i,(f,g) in enumerate([((.62,.42,.22),(.74,.55,.32)),((.44,.24,.12),(.56,.34,.18)),((.56,.60,.26),(.68,.70,.36))])]      # Bläschen und Körnchen im Plasma
rk=np.random.default_rng(2); u8,f8=kugelnetz(18,12); V_=[[],[],[]]; F_=[[],[],[]]
if C>-1.5:
    for q in Z.koerner:
        for y in (q[1],):
            p=np.array([q[0],C+.055+rk.uniform(-.012,.012),q[2]]); ra=rk.uniform(.009,.025)*(1 if rk.random()<.85 else 1.6)
            if Z.innen(p,d1+.05)>-ra/Z.h.min() or (PFL and Z.vakuole(p)<ra*1.6) or np.linalg.norm((p-k0)/(kg+ra))<1: continue
            i=int(rk.integers(2)) if not PFL else int(rk.choice([0,1,2])); n0_=len(V_[i]); V_[i]+=[tuple(p+w*ra) for w in u8]; F_[i]+=[tuple(n0_+j for j in f) for f in f8]
    for i in range(3):
        if V_[i]: netz('Korn',V_[i],F_[i],[KO[i]])
bg,n,l,b=mat('Grund',(.60,.61,.56),.95,spec=.05); zb=float(Z.rand(U,0)[:,2].min()); netz('Boden',[(-60,-40,zb),(60,-40,zb),(60,60,zb),(-60,60,zb)],[(0,1,2,3)],[bg])
wo=bpy.data.worlds.new('W'); sc.world=wo; wo.use_nodes=True; n=wo.node_tree.nodes; l=wo.node_tree.links; e=n.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load('/tmp/w/auge/studio.hdr'); g=n.get('Background') or n.new('ShaderNodeBackground'); l.new(e.outputs[0],g.inputs[0]); g.inputs[1].default_value=.55
if not n.get('World Output'): wout=n.new('ShaderNodeOutputWorld'); l.new(g.outputs[0],wout.inputs[0])
def licht(o_,ziel,gr,en,farbe=(1,1,1)):
    d=bpy.data.lights.new('L','AREA'); d.size=gr; d.energy=en; d.color=farbe; o=bpy.data.objects.new('L',d); sc.collection.objects.link(o); o.location=o_; o.rotation_euler=(Vector(ziel)-Vector(o_)).to_track_quat('-Z','Y').to_euler()
licht((-4.5,-5.5,5.5),(0,0,0),1.3,360,(1,.955,.88)); licht((4.5,-6,1.5),(0,0,0),3.5,120,(.93,.96,1))
ca=bpy.data.cameras.new('K'); k=bpy.data.objects.new('K',ca); sc.collection.objects.link(k); sc.camera=k
ziel=Vector((.0,-.1,-.06)); k.location=ziel+Vector((2.1,-8.6,3.0)); k.rotation_euler=(ziel-k.location).to_track_quat('-Z','Y').to_euler(); ca.lens=70
sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=S; c.use_adaptive_sampling=True; c.adaptive_threshold=.012; c.use_denoising=True; c.denoising_prefilter='ACCURATE'; c.max_bounces=8; c.transparent_max_bounces=12; c.sample_clamp_indirect=6
sc.render.resolution_x=B; sc.render.resolution_y=B*9//16; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=-.05
sc.render.image_settings.file_format='PNG'; sc.render.filepath=AUS; bpy.ops.render.render(write_still=True)
from bpy_extras.object_utils import world_to_camera_view as wk
bpy.context.view_layer.update()
def pro(p): q=wk(sc,k,Vector(p)); return round(q.x*100,1),round(100-q.y*100,1)
y=max(C,-1); print('KERN',pro((k0[0]-.15,y,k0[2]-.1)),'NUK',pro((n0[0],y,n0[2])),'PLASMA',pro((-.85 if not PFL else 1.1,y,-.55 if not PFL else -.93)),'VAK',pro((.3,Z.vak[0][1]+.5,-.1)) if PFL else ''); print('RAND',[pro(Z.rand(np.array([[math.cos(a),y/1.2,math.sin(a)]])/np.linalg.norm([1,y/1.2]),.03)[0]) for a in (0,.6,2.6,3.6,4.4)])
print('CHL',[pro(p) for p,g,_,_ in Z.chl if C-.03<p[1]<C+.10]); print('MIT',[pro(p) for p,g,_,_ in Z.mit if C-.03<p[1]<C+.10])
