"""Südasien als Block, aus echten Höhendaten. Aufruf: python3 block.py SAMPLES BREITE AUSGABE [trocken|gruen|paesse] (vorher holen.py und karte.py)"""
import bpy, sys, math, numpy as np
from mathutils import Vector
S,B,AUS=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; MODUS=sys.argv[4] if len(sys.argv)>4 else ''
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
from hoehe import *
ZU=zu
import json
L0,B0=80.0,20.0; KM=(-1950,1750,-1950,1900); E=400.; XA,XE,YV,YH,ZB=-4.55,4.2,-4.0,4.05,-1.15
def HM(h): return .010+.60*(np.maximum(h,0)/8800)**.72                # Land stark überhöht, niedrige Berge etwas mehr
def z_(x,y,s_=1.): h=gaussian_filter(feld(np.asarray(x)*E,np.asarray(y)*E,L0,B0).astype(float),s_); return np.where(h>0,HM(h),-.02+h/1000/E*26)
def streifen(a,q,name):                                             # Erdkruste und Mantel an den Schnittflächen
    W=len(a); ZO=.7; H=int(W*(ZO-ZB)/(a[-1]-a[0])); z=ZO-(np.arange(H)+.5)/H*(ZO-ZB); X_,Z_=np.meshgrid(a,z); rr=lambda s_: (lambda g:g/g.std())(gaussian_filter(rng.normal(0,1,(H,W)).astype(np.float32),s_)); g,k1,k4=rr(28),rr(1.2),rr(4)
    glatt=gaussian_filter(q,80,mode='nearest'); t=glatt-Z_; f=lambda a_,b_,k_: np.array(a_)*(1-np.clip(k_,0,1)[...,None])+np.array(b_)*np.clip(k_,0,1)[...,None]
    c=f((190,166,126),(146,124,98),t*2+.1*g); lag=.5+.5*np.sin((t+.012*g)*60); c*=(1-.12*(lag>.66))[...,None]; u=t>.42+.02*g; c[u]=f((120,114,106),(96,92,90),t*.8+.2*g)[u]; c*=(1-.5*np.clip(1.5-np.abs(t-.42-.02*g)/.008,0,1))[...,None]; c*=(1+.05*(k1+k4)*.6+.03*g)[...,None]
    Image.fromarray(np.clip(c,0,255).astype(np.uint8)).save(name)
def gitter(name,X,Y,Zz,U,V,m,weich=True):
    H,W=X.shape; me=bpy.data.meshes.new(name); me.vertices.add(H*W); me.vertices.foreach_set('co',np.stack([X,Y,Zz],-1).astype(np.float32).ravel())
    i=np.arange(H*W).reshape(H,W); q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4); n=len(q)
    me.loops.add(n*4); me.loops.foreach_set('vertex_index',q.ravel().astype(np.int32)); me.polygons.add(n); me.polygons.foreach_set('loop_start',np.arange(0,n*4,4,dtype=np.int32)); me.polygons.foreach_set('use_smooth',np.full(n,weich))
    uv=me.uv_layers.new(name='uv'); uv.data.foreach_set('uv',np.stack([U,V],-1).reshape(-1,2)[q.ravel()].astype(np.float32).ravel()); me.materials.append(m); me.update(); o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); return o
def bildmat(name,datei,rau_,b1,b2,sk):
    m,n,l,b=mat(name,(.5,.5,.5),rau_,spec=.25); t=n.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(__import__('os').path.abspath(datei)); t.interpolation='Cubic'; l.new(t.outputs[0],b.inputs['Base Color'])
    beule(n,l,b,rausch(n,l,ort(n),sk,8),b1,b2); return m
# Oberfläche
nx,ny=(2300,2116) if MODUS else (1500,1380); X,Y=np.meshgrid(np.linspace(XA,XE,nx),np.linspace(YV,YH,ny)); Zz=z_(X,Y,.9)
gitter('Land',X,Y,Zz,(X*E-KM[0])/(KM[1]-KM[0]),(Y*E-KM[2])/(KM[3]-KM[2]),bildmat('Land',{'trocken':'farbe-trocken.png','gruen':'farbe-gruen.png'}.get(MODUS,'farbe.png'),.92,.3,.008,40))
def wand(name,a,quer):
    aa=np.linspace(a[0],a[-1],3000); streifen(aa,np.interp(aa,a,quer),name+'.png'); m0=bildmat(name,name+'.png',.8,.35,.012,30); k=40; q=np.linspace(0,1,k)[:,None]; Zw=ZB+(quer[None]-ZB)*q; A=np.broadcast_to(a,Zw.shape); U=(A-a[0])/(a[-1]-a[0]); V=(Zw-ZB)/(.7-ZB)
    return gitter(name,A,np.full_like(Zw,YV),Zw,U,V,m0) if name=='vorn' else gitter(name,np.full_like(Zw,XE),A,Zw,U,V,m0)
