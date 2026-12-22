"""Gemeinsame Teile der Blender-Filme (Jahreszeiten, Plattentektonik, Synapse).

Aufruf eines Films:  python3 <film>.py -- MODUS SAMPLES BREITE F0 F1 AUSGABE
  MODUS film   rendert die Bilder F0 bis F1 nach AUSGABE/f###.png
  MODUS test   rendert nur F0 (Probe)
  MODUS pos    rendert nichts, schreibt AUSGABE/pos.json (Lage der Namen in %)
Nachbearbeitung und Kodieren: film_post.py.
"""
import bpy, bmesh, json, math, os, sys
from mathutils import Vector

ARGV = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["test", "16", "960", "0", "0", "/tmp/b3d/probe"]
MODUS, SAMPLES, RES, F0, F1, AUS = ARGV[0], int(ARGV[1]), int(ARGV[2]), int(ARGV[3]), int(ARGV[4]), ARGV[5]
os.makedirs(AUS, exist_ok=True)


def neu():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SAMPLES
    sc.cycles.use_denoising = True; sc.cycles.use_adaptive_sampling = True
    sc.cycles.max_bounces = 4; sc.cycles.transparent_max_bounces = 8
    sc.render.threads_mode = "FIXED"; sc.render.threads = int(os.environ.get("FADEN", "1"))
    sc.render.film_transparent = True
    sc.render.resolution_x = RES; sc.render.resolution_y = int(RES * 9 / 16); sc.render.resolution_percentage = 100
    sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
    sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"
    w = bpy.data.worlds.new("W"); sc.world = w
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.5, 0.55, 0.65, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = 0.25
    return sc


def welt(farbe, staerke):
    w = bpy.context.scene.world.node_tree.nodes["Background"]
    w.inputs[0].default_value = tuple(farbe) + (1,); w.inputs[1].default_value = staerke


def ease(t):
    t = min(max(t, 0.0), 1.0)
    return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2


def weich(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def mat(name, farbe, rau=0.6, emis=None, alpha=None, metall=0.0, sss=None):
    """Einfaches Material. emis = (Farbe, Stärke). alpha < 1 macht durchsichtig."""
    m = bpy.data.materials.new(name)
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = tuple(farbe) + (1,)
    b.inputs["Roughness"].default_value = rau
    b.inputs["Metallic"].default_value = metall
    if emis:
        b.inputs["Emission Color"].default_value = tuple(emis[0]) + (1,)
        b.inputs["Emission Strength"].default_value = emis[1]
    if alpha is not None:
        b.inputs["Alpha"].default_value = alpha
    if sss:
        b.inputs["Subsurface Weight"].default_value = sss[0]
        b.inputs["Subsurface Radius"].default_value = sss[1]
    return m


def leucht(name, farbe, staerke):
    """Reines Leuchtmaterial. Die Stärke liegt in m['st'] zum Animieren."""
    m = bpy.data.materials.new(name); n = m.node_tree.nodes; l = m.node_tree.links
    n.remove(n["Principled BSDF"])
    em = n.new("ShaderNodeEmission"); em.inputs["Color"].default_value = tuple(farbe) + (1,); em.inputs["Strength"].default_value = staerke
    l.new(em.outputs[0], n["Material Output"].inputs[0])
    return m


def leucht_setzen(m, staerke, farbe=None):
    em = m.node_tree.nodes["Emission"]
    em.inputs["Strength"].default_value = staerke
    if farbe:
        em.inputs["Color"].default_value = tuple(farbe) + (1,)


def objekt(name, me, m=None):
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    if m:
        o.data.materials.append(m)
    return o


def glatt(o):
    for p in o.data.polygons:
        p.use_smooth = True


def profil(name, oben, unten, y0, y1, m=None, u=None):
    """Körper aus einem Querschnitt in der x-z-Ebene, entlang y gezogen.
    oben/unten: gleich lange Listen von (x, z). u: Wert je Punktpaar (für Streifen), landet in UV."""
    bm = bmesh.new()
    n = len(oben)
    vs = []
    for y in (y0, y1):
        reihe_o = [bm.verts.new((x, y, z)) for x, z in oben]
        reihe_u = [bm.verts.new((x, y, z)) for x, z in unten]
        vs.append((reihe_o, reihe_u))
    uvl = bm.loops.layers.uv.new("UVMap")
    flaechen = []
    for s in range(2):
        o_, u_ = vs[s]
        for i in range(n - 1):
            q = [o_[i], o_[i + 1], u_[i + 1], u_[i]] if s == 0 else [o_[i + 1], o_[i], u_[i], u_[i + 1]]
            flaechen.append((bm.faces.new(q), [i, i + 1, i + 1, i] if s == 0 else [i + 1, i, i, i + 1], [0, 0, 1, 1]))
    (oa, ua), (ob, ub) = vs
    for i in range(n - 1):
        flaechen.append((bm.faces.new([oa[i + 1], oa[i], ob[i], ob[i + 1]]), [i + 1, i, i, i + 1], [0, 0, 0, 0]))
        flaechen.append((bm.faces.new([ua[i], ua[i + 1], ub[i + 1], ub[i]]), [i, i + 1, i + 1, i], [1, 1, 1, 1]))
    flaechen.append((bm.faces.new([oa[0], ua[0], ub[0], ob[0]]), [0, 0, 0, 0], [0, 1, 1, 0]))
    flaechen.append((bm.faces.new([oa[-1], ob[-1], ub[-1], ua[-1]]), [n - 1] * 4, [0, 0, 1, 1]))
    uu = u or list(range(n))
    for f, idx, vv in flaechen:
        for lp, i, v in zip(f.loops, idx, vv):
            lp[uvl].uv = (uu[i], v)
    bm.normal_update()
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    return objekt(name, me, m)


def kugel(name, r, ort, m=None, seg=48, ringe=24):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=ringe, radius=r)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = objekt(name, me, m); o.location = ort; glatt(o)
    return o


