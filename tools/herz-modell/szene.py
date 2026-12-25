# python3 szene.py AUS A K SEGEL_ZU TASCHEN_AUF [platte|glas|aussen] [Samples] [Prozent]
import bpy,sys,math,numpy as np,cv2
from mathutils import Vector,Matrix
import lad; from feld import *; from klappen import *
arg=sys.argv; aus=arg[1]; A,K,ZU,TA=map(float,arg[2:6]); art=arg[6] if len(arg)>6 else 'platte'; SA=int(arg[7]) if len(arg)>7 else 12; PZ=int(arg[8]) if len(arg)>8 else 100
D=lad.lade(); bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
q=D['tricuspid_valve']; TRI=Segel(q.vertices,(-10,4),(-45,-27),(.66,-.745),(-27,-11,-12),4.); q=D['mitral_valve']; MIT=Segel(q.vertices,(2,24),(29,20),(-.15,-.99),(20,21,-11),3.)
def bew(p,segel=None):
    if segel is not None: p=segel.zu(p,ZU)
    return bewege(p,A,K)
def knoten(t,typ,**e):
    n=t.nodes.new(typ)
    for k,v in e.items(): setattr(n,k,v)
    return n
def stoff(name,farbe,farbe2=None,rau=.42,sub=0,koernung=.35,mass=.25,schnitt=True,vorn=0.,glas=False,bild=None,coat=.25,ader=0.):
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; L=t.links.new; p=t.nodes['Principled BSDF']; aus_=t.nodes['Material Output']; at=knoten(t,'ShaderNodeAttribute',attribute_name='ruhe')
    p.inputs['Roughness'].default_value=rau; p.inputs['Coat Weight'].default_value=coat; p.inputs['Coat Roughness'].default_value=.25; p.inputs['Specular IOR Level'].default_value=.45
    if bild is not None:
        uv=knoten(t,'ShaderNodeUVMap',uv_map='UV'); ti=knoten(t,'ShaderNodeTexImage',image=bild,extension='CLIP',interpolation='Cubic'); L(uv.outputs[0],ti.inputs[0]); L(ti.outputs[0],p.inputs['Base Color']); L(ti.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=.12
        mi=knoten(t,'ShaderNodeMixShader'); L(ti.outputs[1],mi.inputs[0]); L(knoten(t,'ShaderNodeBsdfTransparent').outputs[0],mi.inputs[1]); L(p.outputs[0],mi.inputs[2]); L(mi.outputs[0],aus_.inputs[0]); av=knoten(t,'ShaderNodeOutputAOV',aov_name='vorn'); av.inputs['Value'].default_value=1; 
        b=knoten(t,'ShaderNodeBump'); b.inputs['Strength'].default_value=.35; b.inputs['Distance'].default_value=.25; L(ti.outputs[0],b.inputs['Height']); L(b.outputs[0],p.inputs['Normal']); return m
    no=knoten(t,'ShaderNodeTexNoise'); no.inputs['Scale'].default_value=mass; no.inputs['Detail'].default_value=7; no.inputs['Roughness'].default_value=.6; L(at.outputs['Vector'],no.inputs['Vector'])
    r=knoten(t,'ShaderNodeMapRange'); r.inputs['From Min'].default_value=.36; r.inputs['From Max'].default_value=.64; L(no.outputs[0],r.inputs[0]); mc=knoten(t,'ShaderNodeMix',data_type='RGBA'); L(r.outputs[0],mc.inputs['Factor']); mc.inputs['A'].default_value=(*farbe,1); mc.inputs['B'].default_value=(*(farbe2 or [x*.7 for x in farbe]),1); fa=mc.outputs['Result']
    if ader:   # feine Aederchen
        vo=knoten(t,'ShaderNodeTexNoise',noise_type='RIDGED_MULTIFRACTAL'); vo.inputs['Scale'].default_value=.13; vo.inputs['Detail'].default_value=5; L(at.outputs['Vector'],vo.inputs['Vector']); vr=knoten(t,'ShaderNodeMapRange'); vr.inputs['From Min'].default_value=.62; vr.inputs['From Max'].default_value=.9; vr.inputs['To Max'].default_value=ader; L(vo.outputs[0],vr.inputs[0]); m2=knoten(t,'ShaderNodeMix',data_type='RGBA'); L(vr.outputs[0],m2.inputs['Factor']); L(fa,m2.inputs['A']); m2.inputs['B'].default_value=(.30,.02,.03,1); fa=m2.outputs['Result']
    L(fa,p.inputs['Base Color'])
    n2=knoten(t,'ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=.9; n2.inputs['Detail'].default_value=6; L(at.outputs['Vector'],n2.inputs['Vector']); b=knoten(t,'ShaderNodeBump'); b.inputs['Strength'].default_value=koernung; b.inputs['Distance'].default_value=.5; L(n2.outputs[0],b.inputs['Height']); L(b.outputs[0],p.inputs['Normal'])
    if sub: p.inputs['Subsurface Weight'].default_value=sub; p.inputs['Subsurface Radius'].default_value=(2,.6,.4)
    raus=p.outputs[0]
    if glas:
        lw=knoten(t,'ShaderNodeLayerWeight'); lw.inputs[0].default_value=.38; mr=knoten(t,'ShaderNodeMapRange'); mr.inputs['To Min'].default_value=.07; mr.inputs['To Max'].default_value=.95; L(lw.outputs['Facing'],mr.inputs[0]); mi=knoten(t,'ShaderNodeMixShader'); 
        w=mr.outputs[0]
        if glas=='kegel': g=knoten(t,'ShaderNodeAttribute',attribute_name='naehe'); mu=knoten(t,'ShaderNodeMath',operation='MULTIPLY'); L(w,mu.inputs[0]); L(g.outputs['Fac'],mu.inputs[1]); w=mu.outputs[0]
        L(w,mi.inputs[0]); L(knoten(t,'ShaderNodeBsdfTransparent').outputs[0],mi.inputs[1]); L(raus,mi.inputs[2]); raus=mi.outputs[0]
    if schnitt:
        c=knoten(t,'ShaderNodeAttribute',attribute_name='schn'); g=knoten(t,'ShaderNodeMath',operation='GREATER_THAN' if not glas else 'LESS_THAN'); g.inputs[1].default_value=0; L(c.outputs['Fac'],g.inputs[0]); mi=knoten(t,'ShaderNodeMixShader'); L(g.outputs[0],mi.inputs[0]); L(raus,mi.inputs[1]); L(knoten(t,'ShaderNodeBsdfTransparent').outputs[0],mi.inputs[2]); raus=mi.outputs[0]
    L(raus,aus_.inputs[0]); pass
    return m
def netz(name,v,f,mat,segel=None,extra=None,bewegt=None):
    n=bpy.data.meshes.new(name); w=bew(v,segel) if bewegt is None else bewegt; n.from_pydata(w.tolist(),[],f.tolist()); n.polygons.foreach_set('use_smooth',[True]*len(n.polygons))
    n.attributes.new('ruhe','FLOAT_VECTOR','POINT').data.foreach_set('vector',v.astype(np.float32).ravel()); a,b,c=uvw(v); n.attributes.new('schn','FLOAT','POINT').data.foreach_set('value',(c-hoehe(a,b)).astype(np.float32))
    for k,x in (extra or {}).items(): n.attributes.new(k,'FLOAT','POINT').data.foreach_set('value',x.astype(np.float32))
    n.materials.append(mat); o=bpy.data.objects.new(name,n); S.collection.objects.link(o); return o
VL_=S.view_layers[0]; x=VL_.aovs.add(); x.name='vorn'; x.type='VALUE'
sch=art!='aussen'; G=art=='glas'
ROT,ROT2=(.62,.055,.04),(.42,.03,.03); BLAU,BLAU2=(.055,.12,.42),(.04,.07,.28); RS,RS2=(.72,.20,.16),(.55,.10,.08); FETT=(.80,.52,.20)
if not G:
    MU=stoff('muskel',(.50,.085,.06),(.54,.13,.085) if not sch else (.40,.05,.04),mass=.07,schnitt=sch,ader=.7); IN=MU; RK=stoff('rk',(.42,.10,.11),(.54,.14,.095) if not sch else (.30,.06,.08),mass=.07,schnitt=sch,ader=.7)
    VRm=stoff('rv',(.40,.12,.14),(.30,.08,.12),mass=.09,schnitt=sch,ader=.6); VLm=stoff('lv',(.62,.20,.15),(.50,.12,.09),mass=.09,schnitt=sch,ader=.6); KP=stoff('klappe',(.86,.72,.55),(.78,.58,.42),rau=.35,koernung=.15,schnitt=sch,coat=.4); PA=stoff('pap',(.60,.16,.11),(.50,.10,.08),mass=.2,schnitt=False,vorn=1.)
    SE=stoff('sehne',(.90,.80,.66),rau=.35,schnitt=False,vorn=1.)
AR=stoff('arterie',ROT,ROT2,mass=.06,schnitt=sch,glas=G and 'ja',koernung=.12); VE=stoff('vene',BLAU,BLAU2,mass=.06,schnitt=sch,glas=G and 'ja',koernung=.12)
if G: KE=stoff('kegel',(.20,.12,.34),(.16,.09,.30),mass=.06,schnitt=True,glas='kegel',koernung=.1)
for k,m in D.items():
    v,f=m.vertices.view(np.ndarray),m.faces; seg=None
    if k=='descending_aorta_b' or 'inferior_vena_cava_b'==k: pass
    if G:
        if k=='heart_right_ventricle': a,b,c=uvw(v); nah=weich((v[:,2]-486)/20); netz(k,v,f,KE,extra={'naehe':nah}); continue
        if any(q in k for q in('aort','pulmonary_trunk','pulmonary_artery','vena_cava','brachiocephalic_v','brachiocephalic_a','carotid','subclavian')) and 'valve' not in k: netz(k,v,f,VE if any(q in k for q in('pulmonary','vena','_vein')) else AR)
        elif 'pulmonary_vein' in k: netz(k,v,f,AR)
        continue
    if k in('aortic_valve',): mat=AR
    elif k=='pulmonary_valve': mat=VE if not sch else None
    elif 'valve' in k: mat=KP; seg=TRI if 'tri' in k else MIT
    elif 'papillary' in k: mat=PA; 
    elif 'left_cardiac' in k: mat=VLm
    elif 'right_cardiac' in k: mat=VRm
    elif 'right_ventricle' in k: mat=RK
    elif 'ventric' in k: mat=MU if 'posterior_vein' not in k else VE
    elif 'pulmonary_vein' in k: mat=AR
    elif 'pulmonary' in k or 'vein' in k or 'vena' in k or 'sinus' in k: mat=VE
    else: mat=AR
    if mat is None or (sch and 'pulmonary_artery' in k): continue
    if 'papillary' in k and sch: mat=stoff('p2',(.60,.16,.11),(.50,.10,.08),mass=.2,schnitt=True,vorn=1.)
    netz(k,v,f,mat,seg)
if art=='platte':
    # Schnittflaeche mit Muskelfasern
    z=np.load('/tmp/herz/kappe.npz'); T=z['T']; s=8; h,b=T.shape; rng=np.random.default_rng(4)
    FA=np.array([(0,0,0),(176,58,46),(150,62,66),(150,84,92),(196,104,84),(196,96,78),(238,214,176),(238,214,176),(238,214,176),(214,70,58),(70,92,168)],float); C=FA[T]
    ge=(T>0).astype(np.uint8); di=cv2.distanceTransform(ge,cv2.DIST_L2,5); mu=np.isin(T,(1,2)).astype(np.uint8); dm=cv2.GaussianBlur(cv2.distanceTransform(mu,cv2.DIST_L2,5),(0,0),6)
    # Fasern laufen laengs der Wand: Rauschen entlang der Wandrichtung verschmieren
    dd=cv2.GaussianBlur(cv2.distanceTransform(1-ge,cv2.DIST_L2,5).astype(np.float32)-di.astype(np.float32),(0,0),9); gx=cv2.Sobel(dd,cv2.CV_32F,1,0); gy=cv2.Sobel(dd,cv2.CV_32F,0,1); l=np.hypot(gx,gy)+1e-6; tx,ty=-gy/l,gx/l
    r=cv2.GaussianBlur(rng.standard_normal((h,b)).astype(np.float32),(0,0),1.3); r/=r.std(); yy,xx=np.mgrid[0:h,0:b].astype(np.float32); su=r.copy()
    for vz in(1,-1):
        px,py=xx.copy(),yy.copy()
        for i in range(26):
            X=cv2.remap(tx,px,py,1); Y=cv2.remap(ty,px,py,1); px+=vz*1.4*X; py+=vz*1.4*Y; su+=cv2.remap(r,px,py,1)
    su=(su-su.mean())/su.std(); gr=cv2.GaussianBlur(rng.standard_normal((h,b)).astype(np.float32),(0,0),30); gr/=gr.std()
    st=np.where(np.isin(T,(1,2)),.115,np.where(np.isin(T,(3,4,5)),.08,.025)); C*=(1+st*np.clip(su,-2.2,2.2)+.05*gr*(T<6))[...,None]
    rand=np.exp(-di/5.)[...,None]*(np.isin(T,(1,2,3,4))[...,None]); C=C*(1-.55*rand)+np.array((232,168,140))*.55*rand
    # Fett aussen am Muskel
    C=np.clip(C,0,255)/255; al=cv2.GaussianBlur(ge.astype(np.float32),(0,0),.9); 
    voll=C.astype(np.float32); g=ge.astype(np.float32)[...,None]; voll=np.where(g>0,voll,cv2.GaussianBlur(voll*g,(0,0),3)/(cv2.GaussianBlur(g,(0,0),3)[...,None]+1e-5)); lin=np.where(voll<=.04045,voll/12.92,((voll+.055)/1.055)**2.4)
    def bildchen(name,mask):
        a=cv2.GaussianBlur((mask&(T>0)).astype(np.float32),(0,0),.9); im=bpy.data.images.new(name,b,h,alpha=True,float_buffer=True); im.alpha_mode='CHANNEL_PACKED'; im.colorspace_settings.name='Non-Color'; im.pixels.foreach_set(np.dstack([lin,a])[::-1].astype(np.float32).ravel()); im.pack(); return im
    for name,mask,seg in(('wand',~np.isin(T,(6,7)),None),('tri',T==7,TRI),('mit',T==6,MIT)):
        sc=4; U_=z['u'][::sc]; V_=z['v'][::sc]; ys,xs=np.nonzero(mask&(T>0)); i0,i1,j0,j1=max(ys.min()//sc-2,0),min(ys.max()//sc+3,len(V_)),max(xs.min()//sc-2,0),min(xs.max()//sc+3,len(U_)); UU,VV=np.meshgrid(U_[j0:j1],V_[i0:i1]); P=xyz(UU,VV,hoehe(UU,VV)+(.0 if seg is None else .15)); ny,nx=UU.shape; i=np.arange(nx*ny).reshape(ny,nx); F=np.stack([i[1:,:-1],i[1:,1:],i[:-1,1:],i[:-1,:-1]],-1).reshape(-1,4)
        if seg is not None: al=cv2.dilate((mask).astype(np.uint8),np.ones((9,9),np.uint8))[(np.arange(i0,i1)*sc)][:,(np.arange(j0,j1)*sc)]>0; F=F[al.ravel()[F].all(1)]
        o=netz('kappe_'+name,P.reshape(-1,3),F,stoff('kappe_'+name,(1,1,1),bild=bildchen(name,mask),rau=.5,coat=.3),seg); uv=o.data.uv_layers.new(name='UV'); li=np.empty(len(o.data.loops),np.int32); o.data.loops.foreach_get('vertex_index',li); X=(np.arange(j0,j1)*sc+.5)/b; Y=1-(np.arange(i0,i1)*sc+.5)/h; XX,YY=np.meshgrid(X,Y); uv.data.foreach_set('uv',np.stack([XX.ravel()[li],YY.ravel()[li]],-1).astype(np.float32).ravel())
if art=='platte':
    for sg in(TRI,MIT): netz('ring',*ring(sg),VRm if sg is TRI else VLm)
    # dunkler Grund hinter den Muendungen der Lebervenen
    vv=D['inferior_vena_cava_a'].vertices; a_,b_,c_=uvw(vv); gx,gy=np.meshgrid(np.linspace(a_.min()+3,a_.max()-3,5),np.linspace(b_.min()+4,b_.max()-1,5)); ii=np.arange(25).reshape(5,5); netz('grund',xyz(gx,gy,gx*0+c_.min()-4).reshape(-1,3),np.stack([ii[1:,:-1],ii[1:,1:],ii[:-1,1:],ii[:-1,:-1]],-1).reshape(-1,4),VE)
def tklappe(name,c,ax,R,H,dr,mat):
    v,f=taschen((0,0,0),(ax),R,H,TA,dr); c=np.array(c,float); d=bew(c[None])[0]-c; netz(name,v+c,f,mat,bewegt=v+c+d)
TK=stoff('tasche',(.90,.80,.66),(.80,.66,.52),rau=.35,schnitt=False,coat=.4,vorn=0.)
if art=='platte': tklappe('aorta_k',xyz(-6.,20.,1.),D['ascending_aorta'].vertices.mean(0)-xyz(-6.,20.,1.),10.2,9.5,.4,TK)
if G: tklappe('pulm_k',D['pulmonary_valve'].vertices.mean(0)+np.array((0,0,-5.)),(-.05,.25,1.),10.8,10,.2,TK)
# Kamera und Licht
Q=lambda n:Matrix((U,V,N)).transposed().to_quaternion()
c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=1440/5.0; c.clip_end=2000; k=bpy.data.objects.new('c',c); S.collection.objects.link(k); S.camera=k; mi=xyz(0.,10.,400.); k.location=Vector(mi); k.rotation_euler=Q(0).to_euler()
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; t=W.node_tree; e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load('/tmp/auge/studio.hdr'); bg=t.nodes['Background']; t.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.5
def licht(p,z,kraft,gr,f=(1,1,1)):
    l=bpy.data.lights.new('l','AREA'); l.energy=kraft; l.size=gr; l.color=f; o=bpy.data.objects.new('l',l); o.location=Vector(xyz(*map(float,p))); o.rotation_euler=(o.location-Vector(xyz(*map(float,z)))).to_track_quat('Z','Y').to_euler(); S.collection.objects.link(o)
licht((-150,170,230),(0,0,-10),1.5e6,110,(1,.96,.90)); licht((190,40,200),(10,0,-10),5e5,140,(.88,.94,1)); licht((60,-160,120),(0,-10,-10),2.5e5,100,(1,.9,.85))
S.render.engine='CYCLES'; S.cycles.samples=SA; S.cycles.use_denoising=True; S.cycles.max_bounces=5; S.cycles.transparent_max_bounces=40; S.cycles.seed=1
S.render.resolution_x,S.render.resolution_y=1440,810; S.render.resolution_percentage=PZ; S.render.film_transparent=True; S.view_settings.view_transform='Khronos PBR Neutral'; S.view_settings.exposure=-.2; S.render.use_persistent_data=True
S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'; S.render.filepath=aus+'.png'
if art=='platte':
    S.use_nodes=True if hasattr(S,'node_tree') else False
bpy.ops.render.render(write_still=True)
