"""Film „Fotosynthese“ (Biologie 7/8): Ein Laubblatt im Morgengrauen. Die Kamera taucht in das Blatt ein.
Kohlenstoffdioxid kommt durch die Spaltöffnung, Wasser aus dem Leitbündel, beide gelangen zum Chloroplasten.
Dort steht alles still, bis das Licht kommt. Dann entstehen Sauerstoff und Traubenzucker.
Zeichen wie in Stunde 13: Kugel = Sauerstoff, Würfel = Kohlenstoffdioxid, Tropfen = Wasser, Sechseck = Traubenzucker.
Mengen nach der Reaktionsgleichung: 6 CO2 + 6 H2O -> 1 Traubenzucker + 6 O2.

SZENE=1|2|3 als Umgebungsvariable, sonst Aufruf wie in film_teile.py. 24 B/s. Szenen verbindet fotosynthese-schnitt.py.
"""
import bpy, bmesh, math, os, random, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from film_teile import *
from mathutils import Vector, noise

SZENE = int(os.environ.get("SZENE", "1"))
ENDEN = {1: 71, 2: 125, 3: 215}
ENDE = ENDEN[SZENE]
sc = neu()
sc.render.use_persistent_data = True
random.seed(11)

GELB = (1.0, 0.70, 0.16)


# ---------- Bewegung ----------
def raus(t, p=3):          # schnell an, sanft ab
    t = min(max(t, 0.0), 1.0); return 1 - (1 - t) ** p


def rein(t, p=3):          # langsam an, dann schneller
    t = min(max(t, 0.0), 1.0); return t ** p


def nach(f, stopp, a, w=0.55, d=0.16):
    """Nachschwingen ab Bild stopp."""
    return 0.0 if f < stopp else a * math.exp(-d * (f - stopp)) * math.sin(w * (f - stopp))


def bogen(a, b, h, t):
    """Weg von a nach b auf einem Bogen, h = Versatz in der Mitte."""
    return a.lerp(b, t) + h * (4 * t * (1 - t))


def bahnen(ziele):
    """Lage der Namen über die Zeit: {Name: [[Bild, x %, y %], ...]}, alle 4 Bilder."""
    erg = {}
    for name, (a, b, wo) in ziele.items():
        erg[name] = []
        for f in list(range(a, b, 4)) + [b]:
            setze(f); erg[name].append([f] + lage(tuple(wo())))
    return erg


# ---------- Zeichen für die Stoffe ----------
def rand_mat(name, innen, rand, st):
    """Helle Kugel mit farbigem Rand (wie das Zeichen in Stunde 13)."""
    m = mat(name, innen, rau=0.25); n = m.node_tree.nodes; l = m.node_tree.links; b = n["Principled BSDF"]
    lw = n.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value = 0.5
    rp = n.new("ShaderNodeValToRGB"); e = rp.color_ramp.elements
    e[0].position = 0.42; e[0].color = tuple(innen) + (1,); e[1].position = 0.58; e[1].color = tuple(rand) + (1,)
    l.new(lw.outputs["Facing"], rp.inputs[0]); l.new(rp.outputs[0], b.inputs["Base Color"]); l.new(rp.outputs[0], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = st
    return m


M_O2 = rand_mat("Sauerstoff", (0.92, 0.96, 1.0), (0.01, 0.13, 0.50), 0.32)
M_CO2 = mat("Kohlenstoffdioxid", (0.42, 0.43, 0.45), rau=0.45, emis=((0.7, 0.72, 0.75), 0.12))
M_H2O = mat("Wasser", (0.02, 0.25, 0.88), rau=0.10, emis=((0.02, 0.28, 1.0), 0.45))
M_ZUCK = mat("Traubenzucker", (0.95, 0.30, 0.03), rau=0.28, emis=((1.0, 0.30, 0.02), 0.42))


def fase(o, breite, seg=3):
    md = o.modifiers.new("f", "BEVEL"); md.width = breite; md.segments = seg
    bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier="f"); glatt(o)
    return o


def wuerfel(r):
    bpy.ops.mesh.primitive_cube_add(size=r * 1.7); o = bpy.context.object
    o.data.materials.append(M_CO2); return fase(o, r * 0.28)


def tropfen(r):
    """Drehkörper, Spitze oben."""
    n = 20; prof = []
    for i in range(n + 1):
        t = math.pi * i / n
        prof.append((r * math.sin(t) * (math.sin(t / 2) ** 1.4), -r * 1.15 * math.cos(math.pi - t) if False else r * 1.25 * math.cos(t)))
    bm = bmesh.new(); ringe = []
    for x, z in prof:
        ringe.append([bm.verts.new((x * math.cos(2 * math.pi * k / 24), x * math.sin(2 * math.pi * k / 24), z)) for k in range(24)])
    for a, b in zip(ringe, ringe[1:]):
        for k in range(24):
            bm.faces.new([a[k], b[k], b[(k + 1) % 24], a[(k + 1) % 24]])
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new("Tropfen"); bm.to_mesh(me); bm.free()
    o = objekt("Tropfen", me, M_H2O); glatt(o); return o


def sechseck(r):
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=r, depth=r * 0.62, rotation=(math.radians(90), 0, 0))
    o = bpy.context.object; bpy.ops.object.transform_apply(rotation=True)
    o.data.materials.append(M_ZUCK); return fase(o, r * 0.13)


