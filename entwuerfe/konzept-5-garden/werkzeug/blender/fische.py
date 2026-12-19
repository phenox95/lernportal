"""Tiere für das Märchenriff (Aquarium der Lärmampel): arttreue Formen und Muster, gezeichneter Stil.

Aufruf:  python3 werkzeug/blender/fische.py [samples] [tier …]   -> /tmp/riff/<tier>.png (freigestellt, 960 x 534)
Danach:  python3 werkzeug/blender/riff_webp.py

Weg:
- Körper als Loft aus Seitenansicht: obere und untere Kontur (Kontrollpunkte, Catmull-Rom), ovale Querschnitte.
- Flossen als flache Flächen nach Umriss; Flossenstrahlen und Muster stehen auf EINEM Bild je Art (mit PIL gezeichnet,
  Seitenansicht), das von der Seite auf Körper und Flossen projiziert wird. So passen Muster und Form genau.
- Gezeichneter Stil: flache Schattierung in 3 Stufen (Emission, kein Licht nötig), Glanzpunkt, Umrisslinien mit Freestyle.
Vorbilder (Arten): Falsche Clownfisch, Zweifarben-Zwergbarsch, Fähnchen-Falterfisch, Sattel-Spitzkopfkugelfisch,
Imperator-Kaiserfisch, Juwelen-Fahnenbarsch, Ohrenqualle. Alle Formen frei nach Lehrbuch-Seitenansichten gezeichnet."""
import math
import os
import sys

import bpy
import bmesh
from mathutils import Vector
from PIL import Image, ImageDraw

SAMPLES = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 16
NUR = [a for a in sys.argv[1:] if not a.isdigit()]
AUS = "/tmp/riff"
os.makedirs(AUS, exist_ok=True)
LINIE = (0.07, 0.09, 0.14)
FLOSSE_HOEHE = 0.78
# Bildbereich der Seitenansicht (Welt-x, Welt-z), in den Muster und Flossen gezeichnet werden
X0, X1, Z0, Z1 = -1.75, 1.15, -1.05, 1.15
BILD_B, BILD_H = 1450, 1100


# ---------------------------------------------------------------- Hilfen
def catmull(pts, n=16, geschlossen=False):
    """Glatte Kurve durch Kontrollpunkte (2D)."""
    p = list(pts)
    if geschlossen:
        p = [p[-1]] + p + [p[0], p[1]]
    else:
        p = [p[0]] + p + [p[-1]]
    aus = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        for k in range(n):
            t = k / n
            t2, t3 = t * t, t * t * t
            aus.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    if not geschlossen:
        aus.append(p[-2])
    return aus


def interp(kurve, x):
    """z der Kurve (nach x absteigend oder aufsteigend sortiert) an der Stelle x."""
    k = sorted(kurve)
    if x <= k[0][0]:
        return k[0][1]
    for (xa, za), (xb, zb) in zip(k, k[1:]):
        if xa <= x <= xb:
            return za + (zb - za) * ((x - xa) / (xb - xa) if xb > xa else 0)
    return k[-1][1]


def px(x, z):
    return ((x - X0) / (X1 - X0) * BILD_B, (Z1 - z) / (Z1 - Z0) * BILD_H)


class Bild:
    """Seitenansicht zum Bemalen in Welt-Koordinaten."""
    def __init__(self, grund):
        self.im = Image.new("RGB", (BILD_B, BILD_H), grund)
        self.d = ImageDraw.Draw(self.im)

    def poly(self, pts, farbe, rand=None, breite=0):
        self.d.polygon([px(*p) for p in pts], fill=farbe, outline=rand, width=breite)

    def linie(self, pts, farbe, breite):
        self.d.line([px(*p) for p in pts], fill=farbe, width=int(breite), joint="curve")

    def kreis(self, x, z, r, farbe, rand=None, breite=0):
        a, b = px(x - r, z + r), px(x + r, z - r)
        self.d.ellipse([a, b], fill=farbe, outline=rand, width=breite)

    def streifen(self, mitte_pts, breite_welt, farbe):
        self.linie(mitte_pts, farbe, breite_welt / (X1 - X0) * BILD_B)


def schrumpf(pts, ziel, f):
    return [(ziel[0] + (x - ziel[0]) * f, ziel[1] + (z - ziel[1]) * f) for x, z in pts]


