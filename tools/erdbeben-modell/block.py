"""Japan als Block, vorne aufgeschnitten, aus echten Höhendaten. Aufruf: python3 block.py SAMPLES BREITE AUSGABE (vorher karte.py und wand.py)"""
import bpy, sys, math, numpy as np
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
sys.path.insert(0,'.')
from hoehe import feld
from scipy.ndimage import gaussian_filter
L0,B0=140.0,37.05; KM=(-470,430,-395,415); UE=.0095; XA,XE,YV,YH,ZB=-4.0,4.2,-1.78,4.05,-2.3; P=np.load('profil.npz')
def gitter(name,X,Y,Zz,U,V,m,weich=True):
    H,W=X.shape; me=bpy.data.meshes.new(name); me.vertices.add(H*W); me.vertices.foreach_set('co',np.stack([X,Y,Zz],-1).astype(np.float32).ravel())
    i=np.arange(H*W).reshape(H,W); q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4); n=len(q)
    me.loops.add(n*4); me.loops.foreach_set('vertex_index',q.ravel().astype(np.int32)); me.polygons.add(n); me.polygons.foreach_set('loop_start',np.arange(0,n*4,4,dtype=np.int32)); me.polygons.foreach_set('use_smooth',np.full(n,weich))
    uv=me.uv_layers.new(name='uv'); uv.data.foreach_set('uv',np.stack([U,V],-1).reshape(-1,2)[q.ravel()].astype(np.float32).ravel()); me.materials.append(m); me.update(); o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); return o
def bildmat(name,datei,rau_,b1,b2,sk):
    m,n,l,b=mat(name,(.5,.5,.5),rau_,spec=.25); t=n.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(__import__('os').path.abspath(datei)); t.interpolation='Cubic'; l.new(t.outputs[0],b.inputs['Base Color'])
    beule(n,l,b,rausch(n,l,ort(n),sk,8),b1,b2); return m
# Oberfläche
nx,ny=1640,1166; X,Y=np.meshgrid(np.linspace(XA,XE,nx),np.linspace(YV,YH,ny)); h=gaussian_filter(feld(X*100,Y*100,L0,B0).astype(float),1.1); Zz=np.where(h>0,h*.0082/100,h*UE/100)
gitter('Land',X,Y,Zz,(X*100-KM[0])/(KM[1]-KM[0]),(Y*100-KM[2])/(KM[3]-KM[2]),bildmat('Land','farbe.png',.9,.3,.008,60))
# Schnittflächen
def wand(name,a,datei,m0,quer):
    prof=np.interp(a,np.linspace(a[0],a[-1],len(quer)),quer); k=60; q=np.linspace(0,1,k)[:,None]; Zw=ZB+(prof[None]-ZB)*q; A=np.broadcast_to(a,Zw.shape); U=(A-a[0])/(a[-1]-a[0]); V=(Zw-ZB)/(.62-ZB)
    return (gitter(name,A,np.full_like(Zw,YV),Zw,U,V,m0) if name=='vorn' else gitter(name,np.full_like(Zw,XE),A,Zw,U,V,m0))
wand('vorn',X[0],'vorn.png',bildmat('vorn','vorn.png',.8,.35,.012,30),Zz[0]); wand('rechts',Y[:,-1],'rechts.png',bildmat('rechts','rechts.png',.8,.35,.012,30),Zz[:,-1])
# Meer: klare, leicht blaue Schicht mit Seitenflächen
wm=bpy.data.materials.new('Meer'); wm.use_nodes=True; n=wm.node_tree.nodes; l=wm.node_tree.links; n.clear(); o_=n.new('ShaderNodeOutputMaterial'); tr=n.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.80,.91,.94,1); gl=n.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.16; fr=n.new('ShaderNodeFresnel'); fr.inputs[0].default_value=1.33; mx=n.new('ShaderNodeMixShader')
bu=n.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.25; bu.inputs['Distance'].default_value=.01; l.new(rausch(n,l,ort(n),26,8),bu.inputs['Height']); l.new(bu.outputs[0],gl.inputs['Normal']); l.new(bu.outputs[0],fr.inputs['Normal'])
lp=n.new('ShaderNodeLightPath'); ma=n.new('ShaderNodeMath'); ma.operation='MULTIPLY'; l.new(fr.outputs[0],ma.inputs[0]); l.new(lp.outputs['Is Camera Ray'],ma.inputs[1]); l.new(ma.outputs[0],mx.inputs[0]); l.new(tr.outputs[0],mx.inputs[1]); l.new(gl.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],o_.inputs[0])
wz=-.002; netz('Meer',[(XA,YV,wz),(XE,YV,wz),(XE,YH,wz),(XA,YH,wz)],[(0,1,2,3)],[wm],weich=False)
ws=bpy.data.materials.new('MeerSeite'); ws.use_nodes=True; n=ws.node_tree.nodes; l=ws.node_tree.links; n.clear(); o_=n.new('ShaderNodeOutputMaterial'); tr=n.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.50,.74,.84,1); df=n.new('ShaderNodeBsdfDiffuse'); df.inputs[0].default_value=(.16,.42,.55,1); mx=n.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.42; l.new(tr.outputs[0],mx.inputs[1]); l.new(df.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],o_.inputs[0])
for a,prof,fest in ((X[0],Zz[0],0),(Y[:,-1],Zz[:,-1],1)):
    v=[];f=[]
    for i in range(0,len(a),2):
        zu=min(prof[i],wz); p=(lambda z:(a[i],YV-.003,z)) if not fest else (lambda z:(XE+.003,a[i],z)); v+=[p(zu),p(wz)]
        if len(v)>2: k=len(v); f.append((k-4,k-2,k-1,k-3))
    netz('Seite',v,f,[ws],weich=False)
