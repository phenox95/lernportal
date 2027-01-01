"""Ein Bild vom Herz von aussen: python3 aussen.py AUS A K [Samples] [Prozent]"""
import bpy,sys,numpy as np
from mathutils import Vector,Matrix
import lad; from feld import *
aus=sys.argv[1]; A,K=map(float,sys.argv[2:4]); SA=int(sys.argv[4]) if len(sys.argv)>4 else 32; PZ=int(sys.argv[5]) if len(sys.argv)>5 else 100; WEIT=1.25
D=lad.lade(); Z=np.load('/tmp/herz/aussen.npz'); bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
def netz(name,v,f,mat,at={}):
    n=bpy.data.meshes.new(name); n.from_pydata(bewege(v,A,K).tolist(),[],f.tolist()); n.polygons.foreach_set('use_smooth',[True]*len(n.polygons))
    for k,x in {'ruhe':v,**at}.items(): x=np.asarray(x,np.float32); n.attributes.new(k,'FLOAT_VECTOR' if x.ndim>1 else 'FLOAT','POINT').data.foreach_set('vector' if x.ndim>1 else 'value',x.ravel())
    n.materials.append(mat); o=bpy.data.objects.new(name,n); S.collection.objects.link(o)
class St:
    def __init__(s,name,rau,coat,sub=0.):
        s.m=bpy.data.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.p=s.t.nodes['Principled BSDF']; p=s.p; p.inputs['Roughness'].default_value=rau; p.inputs['Coat Weight'].default_value=coat; p.inputs['Coat Roughness'].default_value=.16
        if sub: p.inputs['Subsurface Weight'].default_value=sub; p.inputs['Subsurface Radius'].default_value=(2.2,.8,.4); p.inputs['Subsurface Scale'].default_value=1.
    def k(s,typ,**e):
        n=s.t.nodes.new(typ)
        for a,b in e.items(): setattr(n,a,b)
        return n
    def L(s,a,b): s.t.links.new(a,b)
    def at(s,n): return s.k('ShaderNodeAttribute',attribute_name=n)
    def ra(s,vec,mass,det=6,rau=.6,von=.36,bis=.64,typ='FBM'):
        n=s.k('ShaderNodeTexNoise',noise_type=typ); n.inputs['Scale'].default_value=mass; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=rau; s.L(vec,n.inputs['Vector']); r=s.k('ShaderNodeMapRange'); r.inputs[1].default_value=von; r.inputs[2].default_value=bis; s.L(n.outputs[0],r.inputs[0]); return r.outputs[0]
    def mix(s,f,a,b,typ='MIX'):
        m=s.k('ShaderNodeMix',data_type='RGBA',blend_type=typ)
        if hasattr(f,'type'): s.L(f,m.inputs['Factor'])
        else: m.inputs['Factor'].default_value=f
        for q,n in((a,'A'),(b,'B')):
            if isinstance(q,tuple): m.inputs[n].default_value=(*q,1)
            else: s.L(q,m.inputs[n])
        return m.outputs['Result']
    def mal(s,a,b,op='MULTIPLY'):
        m=s.k('ShaderNodeMath',operation=op)
        for i,q in enumerate((a,b)):
            if hasattr(q,'type'): s.L(q,m.inputs[i])
            else: m.inputs[i].default_value=q
        return m.outputs[0]
    def bump(s,h,st,d):
        b=s.k('ShaderNodeBump'); b.inputs['Strength'].default_value=st; b.inputs['Distance'].default_value=d; s.L(h,b.inputs['Height']); s.L(b.outputs[0],s.p.inputs['Normal']); s.L(b.outputs[0],s.p.inputs['Coat Normal'])
