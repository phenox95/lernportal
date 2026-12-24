"""Nervenzelle in 3D (Blender als Python-Modul bpy). Aufruf: python3 modell.py SAMPLES BREITE AUSGABE [ANSICHT] [krank]
ANSICHT: ganz = die ganze Zelle; nah = Axon mit Schnürring und aufgewickelter Myelinscheide; faser = Axon ohne Myelinscheide.
krank = Myelinscheiden an mehreren Stellen beschädigt (Multiple Sklerose). Studiolicht: /tmp/auge/studio.hdr (Poly Haven studio_small_09, CC0).
Vereinfacht: Das Axon ist stark verkürzt, in echt ist es bis über 1 m lang und viel dünner."""
import bpy, sys, math, numpy as np
from mathutils import Vector, noise
S,B,AUS=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
ANSICHT=sys.argv[4] if len(sys.argv)>4 else 'ganz'; KRANK='krank' in sys.argv
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; rng=np.random.default_rng(11); PI=math.pi

# ---------- Material
def mat(name,c1,c2,sk=70,st=.5,sss=.35,rad=(1,.45,.3),coat=.18,rau=.42,ringe=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear()
    b=n.new('ShaderNodeBsdfPrincipled'); o=n.new('ShaderNodeOutputMaterial'); l.new(b.outputs[0],o.inputs[0])
    b.inputs['Roughness'].default_value=rau; b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=rad
    b.inputs['Subsurface Scale'].default_value=.05; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.2
    p=n.new('ShaderNodeNewGeometry').outputs['Position']
    v=n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=sk; l.new(p,v.inputs['Vector'])
    z=n.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=sk*.12; z.inputs['Detail'].default_value=6; l.new(p,z.inputs['Vector'])
    q=n.new('ShaderNodeMath'); q.operation='MULTIPLY_ADD'; l.new(v.outputs['Distance'],q.inputs[0]); q.inputs[1].default_value=-.35; l.new(z.outputs['Fac'],q.inputs[2])
    u=n.new('ShaderNodeBump'); u.inputs['Strength'].default_value=st; u.inputs['Distance'].default_value=.02; l.new(q.outputs[0],u.inputs['Height']); l.new(u.outputs[0],b.inputs['Normal'])
    r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.36; r.color_ramp.elements[1].position=.64
    r.color_ramp.elements[0].color=(*c1,1); r.color_ramp.elements[1].color=(*c2,1); l.new(z.outputs['Fac'],r.inputs[0]); l.new(r.outputs[0],b.inputs['Base Color']); return m
M_zelle=mat('Zelle',(.52,.20,.16),(.82,.47,.35)); M_innen=mat('Innen',(.86,.60,.42),(.96,.80,.62),46,.6)
M_kern=mat('Kern',(.24,.15,.44),(.47,.34,.68),60,.6,.3,(.7,.5,1),.3); M_kk=mat('Kernkoerper',(.17,.09,.32),(.30,.18,.48),80,.4)
M_axon=mat('Axon',(.74,.33,.19),(.92,.55,.33),50,.4); M_mye=mat('Myelin',(.78,.64,.38),(.96,.87,.64),34,.55,.4,(1,.8,.5),.35)
M_schnitt=mat('MyelinSchnitt',(.90,.78,.55),(.99,.94,.80),90,.3); M_mk=mat('MyelinKern',(.46,.36,.62),(.66,.55,.80),50,.4)
M_er=mat('ER',(.34,.42,.56),(.55,.63,.72),90,.4); M_mito=mat('Mito',(.60,.20,.09),(.82,.40,.20),60,.5)

def netz(name,v,f,mats,mi=None):
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.update()
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set('use_smooth',[True]*len(f) if mi is None else [k==0 for k in mi])
    if mi is not None: me.polygons.foreach_set('material_index',mi)
    o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); return o
