"""Raeumliches Ufer mit steigendem Wasser. python3 ufer.py wiese|kai AUSORDNER Stufen(z.B. 0,0.15,...) [Samples] [Prozent]
Modelle und Texturen: Poly Haven (CC0), liegen in roh/ (siehe README)."""
import bpy,sys,math,numpy as np,glob,os
from mathutils import Vector
art,aus,st=sys.argv[1:4]; ST=[float(x) for x in st.split(',')]; SA=int(sys.argv[4]) if len(sys.argv)>4 else 48; PZ=int(sys.argv[5]) if len(sys.argv)>5 else 100
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; rng=np.random.default_rng(5); R=os.path.abspath('roh'); BR,TI=19.,13.
def lade(n):
    vor=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{R}/{n}/{n}.gltf'); neu=[o for o in bpy.data.objects if o not in vor and o.type=='MESH']
    for o in neu: S.collection.objects.unlink(o) if o.name in S.collection.objects else None
    return [o.data for o in neu]
def setz(me,p,s=1.,dreh=0.,kipp=0.):
    o=bpy.data.objects.new('o',me); o.location=p; o.scale=(s,)*3; o.rotation_euler=(kipp,0,dreh); S.collection.objects.link(o); return o
def stoff(name,tex=None,mass=1.,farbe=(1,1,1),rau=None,bump=1.,ton=0.):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; p=t.nodes['Principled BSDF']; L=t.links.new
    if tex:
        co=t.nodes.new('ShaderNodeTexCoord'); ma=t.nodes.new('ShaderNodeMapping'); ma.inputs['Scale'].default_value=(1/mass,)*3; L(co.outputs['Object'],ma.inputs[0])
        def bi(k,c):
            f=f'{R}/tex/{tex}_{k}.jpg'
            if not os.path.exists(f): return None
            n=t.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(f,check_existing=True); n.image.colorspace_settings.name='sRGB' if c else 'Non-Color'; n.projection='BOX'; n.projection_blend=.2; L(ma.outputs[0],n.inputs[0]); return n
        d=bi('Diffuse',1); mi=t.nodes.new('ShaderNodeMix'); mi.data_type='RGBA'; mi.blend_type='MULTIPLY'; mi.inputs['Factor'].default_value=1; L(d.outputs[0],mi.inputs['A']); mi.inputs['B'].default_value=(*farbe,1); L(mi.outputs['Result'],p.inputs['Base Color']); r=bi('Rough',0)
        if r and rau is None: L(r.outputs[0],p.inputs['Roughness'])
        b=t.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.6*bump; b.inputs['Distance'].default_value=.04; L(d.outputs[0],b.inputs['Height']); L(b.outputs[0],p.inputs['Normal'])
    else: p.inputs['Base Color'].default_value=(*farbe,1)
    if rau is not None: p.inputs['Roughness'].default_value=rau
    return m
def netz(name,v,f,mat,glatt=False):
    n=bpy.data.meshes.new(name); n.from_pydata([tuple(map(float,x)) for x in v],[],[tuple(int(i) for i in x) for x in f]); n.materials.append(mat); n.polygons.foreach_set('use_smooth',[glatt]*len(n.polygons)); o=bpy.data.objects.new(name,n); S.collection.objects.link(o); return o
def kiste(a,b,mat,name='k'):
    (x0,y0,z0),(x1,y1,z1)=a,b; v=[(x,y,z) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)]; return netz(name,v,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],mat)
