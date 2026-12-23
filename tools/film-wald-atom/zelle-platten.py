"""Szene Zelle: Querschnitt durch das Blatt, wie im Lichtmikroskop (Durchlicht).
Rechnet wenige große Platten, jede weiter hineingezoomt; zelle-fahrt.py macht daraus die Fahrt (ein Mikroskopbild ist flach).
    python3 zelle-platten.py BREITE SAMPLES ORDNER VERGRÖSSERUNG ...
"""
import bpy,sys,math,random,os,json
from mathutils import Vector,noise
W,S,OUT,STUFEN=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],[float(x) for x in sys.argv[4:]]; os.makedirs(OUT,exist_ok=True); ALLE=[]
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; random.seed(5)
r=sc.render; r.engine='CYCLES'; r.resolution_x=W; r.resolution_y=W*9//16; r.threads_mode='FIXED'; r.threads=4
c=sc.cycles; c.device='CPU'; c.samples=S; c.transparent_max_bounces=90; c.max_bounces=2; c.use_denoising=False; c.use_adaptive_sampling=True; c.adaptive_threshold=.02
sc.view_settings.view_transform='Standard'
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.90,.885,.82,1)
def stoff(name,absorb,art,sk=0,kontrast=0,korn=0):
    """Durchlicht wie im Mikroskop: Farbe = exp(-Absorption * Weglaenge)."""
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; n,l=t.nodes,t.links; n.clear()
    out=n.new('ShaderNodeOutputMaterial'); tr=n.new('ShaderNodeBsdfTransparent'); l.new(tr.outputs[0],out.inputs[0])
    g=n.new('ShaderNodeNewGeometry'); dot=n.new('ShaderNodeVectorMath'); dot.operation='DOT_PRODUCT'; l.new(g.outputs['Normal'],dot.inputs[0]); l.new(g.outputs['Incoming'],dot.inputs[1])
    def M(op,a,b=None):
        q=n.new('ShaderNodeMath'); q.operation=op
        for i,x in enumerate((a,b)):
            if x is None: continue
            if isinstance(x,(int,float)): q.inputs[i].default_value=x
            else: l.new(x,q.inputs[i])
        return q.outputs[0]
    d=M('ABSOLUTE',dot.outputs['Value'])
    if art=='duenn': d=M('MINIMUM',M('DIVIDE',1.0,M('MAXIMUM',d,.001)),16.0)
    else: d=M('ADD',d,M('MULTIPLY',M('POWER',M('SUBTRACT',1.0,d),6.0),.55))   # dunkler Saum durch Brechung
    tc=n.new('ShaderNodeTexCoord'); oi=n.new('ShaderNodeObjectInfo')
    if sk:
        v=n.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=sk; ad=n.new('ShaderNodeVectorMath'); ad.operation='ADD'; l.new(tc.outputs['Object'],ad.inputs[0]); l.new(oi.outputs['Location'],ad.inputs[1]); l.new(ad.outputs[0],v.inputs['Vector'])
        d=M('MULTIPLY',d,M('ADD',1-kontrast*.45,M('MULTIPLY',M('SUBTRACT',.55,v.outputs['Distance']),kontrast*2)))
    if korn:
        z=n.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=korn; z.inputs['Detail'].default_value=6; l.new(g.outputs['Position'],z.inputs['Vector'])
        d=M('MULTIPLY',d,M('MAXIMUM',M('ADD',-1.6,M('MULTIPLY',z.outputs[0],5.2)),.05))
    d=M('MULTIPLY',d,M('ADD',.7,M('MULTIPLY',oi.outputs['Random'],.6)))
    co=n.new('ShaderNodeCombineColor')
    for i,a in enumerate(absorb): l.new(M('EXPONENT',M('MULTIPLY',d,-a)),co.inputs[i])
    l.new(co.outputs[0],tr.inputs[0]); return m
WAND=stoff('Wand',(.060,.052,.085),'duenn'); PLASMA=stoff('Plasma',(.020,.012,.040),'duenn',korn=26)
CHL=[stoff('Chl%d'%i,a,'dick',sk=7.5,kontrast=1.15) for i,a in enumerate([(.66,.34,1.25),(.54,.29,1.12),(.78,.44,1.35)])]
KERN=stoff('Kern',(.20,.22,.20),'dick',sk=5,kontrast=.35); NUC=stoff('Nuc',(.30,.32,.27),'dick'); KRIST=stoff('Koernchen',(.35,.33,.30),'dick')
def netz(name,mat,seg=32,rng=20,f=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=rng,radius=1); o=bpy.context.object; me=o.data; me.name=name
    for v in me.vertices:
        if f: v.co=f(v.co)
    for p in me.polygons: p.use_smooth=True
    me.materials.append(mat); bpy.data.objects.remove(o); return me
def setz(me,loc,sca=(1,1,1),rot=None):
    o=bpy.data.objects.new('o',me); sc.collection.objects.link(o); o.location=loc; o.scale=sca
    if rot is not None: o.rotation_mode='QUATERNION'; o.rotation_quaternion=rot
    return o