def bahn(pts,n):
    """glatte Bahn durch die Punkte, gleichmäßig verteilt; dazu ein mitgeführtes Achsenkreuz"""
    from scipy.interpolate import CubicSpline
    P=np.array(pts,float); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; c=CubicSpline(t,P)(np.linspace(0,t[-1],n*4))
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; q=np.linspace(0,s[-1],n); c=np.stack([np.interp(q,s,c[:,k]) for k in range(3)],1)
    T=np.gradient(c,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.zeros_like(T); a=np.array([0,0,1.]) if abs(T[0][2])<.9 else np.array([1.,0,0]); N[0]=a-T[0]*a.dot(T[0]); N[0]/=np.linalg.norm(N[0])
    for i in range(1,n): N[i]=N[i-1]-T[i]*N[i-1].dot(T[i]); N[i]/=np.linalg.norm(N[i])
    return c,T,N,np.cross(T,N),s[-1]
def rohr(name,c,N,Q,rad,mats,k=20,stoer=0,saat=0):
    """Rohr mit wechselnder Dicke, Enden geschlossen"""
    v=[];n=len(c)
    for i in range(n):
        for j in range(k):
            a=2*PI*j/k; d=N[i]*math.cos(a)+Q[i]*math.sin(a); r=rad[i]*(1+stoer*noise.noise(Vector(c[i]*5+d*1.2+saat))); v.append(c[i]+d*r)
    f=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]+[tuple(range(k))[::-1],tuple((n-1)*k+j for j in range(k))]
    return netz(name,[tuple(x) for x in v],f,mats)

# ---------- Zellkörper, Dendriten, Axon und Endknöpfchen: einzeln bauen, dann zu einer Haut verschmelzen
SOMA=np.array([-2.75,0,.05]); teile=[]
def kugel(ort,r,sk=(1,1,1),seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,radius=r,location=tuple(ort)); o=bpy.context.object; o.scale=sk; bpy.ops.object.transform_apply(location=False,scale=True); return o
k=kugel(SOMA,.55,(1.08,.92,1)); teile.append(k)
def ast(start,ri,laenge,r0,tiefe):
    """ein Dendrit: wird dünner, gabelt sich, trägt Dornen"""
    ri=np.array(ri,float); ri/=np.linalg.norm(ri); P=[np.array(start,float)]; d=ri.copy()
    for _ in range(4): d=d+rng.normal(0,.20,3)*np.array([1,.6,1]); d/=np.linalg.norm(d); P.append(P[-1]+d*laenge/4)
    n=max(14,int(laenge*34)); c,T,N,Q,L=bahn(P,n); r1=r0*.56; q=np.linspace(0,1,n); rad=r0+(r1-r0)*q**.7
    if tiefe==0: rad=rad+.8*r0*np.exp(-q*9)
    if tiefe>=3: rad=rad*(1-.55*q**3)
    teile.append(rohr('Ast',c,N,Q,rad,[M_zelle],16,.25,rng.uniform(0,50)))
    if tiefe>=1:
        for _ in range(int(laenge*11)):                       # Dornen
            i=rng.integers(2,n-1); a=rng.uniform(0,2*PI); w=N[i]*math.cos(a)+Q[i]*math.sin(a); r=rad[i]; h=rng.uniform(.035,.06)
            pc=np.array([c[i]+w*r*.5,c[i]+w*(r+h*.6),c[i]+w*(r+h)]); teile.append(rohr('Dorn',pc,[N[i]]*3,[np.cross(w,N[i])/max(1e-6,np.linalg.norm(np.cross(w,N[i])))]*3,[.0165]*3,[M_zelle],8)) if abs(w.dot(N[i]))<.9 else None
            teile.append(kugel(c[i]+w*(r+h),.023,seg=10))
    if tiefe<3:
        for s in (1,-1):
            w=rng.uniform(.30,.62)*s; e=np.array([ri[0]*math.cos(w)-ri[2]*math.sin(w),d[1]*.6+rng.normal(0,.22),ri[0]*math.sin(w)+ri[2]*math.cos(w)])
            ast(c[-1]-T[-1]*.02,e,laenge*rng.uniform(.62,.84),r1*.95,tiefe+1)