h=St('herz',.34,.75,.12); ru=h.at('ruhe').outputs['Vector']; fa=h.at('fas').outputs['Vector']; fe=h.at('fett').outputs['Fac']; vo=h.at('vor').outputs['Fac']
fib=h.ra(fa,2.6,8,.66,.34,.66); gr=h.ra(ru,.055,4); fl=h.ra(ru,.16,6,.6,.45,.72)
mus=h.mix(fib,(.17,.018,.013),(.37,.066,.040)); mus=h.mix(h.mal(gr,.45),mus,(.33,.040,.036)); mus=h.mix(h.mal(fl,.26),mus,(.66,.33,.20))
vh=h.mix(h.ra(ru,.35,8,.65),(.21,.030,.032),(.42,.105,.085)); mus=h.mix(vo,mus,vh)
fk=h.ra(ru,.42,5); fc=h.mix(fk,(.66,.34,.13),(.80,.55,.29)); fc=h.mix(h.mal(h.ra(ru,.13,7,.6,.62,.86,'RIDGED_MULTIFRACTAL'),.35),fc,(.52,.08,.05))
kante=h.mal(fe,h.mal(h.ra(ru,.5,6),.45),'ADD'); mr=h.k('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); mr.inputs[1].default_value=.30; mr.inputs[2].default_value=1.15; h.L(kante,mr.inputs[0])
far=h.mix(mr.outputs[0],mus,fc); h.L(far,h.p.inputs['Base Color'])
ho=h.mal(h.mal(fib,.55),h.mal(h.ra(ru,1.1,5),.5),'ADD'); h.bump(ho,.55,.55)
netz('herz',Z['v'],Z['f'],h.m,{'fett':Z['fett'],'vor':Z['vor'],'fas':Z['fas']})
def ader(name,a,b,rau=.36,c=None):
    s=St(name,rau,.5,.08); r=s.at('ruhe').outputs['Vector']; f=s.mix(s.ra(r,.12,6),a,b); f=s.mix(s.mal(s.ra(r,.10,7,.6,.60,.9,'RIDGED_MULTIFRACTAL'),.45),f,c or a); s.L(f,s.p.inputs['Base Color']); s.bump(s.ra(r,.7,6),.35,.5); return s.m
AO=ader('aorta',(.50,.075,.050),(.66,.19,.13),c=(.36,.02,.02)); VE=ader('vene',(.045,.075,.20),(.10,.14,.29),c=(.03,.04,.16)); KA=ader('kranz',(.48,.035,.025),(.58,.07,.045)); KV=ader('kranzv',(.07,.07,.24),(.12,.12,.32))
for k,m in D.items():
    if 'valve' in k or 'papillary' in k or k in('heart_left_ventricle','interventricular_septum','heart_right_ventricle','right_cardiac_atrium','left_cardiac_atrium'):
        if k!='pulmonary_valve': continue
    if k=='anterior_cardiac_vein': continue
    kv=any(q in k for q in('cardiac_vein','posterior_vein','oblique','coronary_sinus')); kk=any(q in k for q in('coronary_artery','descending_artery','marginal','diagonal'))
    mat=KV if kv else KA if kk else AO if 'pulmonary_vein' in k or 'aort' in k or 'artery' in k and 'pulmonary' not in k else VE
    netz(k,m.vertices.view(np.ndarray),m.faces,mat)
netz('aeste0',Z['av0'],Z['af0'],KA); netz('aeste1',Z['av1'],Z['af1'],KV)
c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=288*WEIT; c.clip_end=2000; k=bpy.data.objects.new('c',c); S.collection.objects.link(k); S.camera=k; k.location=Vector(xyz(0.,10.,400.)); k.rotation_euler=Matrix((U,V,N)).transposed().to_quaternion().to_euler()
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; t=W.node_tree; e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load('/tmp/auge/studio.hdr'); bg=t.nodes['Background']; t.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.42
def licht(p,z,kraft,gr,f=(1,1,1)):
    l=bpy.data.lights.new('l','AREA'); l.energy=kraft; l.size=gr; l.color=f; o=bpy.data.objects.new('l',l); o.location=Vector(xyz(*map(float,p))); o.rotation_euler=(o.location-Vector(xyz(*map(float,z)))).to_track_quat('Z','Y').to_euler(); S.collection.objects.link(o)
licht((-170,190,190),(0,0,-10),2.0e6,80,(1,.96,.90)); licht((210,30,120),(10,0,-10),5e5,110,(.86,.93,1)); licht((60,-170,90),(0,-10,-10),2.2e5,90,(1,.9,.85))
S.render.engine='CYCLES'; S.cycles.samples=SA; S.cycles.use_denoising=True; S.cycles.max_bounces=4; S.cycles.seed=1
S.render.resolution_x,S.render.resolution_y=1800,1012; S.render.resolution_percentage=PZ; S.render.film_transparent=True; S.view_settings.view_transform='Khronos PBR Neutral'; S.view_settings.exposure=.1
S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'; S.render.filepath=aus+'.png'; bpy.ops.render.render(write_still=True)