def schale(name, umriss, mw, mi, y0=0.0, tief=0.9, rand=0.05, boden=0.32):
    """Aufgeschnittene Zelle: Umriss (x, z) als Schale, vorn offen (y0), mit runder Zellwand und hellem Boden."""
    n = len(umriss); c = Vector((sum(p[0] for p in umriss) / n, sum(p[1] for p in umriss) / n))
    nor = []
    for i in range(n):
        a = Vector(umriss[i - 1]); b = Vector(umriss[(i + 1) % n]); t = (b - a).normalized()
        k = Vector((t.y, -t.x)); p = Vector(umriss[i])
        nor.append(k if k.dot(p - c) > 0 else -k)
    stufen = [(0, tief), (0, 0.05), (-0.25 * rand, 0.012), (-0.5 * rand, 0), (-0.75 * rand, 0.012), (-rand, 0.05), (-rand, boden * 0.75), (-rand * 1.8, boden)]
    bm = bmesh.new(); ringe = []
    for off, y in stufen:
        ringe.append([bm.verts.new((umriss[i][0] + nor[i].x * off, y0 + y, umriss[i][1] + nor[i].y * off)) for i in range(n)])
    for s, (a, b) in enumerate(zip(ringe, ringe[1:])):
        for i in range(n):
            f = bm.faces.new([a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]]); f.material_index = 1 if s >= 5 else 0
    mitte = bm.verts.new((c.x, y0 + boden, c.y))
    for i in range(n):
        f = bm.faces.new([ringe[-1][i], ringe[-1][(i + 1) % n], mitte]); f.material_index = 1
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = objekt(name, me, mw); o.data.materials.append(mi); glatt(o); return o


def oval(cx, cz, a, b, e=2.6, n=40, unruhe=0.0, saat=0.0):
    r = []
    for i in range(n):
        t = 2 * math.pi * i / n; ct, st = math.cos(t), math.sin(t)
        k = 1 + unruhe * noise.noise(Vector((ct * 1.3 + saat, st * 1.3, saat * 1.7)))
        r.append((cx + a * k * math.copysign(abs(ct) ** (2 / e), ct), cz + b * k * math.copysign(abs(st) ** (2 / e), st)))
    return r


def strahl(name, a, b, br_a, br_b, y, staerke, farbe=GELB):
    """Lichtstrahl als weiches Band in der x-z-Ebene. Gibt (Objekt, Stärke-Knoten) zurück."""
    a, b = Vector(a), Vector(b); q = Vector((-(b - a).y, (b - a).x)).normalized()
    ecken = [a + q * br_a, a - q * br_a, b - q * br_b, b + q * br_b]
    bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap"); N = 12
    li = [bm.verts.new((*(ecken[0].lerp(ecken[3], i / N)),  0)) for i in range(N + 1)]
    re = [bm.verts.new((*(ecken[1].lerp(ecken[2], i / N)),  0)) for i in range(N + 1)]
    for i in range(N):
        f = bm.faces.new([li[i], re[i], re[i + 1], li[i + 1]])
        for lp, u in zip(f.loops, [(0, i / N), (1, i / N), (1, (i + 1) / N), (0, (i + 1) / N)]):
            lp[uv].uv = u
    for v in bm.verts:
        v.co = Vector((v.co.x, y, v.co.y))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    m = bpy.data.materials.new(name); n = m.node_tree.nodes; l = m.node_tree.links; n.remove(n["Principled BSDF"])
    uvn = n.new("ShaderNodeUVMap"); sep = n.new("ShaderNodeSeparateXYZ"); l.new(uvn.outputs[0], sep.inputs[0])
    def ma(op, x, y=None):
        k = n.new("ShaderNodeMath"); k.operation = op
        for i, w in enumerate((x, y)):
            if w is None: continue
            if isinstance(w, (int, float)): k.inputs[i].default_value = w
            else: l.new(w, k.inputs[i])
        return k.outputs[0]
    quer = ma("SINE", ma("MULTIPLY", sep.outputs[0], math.pi)); quer = ma("POWER", quer, 1.6)
    enden = ma("POWER", ma("SINE", ma("MULTIPLY", ma("ADD", ma("MULTIPLY", sep.outputs[1], 0.72), 0.25), math.pi)), 1.3)
    st = n.new("ShaderNodeValue"); st.name = "St"; st.outputs[0].default_value = staerke
    em = n.new("ShaderNodeEmission"); em.inputs[0].default_value = tuple(farbe) + (1,)
    l.new(ma("MULTIPLY", ma("MULTIPLY", quer, enden), st.outputs[0]), em.inputs[1])
    tr = n.new("ShaderNodeBsdfTransparent"); add = n.new("ShaderNodeAddShader")
    l.new(em.outputs[0], add.inputs[0]); l.new(tr.outputs[0], add.inputs[1]); l.new(add.outputs[0], n["Material Output"].inputs[0])
    o = objekt(name, me, m)
    o.visible_shadow = False; o.visible_diffuse = False; o.visible_glossy = False
    return o, st.outputs[0]


# ====================================================================== Szene 1: das Blatt
def blatt_bild():
    """Farbe und Adern des Blatts als Bild (u längs, v quer)."""
    W, H = 1400, 800
    u = np.linspace(0, 1, W)[None, :].repeat(H, 0); v = np.linspace(-1, 1, H)[:, None].repeat(W, 1); av = np.abs(v)
    haupt = np.exp(-(av / (0.030 * (1.15 - u))) ** 2)
    # Seitenadern: laufen schräg nach vorn
    s = (u - 0.30 * av ** 1.25) * 13 + np.where(v > 0, 0.0, 0.5)
    d = np.abs(s - np.round(s)); seite = np.exp(-(d / (0.055 * (1.15 - 0.75 * av))) ** 2) * np.clip(1.15 - av, 0, 1)
    # feines Netz
    rng = np.random.default_rng(3); P = rng.random((2600, 2)) * [1, 2] - [0, 1]
    from PIL import Image
    k = 2; gu = u[::k, ::k]; gv = v[::k, ::k]; f1 = np.full(gu.shape, 9.0); f2 = f1.copy()
    for pu, pv in P:
        i0, i1 = int(max(0, (pu - .06) * W / k)), int(min(W / k, (pu + .06) * W / k)); j0, j1 = int(max(0, (pv + 1 - .1) / 2 * H / k)), int(min(H / k, (pv + 1 + .1) / 2 * H / k))
        if i1 <= i0 or j1 <= j0: continue
        q = np.hypot((gu[j0:j1, i0:i1] - pu) * 1.75, gv[j0:j1, i0:i1] - pv)
        a, b = f1[j0:j1, i0:i1], f2[j0:j1, i0:i1]; nb = np.where(q < a, a, np.minimum(b, q)); na = np.minimum(a, q); a[:] = na; b[:] = nb
    netz = np.exp(-((f2 - f1) / 0.008) ** 2)
    netz = np.asarray(Image.fromarray((netz * 255).astype("uint8")).resize((W, H), Image.BILINEAR)) / 255.0
    ader = np.clip(haupt + 0.8 * seite + 0.13 * netz, 0, 1)
    im = bpy.data.images.new("Adern", W, H, float_buffer=False, is_data=True)
    px = np.ones((H, W, 4), "float32"); px[..., 0] = px[..., 1] = px[..., 2] = ader
    im.pixels.foreach_set(px.ravel()); im.update(); im.pack()
    return im