def strahlen(bild, flosse, basis, farbe, n=9, breite=3):
    """Flossenstrahlen: Linien von der Basis zum Rand."""
    rand = catmull(flosse, 6, geschlossen=True)
    schritt = max(1, len(rand) // n)
    for p in rand[::schritt]:
        bild.linie([basis, p], farbe, breite)


# ---------------------------------------------------------------- Szene
def leeren():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = SAMPLES
    sc.cycles.use_denoising = False
    sc.cycles.max_bounces = 2
    sc.render.resolution_x, sc.render.resolution_y = 960, 534
    sc.render.film_transparent = True
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    sc.view_settings.view_transform = "Standard"
    w = bpy.data.worlds.new("Welt")
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[1].default_value = 0.0
    cd = bpy.data.cameras.new("Kamera")
    cd.type = "ORTHO"
    cd.ortho_scale = 3.05
    cam = bpy.data.objects.new("Kamera", cd)
    bpy.context.collection.objects.link(cam)
    cam.location = (-0.3, -10, 0.05)
    cam.rotation_euler = (math.pi / 2, 0, 0)
    sc.camera = cam
    # Umrisslinien
    sc.render.use_freestyle = True
    sc.render.line_thickness_mode = "ABSOLUTE"
    sc.render.line_thickness = 2.6
    fs = bpy.context.view_layer.freestyle_settings
    fs.crease_angle = math.radians(120)
    ls = fs.linesets[0] if len(fs.linesets) else fs.linesets.new("Umriss")
    if ls.linestyle is None:
        ls.linestyle = bpy.data.linestyles.new("Linie")
    ls.select_by_visibility = True
    ls.visibility = "VISIBLE"
    ls.select_by_edge_types = True
    fs.use_culling = False
    ls.select_silhouette = True
    ls.select_border = True
    ls.select_crease = False
    ls.linestyle.color = LINIE
    ls.linestyle.thickness = 2.6


def toon_material(name, bild_pfad=None, farbe=None, alpha=1.0, flach=False, glanz=True):
    """Flache Schattierung in drei Stufen. Farbe aus dem Seitenansicht-Bild (Projektion x/z) oder fest."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    if bild_pfad:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(tc.outputs["Object"], sep.inputs[0])
        def norm(eingang, a, b):
            mr = nt.nodes.new("ShaderNodeMapRange")
            mr.inputs[1].default_value, mr.inputs[2].default_value = a, b
            mr.clamp = True
            nt.links.new(eingang, mr.inputs[0])
            return mr.outputs[0]
        comb = nt.nodes.new("ShaderNodeCombineXYZ")
        nt.links.new(norm(sep.outputs[0], X0, X1), comb.inputs[0])
        nt.links.new(norm(sep.outputs[2], Z0, Z1), comb.inputs[1])
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.image = bpy.data.images.load(bild_pfad)
        tex.interpolation = "Closest" if False else "Linear"
        tex.extension = "EXTEND"
        nt.links.new(comb.outputs[0], tex.inputs[0])
        grund = tex.outputs[0]
    else:
        rgbn = nt.nodes.new("ShaderNodeRGB")
        rgbn.outputs[0].default_value = farbe
        grund = rgbn.outputs[0]
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    # Licht von oben vorne links (zur Kamera hin ist -y)
    def dot(richtung):
        v = Vector(richtung).normalized()
        dp = nt.nodes.new("ShaderNodeVectorMath")
        dp.operation = "DOT_PRODUCT"
        dp.inputs[1].default_value = v
        nt.links.new(geo.outputs["Normal"], dp.inputs[0])
        return dp.outputs["Value"]
    rampe = nt.nodes.new("ShaderNodeValToRGB")
    rampe.color_ramp.interpolation = "CONSTANT"
    el = rampe.color_ramp.elements
    el[0].position, el[0].color = 0.0, (0.64, 0.66, 0.74, 1)
    el[1].position, el[1].color = 0.42, (0.84, 0.85, 0.9, 1)
    e3 = el.new(0.62)
    e3.color = (1, 1, 1, 1)
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs[1].default_value, mr.inputs[2].default_value = -1, 1
    nt.links.new(dot((0.35, -0.75, 0.7)), mr.inputs[0])
    nt.links.new(mr.outputs[0], rampe.inputs[0])
    mul = nt.nodes.new("ShaderNodeMixRGB")
    mul.blend_type = "MULTIPLY"
    mul.inputs[0].default_value = 0.0 if flach else 1.0
    nt.links.new(grund, mul.inputs[1])
    nt.links.new(rampe.outputs[0], mul.inputs[2])
    farbe_out = mul.outputs[0]
    if glanz:
        hl = nt.nodes.new("ShaderNodeValToRGB")
        hl.color_ramp.interpolation = "CONSTANT"
        hl.color_ramp.elements[0].color = (0, 0, 0, 1)
        hl.color_ramp.elements[1].position = 0.975
        hl.color_ramp.elements[1].color = (0.42, 0.42, 0.42, 1)
        nt.links.new(dot((0.25, -0.8, 0.55)), hl.inputs[0])
        add = nt.nodes.new("ShaderNodeMixRGB")
        add.blend_type = "ADD"
        add.inputs[0].default_value = 1.0
        nt.links.new(farbe_out, add.inputs[1])
        nt.links.new(hl.outputs[0], add.inputs[2])
        farbe_out = add.outputs[0]
    em = nt.nodes.new("ShaderNodeEmission")
    nt.links.new(farbe_out, em.inputs[0])
    letzter = em.outputs[0]
    if alpha < 1:
        tr = nt.nodes.new("ShaderNodeBsdfTransparent")
        mix = nt.nodes.new("ShaderNodeMixShader")
        mix.inputs[0].default_value = alpha
        nt.links.new(tr.outputs[0], mix.inputs[1])
        nt.links.new(letzter, mix.inputs[2])
        letzter = mix.outputs[0]
    nt.links.new(letzter, out.inputs[0])
    return m


def objekt(name, me, mat):
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    ob.data.materials.append(mat)
    return ob


def koerper(oben, unten, mat, breite=0.55, ringe=28, abschnitte=90, kopf_rund=0.6):
    """Loft: Querschnitte als Ovale zwischen oberer und unterer Kontur."""
    ko, ku = catmull(oben, 12), catmull(unten, 12)
    xs_max = min(max(p[0] for p in ko), max(p[0] for p in ku))
    xs_min = max(min(p[0] for p in ko), min(p[0] for p in ku))
    me = bpy.data.meshes.new("Körper")
    bm = bmesh.new()
    reihen = []
    for i in range(abschnitte + 1):
        t = i / abschnitte
        x = xs_max - (xs_max - xs_min) * (1 - math.cos(t * math.pi)) / 2   # dichter an Maul und Schwanz
        zt, zb = interp(ko, x), interp(ku, x)
        m, hh = (zt + zb) / 2, max(0.004, (zt - zb) / 2)
        # zur Schnauze hin rund schließen
        nase = max(0.0, min(1.0, (xs_max - x) / 0.12))
        w = breite * hh * (nase ** kopf_rund if i else 0.0)
        ring = []
        for k in range(ringe):
            a = 2 * math.pi * k / ringe
            ring.append(bm.verts.new((x, -w * math.sin(a), m + hh * math.cos(a))))
        reihen.append(ring)
    for r1, r2 in zip(reihen, reihen[1:]):
        for k in range(ringe):
            bm.faces.new((r1[k], r1[(k + 1) % ringe], r2[(k + 1) % ringe], r2[k]))
    bm.faces.new(reihen[-1][::-1])
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bm.to_mesh(me)
    bm.free()
    ob = objekt("Körper", me, mat)
    for p in me.polygons:
        p.use_smooth = True
    return ob


def flosse(name, pts, mat, y=0.0, dicke=0.012, glatt=True):
    kontur = catmull(pts, 8, geschlossen=True) if glatt else pts
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    vs = [bm.verts.new((x, y, z)) for x, z in kontur]
    bm.faces.new(vs)
    bm.to_mesh(me)
    bm.free()
    ob = objekt(name, me, mat)
    s = ob.modifiers.new("dicke", "SOLIDIFY")
    s.thickness = dicke
    return ob


KOERPER = None


def oberflaeche_y(x, z):
    bpy.context.view_layer.update()
    ok, ort, *_ = KOERPER.ray_cast(Vector((x, -5, z)), Vector((0, 1, 0)))
    return ort.y if ok else -0.1


def auge(x, z, r, iris=(0.95, 0.55, 0.1, 1)):
    y = oberflaeche_y(x, z)
    schwarz = toon_material("Pupille", farbe=(0.02, 0.02, 0.03, 1), glanz=False)
    ring = toon_material("Iris", farbe=iris, glanz=False)
    weiss = toon_material("Licht", farbe=(1, 1, 1, 1), flach=True, glanz=False)
    def scheibe(name, rr, mat, dy):
        me = bpy.data.meshes.new(name)
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=rr)
        bm.to_mesh(me)
        bm.free()
        ob = objekt(name, me, mat)
        ob.location = (x, y + dy, z)
        ob.scale = (1, 0.35, 1)
        for p in me.polygons:
            p.use_smooth = True
        return ob
    scheibe("Iris", r, ring, -0.004)
    scheibe("Pupille", r * 0.62, schwarz, -0.035)
    scheibe("Lichtpunkt", r * 0.2, weiss, -0.06).location = (x + r * 0.26, y - 0.06, z + r * 0.26)


# ---------------------------------------------------------------- Arten
def fisch(name, oben, unten, flossen, malen, breite=0.55, auge_xz=(0.72, 0.1), auge_r=0.075, iris=(0.95, 0.55, 0.1, 1), extra=None):
    """flossen: Liste (name, punkte, seite) mit seite 'hinten' (y>0) oder 'vorn' (Brustflosse, y<0)."""
    global KOERPER
    leeren()
    # Rücken-, After- und Bauchflossen etwas niedriger (näher an echten Proportionen); Listen werden an Ort und Stelle
    # geändert, damit das Muster (malen) dieselben Punkte nutzt.
    ko, ku = catmull(oben, 12), catmull(unten, 12)
    for fname, pts, seite in flossen:
        if seite == "hinten" and fname not in ("Schwanz", "Faden"):
            neu = []
            for x, z in pts:
                if z > 0:
                    zt = interp(ko, x)
                    z = zt + (z - zt) * FLOSSE_HOEHE if z > zt else z
                else:
                    zb = interp(ku, x)
                    z = zb + (z - zb) * FLOSSE_HOEHE if z < zb else z
                neu.append((x, z))
            pts[:] = neu
    bild = Bild((0, 0, 0))
    malen(bild)
    pfad = os.path.join(AUS, name + "-muster.png")
    bild.im.save(pfad)
    km = toon_material(name + "K", pfad)
    fm = toon_material(name + "F", pfad, glanz=False)
    for fname, pts, seite in flossen:
        if seite == "vorn":
            continue
        flosse(fname, pts, fm, y=0.6)   # hinter dem Körper: Umriss des Körpers liegt über dem Flossenansatz
    KOERPER = koerper(oben, unten, km, breite=breite)
    for fname, pts, seite in flossen:
        if seite == "vorn":
            yy = oberflaeche_y(pts[0][0], pts[0][1]) - 0.01
            ob = flosse(fname, pts, toon_material(name + "B", pfad, alpha=0.75, glanz=False), y=yy)
            ob.rotation_euler = (0, 0, math.radians(-12))
    auge(auge_xz[0], auge_xz[1], auge_r, iris)
    if extra:
        extra()
    bpy.context.scene.render.filepath = os.path.join(AUS, name + ".png")
    bpy.ops.render.render(write_still=True)


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgbf(h):
    c = [x / 255 for x in rgb(h)]
    return tuple((x / 12.92) if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1,)


# Falscher Clownfisch: orange, drei weiße Binden mit schwarzem Saum, Flossen schwarz gesäumt
def clownfisch():
    oben = [(1.0, 0.0), (0.92, 0.16), (0.72, 0.33), (0.4, 0.45), (0.0, 0.47), (-0.4, 0.38), (-0.72, 0.22), (-0.98, 0.13)]
    unten = [(1.0, -0.05), (0.86, -0.19), (0.6, -0.33), (0.2, -0.41), (-0.2, -0.38), (-0.6, -0.25), (-0.98, -0.13)]
    schwanz = [(-0.9, 0.12), (-1.2, 0.36), (-1.42, 0.38), (-1.52, 0.1), (-1.52, -0.1), (-1.42, -0.38), (-1.2, -0.36), (-0.9, -0.12)]
    ruecken = [(0.55, 0.36), (0.48, 0.58), (0.28, 0.64), (0.08, 0.57), (-0.02, 0.5), (-0.12, 0.7), (-0.42, 0.78), (-0.68, 0.56), (-0.78, 0.24), (-0.2, 0.36)]
    after = [(-0.22, -0.33), (-0.36, -0.62), (-0.6, -0.6), (-0.76, -0.22)]
    bauch = [(0.36, -0.36), (0.22, -0.7), (0.06, -0.66), (0.08, -0.38)]
    brust = [(0.5, -0.1), (0.3, 0.0), (0.22, -0.12), (0.3, -0.24), (0.46, -0.18)]
    O, W, S = rgb("#f36c1c"), rgb("#fbf8f0"), rgb("#16161a")

    def malen(b):
        b.poly([(X0, Z0), (X1, Z0), (X1, Z1), (X0, Z1)], O)
        for f, basis in ((schwanz, (-0.95, 0)), (ruecken, (0.0, 0.38)), (after, (-0.45, -0.3)), (bauch, (0.2, -0.4)), (brust, (0.45, -0.07))):
            b.poly(catmull(f, 8, True), S)
            b.poly(schrumpf(catmull(f, 8, True), basis, 0.88), O)
            strahlen(b, schrumpf(f, basis, 0.78), basis, rgb("#d95510"), 11, 3)
        # Binden: schwarzer Saum, dann weiß
        for mitte, br in (([(0.6, 0.6), (0.53, 0.2), (0.52, -0.1), (0.58, -0.5)], 0.17),
                          ([(-0.08, 0.8), (-0.02, 0.3), (0.12, 0.0), (-0.02, -0.3), (-0.1, -0.5)], 0.2),
                          ([(-0.86, 0.4), (-0.86, -0.4)], 0.12)):
            b.streifen(mitte, br + 0.07, S)
            b.streifen(mitte, br, W)
        b.poly(catmull(schwanz, 8, True), None, S, 10)
    fisch("clownfisch", oben, unten, [("Schwanz", schwanz, "hinten"), ("Rücken", ruecken, "hinten"), ("After", after, "hinten"),
                                      ("Bauch", bauch, "hinten"), ("Brust", brust, "vorn")], malen, breite=0.5, auge_xz=(0.76, 0.12),
          auge_r=0.072, iris=rgbf("#f08a24"))


# Zweifarben-Zwergbarsch: vorne violett, hinten gelb, schlank, lange Rücken- und Afterflosse
def zwergbarsch():
    oben = [(1.0, 0.0), (0.9, 0.13), (0.65, 0.28), (0.3, 0.33), (-0.2, 0.3), (-0.6, 0.2), (-0.95, 0.12)]
    unten = [(1.0, -0.05), (0.85, -0.16), (0.55, -0.27), (0.1, -0.3), (-0.4, -0.24), (-0.95, -0.12)]
    schwanz = [(-0.9, 0.11), (-1.25, 0.3), (-1.48, 0.24), (-1.55, 0.0), (-1.48, -0.24), (-1.25, -0.3), (-0.9, -0.11)]
    ruecken = [(0.55, 0.27), (0.4, 0.42), (0.0, 0.46), (-0.45, 0.44), (-0.8, 0.34), (-0.92, 0.12), (0.0, 0.28)]
    after = [(-0.05, -0.27), (-0.25, -0.46), (-0.65, -0.44), (-0.9, -0.12)]
    bauch = [(0.42, -0.26), (0.3, -0.52), (0.18, -0.28)]
    brust = [(0.46, -0.04), (0.2, 0.06), (0.14, -0.08), (0.3, -0.16)]
    V, G = rgb("#9b3fd1"), rgb("#ffd22e")

    def malen(b):
        b.poly([(X0, Z0), (X1, Z0), (X1, Z1), (X0, Z1)], G)
        # Grenze leicht schräg, mit weichem Übergang in drei Stufen
        b.poly([(X1, Z1), (-0.02, Z1), (0.04, 0), (-0.02, Z0), (X1, Z0)], V)
        b.poly([(-0.02, Z1), (-0.08, Z1), (-0.02, 0), (-0.08, Z0), (-0.02, Z0), (0.04, 0)], rgb("#d58a7a"))
        for f, basis in ((schwanz, (-0.95, 0)), (ruecken, (0.0, 0.3)), (after, (-0.45, -0.25)), (bauch, (0.3, -0.27)), (brust, (0.42, -0.05))):
            strahlen(b, f, basis, rgb("#e0b000") if basis[0] < 0 else rgb("#7a2cae"), 12, 2)
        b.poly(catmull(ruecken, 8, True)[:12], None, rgb("#f5f0ff"), 4)
        b.linie([(0.98, 0.02), (0.72, 0.12)], rgb("#c08af0"), 6)   # heller Streifen über dem Auge
    fisch("riffbarsch", oben, unten, [("Schwanz", schwanz, "hinten"), ("Rücken", ruecken, "hinten"), ("After", after, "hinten"),
                                      ("Bauch", bauch, "hinten"), ("Brust", brust, "vorn")], malen, breite=0.45, auge_xz=(0.76, 0.09),
          auge_r=0.06, iris=rgbf("#f2c230"))


# Fähnchen-Falterfisch: hoch, spitze Schnauze, weiß mit dunklen Schräglinien, hinten gelb, Augenbinde, Augenfleck, Faden
def falterfisch():
    oben = [(1.05, 0.04), (0.92, 0.1), (0.72, 0.3), (0.45, 0.55), (0.1, 0.66), (-0.3, 0.58), (-0.62, 0.36), (-0.9, 0.14)]
    unten = [(1.05, -0.01), (0.92, -0.06), (0.7, -0.24), (0.4, -0.5), (0.0, -0.6), (-0.4, -0.5), (-0.7, -0.28), (-0.9, -0.12)]
    schwanz = [(-0.85, 0.13), (-1.05, 0.3), (-1.3, 0.3), (-1.33, 0.0), (-1.3, -0.3), (-1.05, -0.3), (-0.85, -0.13)]
    ruecken = [(0.5, 0.5), (0.3, 0.7), (-0.05, 0.8), (-0.4, 0.76), (-0.62, 0.62), (-0.82, 0.38), (-0.85, 0.15), (-0.2, 0.55)]
    faden = [(-0.45, 0.74), (-0.7, 0.86), (-0.95, 0.9), (-1.08, 0.86), (-0.92, 0.85), (-0.72, 0.8), (-0.55, 0.7)]
    after = [(0.0, -0.58), (-0.3, -0.72), (-0.6, -0.6), (-0.84, -0.32), (-0.86, -0.14), (-0.5, -0.45)]
    bauch = [(0.32, -0.5), (0.22, -0.78), (0.1, -0.56)]
    brust = [(0.42, -0.08), (0.15, 0.05), (0.1, -0.12), (0.28, -0.2)]
    W, G, S = rgb("#f7f5ee"), rgb("#ffd21a"), rgb("#2a2a33")

    def malen(b):
        b.poly([(X0, Z0), (X1, Z0), (X1, Z1), (X0, Z1)], W)
        b.poly([(-0.3, Z1), (X0, Z1), (X0, Z0), (-0.15, Z0), (-0.2, -0.3)], G)          # gelber Hinterkörper
        for f, basis in ((schwanz, (-0.9, 0)), (after, (-0.4, -0.5)), (faden, (-0.5, 0.7)), (bauch, (0.22, -0.52))):
            b.poly(catmull(f, 8, True), G)
            strahlen(b, f, basis, rgb("#e6b400"), 10, 2)
        b.poly(catmull(ruecken, 8, True), W)
        b.poly([p for p in catmull(ruecken, 8, True) if p[0] < -0.15], G)
        strahlen(b, ruecken, (-0.1, 0.55), rgb("#d8d0c0"), 14, 2)
        for i in range(7):                                                              # Schräglinien nach oben hinten
            x = 0.42 - i * 0.12
            b.linie([(x, -0.5), (x - 0.12, 0.05), (x - 0.3, 0.62)], rgb("#55545e"), 4)
        for i in range(5):                                                              # Schräglinien nach unten hinten
            x = 0.5 - i * 0.14
            b.linie([(x, 0.55), (x - 0.25, 0.0)], rgb("#8a8992"), 3)
        b.kreis(-0.58, 0.5, 0.08, S, W, 4)                                              # Augenfleck auf der Rückenflosse
        b.streifen([(0.78, 0.6), (0.74, 0.1), (0.72, -0.4)], 0.14, S)                   # Augenbinde
        b.poly(catmull(schwanz, 8, True), None, S, 6)
        b.linie(catmull(after, 8, True)[-10:], S, 5)
    fisch("falterfisch", oben, unten, [("Schwanz", schwanz, "hinten"), ("Rücken", ruecken, "hinten"), ("Faden", faden, "hinten"),
                                       ("After", after, "hinten"), ("Bauch", bauch, "hinten"), ("Brust", brust, "vorn")], malen,
          breite=0.32, auge_xz=(0.74, 0.12), auge_r=0.058, iris=rgbf("#2a2a33"))


# Sattel-Spitzkopfkugelfisch: spitze Schnauze, weiß, vier dunkle Sättel, orange Punkte, blaue Linien
def kugelfisch():
    oben = [(1.0, 0.02), (0.9, 0.16), (0.7, 0.34), (0.4, 0.46), (0.0, 0.48), (-0.4, 0.38), (-0.75, 0.2), (-0.98, 0.12)]
    unten = [(1.0, -0.04), (0.88, -0.2), (0.6, -0.4), (0.2, -0.5), (-0.2, -0.46), (-0.6, -0.28), (-0.98, -0.12)]
    schwanz = [(-0.9, 0.12), (-1.15, 0.28), (-1.38, 0.3), (-1.42, 0.0), (-1.38, -0.3), (-1.15, -0.28), (-0.9, -0.12)]
    ruecken = [(-0.42, 0.34), (-0.55, 0.62), (-0.75, 0.56), (-0.8, 0.22)]
    after = [(-0.45, -0.3), (-0.58, -0.58), (-0.78, -0.5), (-0.8, -0.2)]
    brust = [(0.5, -0.02), (0.36, 0.16), (0.28, 0.1), (0.3, -0.12)]
    W, S, O, B = rgb("#f6f1e6"), rgb("#3b2f2a"), rgb("#f08a3c"), rgb("#4f8ccf")

    def malen(b):
        b.poly([(X0, Z0), (X1, Z0), (X1, Z1), (X0, Z1)], W)
        b.poly([(X0, Z1), (X1, Z1), (X1, 0.1), (0.4, 0.18), (-0.4, 0.12), (X0, 0.05)], rgb("#efe3c8"))  # Rücken leicht getönt
        for x0, br, tief in ((0.62, 0.16, -0.05), (0.18, 0.24, -0.3), (-0.28, 0.24, -0.25), (-0.78, 0.18, -0.15)):
            b.poly([(x0 + br / 2, 1.0), (x0 - br / 2, 1.0), (x0 - br * 0.45, tief + 0.08), (x0, tief), (x0 + br * 0.45, tief + 0.08)], S)
        import random
        rnd = random.Random(4)
        for _ in range(70):
            x, z = rnd.uniform(-0.95, 0.9), rnd.uniform(-0.45, 0.45)
            b.kreis(x, z, 0.018, O)
        for k in range(5):                                                               # blaue Linien am Kopf
            b.linie([(0.98 - k * 0.04, 0.02 + k * 0.05), (0.75 - k * 0.06, 0.2 + k * 0.05)], B, 3)
        b.poly([(X0, -0.28), (X1, -0.18), (X1, Z0), (X0, Z0)], rgb("#fbfaf4"))          # Bauch weiß
        for f, basis in ((schwanz, (-0.95, 0)), (ruecken, (-0.6, 0.35)), (after, (-0.6, -0.3)), (brust, (0.45, 0.0))):
            b.poly(catmull(f, 8, True), rgb("#f2c46b"))
            strahlen(b, f, basis, rgb("#d9a246"), 8, 2)
        b.poly(catmull(schwanz, 8, True), None, rgb("#3b5fa8"), 8)
    fisch("kugelfisch", oben, unten, [("Schwanz", schwanz, "hinten"), ("Rücken", ruecken, "hinten"), ("After", after, "hinten"),
                                      ("Brust", brust, "vorn")], malen, breite=0.75, auge_xz=(0.66, 0.2), auge_r=0.07,
          iris=rgbf("#3cae8a"))


# Imperator-Kaiserfisch: blau mit gelben Längslinien, Augenmaske, dunkles Band hinter dem Kopf, gelber Schwanz
def kaiserfisch():
    oben = [(1.0, -0.02), (0.92, 0.12), (0.72, 0.34), (0.4, 0.52), (0.0, 0.58), (-0.4, 0.5), (-0.72, 0.3), (-0.95, 0.15)]
    unten = [(1.0, -0.07), (0.88, -0.2), (0.62, -0.38), (0.25, -0.52), (-0.15, -0.54), (-0.55, -0.4), (-0.95, -0.15)]
    schwanz = [(-0.9, 0.14), (-1.18, 0.34), (-1.4, 0.32), (-1.46, 0.0), (-1.4, -0.32), (-1.18, -0.34), (-0.9, -0.14)]
    ruecken = [(0.4, 0.48), (0.2, 0.66), (-0.2, 0.74), (-0.6, 0.66), (-0.92, 0.46), (-1.05, 0.28), (-0.9, 0.15), (-0.2, 0.52)]
    after = [(0.2, -0.5), (-0.1, -0.7), (-0.55, -0.68), (-0.92, -0.45), (-1.02, -0.26), (-0.9, -0.15), (-0.3, -0.48)]
    bauch = [(0.38, -0.44), (0.28, -0.76), (0.14, -0.5)]
    brust = [(0.4, -0.06), (0.14, 0.08), (0.08, -0.1), (0.24, -0.2)]
    B, G, D, H = rgb("#1d47b0"), rgb("#ffd23a"), rgb("#14153a"), rgb("#7cc3f0")

    def malen(b):
        b.poly([(X0, Z0), (X1, Z0), (X1, Z1), (X0, Z1)], B)
        for i in range(-12, 14):                                                         # gelbe Längslinien, leicht schräg
            z = i * 0.06
            b.linie([(0.45, z - 0.02), (0.0, z + 0.04), (-0.6, z + 0.12), (-1.1, z + 0.18)], G, 5)
        b.poly(catmull(schwanz, 8, True), rgb("#f6c21e"))
        strahlen(b, schwanz, (-0.95, 0), rgb("#e0a400"), 12, 2)
        b.streifen([(0.46, 0.62), (0.4, 0.2), (0.38, -0.2), (0.42, -0.55)], 0.16, D)     # dunkles Band hinter dem Kopf
        b.streifen([(0.46, 0.62), (0.4, 0.2), (0.38, -0.2), (0.42, -0.55)], 0.03, H)
        b.poly([(1.1, 0.02), (0.92, 0.26), (0.62, 0.22), (0.6, 0.0), (0.8, -0.04)], D)    # Augenmaske
        b.linie([(0.98, 0.12), (0.92, 0.27), (0.62, 0.24)], H, 5)
        b.poly([(1.1, -0.04), (0.85, -0.06), (0.62, -0.3), (0.85, -0.3), (1.1, -0.1)], rgb("#cfe6f8"))   # helles Maul/Kehle
        for f in (ruecken, after):
            b.poly(catmull(f, 8, True), None, H, 5)
        b.poly([p for p in catmull(after, 8, True) if p[0] < -0.2], rgb("#163a8f"))
        for k in range(6):
            b.linie([(-0.3 - k * 0.12, -0.5), (-0.4 - k * 0.12, -0.66)], H, 3)
    fisch("kaiserfisch", oben, unten, [("Schwanz", schwanz, "hinten"), ("Rücken", ruecken, "hinten"), ("After", after, "hinten"),
                                       ("Bauch", bauch, "hinten"), ("Brust", brust, "vorn")], malen, breite=0.38, auge_xz=(0.78, 0.12),
          auge_r=0.06, iris=rgbf("#14153a"))


# Juwelen-Fahnenbarsch: orange-rosa, Mondsichel-Schwanz mit Fäden, verlängerter Rückenstachel, violetter Streifen
def fahnenbarsch():
    oben = [(1.0, 0.03), (0.9, 0.14), (0.65, 0.27), (0.3, 0.32), (-0.2, 0.28), (-0.6, 0.18), (-0.95, 0.1)]
    unten = [(1.0, -0.03), (0.86, -0.14), (0.55, -0.25), (0.1, -0.28), (-0.4, -0.22), (-0.95, -0.1)]
    schwanz = [(-0.9, 0.09), (-1.2, 0.3), (-1.62, 0.55), (-1.35, 0.2), (-1.3, 0.0), (-1.35, -0.2), (-1.62, -0.55), (-1.2, -0.3), (-0.9, -0.09)]
    ruecken = [(0.5, 0.26), (0.42, 0.42), (0.34, 0.9), (0.28, 0.44), (0.0, 0.44), (-0.45, 0.42), (-0.82, 0.3), (-0.9, 0.1), (0.0, 0.28)]
    after = [(-0.1, -0.26), (-0.3, -0.5), (-0.7, -0.46), (-0.88, -0.12)]
    bauch = [(0.4, -0.24), (0.15, -0.72), (0.12, -0.3)]
    brust = [(0.44, -0.02), (0.14, 0.06), (0.06, -0.08), (0.26, -0.16)]
    O, P, V, Y = rgb("#ff8a3d"), rgb("#ff5e8a"), rgb("#9d5bd6"), rgb("#ffcf3a")

    def malen(b):
        b.poly([(X0, Z0), (X1, Z0), (X1, Z1), (X0, Z1)], O)
        b.poly([(X0, Z0), (X1, Z0), (X1, -0.08), (X0, -0.02)], rgb("#ffb070"))           # heller Bauch
        for f, basis in ((schwanz, (-0.95, 0)), (ruecken, (0.0, 0.3)), (after, (-0.45, -0.24)), (bauch, (0.3, -0.26))):
            b.poly(catmull(f, 8, True), P)
            strahlen(b, f, basis, rgb("#e04876"), 12, 2)
        b.poly(catmull(schwanz, 8, True), None, V, 6)
        b.linie([(0.84, 0.0), (0.6, -0.1), (0.36, -0.16)], V, 10)                         # Streifen vom Auge
        b.linie([(0.84, 0.0), (0.6, -0.1), (0.36, -0.16)], rgb("#f4d9ff"), 3)
        b.poly(catmull(brust, 8, True), Y)
        for i in range(40):                                                               # Schuppenpunkte
            b.kreis(0.5 - (i % 10) * 0.12, -0.12 + (i // 10) * 0.08, 0.012, rgb("#ffd0a0"))
    fisch("fahnenbarsch", oben, unten, [("Schwanz", schwanz, "hinten"), ("Rücken", ruecken, "hinten"), ("After", after, "hinten"),
                                        ("Bauch", bauch, "hinten"), ("Brust", brust, "vorn")], malen, breite=0.45, auge_xz=(0.78, 0.07),
          auge_r=0.062, iris=rgbf("#c23a6a"))


# Ohrenqualle: durchscheinender Schirm, vier rosa Gonaden (Ringe), feiner Randsaum, vier gekräuselte Mundarme
def qualle():
    leeren()
    schirm_m = toon_material("Schirm", farbe=rgbf("#cfe8f5"), alpha=0.55, glanz=True)
    me = bpy.data.meshes.new("Schirm")
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=1)
    for v in bm.verts:
        if v.co.x < 0.0:
            a = math.atan2(v.co.z, v.co.y)
            v.co.x = -0.04 * (1 + math.sin(a * 16)) * 0.5
    bm.to_mesh(me)
    bm.free()
    ob = objekt("Schirm", me, schirm_m)
    ob.scale = (0.55, 0.62, 0.78)
    ob.location = (0.4, 0, 0)
    for p in me.polygons:
        p.use_smooth = True
    gon = toon_material("Gonaden", farbe=rgbf("#e77fb6"), glanz=False)
    for zz in (-0.36, -0.12, 0.12, 0.36):
        bm = bmesh.new()
        bmesh.ops.create_circle(bm, segments=32, radius=0.1, cap_ends=False)
        me2 = bpy.data.meshes.new("Ring")
        bm.to_mesh(me2)
        bm.free()
        r = objekt("Ring", me2, gon)
        r.location = (0.62, -0.32, zz)
        r.rotation_euler = (math.pi / 2, 0, 0)
        r.scale = (0.7, 1, 1)
        sk = r.modifiers.new("dick", "SKIN")
        for vv in r.data.skin_vertices[0].data:
            vv.radius = (0.022, 0.022)
    rand = toon_material("Saum", farbe=rgbf("#f2b6d6"), alpha=0.8, glanz=False)
    arm = toon_material("Arm", farbe=rgbf("#f6c9e0"), alpha=0.75, glanz=False)
    for i in range(22):                                                     # feine Randtentakel
        zz = -0.74 + i * 0.07
        pts = [(0.38, 0.02, zz)] + [(0.38 - k * 0.09, 0.02, zz + 0.015 * math.sin(k + i)) for k in range(1, 4)]
        cu = bpy.data.curves.new("T", "CURVE")
        cu.dimensions = "3D"
        cu.bevel_depth = 0.007
        sp = cu.splines.new("POLY")
        sp.points.add(len(pts) - 1)
        for k, p in enumerate(pts):
            sp.points[k].co = (*p, 1)
        o = bpy.data.objects.new("T", cu)
        bpy.context.collection.objects.link(o)
        cu.materials.append(rand)
    for i, z0 in enumerate((-0.2, -0.07, 0.07, 0.2)):                          # Mundarme, gekräuselt
        pts = [(0.4, 0.0, z0)] + [(0.4 - k * 0.11, 0.0, z0 * (1 + k * 0.08) + 0.05 * math.sin(k * 1.4 + i * 1.7)) for k in range(1, 8)]
        cu = bpy.data.curves.new("A", "CURVE")
        cu.dimensions = "3D"
        cu.bevel_depth = 0.035
        cu.bevel_resolution = 2
        sp = cu.splines.new("NURBS")
        sp.points.add(len(pts) - 1)
        for k, p in enumerate(pts):
            sp.points[k].co = (*p, 1)
            sp.points[k].radius = 1 - 0.7 * k / 7
        sp.use_endpoint_u = True
        sp.order_u = 4
        o = bpy.data.objects.new("A", cu)
        bpy.context.collection.objects.link(o)
        cu.materials.append(arm)
    bpy.context.scene.render.filepath = os.path.join(AUS, "qualle.png")
    bpy.ops.render.render(write_still=True)


TIERE = {"clownfisch": clownfisch, "riffbarsch": zwergbarsch, "falterfisch": falterfisch, "kugelfisch": kugelfisch,
         "kaiserfisch": kaiserfisch, "fahnenbarsch": fahnenbarsch, "qualle": qualle}
for n in (NUR or list(TIERE)):
    TIERE[n]()
print("fertig")