if ANSICHT=='ganz':
    for w,l,r in [(100,.62,.13),(142,.72,.14),(182,.66,.12),(222,.70,.13),(262,.62,.12),(55,.55,.10)]:
        a=math.radians(w); d=np.array([math.cos(a),rng.uniform(-.15,.3),math.sin(a)]); ast(SOMA+d*.44,d,l,r,0)
AX=[(-2.35,0,.0),(-1.9,0,-.04),(-1.2,0,-.02),(-.3,0,.05),(.6,0,.06),(1.5,0,-.02),(2.35,0,-.02)]
AR=.075; nA=420; ac,aT,aN,aQ,aL=bahn(AX,nA); aq=np.linspace(0,aL,nA)
teile.append(rohr('Axon',ac,aN,aQ,AR+.17*np.exp(-aq/.17),[M_axon],28,.08))
ENDEN=[((3.05,-.05,.82),.0),((3.40,.05,.36),.0),((3.45,-.08,-.10),.0),((3.30,.06,-.55),.0),((2.92,0,-.92),.0)]
for (p,_) in ENDEN:
    p=np.array(p); a=np.array(AX[-1]); m=a+(p-a)*.5+np.array([.12,rng.normal(0,.05),rng.normal(0,.05)-(p[2]-a[2])*.16]); n=60; c,T,N,Q,L=bahn([a-np.array([.06,0,0]),a+(p-a)*.18+np.array([.05,0,0]),m,p],n); q=np.linspace(0,1,n)
    teile.append(rohr('Ende',c,N,Q,.05-.018*q**.6,[M_axon],16,.15,p[2])); o=kugel(p+T[-1]*.07,.118,(1,.95,1),32); teile.append(o)
    if abs(p[2])>.5:                                           # kleiner Seitenast
        j=34; e=c[j]+np.array([.42,.05,-.20*np.sign(p[2])]); c2,T2,N2,Q2,_l=bahn([c[j],c[j]+(e-c[j])*.5+np.array([0,0,.05]),e],30); teile.append(rohr('Ende',c2,N2,Q2,.03-.008*np.linspace(0,1,30),[M_axon],14)); teile.append(kugel(e,.092,seg=28))
bpy.ops.object.select_all(action='DESELECT')
for o in teile: o.select_set(True)
bpy.context.view_layer.objects.active=teile[0]; bpy.ops.object.join(); z=bpy.context.object; z.name='Nervenzelle'
def mod(o,art,**kw):
    m=o.modifiers.new('m',art)
    for a,b in kw.items(): setattr(m,a,b)
    bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier='m')