CHN=[netz('c%d'%i,CHL[i%3],28,16,lambda v,i=i:Vector((v.x,v.y*(1+.08*noise.noise(v*1.2+Vector((i*7,0,0)))),v.z*(.92+.18*noise.noise(v*.9+Vector((0,i*5,0))))))*(1+.10*noise.noise(v*1.5+Vector((i*3,2,1))))) for i in range(9)]
KN=netz('k',KERN); NN=netz('n',NUC); GN=netz('g',KRIST,10,6)
def zelle(cx,cy,cz,a,b,h,e,saat,nchl,kern=True,buckel=.05):
    s=Vector((saat*3.1,saat*1.7,saat*.9))
    def form(u):   # Punkt auf der Zellwand in Richtung u
        q=(abs(u.x)**e+abs(u.y)**e+abs(u.z)**e)**(-1/e); p=u*q; k=1+buckel*2*noise.noise(p*1.1+s)
        return Vector((p.x*a*k+.05*a*math.sin(p.z*2+saat),p.y*b*k,p.z*h*(1+buckel*noise.noise(p*.8+s))))
    for sk,m in ((1,WAND),(.93,PLASMA)):
        me=netz('w',m,64,72,lambda v:form(v.normalized())*1); o=setz(me,(cx,cy,cz),(sk,sk,1-(1-sk)*a/h))
    orte=[]
    for i in range(nchl*30):
        if len(orte)>=nchl: break
        # gleichmaessig ueber Hoehe, damit lange Zellen rundum besetzt sind
        z=random.uniform(-.97,.97); w=random.uniform(0,6.283); u=Vector((math.cos(w)*a,math.sin(w)*b,z*h)); u=Vector((u.x/a,u.y/b,z)).normalized() if abs(z)>.9 else Vector((math.cos(w),math.sin(w),z))
        p=form(u); nrm=Vector((p.x/a**2,p.y/b**2,(p.z/h)**5/h)).normalized(); r0=random.uniform(.046,.066)
        p=p-nrm*(r0*.62+.018)
        if any((p-q).length<(r0+rq)*.84 for q,rq in orte): continue
        orte.append((p,r0)); rot=nrm.to_track_quat('Z','Y')@Vector((0,0,1)).rotation_difference(Vector((random.gauss(0,.13),random.gauss(0,.13),1)))
        setz(random.choice(CHN),Vector((cx,cy,cz))+p,(r0*random.uniform(1,1.25),r0*random.uniform(.85,1),r0*random.uniform(.42,.6)),rot)
    ALLE.extend((Vector((cx,cy,cz))+q,rq) for q,rq in orte)
    if kern:
        kz=random.uniform(-.5,.4)*h; kx=random.choice((-1,1))*a*.42
        setz(KN,(cx+kx,cy-b*.3,cz+kz),(.098,.085,.112)); setz(NN,(cx+kx+.02,cy-b*.3,cz+kz+.02),(.032,)*3)
    for i in range(int(nchl*.9)):
        w=random.uniform(0,6.28); u=Vector((math.cos(w),math.sin(w),random.uniform(-.95,.95))); p=form(u)*.9; setz(GN,Vector((cx,cy,cz))+p,(random.uniform(.004,.011),)*3)
n=0
for lage,y in enumerate((0,.46)):
    x=-3.2+lage*.21
    while x<3.3:                                     # Palisadenzellen
        b=random.uniform(.19,.245); h=random.uniform(.80,.93); x+=b; n+=1
        zelle(x,y+random.uniform(-.05,.05),.40+(.93-h)+random.uniform(-.03,.02),b,.23,h,4.2,n,random.randint(52,72),kern=lage==0 or random.random()<.4); x+=b-.004
    x=-3.3+lage*.3
    while x<3.4:                                     # obere Haut
        b=random.uniform(.30,.50); x+=b; n+=1; zelle(x,y,1.52,b,.3,random.uniform(.15,.175),3.6,n,0,kern=random.random()<.5,buckel=.07); x+=b-.006
    for i in range(16):                              # Schwammgewebe
        n+=1; zelle(-3.2+i*.43+random.uniform(-.1,.1),y+random.uniform(-.15,.15),-.83-random.choice((0,.0,.42))+random.uniform(-.07,.07),random.uniform(.2,.3),.22,random.uniform(.17,.25),2.5,n,random.randint(14,22),kern=random.random()<.4,buckel=.22)
cd=bpy.data.cameras.new('c'); cam=bpy.data.objects.new('c',cd); sc.collection.objects.link(cam); sc.camera=cam; cd.lens=50; cam.location=(.1,-5.2,.42); cam.rotation_euler=(math.pi/2,0,math.radians(.8))
cd.dof.use_dof=True; cd.dof.focus_distance=5.02
# Ziel: ein Chloroplast vorn, nahe der Bildmitte, den wenige andere verdecken
def bildlage(p):
    q=cam.matrix_world.inverted()@p; return q.x/-q.z*50/36,q.y/-q.z*50/36          # Anteil der Bildbreite, Mitte = 0
bpy.context.view_layer.update()
kand=[(p,rr) for p,rr in ALLE if p.y<-.12 and abs(p.x-.1)<.75 and abs(p.z-.45)<.4]
def stoerung(p): return sum(max(0,1-math.hypot(q.x-p.x,q.z-p.z)/.15)*(3 if q.y<p.y+.1 else 1) for q,_ in ALLE if q!=p)
Z,RZ=min(kand,key=lambda k:stoerung(k[0])-12*k[1]); zx,zy=bildlage(Z); json.dump({"ziel":[zx,zy],"r":RZ,"breite":5.12*.72},open(OUT+"/ziel.json","w")); print("Ziel",Z,RZ,zx,zy,flush=True)
for z in STUFEN:                                 # Zoom auf den Zielpunkt: Bildmitte wandert mit 1/z zum Ziel
    mx,my=zx*(1-1/z),zy*(1-1/z); cd.lens=50*z; cd.shift_x=mx*z; cd.shift_y=my*z; cd.dof.aperture_fstop=.32*z
    r.filepath=f"{OUT}/z{z:g}.png"; bpy.ops.render.render(write_still=True)
