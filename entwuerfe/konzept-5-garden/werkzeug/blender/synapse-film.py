"""Film „Synapse“ (Biologie 9): Ein elektrisches Signal läuft das Axon entlang bis zum Endknöpfchen.
Bläschen wandern zur Membran und verschmelzen mit ihr. Transmitter wandern über den synaptischen Spalt
zu den Rezeptoren der nächsten Zelle. Dort entsteht ein neues Signal. 24 B/s, 312 Bilder.
Das Endknöpfchen ist vorn aufgeschnitten. Größen vereinfacht. Aufruf siehe film_teile.py.
"""
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from film_teile import *
from mathutils import Vector

ENDE = 311
sc = neu()
welt((0.45, 0.5, 0.62), 0.45)
random.seed(7)
POST_M = Vector((4.3, 0, 0)); POST_R = 3.0


def mat_zelle(name, farbe, innen, glanzfarbe, schalter):
    """Zellmembran mit wanderndem Leuchten (Signal) entlang x (Weltkoordinate)."""
    m = bpy.data.materials.new(name); nt = m.node_tree; n = nt.nodes; l = nt.links
    b = n["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.45
    b.inputs["Subsurface Weight"].default_value = 0.15
    geo = n.new("ShaderNodeNewGeometry")
    mix = n.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.inputs["A"].default_value = tuple(farbe) + (1,); mix.inputs["B"].default_value = tuple(innen) + (1,)
    l.new(geo.outputs["Backfacing"], mix.inputs["Factor"])
    nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 9; nz.inputs["Detail"].default_value = 3
    tc = n.new("ShaderNodeTexCoord"); l.new(tc.outputs["Object"], nz.inputs["Vector"])
    ov = n.new("ShaderNodeMix"); ov.data_type = "RGBA"; ov.blend_type = "OVERLAY"; ov.inputs["Factor"].default_value = 0.25
    l.new(mix.outputs["Result"], ov.inputs["A"]); l.new(nz.outputs["Color"], ov.inputs["B"]); l.new(ov.outputs["Result"], b.inputs["Base Color"])
    bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.12; l.new(nz.outputs["Fac"], bp.inputs["Height"]); l.new(bp.outputs[0], b.inputs["Normal"])
    sep = n.new("ShaderNodeSeparateXYZ"); l.new(geo.outputs["Position"], sep.inputs[0])
    pos = n.new("ShaderNodeValue"); pos.name = "Ort"; pos.outputs[0].default_value = -99
    st = n.new("ShaderNodeValue"); st.name = "Staerke"; st.outputs[0].default_value = 0
    d = n.new("ShaderNodeMath"); d.operation = "SUBTRACT"; l.new(sep.outputs["X"], d.inputs[0]); l.new(pos.outputs[0], d.inputs[1])
    q = n.new("ShaderNodeMath"); q.operation = "DIVIDE"; q.inputs[1].default_value = schalter; l.new(d.outputs[0], q.inputs[0])
    sq = n.new("ShaderNodeMath"); sq.operation = "MULTIPLY"; l.new(q.outputs[0], sq.inputs[0]); l.new(q.outputs[0], sq.inputs[1])
    ng = n.new("ShaderNodeMath"); ng.operation = "MULTIPLY"; ng.inputs[1].default_value = -1; l.new(sq.outputs[0], ng.inputs[0])
    ex = n.new("ShaderNodeMath"); ex.operation = "EXPONENT"; l.new(ng.outputs[0], ex.inputs[0])
    mu = n.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; l.new(ex.outputs[0], mu.inputs[0]); l.new(st.outputs[0], mu.inputs[1])
    b.inputs["Emission Color"].default_value = tuple(glanzfarbe) + (1,)
    l.new(mu.outputs[0], b.inputs["Emission Strength"])
    return m


def signal(m, ort, staerke):
    m.node_tree.nodes["Ort"].outputs[0].default_value = ort
    m.node_tree.nodes["Staerke"].outputs[0].default_value = staerke


M_NERV = mat_zelle("Nervenzelle", (0.78, 0.5, 0.36), (0.95, 0.78, 0.62), (1.0, 0.82, 0.35), 0.55)
M_POST = mat_zelle("NaechsteZelle", (0.36, 0.55, 0.42), (0.55, 0.72, 0.58), (1.0, 0.82, 0.35), 0.7)

# Axon: Zylinder von x=-13 bis x=-0.6
bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=0.3, depth=12.04, location=(-6.98, 0, 0), rotation=(0, math.radians(90), 0))
axon = bpy.context.object; axon.name = "Axon"; axon.data.materials.append(M_NERV); glatt(axon)
# Endknöpfchen: Kugel mit Wand, vorn aufgeschnitten
bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=1.0, location=(0, 0, 0))
knopf = bpy.context.object; knopf.name = "Endknoepfchen"; knopf.data.materials.append(M_NERV); glatt(knopf)
sd = knopf.modifiers.new("s", "SOLIDIFY"); sd.thickness = 0.06; sd.offset = -1
bpy.context.view_layer.objects.active = knopf; bpy.ops.object.modifier_apply(modifier="s")
bpy.ops.mesh.primitive_cube_add(size=1, location=(0.2, -1.5, 0)); schnitt = bpy.context.object; schnitt.scale = (2.5, 3.0, 3.0)
for o in (knopf,):
    md = o.modifiers.new("b", "BOOLEAN"); md.operation = "DIFFERENCE"; md.object = schnitt; md.solver = "EXACT"
    bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier="b")
