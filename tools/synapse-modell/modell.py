"""Synapse, aufgeschnitten. Aufruf: python3 modell.py SAMPLES BREITE AUSGABE [MODUS]
MODUS für den Film (siehe FILM.md): platte = Ruhe, ohne die 3 bewegten Bläschen und ohne Transmitter im Spalt;
stufe:0 bis stufe:1 = 3 Bläschen an der Membran, geschlossen bis offen (nur Ausschnitt); paesse = Ort jeder Stelle (EXR);
teile = ein Bläschen und ein Transmitter einzeln, durchsichtiger Grund."""
import bpy, sys, math, numpy as np
from mathutils import Vector
S,B,AUS=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
MODUS=sys.argv[4] if len(sys.argv)>4 else ''; FILM=bool(MODUS); AUF=float(MODUS[6:]) if MODUS.startswith('stufe') else -1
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
from mathutils import noise
def beulen(n,l,b,skala,st,d,det=5,vor=.35):
    """Zellmembran: feine Körnchen (Voronoi) und weiches Rauschen"""
    v=n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=skala; l.new(ort(n),v.inputs['Vector']); z=rausch(n,l,ort(n),skala*.12,det)
    m=n.new('ShaderNodeMath'); m.operation='MULTIPLY_ADD'; l.new(v.outputs['Distance'],m.inputs[0]); m.inputs[1].default_value=-vor; l.new(z,m.inputs[2]); beule(n,l,b,m.outputs[0],st,d); return z
def haut(name,c1,c2,sk=70,st=.5,sss=.35,rad=(1,.45,.3),coat=.18,rau=.42):
    m,n,l,b=mat(name,c1,rau,sss,rad,coat); z=beulen(n,l,b,sk,st,.02); faerben(n,l,b,z,c1,c2,.38,.62); return m
M_aussen=haut('Membran',(.62,.33,.27),(.86,.60,.48)); M_schnitt=haut('MembranSchnitt',(.86,.62,.42),(.97,.84,.66),110,.5)
M_innen=haut('Innen',(.70,.36,.30),(.90,.60,.48),34,.55)
N_aussen=haut('Naechste',(.24,.40,.38),(.48,.64,.57),70); N_schnitt=haut('NaechsteSchnitt',(.62,.74,.62),(.86,.92,.80),110); N_innen=haut('NaechsteInnen',(.27,.44,.41),(.52,.69,.61),30,.6)
M_blase=haut('Blaeschen',(.44,.36,.62),(.78,.70,.87),95,.75,.45,(.7,.5,1),.3,.36); M_blaseS=haut('BlaeschenSchnitt',(.80,.74,.88),(.93,.89,.96),160,.3)
M_bote,n,l,b=mat('Transmitter',(.93,.62,.10),.3,.25,(1,.6,.2),coat=.4)
M_rez=haut('Rezeptor',(.07,.20,.46),(.18,.38,.68),60,.5,.2,(.3,.5,1),.35,.35); M_tra=haut('Transporter',(.10,.36,.20),(.28,.58,.34),60,.5,.2,(.4,1,.5),.3,.35)
M_mito=haut('Mito',(.52,.17,.08),(.78,.36,.18),60,.5); M_mitoS=haut('MitoSchnitt',(.86,.50,.28),(.96,.70,.44),90,.4); M_mitoI=haut('MitoInnen',(.44,.11,.06),(.66,.25,.13),50,.5)
M_rohr=haut('Rohr',(.62,.60,.44),(.82,.80,.62),120,.6); M_faden=haut('Faden',(.78,.60,.48),(.90,.74,.62),90,.3)
def versatz(P,d):
    P=np.array(P); t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; return P+np.stack([t[:,1],-t[:,0]],1)*d
def glatt(pts,n=150):
    from scipy.interpolate import PchipInterpolator, CubicSpline
    P=np.array(pts,float); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=np.linspace(0,t[-1],n); return np.stack([PchipInterpolator(t,P[:,0])(q),PchipInterpolator(t,P[:,1])(q)],1)
