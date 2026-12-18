import bpy, math, sys
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:]
MODUS, SAMPLES, RES, F0, F1, HELL = argv[0], int(argv[1]), int(argv[2]), int(argv[3]), int(argv[4]), int(argv[5])
TEX = "/tmp/nasa/welt.jpg"
ENDE = 203
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

DIM = lambda nr: (HELL and HELL != nr)

def gestein(name, nr, c1, c2, c3, scale, distort, emis, bump, detail=8):
    """Gestein mit Körnung, Schlieren und Relief. emis: Glühen der hellen Stellen."""
    m = bpy.data.materials.new(name); nt = m.node_tree; n = nt.nodes; l = nt.links
    bsdf = n["Principled BSDF"]; bsdf.inputs["Roughness"].default_value = 0.85
    tc = n.new("ShaderNodeTexCoord")
    nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale; nz.inputs["Detail"].default_value = detail
    nz.inputs["Roughness"].default_value = 0.62; nz.inputs["Distortion"].default_value = distort
    l.new(tc.outputs["Object"], nz.inputs["Vector"])
    fein = n.new("ShaderNodeTexNoise"); fein.inputs["Scale"].default_value = scale * 9; fein.inputs["Detail"].default_value = 4
    l.new(tc.outputs["Object"], fein.inputs["Vector"])
    r = n.new("ShaderNodeValToRGB"); cr = r.color_ramp
    g = lambda c: tuple(0.45 * x if DIM(nr) else x for x in c)
    cr.elements[0].position, cr.elements[0].color = 0.3, g(c1) + (1,)
    cr.elements[1].position, cr.elements[1].color = 0.72, g(c3) + (1,)
    cr.elements.new(0.5).color = g(c2) + (1,)
    mx = n.new("ShaderNodeMath"); mx.operation = "MULTIPLY_ADD"; mx.inputs[1].default_value = 0.18; mx.inputs[2].default_value = -0.09
    l.new(fein.outputs["Fac"], mx.inputs[0])
    ad = n.new("ShaderNodeMath"); ad.operation = "ADD"; l.new(nz.outputs["Fac"], ad.inputs[0]); l.new(mx.outputs[0], ad.inputs[1])
    l.new(ad.outputs[0], r.inputs["Fac"]); l.new(r.outputs["Color"], bsdf.inputs["Base Color"])
    if emis:
        ef = 0.12 if DIM(nr) else (1.6 if HELL == nr else 1.0)
        er = n.new("ShaderNodeMapRange"); er.inputs[1].default_value = 0.42; er.inputs[2].default_value = 0.75; er.inputs[3].default_value = emis[0] * ef; er.inputs[4].default_value = emis[1] * ef
        l.new(ad.outputs[0], er.inputs[0])
        l.new(r.outputs["Color"], bsdf.inputs["Emission Color"]); l.new(er.outputs[0], bsdf.inputs["Emission Strength"])
    bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = 0.01
    l.new(ad.outputs[0], bp.inputs["Height"]); l.new(bp.outputs["Normal"], bsdf.inputs["Normal"])
    return m

def mat_erde():
    m = bpy.data.materials.new("Oberflaeche"); nt = m.node_tree; n = nt.nodes; l = nt.links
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
    l.new(cmb.outputs[0], img.inputs[0])
    if DIM(1):
        hs = n.new("ShaderNodeHueSaturation"); hs.inputs["Value"].default_value = 0.75; hs.inputs["Saturation"].default_value = 0.5
        l.new(img.outputs["Color"], hs.inputs["Color"]); l.new(hs.outputs["Color"], bsdf.inputs["Base Color"])
    else:
        l.new(img.outputs["Color"], bsdf.inputs["Base Color"])
    msk = n.new("ShaderNodeTexImage"); msk.image = bpy.data.images.load(MASKE); msk.image.colorspace_settings.name = "Non-Color"; msk.extension = "REPEAT"
    l.new(cmb.outputs[0], msk.inputs[0])
    rr = n.new("ShaderNodeMapRange"); rr.inputs[3].default_value = 0.28; rr.inputs[4].default_value = 0.9
    l.new(msk.outputs["Color"], rr.inputs[0]); l.new(rr.outputs[0], bsdf.inputs["Roughness"])
    bw = n.new("ShaderNodeRGBToBW"); l.new(img.outputs["Color"], bw.inputs[0])
    bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.35; bp.inputs["Distance"].default_value = 0.004
    mul = n.new("ShaderNodeMath"); mul.operation = "MULTIPLY"; l.new(bw.outputs[0], mul.inputs[0]); l.new(msk.outputs["Color"], mul.inputs[1])
    l.new(mul.outputs[0], bp.inputs["Height"]); l.new(bp.outputs["Normal"], bsdf.inputs["Normal"])
    return m

