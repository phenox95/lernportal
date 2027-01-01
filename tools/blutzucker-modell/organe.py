# python3 organe.py NAME AUS : Organe aus dem Human Reference Atlas, durchsichtiger Grund
import bpy,sys,math,numpy as np,trimesh
from mathutils import Vector
name,aus=sys.argv[1:3]; R=sys.argv[3]
def lade(f):
    s=trimesh.load(R+f,process=False)
    for n in s.graph.nodes_geometry:
        T,g=s.graph[n]; m=s.geometry[g].copy(); m.apply_transform(T); v=m.vertices*1000; m=trimesh.Trimesh(np.c_[v[:,0],-v[:,2],v[:,1]],m.faces,process=False); m.merge_vertices(merge_tex=True,merge_norm=True); yield n,m
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
def stoff(f1,f2,mass=.03,rau=.4,bump=.4,bm=.4,strich=None,coat=.3,sub=0):
    m=bpy.data.materials.new('m'); m.use_nodes=True; t=m.node_tree; L=t.links.new; p=t.nodes['Principled BSDF']; g=t.nodes.new('ShaderNodeNewGeometry'); v=g.outputs['Position']
    if strich: a=t.nodes.new('ShaderNodeMapping'); a.inputs['Scale'].default_value=strich; L(v,a.inputs['Vector']); v=a.outputs[0]
    n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=mass; n.inputs['Detail'].default_value=8; n.inputs['Roughness'].default_value=.62; L(v,n.inputs['Vector']); r=t.nodes.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value=.35; r.inputs['From Max'].default_value=.65; L(n.outputs[0],r.inputs[0]); x=t.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; L(r.outputs[0],x.inputs['Factor']); x.inputs['A'].default_value=(*f1,1); x.inputs['B'].default_value=(*f2,1); L(x.outputs['Result'],p.inputs['Base Color'])
    n2=t.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=bm; n2.inputs['Detail'].default_value=5; L(v,n2.inputs['Vector']); b=t.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.8; L(n2.outputs[0],b.inputs['Height']); L(b.outputs[0],p.inputs['Normal']); p.inputs['Roughness'].default_value=rau; p.inputs['Coat Weight'].default_value=coat; return m
def netz(m,mat):
    n=bpy.data.meshes.new('n'); n.from_pydata(np.asarray(m.vertices).tolist(),[],m.faces.tolist()); n.polygons.foreach_set('use_smooth',[True]*len(n.polygons)); n.materials.append(mat); o=bpy.data.objects.new('n',n); S.collection.objects.link(o); return o
richt=(0,-1,.05); P=[]
def nimm(f,wahl):
    for n,m in lade(f):
        w=wahl(n.lower())
        if w is not None: netz(m,w); P.append(np.asarray(m.vertices))
if name=='lunge':
    a=[stoff(c,d,.05,.45,.5,.35) for c,d in(((.72,.30,.27),(.60,.20,.20)),((.76,.35,.31),(.64,.24,.23)),((.68,.27,.25),(.56,.18,.18)))]; k=stoff((.80,.70,.58),(.70,.55,.45),.1); mu=stoff((.62,.25,.2),(.5,.18,.15))
    nimm('VH_M_Lung.glb',lambda n:(a[hash_(n)] if 'segment' in n else k if ('cartilage' in n and 'epig' not in n) else mu if n in('vh_m_trachea','vh_m_carina') else None)) if False else None
    def w(n):
        if 'segment' in n or 'hilum' in n: return a[sum(map(ord,n))%3]
        if 'trache' in n or 'cricoid' in n or 'thyroid_c' in n or n.endswith('main_bronchus') or 'bronchial_cart' in n or 'carina' in n: return k if 'cart' in n else mu
    nimm('VH_M_Lung.glb',w)
elif name=='gehirn':
    a=stoff((.80,.50,.44),(.70,.38,.34),.06,.38,.5,.3); b=stoff((.72,.42,.36),(.60,.30,.26),.1,.4,1.,.5); richt=(1,-.25,.12)
    nimm('Allen_M_Brain.glb',lambda n:None if ('ventricle' in n or 'optic' in n and 'radi' not in n) else b if 'cerebell' in n else a)
elif name=='leber':
    l=stoff((.34,.055,.035),(.24,.03,.022),.05,.3,.2,.3,coat=.6); nimm('VH_M_Liver.glb',lambda n:l if ('segment' in n or 'lobe' in n) else None)
