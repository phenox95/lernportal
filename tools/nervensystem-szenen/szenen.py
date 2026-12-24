"""Kleine 3D-Szenen für die Präsentationen Nervensystem (Blender als Python-Modul bpy).
Aufruf: python3 szenen.py SAMPLES BREITE AUSGABE SZENE
SZENE: tor (Rasen, Tor, Netz) | torwart-steht | torwart-fliegt | ball | hand (Finger ohne Daumen) | daumen | herd | hand-flach |
       dose | kamera (aufgeschnitten) | klasse (Tafel fern und unscharf, Buch nah und scharf, Schrift: Andika) | domino
Alles außer tor und herd hat durchsichtigen Grund und liegt in der Präsentation als eigene Ebene. Figuren ohne Gesicht.
Studiolicht: /tmp/auge/studio.hdr (Poly Haven studio_small_09, CC0)."""
import bpy, sys, math, numpy as np
from mathutils import Vector, noise
S,B,AUS,SZ=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4]
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; rng=np.random.default_rng(5); PI=math.pi; SEG=40
def mat(name,c1,c2=None,sk=40,rau=.6,sss=0,beule=.2,coat=0,gluehen=0,metall=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; n.clear(); b=n.new('ShaderNodeBsdfPrincipled'); o=n.new('ShaderNodeOutputMaterial'); l.new(b.outputs[0],o.inputs[0])
    b.inputs['Roughness'].default_value=rau; b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(1,.4,.25); b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.08; b.inputs['Metallic'].default_value=metall
    b.inputs['Subsurface Scale'].default_value=.5 if SZ[:4] in('hand','daum') else .02
    p=n.new('ShaderNodeNewGeometry').outputs['Position']; z=n.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=sk; z.inputs['Detail'].default_value=6; l.new(p,z.inputs['Vector'])
    r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[1].position=.65; r.color_ramp.elements[0].color=(*c1,1); r.color_ramp.elements[1].color=(*(c2 or c1),1); l.new(z.outputs['Fac'],r.inputs[0]); l.new(r.outputs[0],b.inputs['Base Color'])
    if beule: u=n.new('ShaderNodeBump'); u.inputs['Strength'].default_value=beule; u.inputs['Distance'].default_value=.05 if SZ[:4] in('hand','daum') else .01; l.new(z.outputs['Fac'],u.inputs['Height']); l.new(u.outputs[0],b.inputs['Normal'])
    if gluehen: b.inputs['Emission Color'].default_value=(*c1,1); b.inputs['Emission Strength'].default_value=gluehen
    return m
def rohr(pts,rad,k=20,n=40):
    """Rohr durch die Punkte mit Dicke je Punkt, Enden rund"""
    from scipy.interpolate import PchipInterpolator
    P=np.array(pts,float); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.linspace(0,t[-1],n); c=PchipInterpolator(t,P)(q); r=PchipInterpolator(t,np.array(rad,float))(q)
    T=np.gradient(c,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; a=np.array([0,1.,0]) if abs(T[0][1])<.9 else np.array([1.,0,0]); N=np.cross(T,a); N/=np.linalg.norm(N,axis=1)[:,None]; Q=np.cross(T,N)
    v=[c[i]+(N[i]*math.cos(2*PI*j/k)+Q[i]*math.sin(2*PI*j/k))*r[i] for i in range(n) for j in range(k)]; f=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(n-1) for j in range(k)]+[tuple(range(k))[::-1],tuple((n-1)*k+j for j in range(k))]
    me=bpy.data.meshes.new('r'); me.from_pydata([tuple(x) for x in v],[],f); o=bpy.data.objects.new('r',me); sc.collection.objects.link(o); return [o,kugel(P[0],rad[0]),kugel(P[-1],rad[-1])]
def kugel(p,r,sk=(1,1,1),rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=SEG,ring_count=SEG//2,radius=r,location=tuple(p),rotation=rot); o=bpy.context.object; o.scale=sk; bpy.ops.object.transform_apply(location=False,rotation=True,scale=True); return o
def haut(teile,m,voxel,glatt=8,falten=0):
    """Teile zu einer Oberfläche verschmelzen"""
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in teile]; bpy.context.view_layer.objects.active=teile[0]; bpy.ops.object.join(); o=bpy.context.object
    for art,kw in (('REMESH',dict(mode='VOXEL',voxel_size=voxel)),('SMOOTH',dict(factor=.6,iterations=glatt))):
        x=o.modifiers.new('m',art); [setattr(x,a,b) for a,b in kw.items()]; bpy.ops.object.modifier_apply(modifier='m')
    if falten:
        n_=len(o.data.vertices); V=np.empty(n_*3); N=np.empty(n_*3); o.data.vertices.foreach_get('co',V); o.data.vertex_normals.foreach_get('vector',N); V=V.reshape(-1,3); N=N.reshape(-1,3)
        k_=.55 if SZ[:4] in('hand','daum') else 9
        V+=N*falten*np.array([noise.noise(Vector((a*k_,b*k_,c*k_*1.8))) for a,b,c in V])[:,None]; o.data.vertices.foreach_set('co',V.ravel()); o.data.update()
    o.data.materials.clear(); o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); return o
