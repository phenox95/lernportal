"""Nervenzelle in 3D (Blender als Python-Modul bpy). Aufruf: python3 modell.py SAMPLES BREITE AUSGABE [ANSICHT] [krank]
ANSICHT: ganz = die ganze Zelle; nah = Axon mit Schnürring und Myelinscheide; faser = Axon ohne Myelinscheide.
krank = Myelinscheiden an mehreren Stellen abgebaut (Multiple Sklerose). Studiolicht: /tmp/auge/studio.hdr (Poly Haven studio_small_09, CC0).
Zellkörper und Dendriten: echte Nervenzelle eines Menschen (H01, menschenzelle.py schreibt /tmp/h01/zelle.npz). Axon, Myelin und Endknöpfchen
sind nachgebaut und stark verkürzt, in echt ist ein Axon bis über 1 m lang."""
import bpy, sys, math, numpy as np
from mathutils import Vector, noise
S,B,AUS=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
ANSICHT=sys.argv[4] if len(sys.argv)>4 else 'ganz'; KRANK='krank' in sys.argv; DREH=float(sys.argv[sys.argv.index('dreh')+1]) if 'dreh' in sys.argv else 180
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
M_zelle=mat('Zelle',(.50,.17,.10),(.80,.36,.20),70,.35); M_innen=mat('Innen',(.86,.60,.42),(.96,.80,.62),46,.6)
M_kern=mat('Kern',(.24,.15,.44),(.47,.34,.68),60,.6,.3,(.7,.5,1),.3); M_kk=mat('Kernkoerper',(.17,.09,.32),(.30,.18,.48),80,.4)
M_axon=mat('Axon',(.66,.24,.12),(.84,.40,.22),50,.35); M_mye=mat('Myelin',(.80,.68,.45),(.95,.86,.66),26,.22,.5,(1,.8,.5),.3,.36)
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

# ---------- Zellkörper und Dendriten aus Messdaten, Axon und Endknöpfchen nachgebaut
SOMA=np.array([-2.75,0,.05]); EIN=1/20.                       # 1 Einheit = 20 Mikrometer
def kugel(ort,r,sk=(1,1,1),seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,radius=r,location=tuple(ort)); o=bpy.context.object; o.scale=sk; bpy.ops.object.transform_apply(location=False,scale=True); return o
def fest(o,m): o.data.materials.clear(); o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); return o
def mod(o,art,**kw):
    m=o.modifiers.new('m',art)
    for a,b in kw.items(): setattr(m,a,b)
    bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier='m')
def blende(m,fun):
    """Material stellenweise durchsichtig: fun baut aus der Position die Deckkraft"""
    n=m.node_tree.nodes; l=m.node_tree.links; o=n['Material Output']; b=o.inputs[0].links[0].from_socket; t=n.new('ShaderNodeBsdfTransparent'); x=n.new('ShaderNodeMixShader')
    p=n.new('ShaderNodeNewGeometry').outputs['Position']; l.new(fun(n,l,p),x.inputs[0]); l.new(t.outputs[0],x.inputs[1]); l.new(b,x.inputs[2]); l.new(x.outputs[0],o.inputs[0])
if ANSICHT=='ganz':
    q=np.load('/tmp/h01/zelle.npz'); w=math.radians(DREH); V=q['V'].astype(float)*EIN; x,y_,t=V[:,0],-V[:,1],V[:,2]
    V=np.stack([x*math.cos(w)-y_*math.sin(w),t*.8,x*math.sin(w)+y_*math.cos(w)],1)+SOMA; F=q['F']
    o=netz('Zelle',V.tolist(),F.tolist(),[M_zelle])
    hc,_,hN,hQ,hL=bahn([(-2.62,0,.03),(-2.3,0,.01),(-1.9,0,-.04),(-1.62,0,-.035)],120); hq=np.linspace(0,hL,120)            # Axonhügel, wächst mit dem Zellkörper zusammen
    h=rohr('Huegel',hc,hN,hQ,.076+.115*np.exp(-hq/.24),[M_zelle],36,.06)
    bpy.ops.object.select_all(action='DESELECT'); h.select_set(True); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.join()
    mod(o,'REMESH',mode='VOXEL',voxel_size=.0075,use_smooth_shade=True); mod(o,'SMOOTH',factor=.5,iterations=3); print('Zelle',len(o.data.vertices))
    KERN=SOMA+np.array([.02,-.02,.02]); fest(kugel(KERN,.235,(1,.9,1),64),M_kern); fest(kugel(KERN+np.array([.05,-.15,.05]),.066,(1,.8,1),32),M_kk)
    def deck(n,l,p):
        d=n.new('ShaderNodeVectorMath'); d.operation='MULTIPLY'; l.new(p,d.inputs[0]); d.inputs[1].default_value=(1,0,1)
        e=n.new('ShaderNodeVectorMath'); e.operation='DISTANCE'; l.new(d.outputs[0],e.inputs[0]); e.inputs[1].default_value=(KERN[0]-.02,0,KERN[2]+.06)
        a=n.new('ShaderNodeMapRange'); a.interpolation_type='SMOOTHSTEP'; l.new(e.outputs['Value'],a.inputs[0]); a.inputs[1].default_value=.17; a.inputs[2].default_value=.40; a.inputs[3].default_value=.22; a.inputs[4].default_value=1
        return a.outputs[0]
    blende(M_zelle,deck)
