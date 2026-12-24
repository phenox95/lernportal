"""Rote Blutzellen in einer engen Ader werden zu Sicheln (Blender). Kamera ohne Fluchtpunkt, damit Ader und Zellen getrennt gerechnet werden können.
    ader.py WAS ZIEL ERSTES LETZTES SCHRITT BREITE SAMPLES     WAS: platte (nur die Ader), film (nur die Zellen, durchsichtiger Grund), blatt (8 Stufen rund bis Sichel mal 16 Drehungen)"""
import bpy,sys,math,numpy as np
from mathutils import Vector
WAS,Zi,FA,FB,FS,B,S=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:8]); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; A=np.load('/tmp/w/gf/sim.npy'); n=A.shape[1]; rng=np.random.default_rng(1)
E=.01                                                           # 100 Einheiten der Rechnung = 1
halb=lambda x:212-142*np.exp(-((x-420)/105)**2)
def netz(name,V,U,m,zu=True):
    a,b=V.shape[:2]; me=bpy.data.meshes.new(name); me.vertices.add(a*b); me.vertices.foreach_set('co',V.astype('f').ravel()); i=np.arange(a*b).reshape(a,b)
    if zu: j=np.roll(i,-1,1); q=np.stack([i[:-1],j[:-1],j[1:],i[1:]],-1).reshape(-1,4)
    else: q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
    k=len(q); me.loops.add(k*4); me.loops.foreach_set('vertex_index',q.ravel().astype('i4')); me.polygons.add(k); me.polygons.foreach_set('loop_start',np.arange(0,k*4,4,dtype='i4')); me.polygons.foreach_set('use_smooth',np.ones(k,bool)); me.materials.append(m); me.update(); me.validate(); o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); return o
def mat(name,f1,f2,sk,rau=.45,sss=.0,beule=.3,dist=.01,det=6,sheen=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nd=m.node_tree.nodes; l=m.node_tree.links; b=nd.get('Principled BSDF'); b.inputs['Roughness'].default_value=rau; b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(1,.25,.12); b.inputs['Subsurface Scale'].default_value=.10; b.inputs['Specular IOR Level'].default_value=.35
    g=nd.new('ShaderNodeTexCoord'); no=nd.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=sk; no.inputs['Detail'].default_value=det; l.new(g.outputs['Object'],no.inputs['Vector']); r=nd.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.65; r.color_ramp.elements[0].color=(*f1,1); r.color_ramp.elements[1].color=(*f2,1); l.new(no.outputs['Fac'],r.inputs[0]); l.new(r.outputs[0],b.inputs['Base Color'])
    bu=nd.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=beule; bu.inputs['Distance'].default_value=dist; l.new(no.outputs['Fac'],bu.inputs['Height']); l.new(bu.outputs[0],b.inputs['Normal']); return m
rot=mat('Rot',(.40,.026,.017),(.55,.055,.030),7,.38,.0,.35,.012,8); wand=mat('Wand',(.66,.33,.25),(.80,.50,.39),3.2,.6,.3,.5,.03,8); schnitt=mat('Schnitt',(.60,.24,.19),(.78,.44,.35),9,.7,.2,.6,.02,10); aussen=mat('Aussen',(.72,.46,.36),(.84,.63,.52),5,.8,.2,.7,.03,10)
if WAS=='platte':
    # Ader: hintere Hälfte des Rohrs, vorn aufgeschnitten
    x=np.linspace(-420,1330,900); ph=np.linspace(-.02,math.pi+.02,260); X,PH=np.meshgrid(x,ph,indexing='ij'); R=halb(X)+6; 
    f=np.zeros_like(X)
    for k in range(150):                                            # flache Zellen der Aderwand mit Kern
        cx,cp=rng.uniform(-420,1330),rng.uniform(0,math.pi); d=((X-cx)/34)**2+((PH-cp)*R/13)**2; f+=9*np.exp(-d*.9)
    f+=3*np.sin(PH*22+X*.012+2*np.sin(X*.008)); R1=R-f
    netz('Ader',np.stack([X*E,R1*np.sin(PH)*E,R1*np.cos(PH)*E],-1),None,wand,False)
    for vz in(1,-1):                                                # Schnittfläche der Wand
        t=np.linspace(0,1,24); XX,TT=np.meshgrid(x,t,indexing='ij'); dick=34+6*np.sin(XX*.013+vz); rr=halb(XX)+3+TT*dick; netz('Rand%d'%vz,np.stack([XX*E,(-1.5*np.sin(TT*math.pi)*4)*E,vz*rr*E],-1),None,schnitt,False)
        t=np.linspace(0,1,60); XX,TT=np.meshgrid(x,t,indexing='ij'); rr=halb(XX)+36+6*np.sin(XX*.013+vz)+TT*640; tief=60*TT*np.sin(TT*2)+14*np.sin(XX*.02+TT*9)*TT; netz('Gewebe%d'%vz,np.stack([XX*E,tief*E,vz*rr*E],-1),None,aussen,False)
# Blutzellen
th,p2=np.meshgrid(np.linspace(1e-3,np.pi-1e-3,110),np.linspace(0,2*np.pi,220,endpoint=False),indexing='ij')
q=np.sin(th); RU=np.stack([3.91*q*np.cos(p2),3.91*q*np.sin(p2),.5*np.sqrt(np.clip(1-q*q,0,1))*(.81+7.83*q**2-4.39*q**4)*np.sign(np.cos(th))],-1)
a,b,c=np.sin(th)*np.cos(p2),np.sin(th)*np.sin(p2),np.cos(th); bb=np.sqrt(np.clip(1-a*a,0,1))+1e-6
def sichel(k):
    w=1.45*(1-np.abs(a)**2.1)**.72+.05; Xs=5.6*np.sign(a)*np.abs(a)**.92; Y=b/bb*w*(1+.08*np.sin(5*a+k)); Zs=c/bb*w*.62*(1+.10*np.sin(9*a+k)*(b/bb)); return np.stack([Xs,Y+(2.1+.5*math.sin(k*3))*a*a-.9+.12*np.sin(7*a+k),Zs+.25*np.sin(3*a+k)],-1)
SI=[sichel(k) for k in A[0,:,6]]; OB=[netz('Z%d'%i,RU*.1,None,rot) for i in range({'film':n,'blatt':1}.get(WAS,0))]
def rot3(ax,w): K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); return np.eye(3)+math.sin(w)*K+(1-math.cos(w))*K@K
wob=sum(np.sin(a*k1+b*k2+c*k3+k4)*.05 for k1,k2,k3,k4 in((3,2,1,0),(1,4,2,1),(2,1,5,2)))
def setze(f):
    for i,o in enumerate(OB):
        x_,y_,z_,w,s,qq,k=A[f,i]; P=(RU*(1-qq)+SI[i]*qq)*(1+wob[...,None]*.5); druck=(1-qq)*math.exp(-((x_-420)/90)**2)*.35; kipp=.55+.35*math.sin(s); D=rot3(np.array([0,0,1.]),w)@rot3(np.array([1.,0,0]),kipp*(1-.45*qq)+.25)@rot3(np.array([0,0,1.]),s*.5*(1-qq))
        V=(P@D.T)*.093; V[...,0]*=1+druck; V[...,1]*=1-druck*.45; h=halb(x_)-30; tiefe=math.sqrt(max(0,h*h-y_*y_))*.55
        co=np.stack([V[...,0]+x_*E,V[...,2]+(tiefe*.55+z_*.35*min(1,h/150)+10)*E,V[...,1]+y_*E],-1); o.data.vertices.foreach_set('co',co.astype('f').ravel()); o.data.update()