def licht(ort,ziel,gr,en,farbe=(1,1,1)):
    d=bpy.data.lights.new('L','AREA'); d.size=gr; d.energy=en; d.color=farbe; o=bpy.data.objects.new('L',d); sc.collection.objects.link(o); o.location=ort; o.rotation_euler=(Vector(ziel)-Vector(ort)).to_track_quat('-Z','Y').to_euler()
def kamera(ort,ziel,lens,hoehe):
    ca=bpy.data.cameras.new('K'); k=bpy.data.objects.new('K',ca); sc.collection.objects.link(k); sc.camera=k; k.location=ort; k.rotation_euler=(Vector(ziel)-Vector(ort)).to_track_quat('-Z','Y').to_euler(); ca.lens=lens; ca.clip_end=500; sc.render.resolution_x=B; sc.render.resolution_y=int(B*hoehe); return ca
wo=bpy.data.worlds.new('W'); sc.world=wo; wo.use_nodes=True; n=wo.node_tree.nodes; l=wo.node_tree.links; e=n.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load('/tmp/auge/studio.hdr'); g=n.get('Background') or n.new('ShaderNodeBackground'); l.new(e.outputs[0],g.inputs[0]); g.inputs[1].default_value=.7
if not n.get('World Output'): w=n.new('ShaderNodeOutputWorld'); l.new(g.outputs[0],w.inputs[0])
frei=SZ not in ('tor','herd','klasse')

if SZ in ('tor','torwart-steht','torwart-fliegt'):
    kamera((0,-15.5,1.75),(0,0,1.42),66,.56); licht((-9,-9,12),(0,0,1),3,3200,(1,.95,.86)); licht((9,-12,7),(0,0,1),5,900,(.85,.92,1))
