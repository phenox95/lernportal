import bpy, math, sys
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

def mat_erde():
    m = bpy.data.materials.new("Oberflaeche"); m.use_nodes = True
    nt = m.node_tree; n = nt.nodes; l = nt.links
    bsdf = n["Principled BSDF"]
    tc = n.new("ShaderNodeTexCoord")
    noi = n.new("ShaderNodeTexNoise"); noi.inputs["Scale"].default_value = 1.3; noi.inputs["Detail"].default_value = 12; noi.inputs["Roughness"].default_value = 0.58
    l.new(tc.outputs["Object"], noi.inputs["Vector"])
    ramp = n.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
    cr.elements[0].position = 0.5; cr.elements[0].color = (0.02, 0.07, 0.20, 1)
    cr.elements[1].position = 0.515; cr.elements[1].color = (0.20, 0.33, 0.12, 1)
    e = cr.elements.new(0.49); e.color = (0.04, 0.15, 0.30, 1)
    e = cr.elements.new(0.60); e.color = (0.42, 0.37, 0.22, 1)
    e = cr.elements.new(0.70); e.color = (0.55, 0.50, 0.42, 1)
    l.new(noi.outputs["Fac"], ramp.inputs["Fac"])
    l.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    # Wasser glänzt, Land matt
    rr = n.new("ShaderNodeMapRange"); rr.inputs[1].default_value = 0.49; rr.inputs[2].default_value = 0.51; rr.inputs[3].default_value = 0.42; rr.inputs[4].default_value = 0.85
    l.new(noi.outputs["Fac"], rr.inputs[0]); l.new(rr.outputs[0], bsdf.inputs["Roughness"])
    bump = n.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.25
    mx = n.new("ShaderNodeMath"); mx.operation = "MAXIMUM"; mx.inputs[1].default_value = 0.5
    l.new(noi.outputs["Fac"], mx.inputs[0]); l.new(mx.outputs[0], bump.inputs["Height"])
    l.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return m

HELL = int(sys.argv[-3])
def mat_schnitt():
    m = bpy.data.materials.new("Schnitt"); m.use_nodes = True
    nt = m.node_tree; n = nt.nodes; l = nt.links
    bsdf = n["Principled BSDF"]; bsdf.inputs["Roughness"].default_value = 0.8
    tc = n.new("ShaderNodeTexCoord")
    ln = n.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"
    l.new(tc.outputs["Object"], ln.inputs[0])
    # leichte Körnung im Gestein
    noi = n.new("ShaderNodeTexNoise"); noi.inputs["Scale"].default_value = 18; noi.inputs["Detail"].default_value = 6
    l.new(tc.outputs["Object"], noi.inputs["Vector"])
    mix = n.new("ShaderNodeMath"); mix.operation = "MULTIPLY_ADD"; mix.inputs[1].default_value = 0.025
    l.new(noi.outputs["Fac"], mix.inputs[0]); l.new(ln.outputs["Value"], mix.inputs[2])
    ramp = n.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
    pts = [(0.0, (1.0, 0.88, 0.45)), (0.185, (0.98, 0.76, 0.22)),  # innerer Kern
           (0.19, (0.93, 0.46, 0.07)), (0.54, (0.86, 0.36, 0.05)),  # äußerer Kern
           (0.546, (0.55, 0.13, 0.04)), (0.75, (0.45, 0.12, 0.05)), (0.955, (0.33, 0.11, 0.05)),  # Mantel
           (0.96, (0.36, 0.31, 0.27)), (1.1, (0.30, 0.26, 0.22))]  # Kruste (vergrößert)
    grenzen = {4: (0, 0.19), 3: (0.19, 0.546), 2: (0.546, 0.96), 1: (0.96, 2)}
    if HELL:
        a, b = grenzen[HELL]
        def dim(p, c):
            if a <= p < b or (HELL == 1 and p >= 0.96):
                return c
            g = 0.3 * c[0] + 0.5 * c[1] + 0.2 * c[2]
            return tuple(0.35 * (0.6 * g + 0.4 * x) for x in c)
        pts = [(p, dim(p, c)) for p, c in pts]
    cr.elements[0].position, cr.elements[0].color = pts[0][0], pts[0][1] + (1,)
    cr.elements[1].position, cr.elements[1].color = pts[-1][0], pts[-1][1] + (1,)
    for p, c in pts[1:-1]:
        el = cr.elements.new(p); el.color = c + (1,)
    l.new(mix.outputs[0], ramp.inputs["Fac"])
    l.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    # Glühen nach innen
    em = n.new("ShaderNodeMapRange"); em.inputs[1].default_value = 0.0; em.inputs[2].default_value = 0.55; em.inputs[3].default_value = 0.45; em.inputs[4].default_value = 0.0
    l.new(ln.outputs["Value"], em.inputs[0])
    l.new(ramp.outputs["Color"], bsdf.inputs["Emission Color"]); l.new(em.outputs[0], bsdf.inputs["Emission Strength"])
    return m

bpy.ops.mesh.primitive_uv_sphere_add(segments=192, ring_count=96, radius=1)
erde = bpy.context.object; bpy.ops.object.shade_smooth()
erde.data.materials.append(mat_erde())
bpy.ops.mesh.primitive_cube_add(size=2, location=(1, -1, 1))
cut = bpy.context.object; cut.data.materials.append(mat_schnitt()); cut.hide_render = True
mod = erde.modifiers.new("Schnitt", "BOOLEAN"); mod.operation = "DIFFERENCE"; mod.object = cut; mod.solver = "EXACT"; mod.material_mode = "TRANSFER"
bpy.context.view_layer.objects.active = erde; bpy.ops.object.modifier_apply(modifier="Schnitt")
bpy.data.objects.remove(cut)
erde.rotation_euler = (0, 0, math.radians(0))

cam = bpy.data.cameras.new("K"); cam.lens = 85
co = bpy.data.objects.new("K", cam); sc.collection.objects.link(co); sc.camera = co
d = Vector((1.0, -1.15, 0.62)).normalized() * 5.4
co.location = d
co.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
sun = bpy.data.lights.new("S", "SUN"); sun.energy = 3.2; sun.angle = math.radians(4)
so = bpy.data.objects.new("S", sun); sc.collection.objects.link(so); so.rotation_euler = (math.radians(50), math.radians(-25), math.radians(-70))
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.92, 0.94, 0.88, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 0.55

sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = int(sys.argv[-2]); sc.cycles.use_denoising = True
sc.render.film_transparent = True
r = int(sys.argv[-1]); sc.render.resolution_x = r; sc.render.resolution_y = r
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"
sc.render.filepath = "/tmp/b3d/erde-%d.png" % HELL
bpy.ops.render.render(write_still=True)

from bpy_extras.object_utils import world_to_camera_view
import json
pk = []
for r in [1.0, 0.96, 0.546, 0.19, 0.0]:
    v = world_to_camera_view(sc, co, Vector((0, 0, r)))
    pk.append((round(v.x * 100, 2), round((1 - v.y) * 100, 2)))
json.dump(pk, open("/tmp/b3d/achse.json", "w"))