FL=.62                                                       # Membran am Spalt
aus=glatt([(-3.9,.30),(-3.2,.29),(-2.5,.30),(-2.05,.34),(-1.75,.50),(-1.45,.76),(-1.05,.98),(-.6,1.08),(-.1,1.09),(.28,1.02),(.50,.88),(.60,.70),(FL,.5),(FL,.25),(FL,.0003)]); inn=versatz(aus,.062); inn[-1]=(FL-.062,.0003); inn[:,1]=np.maximum(inn[:,1],.0003)
def welle(st,saat):
    def f(i,x,r,p):
        q=min(1,r/.25)*(1 if x<.35 else max(.12,(FL-x)/.27) if x<FL else .12)
        n=noise.noise(Vector((x*1.5+saat,math.sin(p)*r*1.5,math.cos(p)*r*1.5)))+.45*noise.noise(Vector((x*4,math.sin(p)*r*4+saat,math.cos(p)*r*4))); return x,max(.0003,r+st*n*q)
    return f
def schale(name,a,i,mats,st,saat,n=360):
    P=[tuple(p) for p in a]+[tuple(p) for p in i[::-1]]; k=len(a); o=dreh(name,P,[mats[0],mats[2]],n=n,stoer=welle(st,saat)); o.data.materials.append(mats[1])
    for f in o.data.polygons:                                # innen eigenes Material
        if len(f.vertices)==4 and all((v%(2*k))>=k-1 for v in f.vertices): f.material_index=2
    return o
kn=schale('Endknoepfchen',aus,inn,(M_aussen,M_innen,M_schnitt),.075,3.1)
# geöffnete Bläschen: Form in die Membran schneiden
def halb(name,r,x,z,mats,innen=0,stufen=26,n=64):
    ph=np.linspace(.0008,PI-.0008,stufen); P=[(-r*math.cos(t),r*math.sin(t)) for t in ph]
    if innen: P+=[(-innen*math.cos(t),innen*math.sin(t)) for t in ph[::-1]]
    o=dreh(name,P,mats,n=n); o.location=(x,0,z); return o
def bool_(o,w,art):
    m=o.modifiers.new('b','BOOLEAN'); m.operation=art; m.object=w; m.solver='EXACT'; m.material_mode='TRANSFER' if FILM else 'INDEX'; bpy.context.view_layer.objects.active=o; bpy.ops.object.modifier_apply(modifier='b'); bpy.data.objects.remove(w)
OFFEN=[(.40,.125),(.035,.125),(-.40,.125)] if FILM else [(.33,.135),(-.30,.145)]
START=[(.02,.47),(-.20,.03),(.0,-.44)]                       # Film: hier warten die 3 Bläschen
for z,r in OFFEN if not FILM or AUF>=0 else []:
    w=halb('w',r,FL-r*.92,z,[M_blase,M_blaseS]); bool_(kn,w,'UNION')
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=r-.042,location=(FL-r*.92,0,z)); w=bpy.context.object; w.data.materials.append(M_blase); w.data.polygons.foreach_set('use_smooth',[True]*len(w.data.polygons)); bool_(kn,w,'DIFFERENCE')
    if FILM and AUF<.02: continue
    bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=r*.50*(AUF if FILM else 1),depth=.34,location=(FL,0,z),rotation=(0,PI/2,0)); w=bpy.context.object; w.data.materials.append(M_blaseS); bool_(kn,w,'DIFFERENCE')
# nächste Zelle
NX=.90; naus=glatt([(NX,.0003),(NX,.4),(NX,.8),(NX+.04,1.02),(NX+.20,1.22),(NX+.55,1.42),(NX+1.1,1.62),(NX+1.9,1.80),(NX+3.4,1.95)]); ninn=versatz(naus,.066); ninn[0]=(NX+.066,.0003)
def nw(i,x,r,p):
    q=min(1,max(0,(x-NX-.12)/.3)); return x,max(.0003,r+.09*q*noise.noise(Vector((x*1.6+9,math.sin(p)*r*1.6,math.cos(p)*r*1.6))))
P=[tuple(p) for p in naus]+[tuple(p) for p in ninn[::-1]]; k=len(naus); nz=dreh('NaechsteZelle',P,[N_aussen,N_schnitt],n=360,stoer=nw); nz.data.materials.append(N_innen)
for f in nz.data.polygons:
    if len(f.vertices)==4 and all((v%(2*k))>=k-1 for v in f.vertices): f.material_index=2
dreh('Dichte',[(NX+.07,.0003),(NX+.07,.80),(NX+.12,.78),(NX+.155,.5),(NX+.15,.0003)],[haut('DichteM',(.10,.24,.27),(.26,.42,.42),60,.8)]*2,phi=(.004,PI-.004),stoer=lambda i,x,r,p:(x+(.03*noise.noise(Vector((r*9*math.sin(p),r*9*math.cos(p),i)))if i in(2,3)else 0),r))
# ---------- viele kleine Teile als Instanzen
def netz_von(name,mats,ops):
    ops(); o=bpy.context.object; me=o.data; me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.clear(); [me.materials.append(m) for m in mats]; bpy.data.objects.remove(o); return me