mod(z,'REMESH',mode='VOXEL',voxel_size=.0095 if ANSICHT=='ganz' else .008); mod(z,'SMOOTH',factor=.5,iterations=5)
z.data.materials.clear(); [z.data.materials.append(m) for m in (M_zelle,M_innen,M_axon)]
# Fenster in den Zellkörper schneiden: Zellkern sichtbar
if ANSICHT=='ganz':
    w=kugel(SOMA+np.array([.0,-.62,.03]),.56,(.92,1,.86),96); w.data.materials.clear(); w.data.materials.append(M_innen); m=z.modifiers.new('b','BOOLEAN'); m.operation='DIFFERENCE'; m.object=w; m.solver='EXACT'; m.material_mode='TRANSFER'
    bpy.context.view_layer.objects.active=z; bpy.ops.object.modifier_apply(modifier='b'); bpy.data.objects.remove(w)
    def fest(o,m): o.data.materials.clear(); o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); return o
    K=SOMA+np.array([-.03,-.10,.05]); fest(kugel(K,.205,(1,1,1),64),M_kern); fest(kugel(K+np.array([.045,-.175,.03]),.062,(1,.7,1),32),M_kk)
    def boden(x,zz):                                         # Tiefe der Mulde an dieser Stelle
        u=((x-SOMA[0])/(.56*.92))**2+((zz-SOMA[2]-.03)/(.56*.86))**2; return None if u>.80 else SOMA[1]-.62+.56*math.sqrt(1-u)
    er=bpy.data.curves.new('ER','CURVE'); er.dimensions='3D'; er.bevel_depth=.0085; er.materials.append(M_er)
    for r in (.25,.285,.32,.355):                             # Stapel um den Kern
        for a0,a1 in ((-60,38),(70,160),(195,275)):
            s=er.splines.new('POLY'); pp=[]
            for a in np.linspace(math.radians(a0+rng.uniform(-9,9)),math.radians(a1+rng.uniform(-9,9)),40):
                rr=r+.010*math.sin(a*11+r*40); x,zz=K[0]+rr*math.cos(a),K[2]+rr*math.sin(a); y=boden(x,zz)
                if y is not None: pp.append((x,y-.004,zz,1))
            if len(pp)<4: er.splines.remove(s); continue
            s.points.add(len(pp)-1)
            for q_,p in zip(s.points,pp): q_.co=p
    sc.collection.objects.link(bpy.data.objects.new('ER',er))
    for x,zz,w_ in [(-.33,.25,.5),(.36,.16,-.9),(-.37,-.14,1.1),(.10,-.36,.1),(.33,-.22,.7),(.03,.39,-.2)]:
        y=boden(SOMA[0]+x,SOMA[2]+zz)
        if y is None: continue
        o=fest(kugel((SOMA[0]+x,y-.012,SOMA[2]+zz),.034,(1.9,1,1),24),M_mito); o.rotation_euler=(0,w_,0)
co=np.empty(len(z.data.polygons)*3); z.data.polygons.foreach_get('center',co); co=co.reshape(-1,3); mi=np.empty(len(z.data.polygons),int); z.data.polygons.foreach_get('material_index',mi)
mi[(co[:,0]>-1.75)&(mi==0)]=2; z.data.polygons.foreach_set('material_index',mi); z.data.polygons.foreach_set('use_smooth',[True]*len(mi))

# ---------- Myelinscheide: Abschnitte aus aufgewickelten Lagen, dazwischen Schnürringe
LAGEN=9
def profil(q,L):                                              # q = Abstand vom Rand des Abschnitts
    d=min(q,L-q); return min(1,math.sqrt(max(0,1-(1-min(1,d/.10))**2)))
def scheide(a,b,offen=False,loch=None,saat=0):
    """Abschnitt zwischen den Bahnlängen a und b. offen = Lagen stufenweise geöffnet, loch = Stellen, an denen die Hülle fehlt"""
    L=b-a; rI,rA=AR+.012,AR+.15
    lag=range(LAGEN) if offen else [None]
    for h in lag:
        r0=rI if h is None else rI+(rA-rI)*h/LAGEN; r1=rA if h is None else rI+(rA-rI)*(h+.72)/LAGEN
        weg=0 if h is None else math.radians(26+h*9); xs=np.linspace(a,b if h is None else b-(h*.034),150); n=96
        ph=np.linspace(-PI/2+weg,1.5*PI-weg,n+1) if weg else np.linspace(0,2*PI,n+1); v=[]; mi=[]; f=[]
        for x in xs:
            i=min(nA-2,int(x/aL*(nA-1))); u=x/aL*(nA-1)-i; c=ac[i]*(1-u)+ac[i+1]*u
            for p in ph:
                d=aN[i]*math.cos(p)+np.array([0,1,0])*math.sin(p)
                pf=profil(x-a,L if h is None else 9); w=1+.05*noise.noise(Vector((x*3.1+saat,math.cos(p)*1.1,math.sin(p)*1.1))); R=rI+(r1-rI)*pf*w if h is None else r1*w
                if loch is not None:
                    q=noise.noise(Vector((x*4.2+saat*3,math.cos(p)*1.4,math.sin(p)*1.4)))+.35*noise.noise(Vector((x*13,math.cos(p)*4,math.sin(p)*4+saat)))
                    R=rI-.03+(R-rI+.03)*min(1,max(0,(q+loch)*4.5))
                v.append(tuple(c+d*R))
        m=len(ph); f=[(i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j) for i in range(len(xs)-1) for j in range(n)]; o=netz('Myelin',v,f,[M_mye,M_schnitt])
        if h is not None: mod(o,'SOLIDIFY',thickness=r1-r0,offset=-1,material_offset_rim=1)
    if h is None and loch is None:                            # Zellkern der Hüllzelle, leicht vorgewölbt
        i=int((a+L*.55)/aL*(nA-1)); o=kugel(ac[i]+np.array([0,-.05,.125]),.062,(2.3,.8,.62),32); o.data.materials.clear(); o.data.materials.append(M_mye); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