if SZ=='tor':
    rasen=mat('Rasen',(.030,.105,.018),(.075,.20,.035),7,.9,0,.6); streif=mat('Rasen2',(.045,.14,.022),(.10,.25,.045),7,.9,0,.6)
    for i in range(-3,14):                                    # gemähte Streifen
        y=i*2.2-9; me=bpy.data.meshes.new('g'); me.from_pydata([(-40,y,0),(40,y,0),(40,y+2.2,0),(-40,y+2.2,0)],[],[(0,1,2,3)]); o=bpy.data.objects.new('g',me); sc.collection.objects.link(o); me.materials.append(rasen if i%2 else streif)
    halme=[]; f=[]                                            # einzelne Halme
    for _ in range(90000):
        x,y=rng.uniform(-5.5,5.5),rng.uniform(-8.5,2.5); h=rng.uniform(.02,.055); a=rng.uniform(0,PI); d=.004; i=len(halme); halme+=[(x-d*math.cos(a),y-d*math.sin(a),0),(x+d*math.cos(a),y+d*math.sin(a),0),(x+rng.normal(0,.014),y+rng.normal(0,.014),h)]; f.append((i,i+1,i+2))
    me=bpy.data.meshes.new('h'); me.from_pydata(halme,[],f); o=bpy.data.objects.new('h',me); sc.collection.objects.link(o); me.materials.append(mat('Halm',(.07,.22,.03),(.17,.36,.07),3,.7,0,0))
    weiss=mat('Weiss',(.86,.86,.84),None,5,.35,0,0,.4)
    for p in ([(-3.72,0,0),(-3.72,0,2.5)],[(3.72,0,0),(3.72,0,2.5)],[(-3.72,0,2.5),(3.72,0,2.5)]): haut(rohr(p,[.06,.06],24,4),weiss,.02,2)
    me=bpy.data.meshes.new('l'); me.from_pydata([(-40,-.06,.004),(40,-.06,.004),(40,.06,.004),(-40,.06,.004)],[],[(0,1,2,3)]); o=bpy.data.objects.new('l',me); sc.collection.objects.link(o); me.materials.append(weiss)
    cu=bpy.data.curves.new('Netz','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.0065; cu.materials.append(mat('Schnur',(.8,.8,.8),None,5,.7,0,0))
    def seil(p):
        s=cu.splines.new('POLY'); s.points.add(len(p)-1)
        for a,b in zip(s.points,p): a.co=(*b,1)
    def rueck(u,v): return (-3.72+7.44*u,1.0+1.0*(1-v)**.7+.07*math.sin(u*PI)*math.sin(v*PI),2.5*v-.05*math.sin(u*PI*3)*v*(1-v))
    for i in range(52): seil([rueck(i/51,v) for v in np.linspace(0,1,14)]); seil([rueck(i/51,1),(-3.72+7.44*i/51,0,2.5)])
    for j in range(18): seil([rueck(u,j/17) for u in np.linspace(0,1,40)])
    for j in range(1,7): seil([(-3.72+7.44*u,1.0*j/7,2.5) for u in np.linspace(0,1,20)])
    for x in (-3.72,3.72):
        for j in range(18): v=j/17; seil([(x,0,2.5*v),(x,rueck(0,v)[1],2.5*v)])
        for j in range(8): seil([(x,(1+1*(1-v)**.7)*j/8,2.5*v) for v in np.linspace(0,1,14)])
    sc.collection.objects.link(bpy.data.objects.new('Netz',cu))
    laub=mat('Laub',(.012,.045,.012),(.05,.12,.03),2.2,.95,0,.8)
    SEG=90
    for _ in range(150):                                      # Hecke hinter dem Tor
        o=kugel((rng.uniform(-16,16),rng.uniform(9,12),rng.uniform(.3,3.2)),rng.uniform(.7,1.3)); o.data.materials.append(laub); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
        for v,nn in zip(o.data.vertices,[v.normal.copy() for v in o.data.vertices]): v.co+=nn*(.35*noise.noise(Vector(v.co)*3.5+Vector(o.location))+.16*noise.noise(Vector(v.co)*11))
    me=bpy.data.meshes.new('hi'); me.from_pydata([(-60,40,-5),(60,40,-5),(60,40,40),(-60,40,40)],[],[(0,1,2,3)]); o=bpy.data.objects.new('hi',me); sc.collection.objects.link(o); me.materials.append(mat('Himmel',(.35,.55,.78),(.62,.75,.88),.04,1,0,0,0,.55))
elif SZ.startswith('torwart'):
    trikot=mat('Trikot',(.75,.30,.02),(.92,.42,.04),14,.75,0,.3); hose=mat('Hose',(.03,.04,.06),(.06,.07,.10),14,.8,0,.3); h=mat('Haut',(.42,.23,.14),(.56,.33,.21),14,.5,.25,.1); hand=mat('Handschuh',(.80,.84,.82),(.92,.94,.90),20,.6,0,.3); rand=mat('HandschuhR',(.05,.35,.16),(.08,.45,.22),20,.6); haar=mat('Haar',(.03,.018,.01),(.07,.04,.02),60,.7,0,.9); schuh=mat('Schuh',(.02,.02,.02),(.05,.05,.05),20,.4)
    if SZ=='torwart-steht': J=dict(kopf=(0,-.12,1.66),hals=(0,-.05,1.46),schL=(-.21,0,1.42),schR=(.21,0,1.42),elL=(-.50,-.10,1.24),elR=(.50,-.10,1.24),haL=(-.66,-.32,1.46),haR=(.66,-.32,1.46),hue=(0,.10,.95),hL=(-.11,.08,.90),hR=(.11,.08,.90),kL=(-.27,-.14,.50),kR=(.27,-.14,.50),fL=(-.33,.0,.08),fR=(.33,.0,.08),rL=(-.05,-.2,0),rR=(.05,-.2,0))
    else: J=dict(kopf=(-2.02,-.18,1.86),hals=(-1.84,-.10,1.76),schL=(-1.86,-.05,1.92),schR=(-1.72,-.08,1.56),elL=(-2.24,-.16,2.18),elR=(-2.10,-.20,1.86),haL=(-2.66,-.24,2.38),haR=(-2.56,-.26,2.20),hue=(-1.18,0,1.36),hL=(-1.12,.02,1.45),hR=(-1.10,-.02,1.26),kL=(-.70,-.04,1.52),kR=(-.72,-.18,1.02),fL=(-.24,.06,1.40),fR=(-.30,.12,.80),rL=(.08,-.18,-.04),rR=(.06,-.18,-.08))
    J={a:np.array(b,float) for a,b in J.items()}; mi=lambda a,b,t:J[a]*(1-t)+J[b]*t
    haut(rohr([J['hals'],mi('hals','hue',.3),mi('hals','hue',.72),J['hue']],[.11,.175,.150,.150],24)+rohr([J['schL'],J['hals'],J['schR']],[.095,.12,.095])+rohr([J['schL'],J['elL'],mi('elL','haL',.82)],[.088,.066,.052])+rohr([J['schR'],J['elR'],mi('elR','haR',.82)],[.088,.066,.052]),trikot,.014,8,.012)
    haut(rohr([J['hue'],(J['hL']+J['hR'])/2],[.158,.15])+rohr([J['hL'],mi('hL','kL',.62)],[.118,.112])+rohr([J['hR'],mi('hR','kR',.62)],[.118,.112]),hose,.014,6,.012)
    haut(rohr([J['hals'],J['kopf']],[.062,.07])+[kugel(J['kopf']+np.array([0,0,.03]),.108,(.88,1,1.16))]+rohr([mi('hL','kL',.5),J['kL'],mi('kL','fL',.35)],[.092,.066,.066])+rohr([mi('hR','kR',.5),J['kR'],mi('kR','fR',.35)],[.092,.066,.066]),h,.012,6)
    d=np.array([.02,.03,.05]) if SZ[8]=='s' else np.array([.04,.03,.05]); k=kugel(J['kopf']+d,.113,(.90,1.0,1.10)); bpy.context.view_layer.update(); haut([k],haar,.012,2,.02)
    for s in 'LR':
        haut(rohr([mi('k'+s,'f'+s,.22),mi('k'+s,'f'+s,.55),J['f'+s]],[.066,.070,.046]),trikot,.012,5,.004)
        haut(rohr([J['f'+s],J['f'+s]+J['r'+s]*.5,J['f'+s]+J['r'+s]],[.056,.056,.044]),schuh,.010,4)
        w=J['ha'+s]-J['el'+s]; w/=np.linalg.norm(w); q=np.cross(w,[0,1,0]); q/=np.linalg.norm(q); m0=J['ha'+s]
        haut(rohr([m0-w*.05,m0+w*.02],[.056,.058]),rand,.009,3)
        t=[kugel(m0+w*.09,.075,(1,.62,1))]
        for a,ln in ((-.62,.115),(-.24,.145),(.10,.15),(.44,.13)): f_=w*math.cos(a)+q*math.sin(a); t+=rohr([m0+w*.09+q*math.sin(a)*.05,m0+w*.09+f_*ln],[.028,.024],14,8)
        z=-1 if s=='L' else 1; f_=w*.45+q*z*.9; t+=rohr([m0+w*.05,m0+w*.05+f_*.105],[.030,.025],14,8); haut(t,hand,.007,5)
elif SZ=='ball':
    kamera((0,-6,.4),(0,0,0),100,1); licht((-3,-3,4),(0,0,0),1.5,260,(1,.96,.9)); licht((3,-3,0),(0,0,0),3,40)
    ph=(1+5**.5)/2; ik=[np.array(p,float) for a in(-1,1) for b in(-1,1) for p in((0,a,b*ph),(a,b*ph,0),(b*ph,0,a))]; ik=[p/np.linalg.norm(p) for p in ik]   # 12 Fünfecke
    R=Vector((.35,.5,.2)); 
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=9,radius=1); o=bpy.context.object; me=o.data; me.materials.append(mat('w',(.86,.86,.84),(.93,.93,.92),30,.35,0,.05,.4)); me.materials.append(mat('s',(.015,.015,.018),(.03,.03,.035),30,.35,0,.05,.4))
    V=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); IK=np.array(ik)
    # Ecken des Ikosaederstumpfs
    ec=[]; L=min(np.linalg.norm(ik[0]-p) for p in ik[1:])
    for i in range(12):
        for j in range(12):
            if i!=j and np.linalg.norm(ik[i]-ik[j])<L*1.05: ec.append(((ik[i]*2+ik[j])/3,i,j))
    kanten=[]
    for a in range(60):
        for b in range(a):
            if np.linalg.norm(ec[a][0]-ec[b][0])<L/3*1.05: kanten.append((ec[a][0],ec[b][0]))
    D=np.full(len(V),9.)
    for a,b in kanten:
        q=np.clip(((V*.93-a)@(b-a))/((b-a)@(b-a)),0,1); pp=a+q[:,None]*(b-a); pp/=np.linalg.norm(pp,axis=1)[:,None]; D=np.minimum(D,np.linalg.norm(V-pp,axis=1))
    V=V*(1-.045*np.exp(-(D/.020)**2)+.02*np.minimum(1,D/.12))[:,None]; me.vertices.foreach_set('co',V.ravel()); me.update()
    fl=np.empty(len(me.polygons)*3); me.polygons.foreach_get('center',fl); fl=fl.reshape(-1,3); fl/=np.linalg.norm(fl,axis=1)[:,None]; F=[]
    dd=fl@IK.T; nah=dd.argmax(1); sk=[]                       # im Fünfeck: vor allen fünf Kanten
    drin=np.ones(len(fl),bool)
    for i in range(12):
        nb=[j for j in range(12) if j!=i and np.linalg.norm(ik[i]-ik[j])<L*1.05]; idx=nah==i
        g_=fl[idx]/(fl[idx]@ik[i])[:,None]; gut=np.ones(len(g_),bool)
        for j in nb:
            for k_ in nb:
                if k_<j and np.linalg.norm(ik[j]-ik[k_])<L*1.05:  # Kante zwischen zwei Nachbarn
                    mitte=ik[i]+((ik[j]+ik[k_])/2-ik[i])/3; q=mitte-ik[i]*(mitte@ik[i]); q/=np.linalg.norm(q); gut&=(g_@q)<(mitte@q)/(mitte@ik[i])
        drin[idx]=gut
    me.polygons.foreach_set('material_index',drin.astype(int)); me.polygons.foreach_set('use_smooth',[True]*len(fl)); o.rotation_euler=(.5,.35,.2)
