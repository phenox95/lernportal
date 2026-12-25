"""Pflanzenzelle in Blender: python3 szene.py AUS.png SCHNITT [BREITE] [PROBEN] [ORTE.exr]"""
import sys,os,math,numpy as np,bpy,zelle as Z
aus,cut=sys.argv[1],float(sys.argv[2]); B=int(sys.argv[3]) if len(sys.argv)>3 else 720; PR=int(sys.argv[4]) if len(sys.argv)>4 else 24; ORTE=sys.argv[5] if len(sys.argv)>5 else ''
KW,KH=21.,12.5     # halbe Größe der Schnittfläche
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
def lin(h): return tuple(((int(h[i:i+2],16)/255)**2.2) for i in(1,3,5))+(1,)
def netz(name,d,merk):
    v=d['v'][:,[0,2,1]]; f=d['f']; m=bpy.data.meshes.new(name); m.vertices.add(len(v)); m.vertices.foreach_set('co',v.ravel()); m.loops.add(f.size); m.loops.foreach_set('vertex_index',f.ravel()); m.polygons.add(len(f)); m.polygons.foreach_set('loop_start',np.arange(0,f.size,3)); m.polygons.foreach_set('use_smooth',np.ones(len(f),bool)); m.update(calc_edges=True)
    for k in merk: m.attributes.new(k,'FLOAT','POINT').data.foreach_set('value',d[k])
    o=bpy.data.objects.new(name,m); S.collection.objects.link(o); return o
class Mat:
    def __init__(s,name): s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.p=s.t.nodes['Principled BSDF']; s.a=s.t.nodes['Material Output']
    def n(s,art,**k):
        q=s.t.nodes.new('ShaderNode'+art)
        for a,b in k.items(): setattr(q,a,b)
        return q
    def v(s,a,b): s.t.links.new(a,b)
    def math(s,op,a,b=0.,klemm=False):
        q=s.n('Math',operation=op,use_clamp=klemm)
        for i,w in enumerate((a,b)):
            if isinstance(w,(int,float)): q.inputs[i].default_value=w
            else: s.v(w,q.inputs[i])
        return q.outputs[0]
    def attr(s,k): return s.n('Attribute',attribute_name=k).outputs['Fac']
    def rausch(s,gr,det=4,vek=None,ver=0.):
        q=s.n('TexNoise'); q.inputs['Scale'].default_value=gr; q.inputs['Detail'].default_value=det; q.inputs['Distortion'].default_value=ver
        s.v(vek if vek else s.n('NewGeometry').outputs['Position'],q.inputs['Vector']); return q.outputs[0]
    def gestreckt(s,sk,dr=(0,0,0)):
        q=s.n('Mapping'); q.inputs['Scale'].default_value=sk; q.inputs['Rotation'].default_value=dr; s.v(s.n('NewGeometry').outputs['Position'],q.inputs['Vector']); return q.outputs[0]
    def misch(s,f,a,b):
        q=s.n('Mix',data_type='RGBA')
        for i,w in((0,f),(6,a),(7,b)):
            if isinstance(w,(int,float,tuple)): q.inputs[i].default_value=w
            else: s.v(w,q.inputs[i])
        return q.outputs[2]
    def buckel(s,h,st,ab=.1):
        q=s.n('Bump'); q.inputs['Strength'].default_value=st; q.inputs['Distance'].default_value=ab; s.v(h,q.inputs['Height']); s.v(q.outputs[0],s.p.inputs['Normal'])
    def schnitt(s):     # alles über dem Schnitt ist weg
        g=s.n('NewGeometry'); x=s.n('SeparateXYZ'); s.v(g.outputs['Position'],x.inputs[0]); mi=s.n('MixShader'); s.v(s.math('GREATER_THAN',x.outputs[2],cut),mi.inputs[0]); s.v(s.p.outputs[0],mi.inputs[1]); s.v(s.n('BsdfTransparent').outputs[0],mi.inputs[2]); s.v(mi.outputs[0],s.a.inputs[0])