bpy.data.objects.remove(schnitt)
# Axon innen schließen: Deckel an der Schnittkante
M_PLASMA = mat("Zellplasma", (0.95, 0.83, 0.7), rau=0.7)
# Nächste Zelle
nachste = kugel("NaechsteZelle", POST_R, tuple(POST_M), M_POST, 128, 64)

# Bläschen mit Transmittern
M_BL = mat("Blaeschen", (0.85, 0.9, 1.0), rau=0.15, alpha=0.45)
M_TR = mat("Transmitter", (1.0, 0.78, 0.15), rau=0.4, emis=((1.0, 0.7, 0.1), 0.8))
M_RE = mat("Rezeptor", (0.12, 0.35, 0.45), rau=0.5)
M_RE_AN = [mat("RezeptorAn%d" % i, (0.12, 0.35, 0.45), rau=0.5, emis=((0.3, 0.95, 0.4), 0.0)) for i in range(8)]


def auf_knopf(y, z, r=1.0):
    x = math.sqrt(max(0.0, r * r - y * y - z * z))
    return Vector((x, y, z))


def auf_post(y, z):
    x = POST_M.x - math.sqrt(POST_R ** 2 - y * y - z * z)
    return Vector((x, y, z))


blaeschen = []
ORTE = [(-0.35, 0.45, 0.35), (-0.05, 0.3, -0.42), (0.2, 0.5, 0.12), (-0.55, 0.35, -0.1), (0.35, 0.32, -0.25), (-0.25, 0.55, -0.45), (0.05, 0.62, 0.48), (-0.6, 0.6, 0.3)]
ZIELE = [(0.3, 0.38), (0.22, -0.3), (0.4, 0.05), (0.3, -0.05)]   # (y, z) auf der Membran zum Spalt
for i, (x, y, z) in enumerate(ORTE):
    b = kugel("Blaeschen%d" % i, 0.15, (x, y, z), M_BL, 32, 16)
    inhalt = []
    for k in range(5):
        a = random.uniform(0, 6.28); c = random.uniform(-0.7, 0.7)
        t = kugel("T%d_%d" % (i, k), 0.028, (x + 0.06 * math.cos(a), y + 0.06 * math.sin(a), z + 0.06 * c), M_TR, 12, 6)
        inhalt.append(t)
    start = Vector((x, y, z))
    ziel = auf_knopf(ZIELE[i][0], ZIELE[i][1], 0.86) if i < len(ZIELE) else None
    blaeschen.append((b, inhalt, start, ziel))

REZ = [(0.12, 0.42), (0.35, 0.2), (0.15, -0.05), (0.42, -0.3), (0.1, -0.45), (0.55, 0.45), (0.3, 0.62), (0.5, -0.6)]
rezeptoren = []
for i, (y, z) in enumerate(REZ):
    p = auf_post(y, z)
    nrm = (p - POST_M).normalized()
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.075, depth=0.12, location=p + nrm * 0.02)
    r = bpy.context.object; r.rotation_euler = nrm.to_track_quat("Z", "Y").to_euler()
    r.data.materials.append(M_RE_AN[i]); glatt(r)
    rezeptoren.append((r, p + nrm * 0.1))

