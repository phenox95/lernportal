"""Film „Jahreszeiten und Tag/Nacht“ (Geografie): Die Erde läuft einmal um die Sonne und dreht sich dabei.
Die Erdachse ist um 23,4° geneigt und zeigt immer in dieselbe Richtung. Pausen am 21. Juni und 21. Dezember.
Zum Schluss fährt die Kamera an die Erde (21. Juni): Tag- und Nachtseite, Polartag am Nordpol.
Größen und Abstände sind nicht maßstabsgetreu. 24 B/s, 312 Bilder. Aufruf siehe film_teile.py.
Erdoberfläche: NASA Blue Marble (gemeinfrei), erwartet unter /tmp/nasa/welt.jpg.
"""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from film_teile import *
from mathutils import Vector

ENDE = 311
TEX = "/tmp/nasa/welt.jpg"
sc = neu()
welt((0.6, 0.7, 0.9), 0.06)
R = 7.0          # Bahnradius
ER = 0.9         # Erdradius (stark vergrößert)
NEIGUNG = math.radians(23.44)

# Sonne
sonne = kugel("Sonne", 1.6, (0, 0, 0), leucht("SonneM", (1.0, 0.5, 0.1), 1.8), 64, 32)
sonne.visible_shadow = False
korona = kugel("Korona", 1.75, (0, 0, 0), None, 64, 32)
km = bpy.data.materials.new("Korona"); n = km.node_tree.nodes; l = km.node_tree.links; n.remove(n["Principled BSDF"])
lw = n.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.6
em = n.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (1.0, 0.5, 0.12, 1); em.inputs["Strength"].default_value = 2
tr = n.new("ShaderNodeBsdfTransparent"); mx = n.new("ShaderNodeMixShader")
inv = n.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1; l.new(lw.outputs["Facing"], inv.inputs[1])
l.new(inv.outputs[0], mx.inputs[0]); l.new(tr.outputs[0], mx.inputs[1]); l.new(em.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], n["Material Output"].inputs[0])
korona.data.materials.append(km); korona.visible_shadow = False

# Erdbahn
bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=0.025, major_segments=256, minor_segments=8)
bahn = bpy.context.object; bahn.data.materials.append(leucht("Bahn", (0.75, 0.8, 0.9), 0.6))
marken = []
for i in range(4):
    w = i * math.pi / 2
    marken.append(0)
    marken[-1] = kugel("Marke%d" % i, 0.07, (R * math.cos(w), R * math.sin(w), 0), leucht("MarkeM%d" % i, (0.9, 0.92, 1.0), 1.2), 16, 8)

# Erde: Träger (bewegt sich auf der Bahn) -> Neigung (fest im Raum) -> Erdkugel (dreht sich)
traeger = bpy.data.objects.new("Traeger", None); sc.collection.objects.link(traeger)
neig = bpy.data.objects.new("Neigung", None); sc.collection.objects.link(neig); neig.parent = traeger
neig.rotation_euler = (0, NEIGUNG, 0)     # Nordpol neigt sich nach +x (zur Sonne, wenn die Erde links bei -x steht)


