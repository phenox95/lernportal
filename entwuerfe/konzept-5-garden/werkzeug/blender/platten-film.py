"""Film „Plattentektonik im Schnitt“ (Geografie): Blockbild mit Mittelozeanischem Rücken,
Ozeanischer Platte, Tiefseerinne (Subduktion), Kontinentaler Platte, Vulkan und Erdbebenherd.

Streifen auf der Ozeanischen Kruste wandern vom Rücken weg (Gesteinsalter). 24 B/s, 288 Bilder.
Größen stark vereinfacht und überhöht. Aufruf siehe film_teile.py.
"""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from film_teile import *
from mathutils import Vector

ENDE = 287
sc = neu()
welt((0.55, 0.6, 0.7), 0.35)
Y0, Y1 = -1.52, 1.52
RUECKEN = -3.0
KANTE = 1.45          # Beginn der Kontinentalen Platte
GESCHW = 0.32 / 24    # Streifen: Einheiten pro Bild


def meeresboden(x):
    d = abs(x - RUECKEN)
    return -0.2 - 0.3 * math.sqrt(min(d, 4.2) / 4.2)


def dicke(s):
    return 0.2 + 0.42 * min(1.0, s / 4.0)


# --- linke Ozeanische Platte (vom Rücken nach links) ---
xs = [RUECKEN - i * 0.05 for i in range(0, 65)]
xs.reverse()
oben_l = [(x, meeresboden(x)) for x in xs]
unten_l = [(x, z - dicke(RUECKEN - x)) for x, z in oben_l]
u_l = [RUECKEN - x for x in xs]

# --- rechte Ozeanische Platte: vom Rücken bis zur Tiefseerinne, dann abtauchend ---
oben_r, u_r = [], []
x, z, s = RUECKEN, meeresboden(RUECKEN), 0.0
winkel = 0.0
ds = 0.05
while z > -3.75 and x < 6.4:
    oben_r.append((x, z)); u_r.append(s)
    if x < 0.7:
        z2 = meeresboden(x + ds)
        winkel = math.atan2(z2 - z, ds)
    else:
        winkel = max(winkel - math.radians(38) * ds / 1.3, -math.radians(40))
    x += ds * math.cos(winkel); z += ds * math.sin(winkel); s += ds
unten_r = []
for i, (px, pz) in enumerate(oben_r):
    a = oben_r[max(0, i - 1)]; b = oben_r[min(len(oben_r) - 1, i + 1)]
    t = Vector((b[0] - a[0], b[1] - a[1])).normalized()
    nrm = Vector((t.y, -t.x))   # nach unten
    d = dicke(u_r[i])
    unten_r.append((px + nrm.x * d, pz + nrm.y * d))


def platte_oben(xq):
    """z der Oberseite der rechten Platte bei x (x ist monoton)."""
    for (x1, z1), (x2, z2) in zip(oben_r, oben_r[1:]):
        if x1 <= xq <= x2:
            return z1 + (z2 - z1) * (xq - x1) / (x2 - x1)
    return oben_r[-1][1]


def platte_unten(xq):
    for (x1, z1), (x2, z2) in zip(unten_r, unten_r[1:]):
        if x1 <= xq <= x2:
            return z1 + (z2 - z1) * (xq - x1) / (x2 - x1)
    return unten_r[-1][1]


