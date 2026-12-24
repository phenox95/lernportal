"""Japan als Block, vorne aufgeschnitten, aus echten Höhendaten. Aufruf: python3 block.py SAMPLES BREITE AUSGABE [MODUS] (vorher karte.py und wand.py)
MODUS für den Film (siehe FILM.md): platte = Block ohne Herd, mit Stadt und Messstationen; paesse = Ort jeder Stelle (EXR);
nah = Ausschnitt um Tokio, Häuser nur als Schatten; stadt = nur die Häuser, durchsichtig; nahpaesse, stadtpaesse = Ort im Ausschnitt."""
import bpy, sys, math, numpy as np
from mathutils import Vector
S,B,AUS=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; MODUS=sys.argv[4] if len(sys.argv)>4 else ''
NAH=(.375,.485,.425,.540)                        # Ausschnitt um Tokio: links, rechts, unten, oben (Anteil am Bild)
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
wand('vorn',X[0],'vorn.png',bildmat('vorn','vorn-film.png' if MODUS else 'vorn.png',.8,.35,.012,30),Zz[0]); wand('rechts',Y[:,-1],'rechts.png',bildmat('rechts','rechts.png',.8,.35,.012,30),Zz[:,-1])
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
tx,ty=(-.21-.0,-1.52)
if not MODUS:
    hm,n,l,b=mat('Haus',(.70,.66,.60),.6,spec=.4); hv=[];hf=[];
    for _ in range(900):
        r=abs(rng.normal(0,.085)); w=rng.uniform(0,2*PI); x,y=tx+r*math.cos(w)*1.15,ty+r*math.sin(w)*.85
        j,i=int((y-YV)/(YH-YV)*(ny-1)),int((x-XA)/(XE-XA)*(nx-1))
        if j<2 or h[j,i]<=1 or y<YV+.02: continue
        b1,b2=rng.uniform(.005,.0105,2); ho=(.018+.10*math.exp(-(r/.055)**2)*rng.uniform(.35,1)+rng.uniform(0,.014)); z=Zz[j,i]-.005; k=len(hv)
        hv+=[(x+sx*b1,y+sy*b2,z+sz*ho) for sz in (0,1) for sx,sy in ((-1,-1),(1,-1),(1,1),(-1,1))]; hf+=[tuple(k+q for q in t) for t in ((4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]
    netz('Tokio',hv,hf,[hm],weich=False)
else:
    def fassade(name,wand_,glas_,stock,breit):   # Stockwerke und Fensterachsen aus dem Ort gerechnet
        m,n,l,b=mat(name,wand_,.55,spec=.4); s_=n.new('ShaderNodeSeparateXYZ'); l.new(ort(n),s_.inputs[0])
        def stufe(aus,per,anteil):
            q=n.new('ShaderNodeMath'); q.operation='PINGPONG'; l.new(aus,q.inputs[0]); q.inputs[1].default_value=per/2; g=n.new('ShaderNodeMath'); g.operation='GREATER_THAN'; l.new(q.outputs[0],g.inputs[0]); g.inputs[1].default_value=per/2*anteil; return g.outputs[0]
        su=n.new('ShaderNodeMath'); su.operation='ADD'; l.new(s_.outputs[0],su.inputs[0]); l.new(s_.outputs[1],su.inputs[1])
        nn=n.new('ShaderNodeSeparateXYZ'); l.new(n.new('ShaderNodeNewGeometry').outputs['Normal'],nn.inputs[0]); wd=n.new('ShaderNodeMath'); wd.operation='LESS_THAN'; l.new(nn.outputs[2],wd.inputs[0]); wd.inputs[1].default_value=.5
        a1=n.new('ShaderNodeMath'); a1.operation='MULTIPLY'; l.new(stufe(s_.outputs[2],stock,.45),a1.inputs[0]); l.new(stufe(su.outputs[0],breit,.30),a1.inputs[1]); a2=n.new('ShaderNodeMath'); a2.operation='MULTIPLY'; l.new(a1.outputs[0],a2.inputs[0]); l.new(wd.outputs[0],a2.inputs[1])
        mi=n.new('ShaderNodeMix'); mi.data_type='RGBA'; l.new(a2.outputs[0],mi.inputs['Factor']); mi.inputs[6].default_value=(*wand_,1); mi.inputs[7].default_value=(*glas_,1); l.new(mi.outputs[2],b.inputs['Base Color']); return m
    HM=[fassade('F1',(.66,.63,.57),(.07,.11,.15),.0062,.0048),fassade('F2',(.46,.50,.53),(.05,.10,.15),.0050,.0040),fassade('F3',(.60,.45,.36),(.08,.09,.11),.0062,.0055),mat('Dach1',(.32,.27,.25),.7)[0],mat('Dach2',(.50,.47,.43),.7)[0],mat('Rot',(.80,.16,.05),.5)[0],mat('Weiss',(.80,.80,.78),.5)[0]]
    hv=[];hf=[];hm_=[]; STADT=[]
    def boden(x,y): j,i=int((y-YV)/(YH-YV)*(ny-1)),int((x-XA)/(XE-XA)*(nx-1)); return (h[j,i],Zz[j,i]) if j>=2 else (0,0)
    def kasten(x,y,z,b1,b2,ho,m,w=0,oben=1.):
        k=len(hv); c_,s_=math.cos(w),math.sin(w); hv.extend((x+(sx*b1*c_-sy*b2*s_)*(oben if sz else 1),y+(sx*b1*s_+sy*b2*c_)*(oben if sz else 1),z+sz*ho) for sz in (0,1) for sx,sy in ((-1,-1),(1,-1),(1,1),(-1,1)))
        hf.extend(tuple(k+q for q in t) for t in ((4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))); hm_.extend([m]*5)
    platz=[]
    for art,anzahl in (('turm',95),('haus',1500)):
        for _ in range(anzahl*4):
            if anzahl<=0: break
            r=abs(rng.normal(0,.062 if art=='turm' else .125)); w=rng.uniform(0,2*PI); x,y=tx+r*math.cos(w)*1.2,ty+r*math.sin(w)*.85; g_,z=boden(x,y)
            if g_<=1 or y<YV+.02: continue
            b1,b2=rng.uniform(.0055,.0095,2) if art=='turm' else rng.uniform(.0028,.0052,2)
            if any(abs(x-a)<b1+c+.0012 and abs(y-b_)<b2+d+.0012 for a,b_,c,d in platz): continue
            platz.append((x,y,b1,b2)); anzahl-=1
            if art=='turm':
                ho=.030+.105*math.exp(-(r/.07)**2)*rng.uniform(.35,1); m=int(rng.integers(0,3)); kasten(x,y,z-.004,b1,b2,ho,m)
                if ho>.07: kasten(x,y,z-.004+ho,b1*.6,b2*.6,.008,m); 
                kasten(x+b1*.3,y,z-.004+ho,b1*.25,b2*.3,.004 if ho<=.07 else .011,4)
            else: kasten(x,y,z-.003,b1,b2,rng.uniform(.006,.014),int(rng.choice([3,4,4,2])),0)
    # Fernsehturm, rot und weiß, 4 Beine
    fx,fy=tx-.062,ty-.078; fz=boden(fx,fy)[1]-.004
    def strebe(p,q,d,m): 
        k=len(hv); p,q=Vector(p),Vector(q); r_=(q-p).normalized(); s1=r_.orthogonal().normalized(); s2=r_.cross(s1)
        hv.extend(tuple(o_+s1*a*d+s2*b_*d) for o_ in (p,q) for a,b_ in ((-1,-1),(1,-1),(1,1),(-1,1))); hf.extend(tuple(k+q_ for q_ in t) for t in ((0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7))); hm_.extend([m]*5)
    br=lambda t:.021*(1-t)**1.7+.0022; HT=.165; N_=11
    for i in range(N_):
        t0,t1=i/N_*.8,(i+1)/N_*.8; m=6 if i in (5,8,10) else 5; E0=[(fx+a*br(t0),fy+b_*br(t0),fz+HT*t0) for a,b_ in ((-1,-1),(1,-1),(1,1),(-1,1))]; E1=[(fx+a*br(t1),fy+b_*br(t1),fz+HT*t1) for a,b_ in ((-1,-1),(1,-1),(1,1),(-1,1))]
        for a in range(4): strebe(E0[a],E1[a],.0012,m); strebe(E0[a],E1[(a+1)%4],.0006,m); strebe(E1[a],E1[(a+1)%4],.0007,m)
    kasten(fx,fy,fz+HT*.44,.0095,.0095,.007,6); kasten(fx,fy,fz+HT*.66,.005,.005,.005,6); strebe((fx,fy,fz+HT*.8),(fx,fy,fz+HT),.0011,6)
    stadt=netz('Tokio',hv,hf,HM,hm_,weich=False)
    for p_ in stadt.data.polygons: p_.use_smooth=False
    # Messstationen: dieselben Orte wie auf der Karte
    import json; O_=json.load(open('orte.json')); ST=[]; wm_=mat('Station',(.86,.86,.82),.5)[0]
    for x,y in [((px/O_['s']+KM[0])/100,(KM[3]-py/O_['s'])/100) for px,py in O_['st']]+[(.44,-1.50),(.52,-1.22)]:   # 2 dazu an der Küste
        if not(XA+.1<x<XE-.1 and YV+.06<y<YH-.1) or math.hypot(x-tx,y-ty)<.24: continue
        z=boden(x,y)[1]; ST.append((x,y,z)); bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=.040,depth=.10,location=(x,y,z+.045),rotation=(0,0,PI/4)); bpy.context.object.data.materials.append(wm_)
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
sc.render.image_settings.file_format='PNG'; sc.render.filepath=AUS
if MODUS.startswith('nah') or MODUS.startswith('stadt'):
    r=sc.render; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=NAH
if MODUS=='nah': stadt.visible_camera=False
if MODUS=='stadt':
    sc.render.film_transparent=True; sc.render.image_settings.color_mode='RGBA'
    for o in list(sc.objects):
        if o.type=='MESH' and o is not stadt: o.is_holdout=True
        if o.name in ('Meer','Seite','Seite.001'): o.hide_render=True
if MODUS.endswith('paesse'):
    for nm in ('Meer','Seite','Seite.001'): bpy.data.objects[nm].hide_render=True
    if MODUS=='nahpaesse': stadt.hide_render=True
    if MODUS=='stadtpaesse':
        for o in sc.objects:
            if o.type=='MESH' and o is not stadt: o.hide_render=True
    c.samples=1; c.use_denoising=False; c.use_adaptive_sampling=False; sc.view_layers[0].use_pass_position=True; sc.render.filter_size=.01
    sc.render.image_settings.media_type='MULTI_LAYER_IMAGE'; sc.render.image_settings.file_format='OPEN_EXR_MULTILAYER'; sc.render.image_settings.color_depth='32'
if MODUS=='paesse':
    bpy.context.view_layer.update(); pm=k.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=B,y=B*9//16)@k.matrix_world.inverted(); np.savez(AUS[:-4]+'.npz',PM=np.array(pm),ST=np.array(ST),tokio=(tx,ty,.01),NAH=NAH,YV=YV,ZB=ZB,XA=XA,XE=XE,YH=YH,xs=X[0],ys=Y[:,0],Z=Zz)
bpy.ops.render.render(write_still=True)
from bpy_extras.object_utils import world_to_camera_view as wk
bpy.context.view_layer.update()
hx=1.02; tr_=P['tr']; d=tr_[0]-hx; hz=tr_[1]-(.10*d+.155*d**1.62)
for nm,p in dict(Tokio=(tx,ty,.1),Ozean=(3.0,1.2,0),Rinne=(float(tr_[0]),YV,float(tr_[1])),kont=(-2.2,YV,-.35),ozean=(3.4,YV,-.75),Mantel=(-1.6,YV,-1.6),Herd=(hx,YV,hz)).items(): q=wk(sc,k,Vector(p)); print(nm,round(q.x*100,1),round(100-q.y*100,1))