def mat_wolken():
    m = bpy.data.materials.new("Wolken"); nt = m.node_tree; n = nt.nodes; l = nt.links
    out = n["Material Output"]; bsdf = n["Principled BSDF"]; bsdf.inputs["Base Color"].default_value = (1, 1, 1, 1); bsdf.inputs["Roughness"].default_value = 1
    tc = n.new("ShaderNodeTexCoord")
    nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3.2; nz.inputs["Detail"].default_value = 10; nz.inputs["Roughness"].default_value = 0.6; nz.inputs["Distortion"].default_value = 0.6
    l.new(tc.outputs["Object"], nz.inputs["Vector"])
    mr = n.new("ShaderNodeMapRange"); mr.inputs[1].default_value = 0.52; mr.inputs[2].default_value = 0.72; mr.inputs[3].default_value = 0; mr.inputs[4].default_value = 0.0 if DIM(1) else 0.85
    l.new(nz.outputs["Fac"], mr.inputs[0])
    tr = n.new("ShaderNodeBsdfTransparent"); mix = n.new("ShaderNodeMixShader")
    geo = n.new("ShaderNodeNewGeometry"); inv = n.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1
    l.new(geo.outputs["Backfacing"], inv.inputs[1]); fm = n.new("ShaderNodeMath"); fm.operation = "MULTIPLY"
    l.new(mr.outputs[0], fm.inputs[0]); l.new(inv.outputs[0], fm.inputs[1])
    l.new(fm.outputs[0], mix.inputs[0]); l.new(tr.outputs[0], mix.inputs[1]); l.new(bsdf.outputs[0], mix.inputs[2]); l.new(mix.outputs[0], out.inputs[0])
    return m

def mat_luft():
    m = bpy.data.materials.new("Atmosphaere"); nt = m.node_tree; n = nt.nodes; l = nt.links
    out = n["Material Output"]; n.remove(n["Principled BSDF"])
    lw = n.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.35
    pw = n.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 4.0; l.new(lw.outputs["Facing"], pw.inputs[0])
    geo = n.new("ShaderNodeNewGeometry"); inv = n.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1
    l.new(geo.outputs["Backfacing"], inv.inputs[1]); fm = n.new("ShaderNodeMath"); fm.operation = "MULTIPLY"
    l.new(pw.outputs[0], fm.inputs[0]); l.new(inv.outputs[0], fm.inputs[1])
    em = n.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (0.35, 0.6, 1.0, 1); em.inputs["Strength"].default_value = 0.9 if DIM(1) else 1.2
    tr = n.new("ShaderNodeBsdfTransparent"); ad = n.new("ShaderNodeAddShader"); mix = n.new("ShaderNodeMixShader")
    l.new(fm.outputs[0], mix.inputs[0]); l.new(tr.outputs[0], mix.inputs[1]); l.new(em.outputs[0], mix.inputs[2]); l.new(mix.outputs[0], out.inputs[0])
    return m

MASKE = "/tmp/ne/erde-farbe-maske.png"
M_KRUSTE = gestein("Kruste", 1, (0.20, 0.18, 0.16), (0.38, 0.34, 0.29), (0.55, 0.50, 0.43), 14, 0.3, None, 0.5)
M_OMANTEL = gestein("OMantel", 2, (0.10, 0.06, 0.035), (0.22, 0.10, 0.04), (0.45, 0.17, 0.03), 6, 0.6, (0.0, 0.9), 0.45)
M_UMANTEL = gestein("UMantel", 3, (0.12, 0.015, 0.01), (0.35, 0.04, 0.02), (0.65, 0.10, 0.03), 3.5, 3.0, (0.0, 1.2), 0.3)
M_AKERN = gestein("AKern", 4, (0.60, 0.16, 0.01), (0.90, 0.35, 0.03), (1.0, 0.55, 0.08), 5, 4.0, (0.15, 0.7), 0.1)
M_IKERN = gestein("IKern", 5, (1.0, 0.85, 0.50), (1.0, 0.93, 0.70), (1.0, 0.98, 0.88), 18, 0.5, (1.2, 2.2), 0.2, 4)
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
um = schale("UMantel", 0.892, 0.546, M_UMANTEL, M_UMANTEL)
ak = schale("AKern", 0.541, 0.19, M_AKERN, M_AKERN)
ik = schale("IKern", 0.186, 0, M_IKERN, M_IKERN)
def huelle(name, r, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=160, ring_count=80, radius=r)
    o = bpy.context.object; o.name = name; bpy.ops.object.shade_smooth(); o.data.materials.append(mat)
    bpy.ops.mesh.primitive_cube_add(size=2, location=(1, -1, 1)); cc = bpy.context.object
    md = o.modifiers.new("b", "BOOLEAN"); md.operation = "DIFFERENCE"; md.object = cc; md.solver = "EXACT"
    bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier="b"); bpy.data.objects.remove(cc)
    o.parent = kr
    return o
huelle("Wolken", 1.006, mat_wolken())
huelle("Luft", 1.02, mat_luft())

cam = bpy.data.cameras.new("K"); cam.lens = 85
co = bpy.data.objects.new("K", cam); sc.collection.objects.link(co); sc.camera = co
d = Vector((1.0, -1.15, 0.62)).normalized()
co.location = d * 10
co.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
sun = bpy.data.lights.new("S", "SUN"); sun.energy = 4.0; sun.angle = math.radians(4)
so = bpy.data.objects.new("S", sun); sc.collection.objects.link(so)
_links = d.cross(Vector((0, 0, 1))).normalized()
_lr = (d + _links * 0.75 + Vector((0, 0, 0.55))).normalized()
so.rotation_euler = (-_lr).to_track_quat("-Z", "Y").to_euler()
w = bpy.data.worlds.new("W"); sc.world = w
w.node_tree.nodes["Background"].inputs[0].default_value = (0.55, 0.62, 0.75, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 0.2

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
    sc.render.filepath = ("/tmp/b3d/film4/f%03d.png" % f) if MODUS == "film" else ("/tmp/b3d/film4/still-%d.png" % HELL)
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
        json.dump({"achse": ach, "namen": pos}, open("/tmp/b3d/film4/pos.json", "w"))