elif SZ in ('dose','kamera'):
    def dreh(prof,m,phi=(0,2*PI),n=160,achse='z',ms=None):
        """geschlossenes Profil (Lage, Radius) um die Achse drehen; ms = Farbe der Schnittflächen"""
        k=len(prof); voll=abs(phi[1]-phi[0]-2*PI)<1e-6; v=[]
        for a in np.linspace(*phi,n+1):
            for x,r in prof: v.append((r*math.cos(a),r*math.sin(a),x) if achse=='z' else (x,r*math.sin(a),r*math.cos(a)))
        f=[(a*k+i,a*k+(i+1)%k,(a+1)*k+(i+1)%k,(a+1)*k+i) for a in range(n) for i in range(k)]; q=len(f)
        if not voll: f+=[tuple(range(k)),tuple(n*k+i for i in range(k))[::-1]]
        me=bpy.data.meshes.new('d'); me.from_pydata(v,[],f); me.materials.append(m); me.materials.append(ms or m); me.polygons.foreach_set('material_index',[0]*q+[1]*(len(f)-q)); o=bpy.data.objects.new('d',me); sc.collection.objects.link(o)
        import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[i<q for i in range(len(f))]); x=o.modifiers.new('e','EDGE_SPLIT'); x.split_angle=.6; return o
    if SZ=='dose':
        kamera((0,-42,17),(0,0,5.4),88,1.1); licht((-16,-18,24),(0,0,5),8,9000,(1,.96,.9)); licht((18,-14,6),(0,0,5),10,2600,(.86,.93,1))
        blech=mat('Blech',(.62,.63,.64),(.74,.75,.76),.7,.26,0,.03,0,0,1); w=[(0,0),(0,3.75),(.12,3.95),(.35,3.95),(.5,3.72)]
        for z in np.linspace(.5,10.4,150): t=(z-1.8)/7.4; w.append((z,3.72+(.075*math.sin(t*2*PI*9) if 0<t<1 else 0)))
        w+=[(10.55,3.95),(10.8,3.95),(10.92,3.86),(10.86,3.66),(10.45,3.60),(10.45,3.1),(10.56,2.95),(10.56,2.2),(10.46,2.05),(10.46,0)]; dreh(w,blech)
    else:
        kamera((-2.2,-46,9),(-2.2,0,.55),70,.66); licht((-20,-24,26),(-2,0,0),10,15000,(1,.96,.9)); licht((20,-24,4),(0,0,0),12,5200,(.86,.93,1))
        geh=mat('Gehaeuse',(.018,.019,.021),(.035,.036,.04),30,.55,0,.35,.15); schn=mat('Schnitt',(.42,.45,.47),(.52,.55,.57),6,.6,0,.1); innen=mat('Innen',(.05,.055,.06),(.09,.095,.10),12,.8); gummi=mat('Gummi',(.012,.012,.013),(.025,.025,.027),30,.85,0,.6); met=mat('Metall',(.55,.56,.58),(.68,.69,.70),6,.3,0,0,0,0,1); rot=mat('Sensor',(.10,.30,.36),(.20,.18,.42),.8,.12,0,0,1); gruen=mat('Platine',(.02,.16,.08),(.03,.24,.12),4,.5)
        def quader(x0,x1,y0,y1,z0,z1,m,f=.12):
            bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)); o=bpy.context.object; o.scale=(x1-x0,y1-y0,z1-z0); bpy.ops.object.transform_apply(location=False,scale=True); o.data.materials.append(m)
            if f: b=o.modifiers.new('b','BEVEL'); b.width=f; b.segments=4
            return o
        # Gehäuse als Schale, vorn (y < 0) offen; helle Leisten zeigen die Schnittkante
        for x0,x1,z0,z1 in ((0,.5,-4.6,-3.4),(0,.5,3.4,4.8),(5.9,6.5,-4.6,4.8),(0,6.5,-5.1,-4.5),(0,6.5,4.6,5.2)): quader(x0,x1,0,5,z0,z1,geh,.08); quader(x0,x1,-.05,.02,z0,z1,schn,.02)
        quader(0,6.5,4.8,5.2,-5,5,innen,0); quader(1.4,5.2,.3,4.6,5.2,6.9,geh,.6); quader(2.2,3.6,1.6,3,6.9,7.15,met,.1); quader(5.0,5.9,1,3,5.1,5.75,met,.15)
        quader(4.6,4.85,.0,3.6,-2.4,2.4,rot,.03); quader(4.85,5.15,0,3.9,-2.8,2.8,gruen,.03); quader(5.2,5.55,0,3.9,-3.4,3.4,innen,.03)
        H=(0,PI)
        dreh([(-9.6,3.75),(-9.6,4.15),(-6.9,4.15),(-6.7,3.95),(-3.2,3.95),(-3.0,4.05),(-.9,4.05),(-.7,3.6),(.4,3.5),(.4,3.2),(-9.0,3.2)],geh,H,160,'x',schn)
        for i in range(26): x=-6.5+i*.125; dreh([(x,3.9),(x,4.10),(x+.07,4.10),(x+.07,3.9)],gummi,H,90,'x',gummi)
        dreh([(-8.9,3.2),(-8.9,3.75),(-8.75,3.75),(-8.75,3.2)],met,H,120,'x',met)
        gl=bpy.data.materials.new('Glas'); gl.use_nodes=True; n=gl.node_tree.nodes; l=gl.node_tree.links; n.clear(); g_=n.new('ShaderNodeBsdfPrincipled'); o_=n.new('ShaderNodeOutputMaterial'); l.new(g_.outputs[0],o_.inputs[0]); g_.inputs['Base Color'].default_value=(.62,.84,.90,1); g_.inputs['Roughness'].default_value=.04; g_.inputs['Transmission Weight'].default_value=.55; g_.inputs['IOR'].default_value=1.3; g_.inputs['Coat Weight'].default_value=1
        def linse(x,d,r,w1,w2):
            R=np.linspace(0,r,26); a=[(x-d/2-w1*(1-(q/r)**2),max(q,.0005)) for q in R]; b=[(x+d/2+w2*(1-(q/r)**2),max(q,.0005)) for q in R[::-1]]; dreh(a+b,gl,H,120,'x',gl)
        linse(-7.7,.55,3.15,.95,.55); linse(-5.6,.35,2.9,.45,-.30); linse(-2.2,.45,2.6,.35,.75); linse(-.4,.35,2.5,.2,.35)
        dreh([(-4.15,1.25),(-4.15,3.2),(-3.98,3.2),(-3.98,1.25)],innen,H,120,'x',met)
        for i in range(7): a=i*PI/7+.1; quader(-4.25,-4.17,0,.02,0,.02,innen,0)
