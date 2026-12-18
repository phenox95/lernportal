import bpy, math, sys
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:]
MODUS, SAMPLES, RES, F0, F1, HELL = argv[0], int(argv[1]), int(argv[2]), int(argv[3]), int(argv[4]), int(argv[5])
TEX = "/tmp/ne/erde-farbe.png"
ENDE = 203
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

def ramp_mat(name, pts, emis, nr):
    if HELL and HELL != nr:
        pts = [(p, tuple(0.35 * (0.6 * (0.3 * c[0] + 0.5 * c[1] + 0.2 * c[2]) + 0.4 * x) for x in c)) for p, c in pts]; emis = 0
    m = bpy.data.materials.new(name)
    nt = m.node_tree; n = nt.nodes; l = nt.links
    bsdf = n["Principled BSDF"]; bsdf.inputs["Roughness"].default_value = 0.8
    tc = n.new("ShaderNodeTexCoord")
    ln = n.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"; l.new(tc.outputs["Object"], ln.inputs[0])
    r = n.new("ShaderNodeValToRGB"); cr = r.color_ramp
    cr.elements[0].position, cr.elements[0].color = pts[0][0], pts[0][1] + (1,)
    cr.elements[1].position, cr.elements[1].color = pts[-1][0], pts[-1][1] + (1,)
    for p, c in pts[1:-1]:
        cr.elements.new(p).color = c + (1,)
    l.new(ln.outputs["Value"], r.inputs["Fac"]); l.new(r.outputs["Color"], bsdf.inputs["Base Color"])
    l.new(r.outputs["Color"], bsdf.inputs["Emission Color"]); bsdf.inputs["Emission Strength"].default_value = emis
    return m

def mat_erde():
    m = bpy.data.materials.new("Oberflaeche")
    nt = m.node_tree; n = nt.nodes; l = nt.links
    bsdf = n["Principled BSDF"]
    tc = n.new("ShaderNodeTexCoord")
    sep = n.new("ShaderNodeSeparateXYZ"); l.new(tc.outputs["Object"], sep.inputs[0])
    ln = n.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"; l.new(tc.outputs["Object"], ln.inputs[0])
    az = n.new("ShaderNodeMath"); az.operation = "ARCTAN2"; l.new(sep.outputs["Y"], az.inputs[0]); l.new(sep.outputs["X"], az.inputs[1])
    u = n.new("ShaderNodeMath"); u.operation = "MULTIPLY_ADD"; u.inputs[1].default_value = 1 / (2 * math.pi); u.inputs[2].default_value = (180 - 30) / 360
    l.new(az.outputs[0], u.inputs[0])
    dv = n.new("ShaderNodeMath"); dv.operation = "DIVIDE"; l.new(sep.outputs["Z"], dv.inputs[0]); l.new(ln.outputs["Value"], dv.inputs[1])
    asn = n.new("ShaderNodeMath"); asn.operation = "ARCSINE"; l.new(dv.outputs[0], asn.inputs[0])
    v = n.new("ShaderNodeMath"); v.operation = "MULTIPLY_ADD"; v.inputs[1].default_value = 1 / math.pi; v.inputs[2].default_value = 0.5
    l.new(asn.outputs[0], v.inputs[0])
    cmb = n.new("ShaderNodeCombineXYZ"); l.new(u.outputs[0], cmb.inputs[0]); l.new(v.outputs[0], cmb.inputs[1])
    img = n.new("ShaderNodeTexImage"); img.image = bpy.data.images.load(TEX); img.extension = "REPEAT"; img.interpolation = "Cubic"
    l.new(cmb.outputs[0], img.inputs[0]); l.new(img.outputs["Color"], bsdf.inputs["Base Color"])
    msk = n.new("ShaderNodeTexImage"); msk.image = bpy.data.images.load(TEX.replace(".png", "-maske.png")); msk.image.colorspace_settings.name = "Non-Color"; msk.extension = "REPEAT"
    l.new(cmb.outputs[0], msk.inputs[0])
    rr = n.new("ShaderNodeMapRange"); rr.inputs[3].default_value = 0.38; rr.inputs[4].default_value = 0.85
    l.new(msk.outputs["Color"], rr.inputs[0]); l.new(rr.outputs[0], bsdf.inputs["Roughness"])
    bump = n.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.15; bump.inputs["Distance"].default_value = 0.02
    l.new(msk.outputs["Color"], bump.inputs["Height"]); l.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return m

M_KRUSTE = ramp_mat("Kruste", [(0.0, (0.52, 0.46, 0.40)), (1.1, (0.44, 0.39, 0.33))], 0.3, 1)
M_OMANTEL = ramp_mat("OMantel", [(0.88, (0.66, 0.38, 0.24)), (0.97, (0.58, 0.32, 0.20))], 0.08, 2)
M_UMANTEL = ramp_mat("UMantel", [(0.5, (0.50, 0.12, 0.04)), (0.75, (0.42, 0.11, 0.05)), (0.9, (0.34, 0.10, 0.05))], 0.05, 3)
M_AKERN = ramp_mat("AKern", [(0.18, (0.93, 0.46, 0.07)), (0.56, (0.86, 0.36, 0.05))], 0.2, 4)
M_IKERN = ramp_mat("IKern", [(0.0, (1.0, 0.88, 0.45)), (0.2, (0.98, 0.76, 0.22))], 0.45, 5)
ERDE = mat_erde()