# Zellwand: Geflecht aus feinen Fasern, das Grün schimmert durch
w=Mat('wand'); fa=[w.rausch(1.,3,w.gestreckt(k,(0,0,0)),1.2) for k in((1.4,1.4,9.),(1.1,2.2,6.))]; gr=w.rausch(.5,3); fein=w.rausch(5.,5)
grund=w.misch(gr,lin('#c3cb8c'),lin('#dad9a4')); q=w.math('MULTIPLY',w.attr('chl'),.62); f=w.misch(q,grund,lin('#6f9e34')); f=w.misch(w.math('MULTIPLY',w.attr('gr'),.6),f,lin('#4c7a2c')); f=w.misch(w.math('MULTIPLY',w.attr('kern'),.30),f,lin('#a79cc4')); w.v(f,w.p.inputs['Base Color'])
h=w.math('ADD',w.math('MULTIPLY',fa[0],.5),w.math('ADD',w.math('MULTIPLY',fa[1],.4),w.math('MULTIPLY',fein,.5))); w.buckel(h,.5,.35); w.p.inputs['Roughness'].default_value=.55; w.p.inputs['Subsurface Weight'].default_value=.0; w.p.inputs['Coat Weight'].default_value=.12; w.p.inputs['Coat Roughness'].default_value=.3; w.schnitt()
o=netz('wand',np.load('wand.npz'),('chl','gr','kern')); o.data.materials.append(w.m)
# Haut der Vakuole: feucht, dünn, darunter Chloroplasten, Mitochondrien und Zellkern
w=Mat('haut'); n1=w.rausch(1.2,4); n2=w.rausch(6.,5); f=w.misch(n1,lin('#8fbfc0'),lin('#b4d3c6')); f=w.misch(w.math('MULTIPLY',w.attr('mit'),.55),f,lin('#c98a63'))
gruen=w.misch(n2,lin('#5b9c33'),lin('#83b94a')); gruen=w.misch(w.math('MULTIPLY',w.attr('gr'),.8),gruen,lin('#1f5a18')); f=w.misch(w.math('MULTIPLY',w.attr('chl'),.95),f,gruen)
kf=w.misch(w.math('MULTIPLY',w.rausch(1.6,3),1.),lin('#7a69b8'),lin('#b3a5dc')); po=w.n('TexVoronoi'); po.inputs['Scale'].default_value=2.6; w.v(w.n('NewGeometry').outputs['Position'],po.inputs['Vector']); pore=w.math('LESS_THAN',po.outputs['Distance'],.22); kf=w.misch(w.math('MULTIPLY',pore,.35),kf,lin('#54438f')); f=w.misch(w.math('MULTIPLY',w.attr('kern'),.92),f,kf); w.v(f,w.p.inputs['Base Color'])
h=w.math('ADD',w.math('MULTIPLY',n2,.6),w.math('SUBTRACT',w.math('MULTIPLY',w.attr('gr'),.35),w.math('MULTIPLY',w.math('MULTIPLY',pore,w.attr('kern')),.3))); w.buckel(h,.5,.25); w.p.inputs['Roughness'].default_value=.42; w.p.inputs['Coat Weight'].default_value=.3; w.p.inputs['Coat Roughness'].default_value=.12; w.schnitt()
o=netz('haut',np.load('haut.npz'),('chl','gr','kern','mit')); o.data.materials.append(w.m)
# Schnittfläche
if cut<Z.HY+1:
    TW,TH=int(2*KW*B/21),int(2*KH*B/21); x,z=np.meshgrid((np.arange(TW)+.5)/TW*2*KW-KW,(np.arange(TH)+.5)/TH*2*KH-KH); x,z=x.ravel(),z.ravel(); y=np.full(x.size,cut)
    d=np.minimum(-Z.probe(Z.A,x,y,z),Z.probe(Z.V,x,y,z)); al=np.clip(.5+d/.05,0,1); m=d>-.2; C=np.zeros((x.size,4),'f4'); C[m,:3]=Z.malen(x[m],y[m],z[m],2*KW/TW); C[:,3]=al
    im=bpy.data.images.new('schnitt',TW,TH,alpha=True,float_buffer=True); im.colorspace_settings.name='Non-Color'; im.pixels.foreach_set(C.ravel()); im.update()
    me=bpy.data.meshes.new('s'); me.from_pydata([(-KW,-KH,cut),(KW,-KH,cut),(KW,KH,cut),(-KW,KH,cut)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); uv.data.foreach_set('uv',[0,0,1,0,1,1,0,1]); o=bpy.data.objects.new('s',me); S.collection.objects.link(o)
    w=Mat('schnitt'); t=w.n('TexImage',image=im); w.v(t.outputs[0],w.p.inputs['Base Color']); w.v(t.outputs[1],w.p.inputs['Alpha']); w.p.inputs['Roughness'].default_value=.45; b=w.n('RGBToBW'); w.v(t.outputs[0],b.inputs[0]); w.buckel(b.outputs[0],.25,.12); o.data.materials.append(w.m)
# Boden, Licht, Kamera
bpy.ops.mesh.primitive_plane_add(size=600,location=(0,0,-Z.HY-1.0)); w=Mat('boden'); w.p.inputs['Base Color'].default_value=lin('#e9eae0'); w.p.inputs['Roughness'].default_value=.9; bpy.context.object.data.materials.append(w.m)
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; t=W.node_tree; e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load('/tmp/auge/studio.hdr'); t.links.new(e.outputs[0],t.nodes['Background'].inputs[0]); t.nodes['Background'].inputs[1].default_value=.42
def lampe(ort,kraft,gr,farbe,ziel=(0,0,0)):
    from mathutils import Vector
    l=bpy.data.lights.new('l','AREA'); l.energy=kraft; l.size=gr; l.color=farbe; o=bpy.data.objects.new('l',l); o.location=ort; o.rotation_euler=(Vector(ziel)-Vector(ort)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o)
lampe((-40,-6,50),56000,11,(1,.95,.86)); lampe((45,30,30),7000,30,(.86,.93,1))
lampe((10,-60,14),9000,30,(1,.98,.94)); from mathutils import Vector
# Licht in der Vakuole, damit kleine Öffnungen nicht schwarz sind
for q in ((-6,1,-1.5),(6,0,-1.5)):
    l=bpy.data.lights.new('i','POINT'); l.energy=500+650*max(0,min(cut,6)-1); l.shadow_soft_size=1.5; l.color=(.85,.95,1); o=bpy.data.objects.new('i',l); o.location=q; o.visible_camera=False; o.visible_glossy=False; S.collection.objects.link(o)
c=bpy.data.cameras.new('c'); c.lens=70; c.clip_end=1000; k=bpy.data.objects.new('c',c); S.collection.objects.link(k); S.camera=k; ZI=Vector((0,.0,-1.3)); ne=math.radians(47); k.location=ZI+Vector((0,-math.cos(ne),math.sin(ne)))*92; k.rotation_euler=(ZI-k.location).to_track_quat('-Z','Y').to_euler()
S.render.engine='CYCLES'; S.cycles.samples=PR; S.cycles.use_denoising=True; S.cycles.max_bounces=5; S.cycles.diffuse_bounces=3; S.cycles.transparent_max_bounces=12; S.cycles.sample_clamp_indirect=4; S.render.resolution_x=B; S.render.resolution_y=B*9//16; S.view_settings.view_transform='Khronos PBR Neutral'; S.view_settings.exposure=-.25
S.render.use_persistent_data=False; S.render.filepath=os.path.abspath(aus); S.render.image_settings.file_format='PNG'
if ORTE: S.view_layers[0].use_pass_position=True
bpy.ops.render.render(write_still=True)