elif SZ=='klasse':                                            # Blick aus der letzten Reihe, Schärfe liegt auf dem Buch (Kurzsichtigkeit), Maße in m
    import os
    from PIL import Image, ImageDraw, ImageFont
    SCHRIFT=os.environ['ANDIKA']; TMP=os.path.dirname(AUS)
    def bildmat(name,img,rau=.8):
        img.save(TMP+'/'+name+'.png'); m=bpy.data.materials.new(name); m.use_nodes=True; nn=m.node_tree.nodes; ll=m.node_tree.links; b=nn.get('Principled BSDF'); t=nn.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(TMP+'/'+name+'.png'); ll.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rau; return m
    def flaeche(P,m,nx=1):
        """Fläche mit Bild: P(u,v) -> Ort, nx Streifen"""
        v=[P(i/nx,j) for i in range(nx+1) for j in (0,1)]; me=bpy.data.meshes.new('f'); me.from_pydata(v,[],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(nx)]); uv=me.uv_layers.new()
        for i in range(nx):
            for k,(a,b) in enumerate(((i,0),(i+1,0),(i+1,1),(i,1))): uv.data[4*i+k].uv=(a/nx,b)
        o=bpy.data.objects.new('f',me); sc.collection.objects.link(o); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*nx); return o
    def kasten(a,b,m,kante=.006):
        a,b=np.array(a,float),np.array(b,float); bpy.ops.mesh.primitive_cube_add(size=1,location=tuple((a+b)/2)); o=bpy.context.object; o.scale=tuple(b-a); bpy.ops.object.transform_apply(location=False,scale=True); x=o.modifiers.new('b','BEVEL'); x.width=kante; x.segments=3; o.data.materials.append(m); return o
    F=lambda g:ImageFont.truetype(SCHRIFT,g)
    t=Image.new('RGB',(1800,720),(38,72,56)); d=ImageDraw.Draw(t); r_=np.random.default_rng(3)
    for _ in range(260): x,y=r_.integers(-200,1800),r_.integers(0,720); d.line([(x,y),(x+r_.integers(150,500),y+r_.integers(-40,40))],fill=(44,80,63),width=int(r_.integers(6,26)))
    d.text((110,90),'Hausaufgabe bis Freitag:',font=F(118),fill=(238,238,230)); d.text((110,290),'Buch S. 84, Nr. 3 bis 5',font=F(118),fill=(238,238,230)); d.text((110,490),'Test am 14.1.',font=F(118),fill=(250,226,120))
    def seite(titel,zeilen,bild=False):
        q=Image.new('RGB',(1000,1360),(247,244,234)); d=ImageDraw.Draw(q); d.text((90,90),titel,font=F(104),fill=(30,60,45)); y=280
        if bild:
            a=Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../assets/garden/bilder/auge/schnitt.webp')).convert('RGBA'); a.thumbnail((760,660)); q.paste(a,(120,y),a); y+=720
        for z in zeilen: d.text((90,y),z,font=F(58),fill=(30,30,30)); y+=92
        return q
    wand=mat('Wand',(.62,.60,.53),(.68,.66,.58),.6,.9,0,.1); boden=mat('Boden',(.20,.17,.13),(.27,.23,.17),3,.5,0,.1); holz=mat('Holz',(.42,.26,.12),(.58,.39,.21),6,.45,0,.15,.2); stahl=mat('Stahl',(.12,.13,.14),None,5,.35,0,0,0,0,.8); alu=mat('Alu',(.6,.6,.58),None,5,.3,0,0,0,0,.8)
    kasten((-4.2,6.2,0),(4.2,6.3,3.1),wand,0); kasten((-4.2,-2,-.1),(4.2,6.3,0),boden,0); kasten((-4.3,-2,0),(-4.2,6.3,3.1),wand,0)
    flaeche(lambda u,v:(-2.0+4.0*u,6.14,.95+1.6*v),bildmat('tafel',t))
    for a,b in (((-2.07,6.10,2.55),(2.07,6.2,2.61)),((-2.07,6.04,.88),(2.07,6.2,.95)),((-2.07,6.10,.9),(-2.0,6.2,2.6)),((2.0,6.10,.9),(2.07,6.2,2.6))): kasten(a,b,alu)
    for x in (-3.55,3.35): kasten((x-.35,6.15,1.2),(x+.35,6.19,2.1),mat('Plakat%d'%x,(.75,.70,.55),(.35,.50,.40),5,.8,0,0),0)
    for y in (3.9,2.5,1.1):                                   # Tischreihen mit Stühlen
        for x in (-2.6,-.05,2.5):
            kasten((x-.65,y,.70),(x+.65,y+.5,.73),holz); kasten((x-.45,y-.42,.42),(x-.02,y-.05,.45),holz); kasten((x+.05,y-.42,.42),(x+.48,y-.05,.45),holz); kasten((x-.45,y-.46,.62),(x-.02,y-.44,.86),holz); kasten((x+.05,y-.46,.62),(x+.48,y-.44,.86),holz)
            for a in (-.6,.6): kasten((x+a-.015,y+.05,0),(x+a+.015,y+.08,.7),stahl); kasten((x+a-.015,y+.42,0),(x+a+.015,y+.45,.7),stahl)
            for a in (-.43,-.04,.07,.46): kasten((x+a-.01,y-.45,0),(x+a+.01,y-.43,.86),stahl)
    kasten((-.75,-.62,.715),(.75,-.02,.745),holz,.008)         # eigener Tisch mit Buch
    kasten((-.250,-.345,.746),(.190,-.045,.752),mat('Deckel',(.05,.22,.14),None,5,.5,0,0),.002)
    woelb=lambda u:.012+.020*math.sin(min(1,u*1.15)*PI*.62)
    for s,q in ((-1,seite('Das Auge',['Das Licht fällt durch','die Pupille ins Auge.'],True)),(1,seite('Sehen',['Die Linse bündelt','das Licht.','','Auf der Netzhaut','entsteht ein Bild.','','Der Sehnerv leitet','die Signale','zum Gehirn.']))):
        def P(u,v,s=s): w=(1-u) if s<0 else u; return (-.03+s*.213*w,-.338+.286*v,.752+woelb(w)*(1 if w>.02 else .2))
        flaeche(P,bildmat('seite%d'%s,q),30)
    haut(rohr([(.30,-.30,.752),(.36,-.12,.752)],[.0045,.0045],12,6),mat('Stift',(.75,.12,.05),None,5,.3,0,0,.6),.001,1)
    ca=kamera((-.02,-.86,1.24),(-.01,.60,.945),21,.62); ca.clip_start=.01; ca.dof.use_dof=True; ca.dof.focus_distance=.72; ca.dof.aperture_fstop=.5
    licht((-3.6,2.2,2.6),(0,3,.8),2.4,170,(.92,.96,1)); licht((0,1.0,3.0),(0,1.2,0),3,110,(1,.97,.9)); licht((0,4.6,3.0),(0,5.6,1.2),2,60,(1,.97,.9))