def mat_erde():
    m = bpy.data.materials.new("Erde"); nt = m.node_tree; n = nt.nodes; l = nt.links
    b = n["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.75
    uv = n.new("ShaderNodeUVMap")
    img = n.new("ShaderNodeTexImage"); img.image = bpy.data.images.load(TEX); img.extension = "REPEAT"; img.interpolation = "Cubic"
    l.new(uv.outputs[0], img.inputs[0]); l.new(img.outputs["Color"], b.inputs["Base Color"])
    return m


bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64, radius=ER)
erde = bpy.context.object; erde.name = "Erde"; erde.data.materials.append(mat_erde()); glatt(erde); erde.parent = neig
# dünne Lufthülle
luft = kugel("Luft", ER * 1.025, (0, 0, 0), None, 96, 48); luft.parent = neig
lm = bpy.data.materials.new("Luft"); n = lm.node_tree.nodes; l = lm.node_tree.links; n.remove(n["Principled BSDF"])
lw = n.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.3
pw = n.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 3.0; l.new(lw.outputs["Facing"], pw.inputs[0])
df = n.new("ShaderNodeBsdfDiffuse"); df.inputs["Color"].default_value = (0.35, 0.6, 1.0, 1)
tr = n.new("ShaderNodeBsdfTransparent"); mx = n.new("ShaderNodeMixShader")
l.new(pw.outputs[0], mx.inputs[0]); l.new(tr.outputs[0], mx.inputs[1]); l.new(df.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], n["Material Output"].inputs[0])
luft.data.materials.append(lm); luft.visible_shadow = False
# Erdachse und Äquator (drehen sich nicht mit)
bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.018, depth=ER * 3.0)
achse = bpy.context.object; achse.data.materials.append(leucht("Achse", (0.95, 0.95, 1.0), 2.0)); achse.parent = neig
bpy.ops.mesh.primitive_torus_add(major_radius=ER * 1.03, minor_radius=0.005, major_segments=128, minor_segments=6)
aeq = bpy.context.object; aeq.data.materials.append(leucht("Aequator", (1.0, 0.85, 0.4), 0.7)); aeq.parent = neig

# Licht: Sonnenlampe zeigt immer von der Sonne zur Erde
li = bpy.data.lights.new("Licht", "SUN"); li.energy = 6.5; li.angle = math.radians(1.5)
lo = bpy.data.objects.new("Licht", li); sc.collection.objects.link(lo)

UEBER_O, UEBER_Z = Vector((0, -17.5, 12.5)), Vector((0, 0.4, -0.9))
NAH_O, NAH_Z = Vector((-R, -7.6, 0.35)), Vector((-R, 0, 0.05))
cam = kamera(UEBER_O, UEBER_Z, 35)

# Bahnwinkel (90° = 21. März hinten, 180° = 21. Juni links, 360° = 21. Dezember rechts; gegen den Uhrzeigersinn von oben)
WEG = [(0, 90), (24, 90), (70, 180), (106, 180), (178, 360), (214, 360), (262, 540), (ENDE, 540)]


def bahnwinkel(f):
    for (f1, w1), (f2, w2) in zip(WEG, WEG[1:]):
        if f1 <= f <= f2:
            return w1 + (w2 - w1) * ease((f - f1) / max(1, f2 - f1))
    return WEG[-1][1]


def setze(f):
    w = math.radians(bahnwinkel(f))
    p = Vector((R * math.cos(w), R * math.sin(w), 0))
    traeger.location = p
    erde.rotation_euler = (0, 0, math.radians(f * 6.0 + 200))    # eine Umdrehung in 2,5 s
    lo.rotation_euler = p.normalized().to_track_quat("-Z", "Y").to_euler()
    a = ease((f - 250) / 44.0)
    for o in [bahn] + marken:
        o.hide_render = f >= 256
    richte(cam, UEBER_O.lerp(NAH_O, a), UEBER_Z.lerp(NAH_Z, a))
    cam.data.lens = 35 + 15 * a


def namen():
    pos = {}
    setze(90); pos["Juni"] = lage(traeger.location + Vector((0, 0, ER * 1.25)))
    pos["Sonne"] = lage((0, 0, -1.9))
    setze(196); pos["Dezember"] = lage(traeger.location + Vector((0, 0, ER * 1.25)))
    setze(ENDE); bpy.context.view_layer.update()
    nord = neig.matrix_world @ Vector((0, 0, ER * 1.5)); sued = neig.matrix_world @ Vector((0, 0, -ER * 1.5))
    pos["Erdachse"] = lage(nord)
    pos["Polartag"] = lage(neig.matrix_world @ Vector((0, 0, ER * 0.98)))
    pos["Polarnacht"] = lage(neig.matrix_world @ Vector((0, 0, -ER * 0.98)))
    pos["Tag"] = lage(traeger.location + Vector((ER * 0.55, 0, -0.1)))
    pos["Nacht"] = lage(traeger.location + Vector((-ER * 0.55, 0, -0.1)))
    pos["Äquator"] = lage(neig.matrix_world @ Vector((0, -ER * 1.03, 0)))
    return pos


los(setze, ENDE, namen)