def kamera(ort, ziel, linse=50):
    sc = bpy.context.scene
    cam = bpy.data.cameras.new("K"); cam.lens = linse; cam.clip_start = 0.01; cam.clip_end = 500
    co = bpy.data.objects.new("K", cam); sc.collection.objects.link(co); sc.camera = co
    richte(co, ort, ziel)
    return co


def richte(co, ort, ziel):
    co.location = Vector(ort)
    co.rotation_euler = (Vector(ziel) - Vector(ort)).to_track_quat("-Z", "Y").to_euler()


def licht(art, ort, ziel, energie, farbe=(1, 1, 1), groesse=None, winkel=None):
    li = bpy.data.lights.new("L", art); li.energy = energie; li.color = farbe
    if groesse is not None and art in ("AREA",):
        li.size = groesse
    if groesse is not None and art in ("POINT", "SPOT"):
        li.shadow_soft_size = groesse
    if winkel is not None and art == "SUN":
        li.angle = math.radians(winkel)
    o = bpy.data.objects.new("L", li); bpy.context.scene.collection.objects.link(o)
    o.location = Vector(ort)
    o.rotation_euler = (Vector(ziel) - Vector(ort)).to_track_quat("-Z", "Y").to_euler()
    return o


def lage(punkt):
    """Punkt in der Welt -> (x %, y %) im Bild."""
    from bpy_extras.object_utils import world_to_camera_view
    sc = bpy.context.scene; bpy.context.view_layer.update()
    v = world_to_camera_view(sc, sc.camera, Vector(punkt))
    return [round(v.x * 100, 1), round((1 - v.y) * 100, 1)]


def los(setze, ende, namen=None):
    """Rendert je nach MODUS. setze(f) stellt Bild f ein. namen(): dict für pos.json (nach setze aufgerufen)."""
    sc = bpy.context.scene
    if MODUS == "pos":
        json.dump(namen() if namen else {}, open(os.path.join(AUS, "pos.json"), "w"), ensure_ascii=False, indent=1)
        return
    bis = F0 if MODUS == "test" else min(F1, ende)
    folge = range(F0, bis + 1, int(os.environ.get("SCHRITT", "1")))     # SCHRITT=12: nur jedes 12. Bild (Kontaktbogen)
    if os.environ.get("RUECKWAERTS"):
        folge = reversed(folge)
    for f in folge:
        ziel = os.path.join(AUS, ("f%03d.png" % f) if MODUS == "film" else ("test-%03d.png" % f))
        if MODUS == "film":
            # Mehrere Prozesse teilen sich die Bilder: wer die Sperre anlegt, rendert.
            try:
                os.close(os.open(ziel + ".sperre", os.O_CREAT | os.O_EXCL))
            except FileExistsError:
                continue
            if os.path.exists(ziel):
                continue
        setze(f)
        sc.render.filepath = ziel
        bpy.ops.render.render(write_still=True)