elif SZ=='domino':                                            # Reihe aus Dominosteinen, vorn fallen sie schon; Maße in cm
    weiss=mat('Stein',(.80,.77,.68),(.86,.83,.75),3,.28,.1,0,.5); punkt=mat('Punkt',(.02,.02,.02),None,5,.3,0,0,.4)
    H,Q,D,AB=4.8,2.4,.8,2.7; from mathutils import Matrix
    for i in range(15):
        a=[74,70,66,62,57,50,40,27,12,0][i] if i<10 else 0; bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=(D,Q,H); bpy.ops.object.transform_apply(location=False,scale=True); x=o.modifiers.new('b','BEVEL'); x.width=.12; x.segments=5; o.data.materials.append(weiss)
        teile=[o]; bpy.ops.mesh.primitive_cube_add(size=1,location=(-D/2,0,0)); l_=bpy.context.object; l_.scale=(.03,Q*.8,.08); l_.data.materials.append(punkt); teile.append(l_)
        muster={1:[(0,0)],2:[(-1,1),(1,-1)],3:[(-1,1),(0,0),(1,-1)],4:[(-1,1),(1,1),(-1,-1),(1,-1)],5:[(-1,1),(1,1),(0,0),(-1,-1),(1,-1)],6:[(-1,1),(1,1),(-1,0),(1,0),(-1,-1),(1,-1)]}
        for mz,za in ((H/4,(i*2)%6+1),(-H/4,(i*5+2)%6+1)):
            for y,z in muster[za]: k=kugel((-D/2,y*.62,mz+z*.62),.21,(.16,1,1)); k.data.materials.append(punkt); teile.append(k)
        M=Matrix.Translation((i*AB+D/2,0,0))@Matrix.Rotation(math.radians(a),4,'Y')@Matrix.Translation((-D/2,0,H/2)); bpy.context.view_layer.update()
        for q in teile: q.matrix_world=M@q.matrix_world
    kamera((-13,-44,17),(18.5,0,1.7),50,.42); licht((-10,-26,34),(14,0,0),12,24000,(1,.96,.9)); licht((40,-20,14),(20,0,0),14,7000,(.88,.94,1))