def szene1():
    welt((0.16, 0.27, 0.42), 0.40)
    NU, NV = 90, 40; L = 6.0
    def punkt(u, v):
        w = 1.55 * (math.sin(math.pi * u ** 0.82) ** 0.85) * (1 - 0.18 * u)
        x = (u - 0.5) * L; y = v * w
        z = 0.42 * math.sin(u * 2.6) - 0.55 * max(0, u - 0.55) ** 1.5 * 2 + 0.20 * abs(v) ** 1.3 * w
        s = (u - 0.30 * abs(v) ** 1.25) * 13 + (0 if v > 0 else 0.5)
        z += 0.030 * math.cos(2 * math.pi * s) * -1 * min(1, abs(v) * 3) * (1 - abs(v) * 0.5) + 0.05 * math.sin(u * 17) * abs(v) ** 3
        return Vector((x, y, z))
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new("UVMap")
    g = [[bm.verts.new(punkt(0.002 + 0.996 * i / NU, -1 + 2 * j / NV)) for j in range(NV + 1)] for i in range(NU + 1)]
    for i in range(NU):
        for j in range(NV):
            f = bm.faces.new([g[i][j], g[i + 1][j], g[i + 1][j + 1], g[i][j + 1]])
            for lp, (a, b) in zip(f.loops, [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]):
                lp[uvl].uv = (a / NU, b / NV)
    me = bpy.data.meshes.new("Blatt"); bm.to_mesh(me); bm.free()
    m = bpy.data.materials.new("Blatt"); n = m.node_tree.nodes; l = m.node_tree.links; b = n["Principled BSDF"]
    tx = n.new("ShaderNodeTexImage"); tx.image = blatt_bild()
    nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 5; nz.inputs["Detail"].default_value = 5
    tc = n.new("ShaderNodeTexCoord"); l.new(tc.outputs["Object"], nz.inputs["Vector"])
    def misch(fa, a, bb):
        k = n.new("ShaderNodeMix"); k.data_type = "RGBA"; l.new(fa, k.inputs["Factor"])
        for nm, w in (("A", a), ("B", bb)):
            if isinstance(w, tuple): k.inputs[nm].default_value = w + (1,)
            else: l.new(w, k.inputs[nm])
        return k.outputs["Result"]
    grund = misch(nz.outputs["Fac"], (0.018, 0.10, 0.015), (0.05, 0.22, 0.03))
    farbe = misch(tx.outputs[0], grund, (0.22, 0.42, 0.10)); l.new(farbe, b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.52; b.inputs["Specular IOR Level"].default_value = 0.3
    bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.45; bp.inputs["Distance"].default_value = 0.03; bp.invert = True
    l.new(tx.outputs[0], bp.inputs["Height"]); l.new(bp.outputs[0], b.inputs["Normal"])
    durch = n.new("ShaderNodeBsdfTranslucent"); l.new(misch(tx.outputs[0], (0.16, 0.48, 0.03), (0.75, 0.90, 0.28)), durch.inputs[0])
    mx = n.new("ShaderNodeMixShader"); mx.inputs[0].default_value = 0.5
    l.new(b.outputs[0], mx.inputs[1]); l.new(durch.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], n["Material Output"].inputs[0])
    halter = bpy.data.objects.new("Halter", None); sc.collection.objects.link(halter)
    haupt = objekt("Blatt", me, m); glatt(haupt); haupt.parent = halter; haupt.location = (L / 2, 0, -0.03)
    halter.location = (-3.0, 0, 0)
    M_ST = mat("Stiel", (0.10, 0.22, 0.05), rau=0.5)
    # Stiel und Zweig
    def rohr(pts, r0, r1, m_):
        cu = bpy.data.curves.new("r", "CURVE"); cu.dimensions = "3D"; sp = cu.splines.new("POLY"); sp.points.add(len(pts) - 1)
        for i, p in enumerate(pts):
            sp.points[i].co = (*p, 1); sp.points[i].radius = r0 + (r1 - r0) * i / (len(pts) - 1)
        cu.bevel_depth = 1; cu.bevel_resolution = 5; o = bpy.data.objects.new("r", cu); sc.collection.objects.link(o); o.data.materials.append(m_); return o
    st = rohr([(-1.5 + 1.5 * t, 0.0, -0.55 + 0.55 * t ** 0.7) for t in [i / 14 for i in range(15)]], 0.075, 0.05, M_ST); st.parent = halter
    M_HOLZ = mat("Zweig", (0.10, 0.065, 0.04), rau=0.85)
    rohr([(-4.75 + 0.25 * math.sin(i * 0.35), -4 + i * 0.4, -0.75 + 0.09 * i * 0.5) for i in range(26)], 0.17, 0.10, M_HOLZ)
    # Blätter dahinter, unscharf
    for ort, dreh, gr in [((-3.2, 6.0, 0.9), (0.9, -0.2, -0.35), 1.1), ((4.9, 7.5, 1.6), (0.8, 0.3, 1.1), 1.2), ((-6.5, 7, -2.6), (0.6, 0, 0.7), 1.2)]:
        o = objekt("hinten", me); o.location = ort; o.rotation_euler = dreh; o.scale = (gr,) * 3
    # Morgengrauen: kühles Gegenlicht hinten oben, schwaches Licht vorn
    hinten = licht("AREA", (-1.0, 5.5, -3.2), (0.0, 0, 0), 430, (0.80, 0.92, 1.0), groesse=3.0)
    licht("AREA", (-5, -5, 2.5), (0, 0, 0), 120, (0.65, 0.8, 1.0), groesse=4)
    licht("AREA", (3.5, 4.0, 5.0), (0.5, 0, 0), 230, (0.70, 0.86, 1.0), groesse=2.5)
    cam = kamera((0, -9, 5), (0, 0, 0), 50)
    cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 0.12
    O0, Z0 = Vector((-0.9, -6.4, 5.0)), Vector((-0.15, 0, 0.22))
    ZIEL = punkt(0.56, -0.38) + Vector((0, 0, 0.0))
    def setze(f):
        # erst Schwung holen (2 bis 5 % zurück), dann ins Blatt eintauchen
        zurueck = 0.05 * weich((f - 22) / 18.0); hin = rein((f - 38) / 33.0, 2.6)
        t = hin * 0.955 - zurueck * (1 - hin)
        nah = O0 + (ZIEL - O0) * t
        z = Z0.lerp(ZIEL, weich((f - 30) / 28.0))
        richte(cam, nah, z)
        cam.data.dof.focus_distance = max(0.05, (nah - z).length)
        # ein Windhauch, das Blatt schwingt aus
        halter.rotation_euler = (0.05 * math.exp(-f / 26.0) * math.sin(f * 0.24), 0.035 * math.exp(-f / 30.0) * math.sin(f * 0.19 + 0.8), 0)
    return setze, None


