# Bild bilder/getraenke.webp: python3.13 getraenke-blender.py ziel.png (pip install bpy), dann als WebP speichern.
# Drei Getraenke ohne Marken: Dose 500 ml, Mate-Flasche 500 ml, Kola-Flasche 330 ml. Cycles CPU.
import bpy, math, sys
from mathutils import Vector
out = sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

def mat(name, col, rough=0.4, metal=0.0, trans=0.0, ior=1.45, alpha=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Transmission Weight"].default_value = trans
    b.inputs["IOR"].default_value = ior
    return m

def lathe(name, prof, m, loc):
    # prof: Liste (r, z) von unten nach oben, Rotationskoerper
    seg = 64
    verts = []; faces = []
    for i in range(seg):
        a = 2 * math.pi * i / seg
        for r, z in prof:
            verts.append((r * math.cos(a), r * math.sin(a), z))
    n = len(prof)
    for i in range(seg):
        j = (i + 1) % seg
        for k in range(n - 1):
            faces.append((i * n + k, j * n + k, j * n + k + 1, i * n + k + 1))
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    for p in me.polygons: p.use_smooth = True
    ob = bpy.data.objects.new(name, me); ob.location = loc
    bpy.context.collection.objects.link(ob); ob.data.materials.append(m)
    return ob

alu = mat("alu", (0.75, 0.77, 0.8), 0.25, 1.0)
dose_farbe = mat("dosefarbe", (0.02, 0.22, 0.12), 0.35, 0.3)
glas_braun = mat("glasbraun", (0.55, 0.33, 0.12), 0.05, 0.0, 1.0, 1.5)
glas_klar = mat("glasklar", (0.9, 0.95, 0.92), 0.03, 0.0, 1.0, 1.5)
mate_fl = mat("mate", (0.85, 0.6, 0.2), 0.1, 0.0, 0.9, 1.33)
kola_fl = mat("kola", (0.12, 0.04, 0.02), 0.1, 0.0, 0.6, 1.33)
etikett_gelb = mat("etgelb", (0.93, 0.82, 0.45), 0.6)
etikett_rot = mat("etrot", (0.6, 0.06, 0.04), 0.6)
deckel = mat("deckel", (0.2, 0.2, 0.22), 0.35, 0.8)
tisch = mat("tisch", (0.62, 0.48, 0.34), 0.55)
wand = mat("wand", (0.93, 0.94, 0.88), 0.9)

# Dose 500 ml: Radius 3,3 cm, Hoehe 16,8 cm (Einheit dm -> Werte in dm*... wir nehmen cm/10)
s = 0.1
dose_prof = [(0, 0), (2.9*s, 0), (3.3*s, 0.6*s), (3.3*s, 15.6*s), (2.9*s, 16.6*s), (2.85*s, 16.8*s), (0, 16.7*s)]
d = lathe("dose", dose_prof, alu, (-1.05, 0, 0))
band = lathe("doseband", [(3.32*s, 2.5*s), (3.32*s, 14.0*s)], dose_farbe, (-1.05, 0, 0))

# Mate-Flasche 0,5 l: Longneck, Radius 3,4 cm, Hoehe 25 cm
mate_prof = [(0, 0), (3.2*s, 0), (3.4*s, 0.4*s), (3.4*s, 15*s), (3.0*s, 18*s), (1.5*s, 21*s), (1.3*s, 24*s), (1.45*s, 24.4*s), (1.3*s, 25*s), (0, 25*s)]
fl = lathe("mate", mate_prof, glas_braun, (0, 0, 0))
lathe("mateinhalt", [(0, 0.3*s), (3.15*s, 0.3*s), (3.15*s, 15*s), (2.8*s, 17.5*s), (1.3*s, 20.5*s), (0, 20.5*s)], mate_fl, (0, 0, 0))
lathe("mateetikett", [(3.42*s, 4*s), (3.42*s, 11*s)], etikett_gelb, (0, 0, 0))
lathe("matedeckel", [(1.45*s, 24.3*s), (1.5*s, 25.3*s), (0, 25.3*s)], deckel, (0, 0, 0))

# Kola-Flasche 0,33 l: Radius 3,0 cm, Hoehe 22 cm
kola_prof = [(0, 0), (2.8*s, 0), (3.0*s, 0.4*s), (3.0*s, 12*s), (2.6*s, 15*s), (1.4*s, 18*s), (1.25*s, 21.4*s), (1.4*s, 21.7*s), (1.25*s, 22*s), (0, 22*s)]
lathe("kola", kola_prof, glas_klar, (1.0, 0, 0))
lathe("kolainhalt", [(0, 0.3*s), (2.75*s, 0.3*s), (2.75*s, 12*s), (2.3*s, 14.7*s), (1.2*s, 17.6*s), (0, 17.6*s)], kola_fl, (1.0, 0, 0))
lathe("kolaetikett", [(3.02*s, 3*s), (3.02*s, 8.5*s)], etikett_rot, (1.0, 0, 0))
lathe("koladeckel", [(1.4*s, 21.6*s), (1.45*s, 22.3*s), (0, 22.3*s)], deckel, (1.0, 0, 0))

# Tisch und Wand
bpy.ops.mesh.primitive_plane_add(size=12, location=(0, 0, 0)); bpy.context.object.data.materials.append(tisch)
bpy.ops.mesh.primitive_plane_add(size=12, location=(0, 2.0, 3), rotation=(math.pi/2, 0, 0)); bpy.context.object.data.materials.append(wand)

# Licht: Tageslicht von links (Fenster), weiche Aufhellung
bpy.ops.object.light_add(type="AREA", location=(-3.5, -1.5, 3.5)); L = bpy.context.object
L.data.energy = 900; L.data.size = 3; L.data.color = (1, 0.97, 0.92)
L.rotation_euler = (Vector((0, 0, 0.9)) - L.location).to_track_quat("-Z", "Y").to_euler()
bpy.ops.object.light_add(type="AREA", location=(3, -3, 2)); L2 = bpy.context.object
L2.data.energy = 250; L2.data.size = 4; L2.data.color = (0.9, 0.95, 1)
L2.rotation_euler = (Vector((0, 0, 0.9)) - L2.location).to_track_quat("-Z", "Y").to_euler()
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.85, 0.9, 0.95, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 0.6

bpy.ops.object.camera_add(location=(0, -7.0, 1.7)); cam = bpy.context.object
cam.rotation_euler = (Vector((0, 0, 1.22)) - cam.location).to_track_quat("-Z", "Y").to_euler()
cam.data.lens = 52; sc.camera = cam

sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = int(__import__("os").environ.get("SAMPLES","96"))
try: sc.cycles.use_denoising = True
except Exception: pass
sc.render.resolution_x = int(__import__("os").environ.get("BREITE","1200")); sc.render.resolution_y = sc.render.resolution_x*2//3
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
sc.render.filepath = out
bpy.ops.render.render(write_still=True)