w=lambda x,a,b:(lambda q:q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
def hoehe(x,y):
    x=np.asarray(x,float); y=np.asarray(y,float); s=.35*np.sin(y*.55+1)+.12*np.sin(y*1.9); xx=x-s; rau=.05*np.sin(x*2.1+y*1.3)+.04*np.sin(x*3.7-y*2.9)
    bett=-2.3+.35*np.sin(x*.5)**2*1+.0*x
    if art=='wiese': return bett+(.78-bett)*w(xx,5.6,10.2)+.35*w(xx,10.2,14.4)+.36*w(xx,14.2,15.2)+rau*w(xx,7,10)*(1-.8*w(xx,14.4,15.2))
    return bett
ERDE=stoff('erde','excavated_soil_wall',3.2,(.95,.86,.76)); GR=stoff('gras','leafy_grass',2.6,(.95,1.02,.78)); SCH=stoff('schlamm','brown_mud_leaves_01',2.4,(.72,.66,.55))
nx,ny=240,160; X,Y=np.meshgrid(np.linspace(0,BR,nx),np.linspace(0,TI,ny)); Z=hoehe(X,Y); ob=netz('boden',np.stack([X,Y,Z],-1).reshape(-1,3),[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],GR,True); ob.data.materials.append(SCH)
if art=='kai': [setattr(v.co,'x',8.3) for v in ob.data.vertices if v.co.x>8.3]
mz=(Z[:-1,:-1].ravel()<.32); ob.data.polygons.foreach_set('material_index',mz.astype(int))
UN=-3.4
def wand(P,mat): P=np.array(P); n=len(P); u=P.copy(); u[:,2]=UN; netz('wand',np.vstack([P,u]),[(i,i+n,i+n+1,i+1) for i in range(n-1)],mat)
q=X[0]<(8.25 if art=='kai' else 99); wand(np.stack([X[0],Y[0],Z[0]],-1)[q],ERDE)
if art=='wiese': wand(np.stack([X[:,-1],Y[:,-1],Z[:,-1]],-1),ERDE)
if 1: wand(np.stack([X[::-1,0],Y[::-1,0],Z[::-1,0]],-1),ERDE)
GLAS=stoff('fenster',farbe=(.06,.08,.10),rau=.08); RAHM=stoff('rahmen',farbe=(.88,.87,.82),rau=.4); HOLZ=stoff('tuer',farbe=(.13,.22,.17),rau=.5); STEIN=stoff('stein','stone_brick_wall_001',2.2,(.95,.93,.9)); ZI=stoff('ziegel','brick_wall_10',1.7); DACH=stoff('dach','clay_roof_tiles_02',2.4); PUTZ=stoff('putz','yellow_plaster',3.,(1.,.95,.82)); WEISS=stoff('weiss','white_plaster_02',3.,(.96,.93,.88))
def fenster(x,y,z,b,h,sp=True,bank=True):   # Fenster in einer Wand, die nach vorn (-y) schaut
    kiste((x-.07,y-.05,z-.07),(x+b+.07,y+.03,z+h+.07),RAHM); kiste((x,y-.06,z),(x+b,y,z+h),GLAS)
    if sp: kiste((x+b/2-.03,y-.08,z),(x+b/2+.03,y,z+h),RAHM); kiste((x,y-.08,z+h*.62),(x+b,y,z+h*.62+.05),RAHM)
    if bank: kiste((x-.12,y-.16,z-.14),(x+b+.12,y,z-.07),RAHM)
def latte(x,y,unten,oben):   # Pegellatte: 0 ist der normale Wasserstand
    W_=stoff('lw',farbe=(.92,.92,.88),rau=.35); D_=stoff('ld',farbe=(.03,.03,.03),rau=.4); kiste((x-.31,y,unten),(x+.31,y+.07,oben),W_); kiste((x-.05,y+.07,UN+1),(x+.05,y+.17,oben),HOLZ)
    for i in range(int(round(unten*10)),int(round(oben*10))):
        if i%2==0: kiste((x+.08 if i%10 else x-.02,y-.012,i/10),(x+.31,y,i/10+.1),D_)
    for i in range(math.ceil(unten*2),int(oben*2)+1):
        c=bpy.data.curves.new('z','FONT'); c.body=('%.1f'%(i/2)).replace('.',',') if i%2 else str(i//2); c.size=.30 if i%2 else .44; c.align_x='CENTER'; c.align_y='CENTER'; c.materials.append(D_); o=bpy.data.objects.new('z',c); o.location=(x-.115,y-.02,i/2+.03 if i%2 else i/2+.03); o.rotation_euler=(math.pi/2,0,0); S.collection.objects.link(o)
baum=lade('tree_small_02')[0]; busch=lade('shrub_02'); gras=lade('grass_medium_01'); gras2=lade('grass_medium_02'); bank=lade('painted_wooden_bench')[0]; lz=lade('dandelion_01')
if art=='wiese':
    n=0
    for x,y in rng.uniform((6.6,0),(BR,TI),(9000,2)):
        z=float(hoehe(x,y)); 
        if z<.12 or (14.55<x<18.95 and 4.3<y<11.4) or rng.random()>w(z,.1,.5)*.9+.1: continue
        if 13.25<x<14.35 and y<13 and rng.random()<.8: continue      # Weg
        q=gras if rng.random()<.72 else gras2; setz(q[rng.integers(len(q))],(x,y,z-.02),rng.uniform(.9,1.7)*(1. if x>10.2 else 1.35),rng.uniform(0,6.3)); n+=1
        if rng.random()<.035 and x>10: setz(lz[rng.integers(len(lz))],(x+.1,y,z),1.2,rng.uniform(0,6.3))
    for p,s,d in(((12.1,10.6),1.75,.4),((9.9,12.2),1.25,2.2)): setz(baum,(*p,float(hoehe(*p))-.05),s,d)
    for p,s,k in(((8.9,7.2),.9,0),((9.5,9.3),1.1,2),((18.4,3.6),.62,1),((8.4,11.5),1.1,3),((14.4,12.2),1.,1)): setz(busch[k],(*p,float(hoehe(*p))-.05),s,k*1.3)
    setz(bank,(12.1,4.6,float(hoehe(12.1,4.6))),1.25,-.25)
    weg=netz('weg',np.array([(13.25+.25*math.sin(y*.5),y,0) if k==0 else (14.35+.25*math.sin(y*.5),y,0) for y in np.linspace(0,TI,60) for k in(0,1)]),[(2*i,2*i+1,2*i+3,2*i+2) for i in range(59)],stoff('weg','gravel_floor_02',1.8,(.95,.90,.82)))
    for v in weg.data.vertices: v.co.z=float(hoehe(v.co.x,v.co.y))+.035
    x0,x1,y0,y1=14.7,18.8,4.6,11.; h0=1.49
    kiste((x0,y0,h0-.6),(x1,y1,h0+.62),ZI); kiste((x0+.03,y0+.03,h0+.62),(x1-.03,y1-.03,h0+3.2),PUTZ); fi=h0+5.1; mx=(x0+x1)/2
    netz('giebel',[(x0+.03,y0+.03,h0+3.2),(x1-.03,y0+.03,h0+3.2),(mx,y0+.03,fi),(x0+.03,y1-.03,h0+3.2),(x1-.03,y1-.03,h0+3.2),(mx,y1-.03,fi)],[(0,1,2),(3,5,4)],PUTZ)
    for sx in(-1,1):
        r=mx+sx*((x1-x0)/2+.35); zr=h0+3.2-.35*(1.9/((x1-x0)/2)); netz('dach',[(mx,y0-.35,fi+.05),(r,y0-.35,zr),(r,y1+.35,zr),(mx,y1+.35,fi+.05),(mx,y0-.35,fi+.2),(r,y0-.35,zr+.15),(r,y1+.35,zr+.15),(mx,y1+.35,fi+.2)],[(4,5,6,7),(0,3,2,1),(0,1,5,4),(1,2,6,5),(2,3,7,6)],DACH)
    fenster(15.15,y0+.03,h0+1.2,.95,1.25); fenster(17.4,y0+.03,h0+1.2,.95,1.25); fenster(16.4,y0+.03,h0+3.35,.7,.8)
    kiste((16.35,y0-.03,h0+.3),(17.15,y0+.05,h0+2.35),RAHM); kiste((16.42,y0-.05,h0+.3),(17.08,y0,h0+2.28),HOLZ); kiste((16.2,y0-.55,h0-.3),(17.3,y0,h0+.14),STEIN); kiste((16.3,y0-.28,h0+.1),(17.2,y0,h0+.3),STEIN)
    for x in(15.2,17.65): kiste((x-.05,y0-.03,h0+.10),(x+.75,y0+.05,h0+.50),RAHM); kiste((x,y0-.045,h0+.14),(x+.7,y0,h0+.46),GLAS)     # Kellerfenster
    latte(8.7,1.0,-1.2,2.9)
else:
    PF=stoff('pflaster','cobblestone_floor_04',2.2,(.92,.90,.88)); KM=stoff('kai','stone_wall_04',2.6,(.95,.93,.90)); KA=stoff('kante',farbe=(.52,.50,.46),rau=.7)
    ub,ob_=.80,2.05
    kiste((8.2,0,UN),(11.2,TI,ub-.12),KM); kiste((8.05,-.01,ub-.14),(8.6,TI,ub),KA); kiste((8.6,0,ub-.12),(11.2,TI,ub-.015),PF); kiste((11.2,0,UN),(BR,TI,ob_-.12),KM); kiste((11.05,-.01,ob_-.14),(11.6,TI,ob_),KA); kiste((11.6,0,ob_-.12),(BR,TI,ob_-.015),PF)
    for i in range(6): kiste((9.75+i*.24,9.2,ub-.02),(9.75+i*.24+.241,11.,ub+.208*(i+1)),KA)                                   # Treppe zum Uferweg
    EI=stoff('eisen',farbe=(.05,.07,.06),rau=.35)
    for y in np.arange(.3,9.1,.14): kiste((11.27,y,ob_),(11.295,y+.025,ob_+.95),EI)
    for z in(.12,.95): kiste((11.25,.2,ob_+z),(11.315,9.1,ob_+z+.045),EI)
    for y in(.2,3.2,6.2,9.1): kiste((11.24,y-.03,ob_),(11.33,y+.05,ob_+1.05),EI)
    lamp=lade('street_lamp_01')[0]; setz(lamp,(12.1,2.6,ob_),1.05,-1.57); setz(lamp,(12.1,10.4,ob_),1.05,-1.57); setz(bank,(9.9,5.4,ub),1.25,-1.45); setz(bank,(12.7,6.6,ob_),1.25,-1.5); setz(baum,(13.3,8.7,ob_-.05),1.2,1.); kiste((12.8,8.2,ob_-.01),(13.8,9.2,ob_+.03),stoff('scheibe','brown_mud_leaves_01',1.6))
    x0,y0=14.6,5.2; kiste((x0,y0,ob_-.1),(BR,TI,ob_+1.1),STEIN); kiste((x0+.04,y0+.04,ob_+1.1),(BR,TI,ob_+4.5),WEISS); kiste((x0-.2,y0-.2,ob_+4.4),(BR,TI,ob_+4.62),RAHM)
    netz('dach',[(x0-.2,y0-.2,ob_+4.62),(BR,y0-.2,ob_+4.62),(BR,y0+2.6,ob_+6.3),(x0+1.4,y0+2.6,ob_+6.3),(x0-.2,TI,ob_+4.62),(x0+1.4,TI,ob_+6.3)],[(0,1,2,3),(0,3,5,4)],DACH)
    for f in(0,):
        for x in(15.05,16.4,17.75): fenster(x,y0+.04,ob_+1.55+3.1*f,.85,1.75)
    for x in(15.1,17.8): kiste((x-.05,y0-.04,ob_+.28),(x+.8,y0+.03,ob_+.72),RAHM); kiste((x,y0-.05,ob_+.32),(x+.75,y0,ob_+.68),GLAS)
    kiste((16.35,y0-.05,ob_),(17.3,y0+.02,ob_+2.5),RAHM) if 0 else None
    latte(7.65,.9,-1.2,2.4)
# ---- Wasser
def wasser(name,vorn):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; p=t.nodes['Principled BSDF']; L=t.links.new; p.inputs['Roughness'].default_value=.04 if not vorn else .25; p.inputs['Base Color'].default_value=(.10,.165,.15,1) if not vorn else (.10,.21,.22,1); p.inputs['Specular IOR Level'].default_value=.6
    mi=t.nodes.new('ShaderNodeMixShader'); tr=t.nodes.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.75,.86,.84,1); mi.inputs[0].default_value=.84 if not vorn else .74; L(tr.outputs[0],mi.inputs[1]); L(p.outputs[0],mi.inputs[2]); L(mi.outputs[0],t.nodes['Material Output'].inputs[0])
    if not vorn:
        co=t.nodes.new('ShaderNodeTexCoord'); ma=t.nodes.new('ShaderNodeMapping'); ma.inputs['Scale'].default_value=(1.7,.55,1); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.5; n.inputs['Detail'].default_value=5; b=t.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.35; b.inputs['Distance'].default_value=.12; L(co.outputs['Object'],ma.inputs[0]); L(ma.outputs[0],n.inputs[0]); L(n.outputs[0],b.inputs['Height']); L(b.outputs[0],p.inputs['Normal'])
    return m
WO,WV=wasser('wo',0),wasser('wv',1)
KANTE=lambda x:float(hoehe(x,0)) if art=='wiese' or x<8.05 else (.80 if x<11.05 else 2.05)
def flut(z):
    for o in [o for o in bpy.data.objects if o.name.startswith('wasser')]: bpy.data.objects.remove(o)
    netz('wasser_o',[(0,0,z),(BR,0,z),(BR,TI,z),(0,TI,z)],[(0,1,2,3)],WO); xs=np.linspace(0,BR,700); V,F=[],[]
    for a,b in zip(xs[:-1],xs[1:]):
        ha,hb=min(KANTE(a),z),min(KANTE(b),z)
        if ha<z or hb<z: k=len(V); V+=[(a,-.012,ha),(b,-.012,hb),(b,-.012,z),(a,-.012,z)]; F.append((k,k+1,k+2,k+3))
    netz('wasser_v',V,F,WV); q=[(j*1.,KANTE_L(j)) for j in np.linspace(0,TI,60)]; netz('wasser_l',[(-.012,y,h) for y,h in q]+[(-.012,y,z) for y,_ in q],[(i,i+60,i+61,i+1) for i in range(59)],WV)
KANTE_L=lambda y:float(hoehe(0,y))
# ---- Licht und Kamera
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; t=W.node_tree; e=t.nodes.new('ShaderNodeTexSky')
try: e.sky_type='MULTIPLE_SCATTERING'
except Exception: pass
e.sun_elevation=math.radians(38); e.sun_rotation=math.radians(215); e.sun_disc=False; t.links.new(e.outputs[0],t.nodes['Background'].inputs[0]); t.nodes['Background'].inputs[1].default_value=.11 if e.sky_type!='NISHITA' else .16
l=bpy.data.lights.new('s','SUN'); l.energy=3.0; l.angle=math.radians(4); l.color=(1,.95,.87); o=bpy.data.objects.new('s',l); o.rotation_euler=Vector((-.62,-.78,1.05)).to_track_quat('Z','Y').to_euler(); S.collection.objects.link(o)
c=bpy.data.cameras.new('c'); c.lens=70; k=bpy.data.objects.new('c',c); S.collection.objects.link(k); S.camera=k; k.location=(4.6,-40.5,13.6); zi=Vector((9.45,3.2,2.35)); k.rotation_euler=(k.location-zi).to_track_quat('Z','Y').to_euler()
S.render.engine='CYCLES'; S.cycles.samples=SA; S.cycles.use_denoising=True; S.cycles.max_bounces=5; S.cycles.transparent_max_bounces=24; S.cycles.seed=1; S.render.use_persistent_data=True; S.render.film_transparent=True
S.render.resolution_x,S.render.resolution_y=1280,800; S.render.resolution_percentage=PZ; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.55; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'
os.makedirs(aus,exist_ok=True)
for z in ST: flut(z+.001); S.render.filepath=f'{os.path.abspath(aus)}/{int(round(z*100)):03d}.png'; bpy.ops.render.render(write_still=True)