def mat_kruste(name):
    """Ozeanische Kruste: oben Streifen (wandernd), darunter dunkler Lithosphären-Mantel. Am Rücken heiß."""
    m = bpy.data.materials.new(name); nt = m.node_tree; n = nt.nodes; l = nt.links
    b = n["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.8
    uv = n.new("ShaderNodeUVMap"); sep = n.new("ShaderNodeSeparateXYZ"); l.new(uv.outputs[0], sep.inputs[0])
    zeit = n.new("ShaderNodeValue"); zeit.name = "Zeit"; zeit.outputs[0].default_value = 0
    sub = n.new("ShaderNodeMath"); sub.operation = "SUBTRACT"; l.new(sep.outputs["X"], sub.inputs[0]); l.new(zeit.outputs[0], sub.inputs[1])
    mul = n.new("ShaderNodeMath"); mul.operation = "MULTIPLY"; mul.inputs[1].default_value = 1.9; l.new(sub.outputs[0], mul.inputs[0])
    fr = n.new("ShaderNodeMath"); fr.operation = "FRACT"; l.new(mul.outputs[0], fr.inputs[0])
    gt = n.new("ShaderNodeMath"); gt.operation = "GREATER_THAN"; gt.inputs[1].default_value = 0.5; l.new(fr.outputs[0], gt.inputs[0])
    streif = n.new("ShaderNodeMix"); streif.data_type = "RGBA"
    streif.inputs["A"].default_value = (0.13, 0.14, 0.16, 1); streif.inputs["B"].default_value = (0.36, 0.37, 0.39, 1)
    l.new(gt.outputs[0], streif.inputs["Factor"])
    # Tiefe in der Platte: V (0 oben, 1 unten); Kruste = oberes Drittel
    tief = n.new("ShaderNodeMath"); tief.operation = "GREATER_THAN"; tief.inputs[1].default_value = 0.34; l.new(sep.outputs["Y"], tief.inputs[0])
    lm = n.new("ShaderNodeMix"); lm.data_type = "RGBA"; lm.inputs["B"].default_value = (0.24, 0.16, 0.11, 1)
    l.new(tief.outputs[0], lm.inputs["Factor"]); l.new(streif.outputs["Result"], lm.inputs["A"])
    nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 18; nz.inputs["Detail"].default_value = 6
    tc = n.new("ShaderNodeTexCoord"); l.new(tc.outputs["Object"], nz.inputs["Vector"])
    ov = n.new("ShaderNodeMix"); ov.data_type = "RGBA"; ov.blend_type = "OVERLAY"; ov.inputs["Factor"].default_value = 0.35
    l.new(lm.outputs["Result"], ov.inputs["A"]); l.new(nz.outputs["Color"], ov.inputs["B"])
    l.new(ov.outputs["Result"], b.inputs["Base Color"])
    # heiß am Rücken: Emission nach U
    mr = n.new("ShaderNodeMapRange"); mr.inputs[1].default_value = 0.0; mr.inputs[2].default_value = 0.25
    mr.inputs[3].default_value = 1.2; mr.inputs[4].default_value = 0.0
    l.new(sep.outputs["X"], mr.inputs[0])
    b.inputs["Emission Color"].default_value = (1.0, 0.32, 0.05, 1)
    l.new(mr.outputs[0], b.inputs["Emission Strength"])
    bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.25; l.new(nz.outputs["Fac"], bp.inputs["Height"]); l.new(bp.outputs[0], b.inputs["Normal"])
    return m


K_L = mat_kruste("KrusteL"); K_R = mat_kruste("KrusteR")
profil("PlatteL", oben_l, unten_l, Y0, Y1, K_L, u_l)
profil("PlatteR", oben_r, unten_r, Y0, Y1, K_R, u_r)

# --- Kontinentale Platte ---
def land(x):
    if x < 1.95:
        return -0.62 + 0.67 * weich((x - KANTE) / 0.5)
    return 0.05 + 0.28 * weich((x - 1.95) / 1.6) + 0.04 * math.sin(x * 5.1) + 0.03 * math.sin(x * 11.3)

VX = 3.55
V_R = 1.5
VZ0 = 0.05 + 0.28 * weich((VX - 1.95) / 1.6) - 0.3
GIPFEL = VZ0 + 1.25


def mit_vulkan(x):
    kegel_z = GIPFEL - 0.04 - (GIPFEL - VZ0) * abs(x - VX) / V_R
    return max(land(x), kegel_z)

xs_k = [KANTE + i * 0.05 for i in range(0, int((6.4 - KANTE) / 0.05) + 1)]
oben_k = [(x, mit_vulkan(x)) for x in xs_k]
unten_k = [(x, max(platte_oben(x) + 0.03, -1.3)) if x < 4.5 else (x, -1.3) for x in xs_k]
unten_k = [(x, min(z, land(x) - 0.05)) for x, z in unten_k]


def mat_kontinent():
    m = bpy.data.materials.new("Kontinent"); nt = m.node_tree; n = nt.nodes; l = nt.links
    b = n["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.85
    tc = n.new("ShaderNodeTexCoord")
    nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 7; nz.inputs["Detail"].default_value = 8; nz.inputs["Distortion"].default_value = 0.8
    l.new(tc.outputs["Object"], nz.inputs["Vector"])
    r = n.new("ShaderNodeValToRGB"); cr = r.color_ramp
    cr.elements[0].position = 0.35; cr.elements[0].color = (0.33, 0.24, 0.18, 1)
    cr.elements[1].position = 0.7; cr.elements[1].color = (0.62, 0.5, 0.38, 1)
    l.new(nz.outputs["Fac"], r.inputs[0])
    geo = n.new("ShaderNodeNewGeometry"); sep = n.new("ShaderNodeSeparateXYZ"); l.new(geo.outputs["Normal"], sep.inputs[0])
    gr = n.new("ShaderNodeMapRange"); gr.inputs[1].default_value = 0.6; gr.inputs[2].default_value = 0.9; l.new(sep.outputs["Z"], gr.inputs[0])
    gruen = n.new("ShaderNodeMix"); gruen.data_type = "RGBA"
    nz2 = n.new("ShaderNodeTexNoise"); nz2.inputs["Scale"].default_value = 3; l.new(tc.outputs["Object"], nz2.inputs["Vector"])
    gf = n.new("ShaderNodeMix"); gf.data_type = "RGBA"; gf.inputs["A"].default_value = (0.16, 0.26, 0.09, 1); gf.inputs["B"].default_value = (0.36, 0.34, 0.18, 1)
    l.new(nz2.outputs["Fac"], gf.inputs["Factor"])
    l.new(gr.outputs[0], gruen.inputs["Factor"]); l.new(r.outputs["Color"], gruen.inputs["A"]); l.new(gf.outputs["Result"], gruen.inputs["B"])
    l.new(gruen.outputs["Result"], b.inputs["Base Color"])
    bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.35; l.new(nz.outputs["Fac"], bp.inputs["Height"]); l.new(bp.outputs[0], b.inputs["Normal"])
    return m


M_KONT = mat_kontinent()
profil("Kontinent", oben_k, unten_k, Y0, Y1, M_KONT)

# --- Erdmantel: Oberkante knapp unter der Lithosphäre ---
xs_m = [-6.4 + i * 0.05 for i in range(0, 257)]
def litho_unten(x):
    if x <= RUECKEN:
        return meeresboden(x) - dicke(RUECKEN - x)
    if x < KANTE:
        return platte_unten(x)
    return unten_k[min(len(unten_k) - 1, int(round((x - KANTE) / 0.05)))][1]
oben_m = [(x, litho_unten(x) + 0.01) for x in xs_m]
unten_m = [(x, -4.4) for x in xs_m]


def mat_mantel():
    m = bpy.data.materials.new("Mantel"); nt = m.node_tree; n = nt.nodes; l = nt.links
    b = n["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.9
    tc = n.new("ShaderNodeTexCoord"); sep = n.new("ShaderNodeSeparateXYZ"); l.new(tc.outputs["Object"], sep.inputs[0])
    nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 2.2; nz.inputs["Detail"].default_value = 6; nz.inputs["Distortion"].default_value = 2.0
    l.new(tc.outputs["Object"], nz.inputs["Vector"])
    zr = n.new("ShaderNodeMapRange"); zr.inputs[1].default_value = -4.4; zr.inputs[2].default_value = -0.3; l.new(sep.outputs["Z"], zr.inputs[0])
    ad = n.new("ShaderNodeMath"); ad.operation = "MULTIPLY_ADD"; ad.inputs[2].default_value = -0.12
    l.new(nz.outputs["Fac"], ad.inputs[0]); ad.inputs[1].default_value = 0.25
    su = n.new("ShaderNodeMath"); su.operation = "ADD"; l.new(zr.outputs[0], su.inputs[0]); l.new(ad.outputs[0], su.inputs[1])
    r = n.new("ShaderNodeValToRGB"); cr = r.color_ramp
    cr.elements[0].position = 0.0; cr.elements[0].color = (0.16, 0.025, 0.012, 1)
    cr.elements[1].position = 1.0; cr.elements[1].color = (0.42, 0.12, 0.03, 1)
    l.new(su.outputs[0], r.inputs[0]); l.new(r.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Emission Color"].default_value = (0.9, 0.25, 0.05, 1)
    em = n.new("ShaderNodeMapRange"); em.inputs[1].default_value = 0.0; em.inputs[2].default_value = 1.0; em.inputs[3].default_value = 0.0; em.inputs[4].default_value = 0.25
    l.new(su.outputs[0], em.inputs[0]); l.new(em.outputs[0], b.inputs["Emission Strength"])
    return m


profil("Mantel", oben_m, unten_m, Y0 + 0.02, Y1 - 0.02, mat_mantel())

# --- Meer ---
xs_w = [-6.4 + i * 0.05 for i in range(0, int((1.95 + 6.4) / 0.05) + 1)]
def boden(x):
    if x <= RUECKEN:
        return meeresboden(x)
    if x < KANTE + 0.02:
        return platte_oben(x)
    return land(x)
oben_w = [(x, 0.0) for x in xs_w]
unten_w = [(x, min(boden(x) - 0.03, -0.005)) for x in xs_w]
wasser = mat("Meer", (0.05, 0.2, 0.42), rau=0.08, alpha=0.62)
profil("Meer", oben_w, unten_w, Y0 + 0.02, Y1 - 0.02, wasser)


def mat_magma(name, staerke):
    m = bpy.data.materials.new(name); nt = m.node_tree; n = nt.nodes; l = nt.links
    n.remove(n["Principled BSDF"])
    tc = n.new("ShaderNodeTexCoord")
    nz = n.new("ShaderNodeTexNoise"); nz.noise_dimensions = "4D"; nz.name = "Rauschen"
    nz.inputs["Scale"].default_value = 6; nz.inputs["Detail"].default_value = 5; nz.inputs["Distortion"].default_value = 1.2
    l.new(tc.outputs["Object"], nz.inputs["Vector"])
    r = n.new("ShaderNodeValToRGB"); cr = r.color_ramp
    cr.elements[0].position = 0.35; cr.elements[0].color = (0.55, 0.06, 0.01, 1)
    cr.elements[1].position = 0.7; cr.elements[1].color = (1.0, 0.62, 0.12, 1)
    l.new(nz.outputs["Fac"], r.inputs[0])
    em = n.new("ShaderNodeEmission"); em.name = "Emission"; em.inputs["Strength"].default_value = staerke
    l.new(r.outputs["Color"], em.inputs["Color"]); l.new(em.outputs[0], n["Material Output"].inputs[0])
    return m


# Magma unter dem Rücken: steigt auf, oben schmaler Spalt
MAG_R = mat_magma("MagmaRuecken", 1.3)
hz = [-0.19, -0.3, -0.5, -0.8, -1.2, -1.7, -2.2]
breite = [0.03, 0.05, 0.09, 0.16, 0.24, 0.3, 0.26]
links = [(RUECKEN - b, z) for b, z in zip(breite, hz)]
rechts = [(RUECKEN + b, z) for b, z in zip(breite, hz)]
# als Profil: oben = rechte Kante, unten = linke Kante (beide von oben nach unten)
mr_o = rechts; mr_u = links
bm_pts_o = [(RUECKEN - 0.035, -0.19), (RUECKEN + 0.035, -0.19)]
# einfacher: Fläche aus x-Schnitt — Profilfunktion erwartet x-geordnete Paare, also senkrecht als Streifen bauen
import bmesh
def senkrecht(name, mitte, hoehen, breiten, y0, y1, m):
    bm = bmesh.new()
    def ring(y):
        lks = [bm.verts.new((mitte - b, y, z)) for b, z in zip(breiten, hoehen)]
        rts = [bm.verts.new((mitte + b, y, z)) for b, z in zip(breiten, hoehen)]
        return lks, rts
    (la, ra), (lb, rb) = ring(y0), ring(y1)
    for i in range(len(hoehen) - 1):
        bm.faces.new([la[i], ra[i], ra[i + 1], la[i + 1]])
        bm.faces.new([lb[i + 1], rb[i + 1], rb[i], lb[i]])
        bm.faces.new([la[i + 1], lb[i + 1], lb[i], la[i]])
        bm.faces.new([ra[i], rb[i], rb[i + 1], ra[i + 1]])
    bm.faces.new([la[0], lb[0], rb[0], ra[0]])
    bm.faces.new([la[-1], ra[-1], rb[-1], lb[-1]])
    bm.normal_update()
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = objekt(name, me, m); return o
senkrecht("MagmaR", RUECKEN, hz, breite, Y0 - 0.005, Y1 + 0.005, MAG_R)

# --- Vulkan (halber Kegel an der Vorderkante) und Schlot ---
VZ = VZ0
bpy.ops.mesh.primitive_cone_add(vertices=96, radius1=V_R, radius2=0.1, depth=1.25, location=(VX, Y0 + 0.012, VZ + 0.625))
kegel = bpy.context.object; kegel.name = "Vulkan"; kegel.data.materials.append(M_KONT); glatt(kegel)
bpy.ops.mesh.primitive_cube_add(size=4, location=(VX, Y0 + 0.012 - 2, VZ)); schnitt = bpy.context.object
md = kegel.modifiers.new("b", "BOOLEAN"); md.operation = "DIFFERENCE"; md.object = schnitt; md.solver = "EXACT"
bpy.context.view_layer.objects.active = kegel; bpy.ops.object.modifier_apply(modifier="b"); bpy.data.objects.remove(schnitt)
MAG_V = mat_magma("MagmaVulkan", 0.35)
s_z = [GIPFEL - 0.04, GIPFEL - 0.3, VZ, VZ - 0.5, -1.05, -1.4, -1.75, platte_oben(VX - 0.25) + 0.05]
s_b = [0.05, 0.04, 0.04, 0.05, 0.07, 0.2, 0.26, 0.12]
senkrecht("Schlot", VX - 0.04, s_z, s_b, Y0 - 0.012, Y0 + 0.35, MAG_V)
krater = kugel("Krater", 0.11, (VX, Y0 + 0.05, GIPFEL - 0.02), leucht("KraterL", (1.0, 0.45, 0.08), 0.0))
krater.scale = (1, 1, 0.35)
asche = []
M_ASCHE = mat("Asche", (0.22, 0.21, 0.2), rau=1.0)
for i in range(7):
    a = kugel("Asche%d" % i, 0.2, (VX, Y0 + 0.1, GIPFEL), M_ASCHE, 48, 24)
    tx = bpy.data.textures.new("W%d" % i, "CLOUDS"); tx.noise_scale = 0.12
    dm = a.modifiers.new("d", "DISPLACE"); dm.texture = tx; dm.strength = 0.09; dm.texture_coords = "LOCAL"
    a.scale = (0, 0, 0); asche.append(a)

# --- Erdbebenherd ---
HX = 2.55
HZ = platte_oben(HX) - 0.06
HERD = (HX, Y0 - 0.02, HZ)
M_STERN = leucht("Herd", (1.0, 0.95, 0.75), 0.0)
stern = kugel("Herd", 0.065, HERD, M_STERN)
ringe = []
for i in range(3):
    bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.03, major_segments=96, minor_segments=8, location=HERD, rotation=(math.radians(90), 0, 0))
    r = bpy.context.object; r.data.materials.append(leucht("Welle%d" % i, (1.0, 0.92, 0.6), 0.0)); r.scale = (0.001, 0.001, 0.001)
    ringe.append(r)

# --- Pfeile auf dem Meer ---
def pfeil(name, x, richtung, laenge=1.1):
    bm = bmesh.new()
    pts = [(0, -0.07), (laenge - 0.28, -0.07), (laenge - 0.28, -0.2), (laenge, 0), (laenge - 0.28, 0.2), (laenge - 0.28, 0.07), (0, 0.07)]
    vs = [bm.verts.new((x + richtung * px, py - 0.5, 0.02)) for px, py in pts]
    bm.faces.new(vs if richtung > 0 else list(reversed(vs)))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    return objekt(name, me, leucht(name + "M", (0.92, 0.96, 1.0), 1.6))
pfeil("PfeilL", RUECKEN - 0.5, -1)
pfeil("PfeilR", RUECKEN + 0.5, 1)
pfeil("PfeilR2", -0.6, 1, 0.9)
pfeil("PfeilK", 5.6, -1, 0.9)

# --- Licht und Kamera ---
licht("SUN", (-6, -8, 10), (0, 0, -1), 3.2, (1.0, 0.97, 0.92), winkel=4)
licht("AREA", (0, -10, -1.5), (0, 0, -1.5), 170, (0.9, 0.93, 1.0), groesse=8)
ZIEL = Vector((0.35, 0, -1.75))
NAH = Vector((-1.2, -14.8, 5.4))
FERN = Vector((-5.5, -21, 9.5))
cam = kamera(FERN, ZIEL, 37)


def setze(f):
    a = ease(f / 40.0)
    richte(cam, FERN.lerp(NAH, a), ZIEL)
    t = f * GESCHW
    K_L.node_tree.nodes["Zeit"].outputs[0].default_value = t
    K_R.node_tree.nodes["Zeit"].outputs[0].default_value = t
    MAG_R.node_tree.nodes["Rauschen"].inputs["W"].default_value = f * 0.025
    MAG_V.node_tree.nodes["Rauschen"].inputs["W"].default_value = f * 0.03
    # Erdbeben ab Bild 150
    hb = f - 150
    leucht_setzen(M_STERN, 0 if hb < 0 else (14 * (1 - weich(hb / 60.0)) + 3))
    for i, r in enumerate(ringe):
        p = (hb - i * 9) / 30.0
        if 0 <= p <= 1:
            s = 0.08 + 0.9 * p; r.scale = (s, s, s)
            leucht_setzen(r.data.materials[0], 6 * (1 - p))
        else:
            r.scale = (0.001, 0.001, 0.001); leucht_setzen(r.data.materials[0], 0)
    # Vulkan: Magma steigt ab 170, Ausbruch ab 215
    leucht_setzen(MAG_V, 0.35 + 2.7 * weich((f - 165) / 45.0))
    leucht_setzen(krater.data.materials[0], 9.0 * weich((f - 210) / 10.0))
    for i, a_ in enumerate(asche):
        p = (f - 212 - i * 8) / 56.0
        if p <= 0:
            a_.scale = (0, 0, 0); continue
        p = p % 1.0
        s = 0.35 + 1.2 * p
        a_.scale = (s, s, s * 0.8)
        a_.location = (VX + 0.22 * math.sin(i * 1.7) * p + 0.35 * p, Y0 + 0.25, GIPFEL + 0.1 + 0.55 * p + 0.07 * i * p)


def namen():
    setze(ENDE)
    return {
        "Mittelozeanischer Rücken": lage((RUECKEN, Y0, meeresboden(RUECKEN))),
        "Ozeanische Platte": lage((-1.2, Y0, meeresboden(-1.2) - 0.18)),
        "Erdmantel": lage((-1.0, Y0, -2.9)),
        "Magma": lage((RUECKEN, Y0, -1.1)),
        "Kontinentale Platte": lage((5.3, Y0, -0.6)),
        "Tiefseerinne": lage((KANTE - 0.1, Y0, platte_oben(KANTE - 0.1))),
        "Erdbebenherd": lage(HERD),
        "Vulkan": lage((VX, Y0, GIPFEL)),
    }


los(setze, ENDE, namen)