def kopie(me,ort_,sk=(1,1,1),rot=(0,0,0)):
    o=bpy.data.objects.new(me.name,me); sc.collection.objects.link(o); o.location=ort_; o.scale=sk; o.rotation_euler=rot; return o
KUGEL=netz_von('Kugel',[M_blase],lambda:bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=20,radius=1)); BOTE=netz_von('Bote',[M_bote],lambda:bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1))
from scipy.interpolate import interp1d
wand=interp1d(inn[:-12,0],inn[:-12,1],bounds_error=False,fill_value=(.2,.45))
MITO=[(-1.02,.44,.46,.21,.30),(-.78,-.56,.42,.20,-.22)]
def in_mito(x,y,z,r):
    for a,c,L,R,w in MITO:
        dx,dz=x-a,z-c; u=dx*math.cos(w)+dz*math.sin(w); v=-dx*math.sin(w)+dz*math.cos(w)
        if (u/(L+r+.03))**2+(v/(R+r+.03))**2+(y/(R+r+.03))**2<1: return True
    return False
BL=[]
def frei(x,y,z,r): return all((x-a)**2+(y-b)**2+(z-c)**2>(r+s+.008)**2 for a,b,c,s in BL)
for z,r in OFFEN: BL.append((FL-r*.92,0,z,r+.01))
def im_weg(x,z,r):                                           # Film: der Weg der 3 Bläschen bleibt vorn frei
    for (sx,sz),(oz,o) in zip(START,OFFEN):
        for q in np.linspace(0,1,12):
            if math.hypot(x-(sx+(FL-o*.92-sx)*q),z-(sz+(oz-sz)*q))<r+o+.012: return True
    return False
ver=0
NV=len(OFFEN)
while len(BL)<150 and ver<60000:
    ver+=1; r=rng.uniform(.078,.104); x=.53-abs(rng.normal(0,.62)); y=0 if len(BL)<30 else rng.uniform(0,1.0); z=rng.uniform(-1,1); 
    if x<-1.5 or x+r>FL-.07: continue
    if FILM and y==0 and im_weg(x,z,r): continue
    if 0<y<r*1.02: y=r*1.05
    if math.hypot(y,z)+r>float(wand(x))-.05 or in_mito(x,y,z,r) or not frei(x,y,z,r): continue
    BL.append((x,y,z,r))
for x,y,z,r in BL[NV:]:
    if y==0:
        halb('BlaseOffen',r,x,z,[M_blase,M_blaseS],r-.022,20,48)
        for _ in range(9):
            for _ in range(20):
                p=rng.normal(0,.5,3); p[1]=abs(p[1])
                if np.linalg.norm(p)<1: break
            q=np.array(p)*(r-.045); kopie(BOTE,(x+q[0],.012+q[1]*.8,z+q[2]),(.0165,)*3)
    else: kopie(KUGEL,(x,y,z),(r,r*rng.uniform(.95,1.05),r*rng.uniform(.95,1.05)),tuple(rng.uniform(0,6,3)))
# Transmitter: aus den Öffnungen in den Spalt
for z,r in [] if FILM else OFFEN:
    for _ in range(15): kopie(BOTE,(FL-r*.92+rng.uniform(-.06,.12),abs(rng.normal(0,.03))+.01,z+rng.normal(0,.035)),(.0175,)*3)
    for _ in range(62):
        t=rng.random()**.8; kopie(BOTE,(FL+.02+(NX-FL-.05)*t,abs(rng.normal(0,.03+.16*t)),z+rng.normal(0,.035+.13*t)),(.0175,)*3)
# Rezeptoren: fünf Untereinheiten um eine Pore
def eiweiss(mat_,x,y,z,s,l_=.075,n=5,rad=.030):
    me=EI[mat_]; d=rng.uniform(0,6)
    for i in range(n):
        a=d+2*PI*i/n; kopie(me,(x,max(y,0)+rad*s*math.cos(a)+(.03 if y<.05 else 0),z+rad*s*math.sin(a)),(l_*s,.021*s,.021*s),(0,.10*math.cos(a),.10*math.sin(a)))
EI={m:netz_von(m.name,[m],lambda:bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=1)) for m in (M_rez,M_tra)}
R=[]
for z in np.arange(-.66,.70,.147): R.append((.025,z+rng.normal(0,.012)))
v_=0
while len(R)<52 and v_<4000:
    v_+=1; y,z=rng.uniform(.15,.75),rng.uniform(-.75,.75)
    if y*y+z*z<.62 and all((y-a)**2+(z-b)**2>.0165 for a,b in R): R.append((y,z))