else:                                                         # Hände (cm) und Herd
    hm=mat('Haut',(.46,.23,.14),(.62,.36,.24),.9,.46,.35,.10,.05); na=mat('Nagel',(.70,.42,.34),(.78,.52,.43),1,.25,.3,0,.5); st=mat('Stoff',(.03,.12,.10),(.06,.19,.15),3,.9,0,.9)
    flach=SZ=='hand-flach'
    def finger(wurzel,ri,laengen,r,beug,quer):
        """drei Glieder, beug = Winkel je Gelenk zur Handfläche (−y)"""
        P=[np.array(wurzel,float)]; d=np.array(ri,float); d/=np.linalg.norm(d); a=0; R=[r]; D=[d]
        for ln,b in zip(laengen,beug):
            a+=b; dd=d*math.cos(a)+np.array([0,-1,0])*math.sin(a); P.append(P[-1]+dd*ln); R.append(R[-1]*.90); D.append(dd)
        t=rohr(P,R,20,36)+[kugel(p,q*1.05) for p,q in zip(P[1:-1],R[1:-1])]
        dd=D[-1]; hoch=np.cross(np.cross(dd,[0,-1,0]),dd); hoch/=np.linalg.norm(hoch); return t,(P[-1]-dd*.25-hoch*R[-1]*.82,dd,hoch,R[-1])
    teile=[]; naegel=[]
    bg=[(.10,.18,.12)]*4 if flach else [(.18,.30,.22),(.20,.36,.26),(.24,.42,.30),(.30,.50,.36)]
    W=[((-9.2,.2,3.1),(-1,0,.07),(4.1,2.6,2.0),.92),((-9.6,.0,1.05),(-1,0,.01),(4.6,3.0,2.1),.95),((-9.2,.1,-.95),(-1,0,-.05),(4.2,2.8,2.0),.90),((-8.3,.3,-2.8),(-1,0,-.12),(3.3,2.0,1.8),.76)]
    for (p,ri,ln,r),b in zip(W,bg):
        t,nn=finger(p,ri,ln,r,b,0); teile+=t; naegel.append(nn); teile+=rohr([(0,0,p[2]*.45),(-4.5,.15,p[2]*.86),p],[1.45,1.42,r*1.12],20,24)
    teile+=[kugel((-5,-.35,0),3.1,(1.3,.42,1.05)),kugel((-2.8,-.95,2.3),1.75,(1.5,.75,1))]+rohr([(0,0,0),(5,0,0),(16,0,0)],[1.95,2.15,2.9],28,30)
    dt=rohr([(-2.2,-1.1,2.3),(-5.2,-2.3,4.0),(-8.3,-2.9,4.2),(-11.0,-2.8,3.4)] if not flach else [(-2.2,-.8,2.3),(-4.6,-1.2,4.9),(-7.2,-1.3,6.2),(-9.6,-1.3,6.7)],[1.55,1.18,1.06,.86],24,44)
    if SZ=='daumen': [bpy.data.objects.remove(x) for x in teile]; o=haut(dt,hm,.10,8)
    elif SZ=='herd': [bpy.data.objects.remove(x) for x in teile+dt]
    else:
        if flach: teile+=dt
        else: [bpy.data.objects.remove(x) for x in dt]
        o=haut(teile,hm,.13,9); o2=haut(rohr([(6.5,0,0),(9,.0,0),(20,0,0)],[2.75,2.95,3.7],36,40),st,.12,3,.10)
        if flach:
            for p,dd,hoch,r in naegel:
                q=kugel((0,0,0),1,(.80,r*.30,r*.68)); q.location=p-hoch*.02; M=np.stack([-dd,-hoch,np.cross(-dd,-hoch)],1); from mathutils import Matrix; q.rotation_euler=Matrix(M.tolist()).to_euler(); q.data.materials.append(na); q.data.polygons.foreach_set('use_smooth',[True]*len(q.data.polygons))
    if SZ in ('hand','daumen'): kamera((-7,-70,8),(-4.6,0,1),70,.62); licht((-20,-30,34),(-5,0,0),12,22000,(1,.95,.88)); licht((26,-30,-4),(-4,0,0),20,5000,(.88,.94,1))
    else:
        if flach:
            for x in list(sc.objects):
                if x.type=='MESH': bpy.context.view_layer.update(); from mathutils import Matrix; x.matrix_world=Matrix.Translation((0,0,5.2))@Matrix.Rotation(-.10,4,'Y')@Matrix.Rotation(PI/2,4,'X')@x.matrix_world
        kamera((-5,-46,27),(-4,0,2.5),58,.62); licht((-24,-20,40),(-5,0,0),14,26000,(1,.96,.9)); licht((-7,0,1),(-7,0,6),14,2600 if flach else 0,(1,.16,.03))
    if SZ=='herd':
        glas=mat('Ceran',(.006,.006,.007),(.012,.012,.013),3,.09,0,0,1); me=bpy.data.meshes.new('p'); me.from_pydata([(-70,-34,0),(60,-34,0),(60,44,0),(-70,44,0)],[],[(0,1,2,3)]); o=bpy.data.objects.new('p',me); sc.collection.objects.link(o); me.materials.append(glas)
        glut=mat('Glut',(1,.055,.004),None,4,.5,0,0,0,2.0); grau=mat('Druck',(.35,.35,.35),None,4,.5,0,0)
        def ring(x,y,r0,r1,z,m,k=160):
            v=[(x+r*math.cos(2*PI*i/k),y+r*math.sin(2*PI*i/k),z) for r in(r0,r1) for i in range(k)]; me=bpy.data.meshes.new('ri'); me.from_pydata(v,[],[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)]); o=bpy.data.objects.new('ri',me); sc.collection.objects.link(o); me.materials.append(m)
        for i in range(13): ring(-9,0,1.1+i*.78,1.1+i*.78+.40,.03,glut)
        ring(-9,0,11.6,11.8,.03,grau); ring(26,12,8.6,8.8,.03,grau); ring(24,-19,6.6,6.8,.03,grau); ring(-36,16,7.6,7.8,.03,grau)
        me=bpy.data.meshes.new('w'); me.from_pydata([(-160,60,-20),(160,60,-20),(160,60,90),(-160,60,90)],[],[(0,1,2,3)]); o=bpy.data.objects.new('w',me); sc.collection.objects.link(o); me.materials.append(mat('Wand',(.10,.13,.12),(.13,.16,.15),.1,.9,0,0))
sc.render.film_transparent=frei
sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=S; c.use_adaptive_sampling=True; c.adaptive_threshold=.02; c.use_denoising=True; c.max_bounces=6; c.sample_clamp_indirect=6
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.2
sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA' if frei else 'RGB'; sc.render.filepath=AUS; bpy.ops.render.render(write_still=True)