# ====================================================================== Szene 2: im Blatt
ZIELZELLE = (0.62, 1.02)        # Mitte der Palisadenzelle, zu der alles läuft
ZIEL_CHL = Vector((0.62, 0.10, 0.62))


def szene2():
    welt((0.30, 0.44, 0.52), 0.22); sc.view_settings.exposure = -0.45
    WAND = mat("Zellwand", (0.42, 0.60, 0.22), rau=0.5, sss=(0.2, (0.1, 0.2, 0.05)))
    INN = mat("Zellinneres", (0.20, 0.33, 0.13), rau=0.6)
    INN_S = mat("ZellinneresS", (0.17, 0.29, 0.13), rau=0.6)
    WAND_E = mat("ZellwandE", (0.62, 0.72, 0.48), rau=0.45); INN_E = mat("ZellinneresE", (0.42, 0.52, 0.38), rau=0.55)
    CHL = mat("Chloroplast", (0.03, 0.24, 0.03), rau=0.38, emis=((0.05, 0.5, 0.05), 0.10))
    WACHS = mat("Kutikula", (0.80, 0.80, 0.58), rau=0.15)
    HINTEN = mat("Hinten", (0.012, 0.035, 0.018), rau=0.9)
    chl = []
    grund = kugel("c0", 1.0, (0, 0, 0), CHL, 24, 12); grund.hide_render = True
    def chloroplast(x, y, z, w, r=0.105):
        o = bpy.data.objects.new("c", grund.data); sc.collection.objects.link(o)
        o.scale = (r * 1.45, r * 0.85, r * 0.8); o.rotation_euler = (0, w, 0); o.location = (x, y, z); chl.append(o); return o
    # obere Epidermis und Kutikula
    x = -5.6
    while x < 5.6:
        b = random.uniform(0.82, 1.1); schale("E", oval(x + b / 2, 2.12, b / 2 - 0.015, 0.21, 4.5), WAND_E, INN_E, boden=0.25); x += b
    profil("Kutikula", [(-6, 2.42), (6, 2.42)], [(-6, 2.33), (6, 2.33)], -0.01, 0.9, WACHS)
    # Palisadengewebe
    x = -5.34; ziel = None
    while x < 5.5:
        b = 0.596
        lo = 0.12 + 0.10 * math.sin(x * 3.1); hi = 1.88
        if abs(x - 0.62) < 0.2: lo = 0.10
        schale("P", oval(x, (lo + hi) / 2, b / 2 - 0.012, (hi - lo) / 2, 5), WAND, INN, rand=0.045)
        for k in range(5):
            for s in (-1, 1):
                if random.random() < 0.10: continue
                zz = lo + 0.27 + k * 0.315 + random.uniform(-0.03, 0.03)
                if zz > hi - 0.14: continue
                if abs(x - 0.62) < 0.2 and zz < 0.95: continue
                chloroplast(x + s * 0.155, 0.17 + random.uniform(-0.03, 0.04), zz, math.radians(90 + random.uniform(-12, 12)))
        if abs(x - 0.62) < 0.2:
            ziel = chloroplast(*ZIEL_CHL, 0.0, 0.15)
        x += b
    # Schwammgewebe, mit Gang von der Spaltöffnung nach oben
    SCHW = [(-4.9, -.35, .5, .36), (-4.25, -1.08, .42, .27), (-5.3, -1.1, .4, .30), (-1.75, -.25, .42, .30), (-1.95, -1.1, .42, .27), (0.28, -1.05, .5, .30), (0.95, -.32, .46, .30), (1.45, -1.0, .42, .30),
            (2.0, -.25, .42, .33), (2.55, -1.05, .5, .31), (3.05, -.3, .44, .3), (3.7, -1.0, .44, .33), (4.15, -.25, .48, .33), (4.9, -1.0, .5, .3), (5.2, -.2, .4, .34)]
    for i, (cx, cz, a, b) in enumerate(SCHW):
        schale("S", oval(cx, cz, a, b, 2.2, 44, 0.42, i * 3.7), WAND, INN_S, rand=0.045)
        for k in range(4):
            w = k * math.pi / 2 + 0.6 + random.uniform(-.3, .3)
            chloroplast(cx + 0.6 * a * math.cos(w), 0.18, cz + 0.58 * b * math.sin(w), -w + math.pi / 2, 0.095)
    TW = mat("WandTief", (0.10, 0.20, 0.07), rau=0.7); TI = mat("InnenTief", (0.05, 0.11, 0.045), rau=0.7)
    for i, (cx, cz, a, b) in enumerate([(-1.12, -.62, .40, .30), (-0.22, -.45, .38, .30), (0.75, -.75, .5, .3), (-0.75, .02, .36, .22), (1.7, -.6, .45, .3), (2.9, -.7, .5, .3)]):
        schale("T", oval(cx, cz, a, b, 2.2, 36, 0.42, 50 + i * 2.9), TW, TI, y0=0.62, tief=0.5, rand=0.045)
    # Leitbündel
    LB = Vector((-2.98, 0, -0.62))
    schale("Leitbuendel", oval(LB.x, LB.z, 0.74, 0.62, 2.2), WAND_E, INN_E, boden=0.14, rand=0.06)
    XY = mat("Wasserleitung", (0.30, 0.52, 0.62), rau=0.4); XI = mat("WasserleitungInnen", (0.05, 0.22, 0.34), rau=0.3, emis=((0.1, 0.5, 0.9), 0.12))
    PH = mat("Zuckerleitung", (0.72, 0.60, 0.30), rau=0.5); PI = mat("ZuckerleitungInnen", (0.40, 0.30, 0.12), rau=0.5)
    for dx, dz, r in [(-.33, .22, .135), (0.0, .28, .165), (.34, .20, .14), (-.17, -.02, .115), (.17, -.01, .12)]:
        schale("X", oval(LB.x + dx, LB.z + dz, r, r, 2, 28), XY, XI, y0=-0.02, boden=0.5, rand=0.035)
    for dx, dz, r in [(-.3, -.24, .09), (-.1, -.27, .10), (.11, -.27, .10), (.31, -.23, .085), (0, -.44, .07)]:
        schale("Ph", oval(LB.x + dx, LB.z + dz, r, r, 2, 24), PH, PI, y0=-0.02, boden=0.3, rand=0.03)
    # untere Epidermis mit Spaltöffnung
    SP = -0.72
    for a, e in ((-5.7, SP - 0.42), (SP + 0.42, 5.7)):
        n = max(1, round((e - a) / 0.95)); b = (e - a) / n
        for i in range(n):
            schale("E", oval(a + b * (i + .5), -1.68, b / 2 - 0.015, 0.19, 4.5), WAND_E, INN_E, boden=0.25)
    SZ = mat("Schliesszelle", (0.30, 0.56, 0.16), rau=0.45)
    for s in (-1, 1):
        schale("Schliesszelle", oval(SP + s * 0.275, -1.66, 0.135, 0.215, 2.2), SZ, INN, y0=-0.03, rand=0.04)
        chloroplast(SP + s * 0.275, 0.16, -1.62, 1.5, 0.06)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 1.0, 0.33), rotation=(math.radians(90), 0, 0)); w = bpy.context.object; w.scale = (12, 4.1, 1); w.data.materials.append(HINTEN)
    # Licht: schwach, von oben links; Kante von hinten
    licht("AREA", (-3, -5, 6), (0, 0, 0.3), 95, (0.80, 0.92, 1.0), groesse=3)
    folge = licht("AREA", (0, -4, 1), (0, 0, 0), 60, (1.0, 0.95, 0.85), groesse=0.8)
    # 6 Kohlenstoffdioxid, 6 Wasser
    K, W = [], []
    for i in range(6):
        o = wuerfel(0.085); t0 = 8 + i * 5
        weg = [Vector((SP + random.uniform(-.5, .5), -0.12, -2.75 - 0.10 * i)), Vector((SP, 0.10, -1.66)), Vector((SP + 0.12 + 0.1 * math.sin(i * 2), 0.12, -0.75)),
               Vector((-0.12 + 0.05 * math.cos(i), 0.05, -0.12)), Vector((0.36, -0.08, 0.17)), Vector((0.47 + 0.15 * (i % 3), 0.0, 0.43 - 0.14 * (i // 3)))]
        K.append((o, t0, weg, random.uniform(0, 6)))
        o = tropfen(0.088); t0 = 14 + i * 5
        weg = [LB + Vector((-.33 + .33 * (i % 3), 0.35, .24)), LB + Vector((-.2 + .3 * (i % 3), -0.12, .34)), Vector((-2.0, -0.16, 0.42)), Vector((-1.0, -0.14, 0.62)), Vector((-0.1, -0.13, 0.95)), Vector((0.47 + 0.15 * (i % 3), 0.0, 0.83 + 0.17 * (i // 3)))]
        W.append((o, t0, weg, random.uniform(0, 6)))
    def kurve(weg, t):
        """Catmull-Rom durch alle Punkte, t in 0..1."""
        n = len(weg) - 1; s = min(max(t, 0), 0.99999) * n; i = int(s); u = s - i
        p = [weg[max(0, i - 1)], weg[i], weg[i + 1], weg[min(n, i + 2)]]
        return 0.5 * ((2 * p[1]) + (p[2] - p[0]) * u + (2 * p[0] - 5 * p[1] + 4 * p[2] - p[3]) * u * u + (3 * p[1] - p[0] - 3 * p[2] + p[3]) * u ** 3)
    cam = kamera((0, -9, 0), (0, 0, 0), 46)
    A_O, A_Z = Vector((-1.35, -7.7, -1.35)), Vector((-1.15, 0, -0.62))
    B_O, B_Z = Vector((-1.05, -7.2, -0.75)), Vector((-1.0, 0, -0.22))
    C_O, C_Z = Vector((0.60, -0.62, 0.66)), Vector((0.62, 0.1, 0.62))
    def setze(f):
        a = weich(f / 92.0); b = rein((f - 88) / 37.0, 2.4)
        o = A_O.lerp(B_O, a) + Vector((0, -0.16 * weich((f - 80) / 12.0) * (1 - b), 0)); z = A_Z.lerp(B_Z, a).lerp(C_Z, weich((f - 84) / 26.0))
        richte(cam, o.lerp(C_O, b), z)
        for liste, dauer in ((K, 72.0), (W, 70.0)):
            for i, (ob, t0, weg, ph) in enumerate(liste):
                p = (f - t0) / dauer
                t = 1 - (1 - min(max(p, 0), 1)) ** 1.7; t = t * 0.75 + 0.25 * weich(p)
                ob.location = kurve(weg, t)
                r = 1 - min(max(p, 0), 1)
                if liste is K: ob.rotation_euler = (0.5 + 2.2 * r, 0.3 + ph * r, 0.6 + 3 * r)
                else: ob.rotation_euler = (0, 0.5 * math.sin(ph + f * 0.12) * r + nach(f, t0 + dauer, 0.18), 0)
                g = 1.0 if liste is K else weich((f - t0 + 6) / 10.0)
                ob.scale = (g * (1 - 0.28 * weich((p - 0.5) / 0.5)),) * 3
        # das Führungslicht läuft mit den Teilchen
        p = Vector((-1.4, -2.6, -0.6)).lerp(Vector((0.4, -2.6, 0.9)), weich((f - 20) / 70.0))
        folge.location = p; folge.rotation_euler = (Vector((p.x + 0.1, 0.2, p.z - 0.1)) - p).to_track_quat("-Z", "Y").to_euler()
        folge.data.energy = 150 * (1 - 0.6 * weich((f - 92) / 30.0))
    def namen():
        return bahnen({
            "Spaltöffnung": (14, 62, lambda: (SP + 0.27, 0, -1.66)), "Kohlenstoffdioxid": (26, 84, lambda: K[3][0].location),
            "Leitbündel": (14, 62, lambda: (LB.x - 0.1, 0, LB.z - 0.45)), "Wasser": (34, 84, lambda: W[3][0].location)})
    return setze, namen


# ====================================================================== Szene 3: der Chloroplast
LICHT_AN = 70


def szene3():
    welt((0.34, 0.46, 0.55), 0.38)
    RX, RY, RZ = 2.05, 1.0, 1.12
    HUELLE = mat("Huelle", (0.17, 0.42, 0.12), rau=0.35, sss=(0.25, (0.1, 0.25, 0.05)))
    INNEN = mat("Innenraum", (0.10, 0.24, 0.08), rau=0.6)
    # Körper: Linse, vorn aufgeschnitten, mit doppelter Hülle am Rand
    def halb(name, k, m, dicke, vor=0.0):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64, radius=1, rotation=(math.radians(90), 0, 0)); o = bpy.context.object
        bpy.ops.object.transform_apply(rotation=True)
        o.scale = (RX * k, RY * k, RZ * k); bpy.ops.object.transform_apply(scale=True)
        bm = bmesh.new(); bm.from_mesh(o.data)
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, vor, 0), plane_no=(0, -1, 0), clear_outer=True)
        bm.to_mesh(o.data); bm.free()
        sd = o.modifiers.new("s", "SOLIDIFY"); sd.thickness = dicke; sd.offset = -1
        bv = o.modifiers.new("b", "BEVEL"); bv.width = dicke * 0.42; bv.segments = 3; bv.limit_method = "ANGLE"
        o.data.materials.append(m); glatt(o); o.name = name; return o
    koerper = [halb("Huelle1", 1.0, HUELLE, 0.05), halb("Huelle2", 0.945, HUELLE, 0.045, 0.01), halb("Innen", 0.90, INNEN, 0.02, 0.05)]
    def verzug(x, z):
        """Macht aus der Linse einen gewachsenen Körper: leicht gebogen, uneben."""
        return 0.13 * math.cos(x * 0.95 + 0.25) - 0.08 + 0.05 * noise.noise(Vector((x * 1.1, z * 1.1, 4.2)))
    for o in koerper:
        for md in list(o.modifiers):
            bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier=md.name)
        for v in o.data.vertices:
            w = math.atan2(v.co.z / RZ, v.co.x / RX); k = 1 + 0.045 * noise.noise(Vector((math.cos(w) * 1.6, math.sin(w) * 1.6, 9.1)))
            v.co = Vector((v.co.x * k, v.co.y, v.co.z * k + verzug(v.co.x, v.co.z)))
    for m_, st in ((HUELLE, 0.25), (INNEN, 0.35)):
        n_ = m_.node_tree.nodes; nz = n_.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 7; nz.inputs["Detail"].default_value = 4
        tc = n_.new("ShaderNodeTexCoord"); bp = n_.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = st; bp.inputs["Distance"].default_value = 0.06
        l_ = m_.node_tree.links; l_.new(tc.outputs["Object"], nz.inputs["Vector"]); l_.new(nz.outputs["Fac"], bp.inputs["Height"]); l_.new(bp.outputs[0], n_["Principled BSDF"].inputs["Normal"])
    # Hintergrund: dunkles Zellinneres, zu den Rändern schwarz
    hg = bpy.data.materials.new("Hintergrund"); n_ = hg.node_tree.nodes; l_ = hg.node_tree.links; n_.remove(n_["Principled BSDF"])
    tc = n_.new("ShaderNodeTexCoord"); gr_ = n_.new("ShaderNodeTexGradient"); gr_.gradient_type = "QUADRATIC_SPHERE"; rp = n_.new("ShaderNodeValToRGB"); em = n_.new("ShaderNodeEmission")
    rp.color_ramp.elements[0].color = (0.003, 0.004, 0.0052, 1); rp.color_ramp.elements[1].color = (0.010, 0.034, 0.018, 1)
    l_.new(tc.outputs["Object"], gr_.inputs[0]); l_.new(gr_.outputs[0], rp.inputs[0]); l_.new(rp.outputs[0], em.inputs[0]); l_.new(em.outputs[0], n_["Material Output"].inputs[0])
    bpy.ops.mesh.primitive_plane_add(size=2, location=(0, 3.2, 0), rotation=(math.radians(90), 0, 0)); o = bpy.context.object; o.scale = (9, 6, 1); o.data.materials.append(hg); hg_em = em
    # Stapel (Grana)
    stapel = []
    orte = [(-1.28, 0.24, 0.02, 4, .20), (-0.86, 0.34, 0.36, 5, .23), (-0.80, 0.20, -0.36, 5, .23), (-0.30, 0.42, 0.08, 7, .25), (-0.16, 0.22, -0.62, 4, .22), (-0.12, 0.30, 0.68, 4, .22),
            (0.36, 0.22, 0.34, 6, .25), (0.36, 0.30, -0.28, 6, .25), (0.88, 0.32, 0.44, 4, .22), (0.92, 0.22, -0.10, 6, .24), (0.86, 0.40, -0.56, 3, .20), (1.36, 0.26, 0.12, 4, .19)]
    orte = [(x, y, z + verzug(x, z), n, r) for x, y, z, n, r in orte]
    for i, (x, y, z, n, r) in enumerate(orte):
        kipp = random.uniform(-0.20, 0.20)
        m = mat("Granum%d" % i, (0.045, 0.30, 0.035), rau=0.35, emis=((0.38, 0.95, 0.05), 0.0)); teile = []
        for k in range(n):
            bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=r * (1 - 0.03 * abs(k - n / 2)), depth=0.058, location=(x + random.uniform(-.014, .014) + math.sin(kipp) * (k - (n - 1) / 2) * 0.072, y, z + (k - (n - 1) / 2) * 0.072))
            o = bpy.context.object; o.rotation_euler = (0, kipp, 0); o.data.materials.append(m); fase(o, 0.024); teile.append((o, o.location.copy()))
        stapel.append((x, y, z, m, teile))
    LAM = mat("Lamelle", (0.05, 0.22, 0.05), rau=0.5)
    for a, b, h in [(0, 1, .0), (0, 2, .0), (1, 3, .0), (2, 3, -.07), (2, 4, -.07), (1, 5, .07), (3, 6, .07), (3, 7, -.07), (5, 6, .07), (4, 7, -.07), (6, 8, .07), (7, 9, 0), (6, 9, 0), (7, 10, -.07), (9, 11, 0), (8, 11, .0)]:
        p, q = Vector(orte[a][:3]), Vector(orte[b][:3]); p.z += h; q.z += h; d = q - p
        bpy.ops.mesh.primitive_cube_add(size=1, location=(p + q) / 2 + Vector((0, 0.06, 0))); o = bpy.context.object
        o.scale = (d.length, 0.20, 0.022); o.rotation_euler = d.to_track_quat("X", "Z").to_euler(); o.data.materials.append(LAM)
    # Licht: Grundlicht schwach und kühl, Kantenlicht, dann die Sonne
    grundl = licht("AREA", (-2.5, -5.5, 3.0), (0, 0, 0), 150, (0.78, 0.90, 1.0), groesse=3)
    licht("AREA", (3.5, 3.5, 2.5), (0, 0, 0), 260, (0.65, 0.85, 1.0), groesse=2)
    sonne = licht("SPOT", (-2.2, -3.2, 6.5), (-0.1, 0.1, 0.0), 0.0, (1.0, 0.86, 0.60), groesse=0.35); sonne.data.spot_size = math.radians(38); sonne.data.spot_blend = 0.7
    band = [strahl("Strahl%d" % i, a, b, c, d, y, 0.0) for i, (a, b, c, d, y) in enumerate([((-1.75, 3.6), (-0.05, -0.35), 0.80, 1.25, -0.75), ((-2.05, 3.6), (-0.65, 0.10), 0.20, 0.34, -0.70), ((-1.40, 3.6), (0.45, 0.05), 0.14, 0.26, -0.72)])]
    glanz = licht("POINT", (0.1, -0.35, 0.0), (0, 0, 0), 0.0, (0.75, 1.0, 0.35), groesse=0.5)
    # Teilchen
    r_ = 0.125
    def warte(i, art):
        s, z = i % 2, i // 2
        if art == "w": return Vector((-2.52 - 0.38 * s - 0.05 * math.sin(i * 1.3), -0.45, 1.06 - 0.37 * z + 0.06 * s))
        return Vector((-2.52 - 0.38 * s - 0.05 * math.cos(i * 1.3), -0.45, -0.38 - 0.35 * z + 0.06 * s))
    runden = []
    for runde in range(2):
        for art in "wk":
            for i in range(6):
                o = tropfen(r_) if art == "w" else wuerfel(r_ * 0.95)
                ziel = Vector(stapel[[1, 3, 5, 6, 0, 8][i] if art == "w" else [2, 3, 7, 4, 0, 9][i]][:3]); ziel.y -= 0.30
                runden.append((o, art, i, runde, warte(i, art), ziel, random.uniform(0, 6)))
    zucker = sechseck(0.40)
    ZU_A, ZU_B = Vector((0.45, -0.35, -0.10)), Vector((2.72, -0.55, -0.72))
    sauer = []
    for i in range(6):
        o = kugel("O%d" % i, 0.155, (0, 0, 0), M_O2, 32, 16)
        von = Vector(stapel[[5, 6, 8, 3, 9, 11][i]][:3]) + Vector((0, -0.32, 0))
        bis = Vector((2.50 + 0.44 * (i % 2) + 0.05 * math.sin(i * 1.4), -0.5, 1.14 - 0.42 * (i // 2) + 0.07 * (i % 2)))
        sauer.append((o, von, bis, LICHT_AN + 52 + i * 3, random.uniform(0, 6)))
    LANDUNG = LICHT_AN + 98      # Traubenzucker kommt an
    cam = kamera((0, -9, 0), (0, 0, 0), 46)
    def setze(f):
        L = LICHT_AN
        # Kamera: langsam heran, solange alles wartet; zurück, wenn die neuen Stoffe herauskommen
        t = weich(f / float(L + 20)); u = weich((f - L - 12) / 54.0)
        o = Vector((-0.75, -7.7, 1.55)).lerp(Vector((-0.62, -7.15, 1.40)), t).lerp(Vector((0.0, -9.0, 1.65)), u)
        z = Vector((-0.75, 0, 0.10)).lerp(Vector((-0.62, 0, 0.10)), t).lerp(Vector((0.0, 0, 0.16)), u)
        z.z += nach(f, LANDUNG, 0.018, 1.1, 0.25)
        richte(cam, o, z)
        # Licht geht an: in 5 Bildern, kurzer Blitz, dann ruhig
        an = raus((f - L) / 5.0); blitz = math.exp(-max(0, f - L - 4) / 7.0) if f >= L else 0.0
        sonne.data.energy = 1700 * an * (1 + 0.8 * blitz)
        grundl.data.energy = 150 - 55 * an
        for k, (_, st) in enumerate(band):
            st.default_value = an * (0.15 if k == 0 else 0.17) * (1 + 1.0 * blitz) * (1 - 0.25 * weich((f - L - 30) / 40.0))
        # Stapel leuchten nacheinander auf, von links nach rechts; Höhepunkt kurz vor dem Traubenzucker
        for x, y, zz, m, teile in stapel:
            t0 = L + 3 + (x + 1.3) * 4.5
            g = raus((f - t0) / 7.0); w = math.exp(-max(0, f - t0 - 7) / 12.0)
            hoch = weich((f - L - 30) / 14.0) * (1 - weich((f - L - 68) / 24.0))
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = g * (0.13 + 0.36 * w + 0.26 * hoch)
            for k, (ob, p0) in enumerate(teile):
                ob.location = p0 + Vector((0, 0, (k - (len(teile) - 1) / 2) * (0.010 * g + nach(f, t0, 0.010))))
        glanz.data.energy = 26 * weich((f - L - 28) / 14.0) * (1 - 0.75 * weich((f - L - 62) / 24.0))
        # Wasser und Kohlenstoffdioxid
        for ob, art, i, runde, w, ziel, ph in runden:
            s = i * 2 + (1 if art == "k" else 0)
            t0 = (0 + s * 1.3) if runde == 0 else (L + 74 + s * 2)
            herein = raus((f - t0) / 34.0, 3)
            start = w + Vector((-2.6, 0, 0.35 if art == "w" else -0.45))
            ort = bogen(start, w, Vector((0, 0, 0.18 if art == "w" else -0.18)), herein)
            dreh = (1 - herein) * 1.6; gr = 1.0
            if runde == 0 and f >= L + 6:
                ta = L + 6 + s * 1.4
                zug = weich((f - ta) / 6.0) * (1 - weich((f - ta - 6) / 6.0)); los_ = rein((f - ta - 6) / 20.0, 2.2)
                ort = bogen(w, ziel, Vector((0, -0.12, 0.38 if art == "w" else -0.34)), los_) + Vector((-0.13 * zug, 0, 0))
                gr = 1 - weich((los_ - 0.80) / 0.20); dreh = los_ * 1.4
            ob.location = ort
            ob.rotation_euler = (0.42 + dreh, 0.25 + dreh * 0.6, 0.62 + dreh) if art == "k" else (0, -0.55 * dreh + nach(f, t0 + 26, 0.20, 0.5, 0.12), 0)
            ob.scale = (gr,) * 3; ob.hide_render = gr < 0.01
        # Sauerstoff: leicht, schnell, federt
        for ob, von, bis, t0, ph in sauer:
            p = (f - t0) / 26.0; gr = raus((f - t0) / 8.0) * (1 + nach(f, t0 + 5, 0.22, 0.75, 0.2))
            ob.hide_render = p <= 0
            ob.location = bogen(von, bis, Vector((-0.1, -0.35, 0.42)), raus(p, 3.2)) + Vector((nach(f, t0 + 22, 0.03, 0.4, 0.09), 0, nach(f, t0 + 22, 0.05, 0.45, 0.09)))
            ob.scale = (max(gr, 0.001),) * 3
        # Traubenzucker: schwer, entsteht langsam, landet hart
        t0 = L + 63; gr = raus((f - t0) / 14.0, 4) * (1 + nach(f, t0 + 9, 0.10, 0.6, 0.22)); p = (f - t0 - 14) / float(LANDUNG - t0 - 14)
        zucker.hide_render = f <= t0
        weg = weich(p) if p < 1 else 1.0
        zucker.location = bogen(ZU_A, ZU_B, Vector((0, -0.35, 0.22)), weg) + Vector((-0.10 * weich((f - t0 - 9) / 5.0) * (1 - weich((f - t0 - 14) / 8.0)), 0, nach(f, LANDUNG, -0.035, 0.7, 0.22)))
        zucker.scale = (max(gr, 0.001),) * 3
        zucker.rotation_euler = (math.radians(-12), math.radians(8) * (1 - weg) + nach(f, LANDUNG, 0.06, 0.6, 0.18), math.radians(26 - 8 * weg))
    def namen():
        return bahnen({
            "Wasser 1": (34, 74, lambda: runden[0][0].location), "Kohlenstoffdioxid 1": (34, 74, lambda: runden[10][0].location), "Chloroplast 1": (34, 74, lambda: (0.1, 0, -1.02)),
            "Licht": (150, ENDE, lambda: (-1.02, -0.7, 1.75)), "Wasser": (184, ENDE, lambda: runden[12][0].location), "Kohlenstoffdioxid": (184, ENDE, lambda: runden[22][0].location),
            "Chloroplast": (150, ENDE, lambda: (0.1, 0, -1.02)), "Sauerstoff": (150, ENDE, lambda: sauer[0][0].location), "Traubenzucker": (LANDUNG, ENDE, lambda: zucker.location)})
    return setze, namen


setze, namen = {1: szene1, 2: szene2, 3: szene3}[SZENE]()
los(setze, ENDE, namen)