for i,(y,z) in enumerate(R):
    eiweiss(M_rez,NX-.005,y,z,1.12)
    if not FILM and rng.random()<.55 and min(abs(z-.33),abs(z+.30))<.26: kopie(BOTE,(NX-.085,max(0,y)+.012,z+.012),(.0175,)*3)
for y,z in ((.02,.62),(.02,-.62),(.02,.22),(.02,-.18),(.30,.62),(.34,-.55)) if FILM else ((.02,.60),(.02,-.60),(.02,.02),(.30,.62),(.34,-.55)): eiweiss(M_tra,FL-.028,y,z,1.2,.062,3,.022)
# Mitochondrien
for a,c,L,Rm,w in MITO:
    par=bpy.data.objects.new('m',None); sc.collection.objects.link(par); par.location=(a,0,c); par.rotation_euler=(0,-w,0)
    ph=np.linspace(.001,PI-.001,50); el=lambda d:[(-(L-d)*math.copysign(abs(math.cos(t))**.8,math.cos(t)),(Rm-d)*math.sin(t)**.85) for t in ph]
    o=dreh('Mito',el(0)+el(.022)[::-1],[M_mito,M_mitoS],n=90); o.parent=par; o=dreh('MitoInnen',el(.030)+el(.046)[::-1],[M_mitoI,M_mitoS],n=90); o.parent=par
    for i,u in enumerate(np.linspace(-L*.78,L*.78,11)):
        s=1 if i%2 else -1; H=(Rm-.036)*(1-(abs(u)/(L-.03))**2.4)**.5; T_=.013; v=[];n_=22; tief=rng.uniform(.45,.75)
        q=[(H*math.cos(t)*s,H*math.sin(t)) for t in np.linspace(0,PI,n_)]; q=[(max(z_*s,H*(1-2*tief))*s,y_) for z_,y_ in q]
        for d in (-T_,T_): v+=[(u+d+.018*math.sin(z_*22+i),y_,z_) for z_,y_ in q]
        f=[tuple(range(n_)),tuple(range(2*n_-1,n_-1,-1))]+[(j,(j+1)%n_,(j+1)%n_+n_,j+n_) for j in range(n_)]; o=netz('Crista',v,f,[M_mitoS],weich=False); o.parent=par
# Röhrchen im Axon, feine Fäden
cu=bpy.data.curves.new('Rohre','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.019; cu.bevel_resolution=4; cu.materials.append(M_rohr)
for i in range(9):
    z0=-.19+.38*i/8; y0=.035+.10*(i%3)*(1-abs(z0)/.25); s=cu.splines.new('NURBS'); e=rng.uniform(-1.75,-1.35); X=np.linspace(-3.9,e,14); s.points.add(13); s.use_endpoint_u=True
    for j,x in enumerate(X): g=max(0,x+2.1); s.points[j].co=(x,y0+.01*math.sin(j*1.3+i),z0*(1+g*1.1)+.012*math.sin(j*1.1+i*2),1)
sc.collection.objects.link(bpy.data.objects.new('Rohre',cu))
fa=bpy.data.curves.new('Faeden','CURVE'); fa.dimensions='3D'; fa.bevel_depth=.0042; fa.materials.append(M_faden)
for _ in range(420):
    i,j=rng.integers(2,len(BL),2); p,q=np.array(BL[i][:3]),np.array(BL[j][:3])
    if i==j or np.linalg.norm(p-q)>.36: continue
    s=fa.splines.new('NURBS'); s.points.add(3); s.use_endpoint_u=True
    for k_,t in enumerate((0,.33,.66,1)): c=p+(q-p)*t+rng.normal(0,.018,3)*(0<t<1); s.points[k_].co=(c[0],max(.03,c[1]),c[2],1)
sc.collection.objects.link(bpy.data.objects.new('Faeden',fa))
# nächste Zelle innen: Fäden und Körnchen
fn=bpy.data.curves.new('FaedenN','CURVE'); fn.dimensions='3D'; fn.bevel_depth=.0048; fn.materials.append(haut('FadenN',(.36,.53,.47),(.56,.70,.61),90,.3))
for _ in range(75):
    z0=rng.uniform(-.75,.75); y0=abs(rng.normal(0,.45))+.05; w=rng.normal(0,.35); L=rng.uniform(.5,1.7); x0=NX+.13+abs(rng.normal(0,.35)); s=fn.splines.new('NURBS'); s.points.add(5); s.use_endpoint_u=True
    for j in range(6):
        q=j/5; x=x0+L*q; z=z0*(1+.5*q)+w*q+rng.normal(0,.03); m=1.25+.25*min(1,x-NX); s.points[j].co=(x,min(y0,m*.7),max(-m,min(m,z)),1)
sc.collection.objects.link(bpy.data.objects.new('FaedenN',fn))
KORN=netz_von('Korn',[haut('KornM',(.30,.46,.40),(.55,.68,.56),90,.5)],lambda:bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1))
for _ in range(420):
    x=NX+rng.uniform(.2,2.6); y=abs(rng.normal(0,.4))+.03; z=rng.uniform(-1.3,1.3)*min(1,.65+.3*(x-NX)); r=rng.uniform(.012,.024); kopie(KORN,(x,y,z),(r,r,r*1.2))