wand('vorn',X[0],Zz[0]); wand('rechts',Y[:,-1],Zz[:,-1])
# Meer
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
# Boden, Licht, Kamera
bg,n,l,b=mat('Grund',(.60,.61,.56),.95,spec=.05); netz('Boden',[(-60,-40,ZB-.01),(60,-40,ZB-.01),(60,60,ZB-.01),(-60,60,ZB-.01)],[(0,1,2,3)],[bg])
wo=bpy.data.worlds.new('W'); sc.world=wo; wo.use_nodes=True; n=wo.node_tree.nodes; l=wo.node_tree.links; e=n.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load('/tmp/auge/studio.hdr'); g=n.get('Background') or n.new('ShaderNodeBackground'); l.new(e.outputs[0],g.inputs[0]); g.inputs[1].default_value=.5
if not n.get('World Output'): wout=n.new('ShaderNodeOutputWorld'); l.new(g.outputs[0],wout.inputs[0])
def licht(o_,ziel,gr,en,farbe=(1,1,1)):
    d=bpy.data.lights.new('L','AREA'); d.size=gr; d.energy=en; d.color=farbe; o=bpy.data.objects.new('L',d); sc.collection.objects.link(o); o.location=o_; o.rotation_euler=(Vector(ziel)-Vector(o_)).to_track_quat('-Z','Y').to_euler()
licht((-9,-3.5,7.5),(0,.6,0),1.6,1900,(1,.955,.88)); licht((3,-13,4),(0,-1,-1),6,620,(.93,.96,1))
ca=bpy.data.cameras.new('K'); k=bpy.data.objects.new('K',ca); sc.collection.objects.link(k); sc.camera=k
ziel=Vector((-.1,-.45,-.2)); k.location=ziel+Vector((-1.0,-14.4,11.2)); k.rotation_euler=(ziel-k.location).to_track_quat('-Z','Y').to_euler(); ca.lens=50
sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=S; c.use_adaptive_sampling=True; c.adaptive_threshold=.012; c.use_denoising=True; c.denoising_prefilter='ACCURATE'; c.max_bounces=8; c.transparent_max_bounces=12; c.sample_clamp_indirect=6
sc.render.resolution_x=B; sc.render.resolution_y=B*9//16; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.25
sc.render.image_settings.file_format='PNG'; sc.render.filepath=AUS
if MODUS=='paesse':
    for o in sc.objects:
        if o.name in ('Meer','Seite','Seite.001'): o.hide_render=True
    c.samples=1; c.use_denoising=False; c.use_adaptive_sampling=False; sc.view_layers[0].use_pass_position=True; sc.render.filter_size=.01
    sc.render.image_settings.media_type='MULTI_LAYER_IMAGE'; sc.render.image_settings.file_format='OPEN_EXR_MULTILAYER'; sc.render.image_settings.color_depth='32'
    bpy.context.view_layer.update(); pm=k.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=B,y=B*9//16)@k.matrix_world.inverted(); np.savez(AUS[:-4]+'.npz',PM=np.array(pm),KO=np.array(k.location),YV=YV,ZB=ZB,XA=XA,XE=XE,YH=YH,E=E,Z=Zz)
bpy.ops.render.render(write_still=True)
from bpy_extras.object_utils import world_to_camera_view as wk
bpy.context.view_layer.update()
for nm,lo,la in (('Himalaya',86.9,27.9),('Tibet',86.5,32.0),('Westghats',75.4,14.6),('Arabisch',66.5,15),('Bengalen',88.5,15.5),('Mumbai',72.88,19.07),('Ganges',81.5,26.3),('Dekkan',77.6,17.2)):
    x,y=ZU(lo,la,L0,B0); x,y=float(x)/E,float(y)/E; q=wk(sc,k,Vector((x,y,max(0,float(z_(np.array([[x]]),np.array([[y]]))[0,0]))))); print(nm,round(q.x*100,1),round(100-q.y*100,1))