def einzeln(st,dr):                                             # ein Bild fürs Blatt: Stufe 0 bis 7, Drehung 0 bis 15
    qq=st/7; P=(RU*(1-qq)+SI[0]*qq)*(1+wob[...,None]*.5); w=dr/16*2*math.pi; ax=np.array([1,0,0.]) if qq>.5 else np.array([1.,0,0]); D=rot3(ax,.55+(.55*math.sin(w) if qq<1 else 0)*(1-qq)+.35*qq*math.sin(w))@rot3(np.array([0,1.,0]),.45*math.cos(w)*(1-.6*qq)); V=(P@D.T)*.1; OB[0].data.vertices.foreach_set('co',np.stack([V[...,0],-V[...,2],V[...,1]],-1).astype('f').ravel()); OB[0].data.update()
# Licht, Kamera
wo=bpy.data.worlds.new('W'); sc.world=wo; wo.use_nodes=True; bg=wo.node_tree.nodes.get('Background') or wo.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value=(.93,.92,.88,1); bg.inputs[1].default_value=.55
if not wo.node_tree.nodes.get('World Output'): o_=wo.node_tree.nodes.new('ShaderNodeOutputWorld'); wo.node_tree.links.new(bg.outputs[0],o_.inputs[0])
def licht(p,z,g,e,f=(1,1,1)): d=bpy.data.lights.new('L','AREA'); d.size=g; d.energy=e; d.color=f; o=bpy.data.objects.new('L',d); sc.collection.objects.link(o); o.location=p; o.rotation_euler=(Vector(z)-Vector(p)).to_track_quat('-Z','Y').to_euler()
licht((1,-9,8),(5,0,0),3,1250,(1,.96,.9)) if WAS!='blatt' else licht((-1.2,-9,2.4),(0,0,0),3,700,(1,.97,.93)); licht((11,-10,-3),(5,0,0),6,230,(.9,.95,1)) if WAS!='blatt' else None
ca=bpy.data.cameras.new('K'); k=bpy.data.objects.new('K',ca); sc.collection.objects.link(k); sc.camera=k; ca.type='ORTHO'; k.rotation_euler=(math.pi/2,0,0)
def ausschnitt(f): u=min(1,max(0,f/85)); u=u*u*(3-2*u); return 2.55+2.45*u,.0,5.0+4.7*u        # Mitte x, Mitte z, Breite
def kam(f): x_,z_,br=ausschnitt(f); k.location=(x_,-20,z_); ca.ortho_scale=br
sc.render.engine='CYCLES'; c_=sc.cycles; c_.device='CPU'; c_.samples=S; c_.use_adaptive_sampling=True; c_.adaptive_threshold=.03; c_.use_denoising=True; c_.max_bounces=5; sc.render.use_persistent_data=True
sc.render.resolution_x=B; sc.render.resolution_y={'platte':B*63//100,'blatt':B}.get(WAS,B*10//16); sc.render.film_transparent=WAS!='platte'; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.15; sc.render.image_settings.file_format='PNG'
sc.render.threads_mode='FIXED'; sc.render.threads=int(__import__('os').environ.get('KERNE','4')); sc.render.image_settings.color_mode='RGBA'
if WAS=='platte': k.location=(5,-20,0); ca.ortho_scale=10; sc.render.filepath=Zi+'/platte.png'; bpy.ops.render.render(write_still=True)
if WAS=='blatt': k.location=(0,-20,0); ca.ortho_scale=1.4
for f in range(FA,FB,FS) if WAS!='platte' else ():
    if WAS=='film': setze(f); kam(f)
    else: einzeln(f//16,f%16)
    sc.render.filepath='%s/%04d.png'%(Zi,f); bpy.ops.render.render(write_still=True)