AX=[(-2.42,0,.02),(-1.9,0,-.04),(-1.2,0,-.02),(-.3,0,.05),(.6,0,.06),(1.5,0,-.02),(2.35,0,-.02)]
AR=.072; nA=700; ac,aT,aN,aQ,aL=bahn(AX,nA); aq=np.linspace(0,aL,nA)
rohr('Axon',ac,aN,aQ,AR+(.20*np.exp(-aq/.16) if ANSICHT!='ganz' else 0)+.006*np.sin(aq*9),[M_axon],36,.10)
ENDEN=[(3.02,-.05,.84),(3.36,.05,.42),(3.46,-.08,-.06),(3.30,.06,-.52),(2.94,0,-.92)]
for p in ENDEN:                                                # Endbäumchen: dünne Äste mit Verdickungen
    p=np.array(p); a=np.array(AX[-1]); s_=np.sign(p[2]) if abs(p[2])>.1 else 0; m=[a+(p-a)*f+np.array([.05*math.sin(f*7+p[2]*5),rng.normal(0,.05),.10*s_*math.sin(f*PI)*(1 if abs(p[2])<.7 else -1)+.03*math.sin(f*11+p[2]*9)]) for f in (.2,.4,.6,.8)]
    n=110; c,T,N,Q,L=bahn([a-np.array([.08,0,0])]+m+[p],n); u=np.linspace(0,1,n); r=.046-.024*u**.5
    for k0 in (.55,.78): r=r+.017*np.exp(-((u-k0-rng.uniform(-.05,.05))/.022)**2)
    r=np.maximum(r,.085*np.sqrt(np.clip(1-((u-.955)/.052)**2,0,1))); rohr('Ende',c,N,Q,r,[M_axon],24,.22,p[2])
    for j,sg in ((50,1),(72,-1)):                              # Seitenäste
        ln=rng.uniform(.26,.38); w_=np.array([T[j][0]*.75,rng.normal(0,.2),T[j][2]*.6+sg*.62]); w_/=np.linalg.norm(w_); e=c[j]+w_*ln; c2,T2,N2,Q2,_l=bahn([c[j],c[j]+w_*ln*.5+np.array([.05,0,-.02*sg]),e],50); u2=np.linspace(0,1,50)
        rohr('Ende',c2,N2,Q2,np.maximum(.021-.006*u2,.062*np.sqrt(np.clip(1-((u2-.90)/.11)**2,0,1))),[M_axon],20,.22,p[2]+j)