elif name=='darm':
    d=stoff((.74,.36,.28),(.62,.24,.19),.07,.35,.4,.25); nimm('VH_M_Small_Intestine.glb',lambda n:d)
elif name=='pankreas':
    d=stoff((.83,.60,.36),(.70,.44,.24),.35,.42,1.,.55); nimm('VH_M_Pancreas.glb',lambda n:d if 'duct' not in n else None)
elif name=='bauch':
    l=stoff((.34,.055,.035),(.24,.03,.022),.05,.3,.2,.3,coat=.6); d=stoff((.74,.36,.28),(.62,.24,.19),.07,.35,.4,.25); e=stoff((.70,.42,.30),(.58,.30,.22),.06,.4,.5,.2)
    nimm('VH_M_Liver.glb',lambda n:l if ('segment' in n or 'lobe' in n) else None); nimm('VH_M_Small_Intestine.glb',lambda n:d); nimm('SBU_M_Intestine_Large.glb',lambda n:None if 'rectum' in n else e)
elif name=='nieren':
    a=stoff((.42,.09,.06),(.32,.05,.04),.08,.3,.2,.4,coat=.6); r=stoff((.62,.055,.04),(.42,.03,.03)); b=stoff((.055,.12,.42),(.04,.07,.28))
    for s in 'LR': nimm(f'VH_M_Kidney_{s}.glb',lambda n:a if ('cortex' in n or 'capsule' in n) else None)

    for n,m in lade('VH_M_Blood_Vasculature.glb'):
        if 'abdominal' in n.lower() or 'renal' in n.lower() or 'inferior_vena' in n.lower(): print(n,m.bounds.round().tolist())
elif name=='muskel':
    a=stoff((.50,.07,.05),(.34,.035,.03),.35,.42,1.,.6,strich=(1,1,.08)); b=stoff((.85,.76,.62),(.75,.62,.5),.3,.35,.6,.6,strich=(1,1,.08)); nimm('VH_M_Muscles_Knee_L.glb',lambda n:b if 'tendon' in n else a)
P=np.vstack(P); lo,hi=P.min(0),P.max(0); M=Vector((lo+hi)/2); n=Vector(richt).normalized(); k=bpy.data.cameras.new('c'); k.type='ORTHO'; k.clip_end=5000; o=bpy.data.objects.new('c',k); S.collection.objects.link(o); S.camera=o; o.location=M+n*1500; q=(n).to_track_quat('Z','Y'); o.rotation_euler=q.to_euler(); X=np.array(q@Vector((1,0,0))); Y=np.array(q@Vector((0,1,0))); a=(P-np.array(M))@X; b=(P-np.array(M))@Y; o.location+=Vector(X*(a.min()+a.max())/2+Y*(b.min()+b.max())/2); br,ho=np.ptp(a)*1.04,np.ptp(b)*1.04; k.ortho_scale=max(br,ho); g=900
S.render.resolution_x,S.render.resolution_y=(g,int(g*ho/br)) if br>ho else (int(g*br/ho),g); print('MASS',br,ho)
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; t=W.node_tree; e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load('/tmp/auge/studio.hdr'); t.links.new(e.outputs[0],t.nodes['Background'].inputs[0]); t.nodes['Background'].inputs[1].default_value=.5
d=max(br,ho); Mv=np.array(M)
def licht(u,v,w,kraft,gr,f=(1,1,1)):
    l=bpy.data.lights.new('l','AREA'); l.energy=kraft*(d*d)*80; l.size=gr*d; l.color=f; x=bpy.data.objects.new('l',l); x.location=Vector(Mv+X*u*d+Y*v*d+np.array(n)*w*d); x.rotation_euler=(x.location-M).to_track_quat('Z','Y').to_euler(); S.collection.objects.link(x)
licht(-.9,1.1,1.4,1.0,.6,(1,.96,.9)); licht(1.3,.2,1.2,.35,.8,(.88,.94,1)); licht(.3,-1.2,.6,.15,.6)
S.render.engine='CYCLES'; S.cycles.samples=24; S.cycles.use_denoising=True; S.cycles.max_bounces=4; S.render.film_transparent=True; S.view_settings.view_transform='Khronos PBR Neutral'; S.view_settings.exposure=-.2; S.render.image_settings.color_mode='RGBA'; S.render.filepath=aus+'.png'; bpy.ops.render.render(write_still=True)