# Tokio: Häuser, stark vergrößert
hm,n,l,b=mat('Haus',(.70,.66,.60),.6,spec=.4); hv=[];hf=[]; tx,ty=(-.21-.0,-1.52); 
for _ in range(900):
    r=abs(rng.normal(0,.085)); w=rng.uniform(0,2*PI); x,y=tx+r*math.cos(w)*1.15,ty+r*math.sin(w)*.85
    j,i=int((y-YV)/(YH-YV)*(ny-1)),int((x-XA)/(XE-XA)*(nx-1))
    if j<2 or h[j,i]<=1 or y<YV+.02: continue
    b1,b2=rng.uniform(.005,.0105,2); ho=(.018+.10*math.exp(-(r/.055)**2)*rng.uniform(.35,1)+rng.uniform(0,.014)); z=Zz[j,i]-.005; k=len(hv)
    hv+=[(x+sx*b1,y+sy*b2,z+sz*ho) for sz in (0,1) for sx,sy in ((-1,-1),(1,-1),(1,1),(-1,1))]; hf+=[tuple(k+q for q in t) for t in ((4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]
netz('Tokio',hv,hf,[hm],weich=False)
# Boden, Licht, Kamera
bg,n,l,b=mat('Grund',(.60,.61,.56),.95,spec=.05); netz('Boden',[(-60,-40,ZB-.01),(60,-40,ZB-.01),(60,60,ZB-.01),(-60,60,ZB-.01)],[(0,1,2,3)],[bg])
wo=bpy.data.worlds.new('W'); sc.world=wo; wo.use_nodes=True; n=wo.node_tree.nodes; l=wo.node_tree.links; e=n.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load('/tmp/auge/studio.hdr'); g=n.get('Background') or n.new('ShaderNodeBackground'); l.new(e.outputs[0],g.inputs[0]); g.inputs[1].default_value=.5
if not n.get('World Output'): wout=n.new('ShaderNodeOutputWorld'); l.new(g.outputs[0],wout.inputs[0])
def licht(o_,ziel,gr,en,farbe=(1,1,1)):
    d=bpy.data.lights.new('L','AREA'); d.size=gr; d.energy=en; d.color=farbe; o=bpy.data.objects.new('L',d); sc.collection.objects.link(o); o.location=o_; o.rotation_euler=(Vector(ziel)-Vector(o_)).to_track_quat('-Z','Y').to_euler()
licht((-9,-3.5,7.5),(0,.6,0),1.6,1900,(1,.955,.88)); licht((3,-13,4),(0,-1,-1),6,620,(.93,.96,1))
ca=bpy.data.cameras.new('K'); k=bpy.data.objects.new('K',ca); sc.collection.objects.link(k); sc.camera=k
ziel=Vector((.12,.45,-.80)); k.location=ziel+Vector((2.3,-14.4,7.6)); k.rotation_euler=(ziel-k.location).to_track_quat('-Z','Y').to_euler(); ca.lens=57.5
sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=S; c.use_adaptive_sampling=True; c.adaptive_threshold=.012; c.use_denoising=True; c.denoising_prefilter='ACCURATE'; c.max_bounces=8; c.transparent_max_bounces=12; c.sample_clamp_indirect=6
sc.render.resolution_x=B; sc.render.resolution_y=B*9//16; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.25
sc.render.image_settings.file_format='PNG'; sc.render.filepath=AUS; bpy.ops.render.render(write_still=True)
from bpy_extras.object_utils import world_to_camera_view as wk
bpy.context.view_layer.update()
hx=1.02; tr_=P['tr']; d=tr_[0]-hx; hz=tr_[1]-(.10*d+.155*d**1.62)
for nm,p in dict(Tokio=(tx,ty,.1),Ozean=(3.0,1.2,0),Rinne=(float(tr_[0]),YV,float(tr_[1])),kont=(-2.2,YV,-.35),ozean=(3.4,YV,-.75),Mantel=(-1.6,YV,-1.6),Herd=(hx,YV,hz)).items(): q=wk(sc,k,Vector(p)); print(nm,round(q.x*100,1),round(100-q.y*100,1))