def bei(x): return float(np.interp(x,ac[:,0],aq))
ABS=[(-1.72,-1.02),(-.93,-.23),(-.14,.56),(.65,1.35),(1.44,2.14)]
if ANSICHT!='faser':
    for i,(a,b) in enumerate(ABS):
        if KRANK: scheide(bei(a),bei(b),False,[.42,.02,-.10,.16,.40][i],i*7.3+1)
        else: scheide(bei(a),bei(b),i==2,None,i*7.3)

# ---------- Bühne, Licht, Kamera (wie Synapse und Auge)
bg=mat('Grund',(.36,.42,.37),(.42,.48,.42),2,0,0,rau=.9,coat=0); netz('Wand',[(-30,2.9,-20),(30,2.9,-20),(30,2.9,20),(-30,2.9,20)],[(0,1,2,3)],[bg])
wo=bpy.data.worlds.new('W'); sc.world=wo; wo.use_nodes=True; n=wo.node_tree.nodes; l=wo.node_tree.links; e=n.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load('/tmp/auge/studio.hdr'); g=n.get('Background') or n.new('ShaderNodeBackground'); l.new(e.outputs[0],g.inputs[0]); g.inputs[1].default_value=.55
if not n.get('World Output'): wout=n.new('ShaderNodeOutputWorld'); l.new(g.outputs[0],wout.inputs[0])
def licht(ort_,ziel,gr,en,farbe=(1,1,1)):
    d=bpy.data.lights.new('L','AREA'); d.size=gr; d.energy=en; d.color=farbe; o=bpy.data.objects.new('L',d); sc.collection.objects.link(o); o.location=ort_; o.rotation_euler=(Vector(ziel)-Vector(ort_)).to_track_quat('-Z','Y').to_euler()
licht((-3.6,-4.2,4.2),(0,.3,0),1.5,360,(1,.965,.91)); licht((4.5,-3.5,.5),(0,.4,0),3,80,(.88,.94,1))
ca=bpy.data.cameras.new('K'); ka=bpy.data.objects.new('K',ca); sc.collection.objects.link(ka); sc.camera=ka
if ANSICHT=='ganz': ziel=Vector((-.42,0,.08)); ka.location=ziel+Vector((-.6,-13,1.6)); ca.lens=53; ab,bl=13,2.8
else: ziel=Vector((.40,0,.03)); ka.location=ziel+Vector((-.5,-5.2,1.1)); ca.lens=74; ab,bl=5.3,4
ka.rotation_euler=(ziel-ka.location).to_track_quat('-Z','Y').to_euler(); ca.dof.use_dof=True; ca.dof.focus_distance=ab; ca.dof.aperture_fstop=bl
sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=S; c.use_adaptive_sampling=True; c.adaptive_threshold=.015; c.use_denoising=True; c.denoising_prefilter='ACCURATE'; c.max_bounces=8; c.sample_clamp_indirect=6
sc.render.resolution_x=B; sc.render.resolution_y=B*9//16 if ANSICHT=='ganz' else B*7//16; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - High Contrast'; sc.view_settings.exposure=.12
sc.render.image_settings.file_format='PNG'; sc.render.filepath=AUS; bpy.ops.render.render(write_still=True)