# ---------- Myelinscheide: Abschnitte, die an den Enden flach auslaufen, dazwischen Schnürringe
RI,RA=AR+.004,AR+.092
def glatt(t): t=np.clip(t,0,1); return t*t*(3-2*t)
def scheide(a,b,schnitt=False,abbau=None,saat=0):
    """Abschnitt zwischen den Bahnlängen a und b. schnitt = vorn oben ein Viertel offen (Lagen sichtbar), abbau = wie viel Myelin fehlt (0 bis 1)"""
    L=b-a; nx=260; np_=150; xs=np.linspace(a,b,nx); ph=np.linspace(math.radians(205),math.radians(435),np_) if schnitt else np.linspace(0,2*PI,np_,endpoint=False)
    aus=np.empty((nx,len(ph),3)); inn=np.empty_like(aus); kahl=np.zeros((nx,len(ph)),bool)
    for i,x in enumerate(xs):
        u=x/aL*(nA-1); g=min(nA-2,int(u)); u-=g; c=ac[g]*(1-u)+ac[g+1]*u; e=min(x-a,b-x); pf=math.sqrt(max(0,1-(1-min(1,e/.15))**2.4))
        for j,p in enumerate(ph):
            d=aN[g]*math.sin(p)*1+np.array([0,1,0])*math.cos(p); w_=1+.07*noise.noise(Vector((x*2.3+saat,math.cos(p)*.9,math.sin(p)*.9)))+.018*noise.noise(Vector((x*16+saat,math.cos(p)*3,math.sin(p)*3))); dk=(RA-RI)*pf*w_
            if abbau is not None:
                q=.5+.9*noise.noise(Vector((x*2.6+saat*3,math.cos(p)*1.0+saat,math.sin(p)*1.0)))+.16*noise.noise(Vector((x*9,math.cos(p)*2.6,math.sin(p)*2.6+saat)))+.05*noise.noise(Vector((x*30,math.cos(p)*8,math.sin(p)*8)))
                f=float(glatt((q-abbau)/.34)); rand=float(glatt((q-abbau+.10)/.14)); kahl[i,j]=rand<.02; dk=dk*f*(.72+.28*float(glatt((q-abbau-.12)/.3)))-.034*(1-rand)   # Ränder laufen unter die Oberfläche des Axons, so gibt es keine Zacken
            aus[i,j]=c+d*(RI+dk+.002); inn[i,j]=c+d*(RI-.01)
    m=len(ph); um=m if not schnitt else m-1; v=[tuple(z) for z in aus.reshape(-1,3)]+[tuple(z) for z in inn.reshape(-1,3)]; o_=nx*m; f=[]; mi=[]
    for i in range(nx-1):
        for j in range(um):
            k_=(j+1)%m
            if kahl[i,j] and kahl[i+1,j] and kahl[i,k_] and kahl[i+1,k_]: continue
            f.append((i*m+j,i*m+k_,(i+1)*m+k_,(i+1)*m+j)); mi.append(0)
        if schnitt:
            for j in (0,m-1): f.append((i*m+j,(i+1)*m+j,o_+(i+1)*m+j,o_+i*m+j)); mi.append(1)
    netz('Myelin',v,f,[M_mye,M_lagen],mi)
# Schnittfläche mit feinen Lagen: Streifen nach dem Abstand von der Achse
M_lagen=mat('Lagen',(.62,.47,.25),(.97,.90,.72),40,.1,.2,rau=.5)
n=M_lagen.node_tree.nodes; l=M_lagen.node_tree.links; p=n.new('ShaderNodeNewGeometry').outputs['Position']; t=n.new('ShaderNodeVectorMath'); t.operation='SUBTRACT'; l.new(p,t.inputs[0]); t.inputs[1].default_value=(0,0,.052); t2=n.new('ShaderNodeVectorMath'); t2.operation='MULTIPLY'; l.new(t.outputs[0],t2.inputs[0]); t2.inputs[1].default_value=(0,1,1)
le=n.new('ShaderNodeVectorMath'); le.operation='LENGTH'; l.new(t2.outputs[0],le.inputs[0]); s1=n.new('ShaderNodeMath'); s1.operation='MULTIPLY'; l.new(le.outputs['Value'],s1.inputs[0]); s1.inputs[1].default_value=2*PI/.0105; s2=n.new('ShaderNodeMath'); s2.operation='SINE'; l.new(s1.outputs[0],s2.inputs[0]); s3=n.new('ShaderNodeMapRange'); l.new(s2.outputs[0],s3.inputs[0]); s3.inputs[1].default_value=-1; r=[x for x in n if x.type=='VALTORGB'][0]; r.color_ramp.elements[0].position=.2; r.color_ramp.elements[1].position=.7; l.new(s3.outputs[0],r.inputs[0])
def bei(x): return float(np.interp(x,ac[:,0],aq))
ABS=[(-1.74,-1.00),(-.95,-.21),(-.16,.58),(.63,1.37),(1.42,2.16)]
if ANSICHT!='faser':
    for i,(a,b) in enumerate(ABS): scheide(bei(a),bei(b),i==2 and not KRANK,[.30,.62,.60,.44,.22][i] if KRANK else None,i*7.3+1)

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