# Bühne
bg,n,l,b=mat('Grund',(.55,.60,.52),.9,0,spec=.1); netz('Wand',[(-30,2.9,-20),(30,2.9,-20),(30,2.9,20),(-30,2.9,20)],[(0,1,2,3)],[bg])
wo=bpy.data.worlds.new('W'); sc.world=wo; wo.use_nodes=True; n=wo.node_tree.nodes; l=wo.node_tree.links; e=n.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load('/tmp/auge/studio.hdr'); g=n.get('Background') or n.new('ShaderNodeBackground'); l.new(e.outputs[0],g.inputs[0]); g.inputs[1].default_value=.55
if not n.get('World Output'): wout=n.new('ShaderNodeOutputWorld'); l.new(g.outputs[0],wout.inputs[0])
def licht(ort_,ziel,gr,en,farbe=(1,1,1)):
    d=bpy.data.lights.new('L','AREA'); d.size=gr; d.energy=en; d.color=farbe; o=bpy.data.objects.new('L',d); sc.collection.objects.link(o); o.location=ort_; o.rotation_euler=(Vector(ziel)-Vector(ort_)).to_track_quat('-Z','Y').to_euler()
licht((-3.6,-4.2,4.2),(0,.3,0),1.5,330,(1,.965,.91)); licht((4.5,-3.5,.5),(0,.4,0),3,70,(.88,.94,1)); 
ca=bpy.data.cameras.new('K'); k=bpy.data.objects.new('K',ca); sc.collection.objects.link(k); sc.camera=k
ziel=Vector((-.28,.2,0)); k.location=ziel+Vector((-1.9,-8.6,1.9)); k.rotation_euler=(ziel-k.location).to_track_quat('-Z','Y').to_euler(); ca.lens=74
ca.dof.use_dof=True; ca.dof.focus_distance=8.85; ca.dof.aperture_fstop=1.4
sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=S; c.use_adaptive_sampling=True; c.adaptive_threshold=.012; c.use_denoising=True; c.denoising_prefilter='ACCURATE'; c.max_bounces=12; c.transmission_bounces=10; c.transparent_max_bounces=16; c.sample_clamp_indirect=6
sc.render.resolution_x=B; sc.render.resolution_y=B*9//16; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.12
if AUF>=0:                                                    # nur die Wand mit den 3 Bläschen
    sc.render.use_border=True; sc.render.use_crop_to_border=False; sc.render.border_min_x,sc.render.border_max_x,sc.render.border_min_y,sc.render.border_max_y=.63,.725,.22,.78
if MODUS=='teile':
    for o in sc.objects: o.hide_render=o.type!='LIGHT'
    halb('T',.125,.1,0,[M_blase,M_blaseS],.103,40,96); kopie(BOTE,(.76,.12,0),(.10,)*3); sc.render.film_transparent=True; ca.dof.use_dof=False
if MODUS=='platte': np.savez(AUS[:-4]+'.npz',R=np.array(R),OFFEN=np.array(OFFEN),START=np.array(START))
if MODUS=='paesse':
    ca.dof.use_dof=False; c.samples=1; c.use_denoising=False; c.max_bounces=0; bpy.context.view_layer.use_pass_position=True
    sc.render.image_settings.media_type='MULTI_LAYER_IMAGE'; sc.render.image_settings.file_format='OPEN_EXR_MULTILAYER'; sc.render.image_settings.color_depth='32'
else: sc.render.image_settings.file_format='PNG'
sc.render.filepath=AUS; bpy.ops.render.render(write_still=True)
