import bpy, math, sys
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:]
SAMPLES, RES, F0, F1 = int(argv[0]), int(argv[1]), int(argv[2]), int(argv[3])
ROT = float(argv[4]) if len(argv) > 4 else 70
ZIEL = tuple(float(x) for x in argv[5].split(',')) if len(argv) > 5 else (0, 0, 0)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

def ramp_mat(name, pts, emis):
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
    noi = n.new("ShaderNodeTexNoise"); noi.inputs["Scale"].default_value = 1.3; noi.inputs["Detail"].default_value = 12; noi.inputs["Roughness"].default_value = 0.58
    l.new(tc.outputs["Object"], noi.inputs["Vector"])
    ramp = n.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
    cr.elements[0].position = 0.5; cr.elements[0].color = (0.02, 0.07, 0.20, 1)
    cr.elements[1].position = 0.515; cr.elements[1].color = (0.20, 0.33, 0.12, 1)
    cr.elements.new(0.49).color = (0.04, 0.15, 0.30, 1)
    cr.elements.new(0.60).color = (0.42, 0.37, 0.22, 1)
    cr.elements.new(0.70).color = (0.55, 0.50, 0.42, 1)
    l.new(noi.outputs["Fac"], ramp.inputs["Fac"]); l.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    rr = n.new("ShaderNodeMapRange"); rr.inputs[1].default_value = 0.49; rr.inputs[2].default_value = 0.51; rr.inputs[3].default_value = 0.42; rr.inputs[4].default_value = 0.85
    l.new(noi.outputs["Fac"], rr.inputs[0]); l.new(rr.outputs[0], bsdf.inputs["Roughness"])
    bump = n.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.25
    mx = n.new("ShaderNodeMath"); mx.operation = "MAXIMUM"; mx.inputs[1].default_value = 0.5
    l.new(noi.outputs["Fac"], mx.inputs[0]); l.new(mx.outputs[0], bump.inputs["Height"]); l.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return m

M_KRUSTE = ramp_mat("Kruste", [(0.0, (0.36, 0.31, 0.27)), (1.1, (0.30, 0.26, 0.22))], 0)
M_MANTEL = ramp_mat("Mantel", [(0.5, (0.55, 0.13, 0.04)), (0.75, (0.45, 0.12, 0.05)), (0.97, (0.33, 0.11, 0.05))], 0.05)
M_AKERN = ramp_mat("AKern", [(0.18, (0.93, 0.46, 0.07)), (0.56, (0.86, 0.36, 0.05))], 0.2)
M_IKERN = ramp_mat("IKern", [(0.0, (1.0, 0.88, 0.45)), (0.2, (0.98, 0.76, 0.22))], 0.45)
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
ma = schale("Mantel", 0.96, 0.546, M_MANTEL, M_MANTEL)
ak = schale("AKern", 0.546, 0.19, M_AKERN, M_AKERN)
ik = schale("IKern", 0.19, 0, M_IKERN, M_IKERN)

cam = bpy.data.cameras.new("K"); cam.lens = 85
co = bpy.data.objects.new("K", cam); sc.collection.objects.link(co); sc.camera = co
d = Vector((1.0, -1.15, 0.62)).normalized()
ziel = Vector(ZIEL)
co.location = ziel + d * 9.0
co.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
sun = bpy.data.lights.new("S", "SUN"); sun.energy = 3.2; sun.angle = math.radians(4)
so = bpy.data.objects.new("S", sun); sc.collection.objects.link(so); so.rotation_euler = (math.radians(50), math.radians(-25), math.radians(-70))
w = bpy.data.worlds.new("W"); sc.world = w
w.node_tree.nodes["Background"].inputs[0].default_value = (0.92, 0.94, 0.88, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 0.95

def ease(t):
    t = min(max(t, 0), 1); return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2

# Ablauf: 0-47 hereindrehen, 48-59 halten, 60-99 Schalen gleiten nebeneinander, Kamera fährt zurück
rechts = d.cross(Vector((0, 0, 1))).normalized() * -1
WEG = [(kr, -1.97, 60), (ma, 0.23, 66), (ak, 1.89, 72), (ik, 2.78, 76)]
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SAMPLES; sc.cycles.use_denoising = True
sc.render.film_transparent = True
sc.render.resolution_x = RES; sc.render.resolution_y = int(RES * 0.625)
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"
from bpy_extras.object_utils import world_to_camera_view
import json
for f in range(F0, F1 + 1):
    a = ease(f / 47.0)
    root.rotation_euler = (0, 0, math.radians(-200 * (1 - a)))
    s = 0.55 + 0.45 * (1 - (1 - min(f / 47.0, 1)) ** 3)
    root.scale = (s, s, s)
    for o, x, start in WEG:
        o.location = rechts * (x * ease((f - start) / 24.0))
    z = ease((f - 60) / 36.0)
    co.location = d * (7.6 + 8.2 * z)
    sc.render.filepath = "/tmp/b3d/film/f%03d.png" % f
    bpy.ops.render.render(write_still=True)
    if f == 99:
        bpy.context.view_layer.update()
        pos = []
        for o, x, start in WEG:
            v = world_to_camera_view(sc, co, o.matrix_world.translation)
            pos.append((round(v.x * 100, 1), round((1 - v.y) * 100, 1)))
        json.dump(pos, open("/tmp/b3d/film/pos.json", "w"))