# Freigesetzte Transmitter: je verschmelzendem Bläschen 6 Stück
frei = []
for i in range(len(ZIELE)):
    b, inhalt, start, ziel = blaeschen[i]
    for k in range(6):
        t = kugel("F%d_%d" % (i, k), 0.032, (0, 0, 0), M_TR, 12, 6)
        t.scale = (0, 0, 0)
        rz = (i * 2 + k) % len(REZ) if k < 3 else None
        weg_y = ZIELE[i][0] + random.uniform(-0.2, 0.2); weg_z = ZIELE[i][1] + random.uniform(-0.25, 0.25)
        ende = rezeptoren[rz][1] if rz is not None else Vector((1.12 + random.uniform(0, 0.12), weg_y, weg_z))
        frei.append((t, auf_knopf(ZIELE[i][0], ZIELE[i][1], 1.0), ende, 166 + i * 4 + k * 3, rz, random.uniform(0, 6.28)))

licht("SUN", (-4, -6, 7), (0, 0, 0), 2.6, (1.0, 0.97, 0.92), winkel=6)
licht("AREA", (-1, -7, 0.5), (0.5, 0, 0), 220, (0.85, 0.9, 1.0), groesse=6)
licht("POINT", (0.0, 0.5, 0.0), (0, 0, 0), 12, (1.0, 0.9, 0.8), groesse=0.5)

WEIT_O, WEIT_Z = Vector((-4.6, -17.5, 3.4)), Vector((-3.6, 0, -0.3))
NAH_O, NAH_Z = Vector((-0.9, -4.9, 1.3)), Vector((0.85, 0.2, -0.05))
cam = kamera(WEIT_O, WEIT_Z, 40)


def setze(f):
    a = ease((f - 70) / 48.0)
    richte(cam, WEIT_O.lerp(NAH_O, a), WEIT_Z.lerp(NAH_Z, a))
    # Signal im Axon
    if f < 10:
        signal(M_NERV, -99, 0)
    else:
        x = -13 + 13.4 * weich((f - 10) / 105.0)
        signal(M_NERV, x, 6.0 if f < 120 else 6.0 * (1 - weich((f - 120) / 40.0)))
    # Bläschen
    for i, (b, inhalt, start, ziel) in enumerate(blaeschen):
        wackel = Vector((0.015 * math.sin(f * 0.11 + i), 0.015 * math.cos(f * 0.09 + i * 2), 0.015 * math.sin(f * 0.07 + i * 3)))
        if ziel is None:
            ort = start + wackel; s = 1.0
        else:
            p = weich((f - 118 - i * 5) / 42.0)
            ort = start.lerp(ziel, p) + wackel * (1 - p)
            s = 1.0 - weich((f - 160 - i * 4) / 14.0)
        b.location = ort; b.scale = (s, s, s)
        for k, t in enumerate(inhalt):
            a = k * 1.25 + f * 0.05
            t.location = ort + Vector((0.06 * math.cos(a), 0.06 * math.sin(a), 0.05 * math.sin(a * 1.7))) * s
            t.scale = (s, s, s)
    # freie Transmitter
    gebunden = set()
    for t, von, nach, t0, rz, ph in frei:
        p = (f - t0) / 44.0
        if p <= 0:
            t.scale = (0, 0, 0); continue
        q = weich(min(p, 1.0))
        zitter = Vector((0, 0.05 * math.sin(ph + f * 0.3), 0.05 * math.cos(ph + f * 0.23))) * math.sin(math.pi * min(p, 1.0))
        t.location = von.lerp(nach, q) + zitter
        t.scale = (1, 1, 1)
        if p >= 1 and rz is not None:
            gebunden.add(rz)
    for i, m in enumerate(M_RE_AN):
        m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.1 if i in gebunden else 0.0
    # neues Signal in der nächsten Zelle
    if f >= 214:
        x2 = 1.3 + 3.2 * weich((f - 214) / 70.0)
        signal(M_POST, x2, 5.0 * min(1.0, (f - 214) / 12.0) * (1 - 0.6 * weich((f - 270) / 40.0)))
    else:
        signal(M_POST, -99, 0)


def namen():
    setze(40)
    weit = {"Axon": lage((-7.5, -0.3, 0.3))}
    setze(ENDE)
    nah = {
        "Endknöpfchen": lage((-0.55, -0.02, 0.84)),
        "Bläschen": lage(tuple(blaeschen[5][2])),
        "Transmitter": lage(tuple(frei[3][2])),
        "Synaptischer Spalt": lage((1.15, 0.0, -0.95)),
        "Rezeptor": lage(tuple(rezeptoren[2][1])),
        "Nächste Zelle": lage((2.2, -1.3, -0.9)),
    }
    return {"weit": weit, "nah": nah}


los(setze, ENDE, namen)