root = bpy.data.objects.new("Erde", None); sc.collection.objects.link(root)

def schale(name, r_out, r_in, aussen, innen):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=160, ring_count=80, radius=r_out)
    o = bpy.context.object; o.name = name; bpy.ops.object.shade_smooth()
    o.data.materials.append(aussen)
    cutters = []
    if r_in > 0:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=160, ring_count=80, radius=r_in)
        ci = bpy.context.object; bpy.ops.object.shade_smooth(); ci.data.materials.append(innen); cutters.append(ci)
    bpy.ops.mesh.primitive_cube_add(size=2, location=(1, -1, 1))
    cc = bpy.context.object; cc.data.materials.append(innen); cutters.append(cc)
    for c in cutters:
        md = o.modifiers.new("b", "BOOLEAN"); md.operation = "DIFFERENCE"; md.object = c; md.solver = "EXACT"; md.material_mode = "TRANSFER"
        bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier="b")
        bpy.data.objects.remove(c)
    o.parent = root
    return o

kr = schale("Kruste", 1.0, 0.96, ERDE, M_KRUSTE)
om = schale("OMantel", 0.96, 0.896, M_OMANTEL, M_OMANTEL)
um = schale("UMantel", 0.896, 0.546, M_UMANTEL, M_UMANTEL)
ak = schale("AKern", 0.546, 0.19, M_AKERN, M_AKERN)
ik = schale("IKern", 0.19, 0, M_IKERN, M_IKERN)

cam = bpy.data.cameras.new("K"); cam.lens = 85
co = bpy.data.objects.new("K", cam); sc.collection.objects.link(co); sc.camera = co
d = Vector((1.0, -1.15, 0.62)).normalized()
co.location = d * 10
co.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
sun = bpy.data.lights.new("S", "SUN"); sun.energy = 3.2; sun.angle = math.radians(4)
so = bpy.data.objects.new("S", sun); sc.collection.objects.link(so); so.rotation_euler = (math.radians(50), math.radians(-25), math.radians(-70))
w = bpy.data.worlds.new("W"); sc.world = w
w.node_tree.nodes["Background"].inputs[0].default_value = (0.92, 0.94, 0.88, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 0.95

def ease(t):
    t = min(max(t, 0), 1); return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2

# Ablauf (24 B/s): 0-47 hereindrehen, 48-59 halten, 60-107 Schalen gleiten nebeneinander, 108-131 halten (Namen),
# 132-167 zurück zusammen, 168-179 halten: Ende = geöffnete Erde wie im Bohrbild
rechts = d.cross(Vector((0, 0, 1))).normalized() * -1
WEG = [(kr, -2.9, 60, 168), (om, -0.79, 66, 162), (um, 1.22, 72, 156), (ak, 2.81, 78, 150), (ik, 3.69, 84, 144)]
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SAMPLES; sc.cycles.use_denoising = True
sc.render.film_transparent = True
sc.render.resolution_x = RES; sc.render.resolution_y = int(RES * 9 / 16)
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"
from bpy_extras.object_utils import world_to_camera_view
import json
def setze(f):
    a = ease(f / 47.0)
    root.rotation_euler = (0, 0, math.radians(-200 * (1 - a)))
    sk = 0.55 + 0.45 * (1 - (1 - min(f / 47.0, 1)) ** 3)
    root.scale = (sk, sk, sk)
    for o, x, s1, s2 in WEG:
        o.location = rechts * (x * (ease((f - s1) / 30.0) - ease((f - (s2 - 6)) / 30.0)))
    z = ease((f - 60) / 48.0) - ease((f - 140) / 50.0)
    co.location = d * (10 + 8.6 * z)

if MODUS == "still":
    F0 = F1 = ENDE
for f in range(F0, F1 + 1):
    setze(f)
    sc.render.filepath = ("/tmp/b3d/film2/f%03d.png" % f) if MODUS == "film" else ("/tmp/b3d/film2/still-%d.png" % HELL)
    bpy.ops.render.render(write_still=True)
    if MODUS == "still" and HELL == 0:
        bpy.context.view_layer.update()
        ach = []
        for r in [1.0, 0.96, 0.896, 0.546, 0.19, 0.0]:
            v = world_to_camera_view(sc, co, Vector((0, 0, r)))
            ach.append((round(v.x * 100, 2), round((1 - v.y) * 100, 2)))
        setze(125); bpy.context.view_layer.update()
        pos = []
        for o, *_ in WEG:
            v = world_to_camera_view(sc, co, o.matrix_world.translation)
            pos.append((round(v.x * 100, 1), round((1 - v.y) * 100, 1)))
        json.dump({"achse": ach, "namen": pos}, open("/tmp/b3d/film2/pos.json", "w"))
