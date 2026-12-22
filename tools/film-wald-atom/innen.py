"""Szenen 2 bis 4 des Films „Vom Wald bis zum Atom“: Zelle, Chloroplast, Molekül.
SZENE=2|3|4 als Umgebungsvariable, sonst Aufruf wie in film_teile.py. 24 B/s.
Das Molekül ist Chlorophyll a (C55H72MgN4O5, 137 Atome), Lage der Atome aus chlorophyll-bauen.py.
"""
import bpy, bmesh, json, math, os, random, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, os.path.join(H, "..", "film-fotosynthese"))
from film_teile import *
from wa_teile import *
from mathutils import Vector, Matrix, noise

SZENE = int(os.environ.get("SZENE", "2")); ENDE = {2: 131, 3: 83, 4: 131}[SZENE]
sc = neu(); sc.render.use_persistent_data = True; random.seed(11); sc.cycles.adaptive_threshold = .02


def flug(cam, f, stationen, fahrten, richtung):
    """stationen: [(Ziel, Entfernung), ...], fahrten: [(von, bis, Kurve), ...]. Der Zielpunkt bleibt beim Zoomen fest im Bild."""
    z, D = stationen[0]
    for (z1, D1), (a, b, kurve) in zip(stationen[1:], fahrten):
        p = kurve((f - a) / float(b - a)); zug = .035 * weich((f - a + 12) / 10.0) * (1 - weich((f - a) / 10.0))
        Dn = math.exp(math.log(D) + (math.log(D1) - math.log(D)) * p + zug)
        w = min(1, max(0, (Dn - D1) / (D - D1))) if p > 0 else 1.0
        z = z1.lerp(z, w); D = Dn
        if p <= 0: break
    richte(cam, z + richtung.normalized() * D, z); cam.data.dof.focus_distance = D; return D


def rauschen(m, st, sk, dist=.05):
    n = m.node_tree.nodes; l = m.node_tree.links; nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = sk; nz.inputs["Detail"].default_value = 4
    tc = n.new("ShaderNodeTexCoord"); bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = st; bp.inputs["Distance"].default_value = dist
    l.new(tc.outputs["Object"], nz.inputs["Vector"]); l.new(nz.outputs["Fac"], bp.inputs["Height"]); l.new(bp.outputs[0], n["Principled BSDF"].inputs["Normal"]); return m


# ====================================================================== Szene 2: Zellen im Blatt
def szene2():
    welt((0.30, 0.44, 0.52), 0.16); sc.view_settings.exposure = -0.25
    WAND = rauschen(mat("Zellwand", (0.42, 0.60, 0.22), rau=0.5, sss=(0.2, (0.1, 0.2, 0.05))), .25, 6); INN = rauschen(mat("Zellinneres", (0.17, 0.29, 0.11), rau=0.6), .3, 5)
    WAND_E = mat("ZellwandE", (0.62, 0.72, 0.48), rau=0.45); INN_E = mat("ZellinneresE", (0.36, 0.45, 0.32), rau=0.55); WACHS = mat("Kutikula", (0.80, 0.80, 0.58), rau=0.15)
    CHL = rauschen(mat("Chloroplast", (0.03, 0.26, 0.03), rau=0.38, emis=((0.05, 0.5, 0.05), 0.10)), .14, 3); HINTEN = mat("Hinten", (0.012, 0.035, 0.018), rau=0.9)
    KERN = rauschen(mat("Zellkern", (0.42, 0.30, 0.46), rau=0.4, sss=(0.3, (.2, .1, .2)), emis=((.45, .25, .5), .05)), .35, 5); VAK = mat("Vakuole", (0.35, 0.60, 0.68), rau=0.12, alpha=.20)
    grund = kugel("c0", 1.0, (0, 0, 0), CHL, 32, 16); grund.hide_render = True
    for v in grund.data.vertices: v.co *= 1 + .10 * noise.noise(v.co * 1.4)
    def chl(x, y, z, w, r=.088):
        o = bpy.data.objects.new("c", grund.data); sc.collection.objects.link(o); o.scale = (r * 1.5 * random.uniform(.9, 1.1), r * .9, r * .85); o.rotation_euler = (random.uniform(-.3, .3), w, random.uniform(-.3, .3)); o.location = (x, y, z); return o
    x = -7.6
    while x < 7.6:
        b = random.uniform(0.82, 1.1); schale("E", oval(x + b / 2, 2.12, b / 2 - 0.015, 0.21, 4.5), WAND_E, INN_E, boden=0.25); x += b
    profil("Kutikula", [(-8, 2.42), (8, 2.42)], [(-8, 2.33), (8, 2.33)], -0.01, 0.9, WACHS)
    x = -7.15; k0 = 0
    while x < 7.5:
        held = abs(x) < .3; b = .715; lo = 0.02 + 0.09 * math.sin(x * 3.1); hi = 1.88; cx = x
        if held: X0 = x; LO = lo
        schale("P", oval(x, (lo + hi) / 2, b / 2 - 0.014, (hi - lo) / 2, 5), WAND, INN, rand=0.05, boden=.42)
        va = kugel("V", 1, (x, .33, (lo + hi) / 2 - .06), VAK, 40, 20); va.scale = (.180, .13, .62); va.visible_shadow = False
        kz = lo + .30 if (k0 % 2 == 0 or held) else hi - .30
        ke = kugel("K", .125, (x + (.02 if held else random.uniform(-.05, .05)), .16, kz), KERN, 40, 20); ke.scale = (1, .8, 1.06)
        if held: KE = ke.location.copy()
        for k in range(8):
            for s in (-1, 1):
                zz = lo + 0.20 + k * 0.212 + random.uniform(-.02, .02) + .05 * s
                if zz > hi - 0.10 or (random.random() < .10 and not held): continue
                if abs(zz - kz) < .16 and random.random() < .5: continue
                xx = x + s * 0.232
                if held and s == 1 and k == 4: ZC = Vector((xx - .01, .14, zz)); chl(*ZC, math.radians(82), .095).rotation_euler = (0, math.radians(82), 0)
                else: chl(xx, .17 + random.uniform(-.03, .05), zz, math.radians(90 + random.uniform(-12, 12)))
        for q in range(2):
            if random.random() < .8: chl(x + random.uniform(-.12, .12), .13, (hi - .10 if q else lo + .09), random.uniform(-.2, .2))
        x += b; k0 += 1
    for i in range(34):
        cx = -7.4 + (i % 12) * 1.35 + random.uniform(-.2, .2); cz = -.42 - .74 * (i // 12) + random.uniform(-.1, .1); a, b = random.uniform(.40, .56), random.uniform(.25, .34)
        schale("S", oval(cx, cz, a, b, 2.2, 44, 0.42, i * 3.7), WAND, INN, rand=0.05, y0=random.uniform(0, .3))
        for k in range(5):
            w = k * 1.257 + random.uniform(-.2, .2); chl(cx + 0.62 * a * math.cos(w), 0.2, cz + 0.58 * b * math.sin(w), -w + math.pi / 2)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 1.1, 0), rotation=(math.radians(90), 0, 0)); w = bpy.context.object; w.scale = (18, 7, 1); w.data.materials.append(HINTEN)
    grundl = licht("AREA", (-4, -5, 6), (0, 0, 0.3), 120, (0.80, 0.92, 1.0), groesse=3)
    held_l = licht("SPOT", (X0 - .7, -4.2, 4.0), (X0, .2, .95), 10, (1.0, .95, .78), groesse=.25); held_l.data.spot_size = math.radians(15.5); held_l.data.spot_blend = .55
    cam = kamera((0, -9, 0), (0, 0, 0), 50); cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 1.2; cam.data.clip_start = .001
    ST = [(Vector((X0, .1, .62)), 6.6), (Vector((X0, .1, .97)), 5.1), (ZC, .42)]
    def setze(f):
        flug(cam, f, ST, [(14, 62, fahrt), (96, 134, lambda t: rein(t, 2.1))], Vector((-.10, -1, .13)))
        h = weich((f - 22) / 34.0); held_l.data.energy = 60 + 640 * h * (1 - .45 * weich((f - 104) / 24.0)); grundl.data.energy = 185 - 125 * h
        # Dreht zuletzt den Blick so, dass der Chloroplast quer liegt wie in der nächsten Szene
        cam.rotation_euler.rotate_axis("Z", math.radians(-72) * weich((f - 100) / 32.0))
    def namen():
        return bahnen(setze, {"Zelle": (58, 100, lambda: (X0 + .33, 0, 1.52)), "Zellkern": (66, 100, lambda: KE + Vector((-.05, -.08, -.03)))}) | {"_breite": [[f, .72 * (setze(f) or (cam.location - (ST[1][0] if f < 96 else ZC)).length) * .028] for f in range(0, ENDE + 1, 4)]}
    return setze, namen


# ====================================================================== Szene 3: Chloroplast
def szene3():
    welt((0.34, 0.46, 0.55), 0.22); sc.view_settings.exposure = -.1
    RX, RY, RZ = 2.05, 1.0, 1.12
    HUELLE = rauschen(mat("Huelle", (0.17, 0.42, 0.12), rau=0.35, sss=(0.25, (0.1, 0.25, 0.05))), .25, 7, .06); INNEN = rauschen(mat("Innenraum", (0.09, 0.22, 0.07), rau=0.6), .35, 7, .06)
    def verzug(x, z): return 0.13 * math.cos(x * 0.95 + 0.25) - 0.08 + 0.05 * noise.noise(Vector((x * 1.1, z * 1.1, 4.2)))
    for k, m, dicke, vor in ((1.0, HUELLE, .05, 0), (.945, HUELLE, .045, .01), (.90, INNEN, .02, .05)):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64, radius=1, rotation=(math.radians(90), 0, 0)); o = bpy.context.object; bpy.ops.object.transform_apply(rotation=True)
        o.scale = (RX * k, RY * k, RZ * k); bpy.ops.object.transform_apply(scale=True); bm = bmesh.new(); bm.from_mesh(o.data)
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, vor, 0), plane_no=(0, -1, 0), clear_outer=True); bm.to_mesh(o.data); bm.free()
        sd = o.modifiers.new("s", "SOLIDIFY"); sd.thickness = dicke; sd.offset = -1; bv = o.modifiers.new("b", "BEVEL"); bv.width = dicke * .42; bv.segments = 3; bv.limit_method = "ANGLE"
        o.data.materials.append(m); glatt(o)
        for md in ("s", "b"): bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier=md)
        for v in o.data.vertices:
            w = math.atan2(v.co.z / RZ, v.co.x / RX); q = 1 + .045 * noise.noise(Vector((math.cos(w) * 1.6, math.sin(w) * 1.6, 9.1))); v.co = Vector((v.co.x * q, v.co.y, v.co.z * q + verzug(v.co.x, v.co.z)))
    bpy.ops.mesh.primitive_plane_add(size=2, location=(0, 3.2, 0), rotation=(math.radians(90), 0, 0)); o = bpy.context.object; o.scale = (12, 8, 1); o.data.materials.append(leucht("Hg", (.004, .016, .008), 1))
    orte = [(-1.28, 0.24, 0.02, 4, .20), (-0.86, 0.34, 0.36, 5, .23), (-0.80, 0.20, -0.36, 5, .23), (-0.30, 0.42, 0.08, 7, .25), (-0.16, 0.22, -0.62, 4, .22), (-0.12, 0.30, 0.68, 4, .22),
            (0.36, 0.22, 0.34, 6, .25), (0.36, 0.30, -0.28, 6, .25), (0.88, 0.32, 0.44, 4, .22), (0.92, 0.22, -0.10, 6, .24), (0.86, 0.40, -0.56, 3, .20), (1.36, 0.26, 0.12, 4, .19)]
    orte = [(x, y, z + verzug(x, z), n, r) for x, y, z, n, r in orte]; HELD = 6; mats = []
    for i, (x, y, z, n, r) in enumerate(orte):
        kipp = random.uniform(-.16, .16) if i != HELD else .05; m = rauschen(mat("Gr%d" % i, (0.045, 0.30, 0.035), rau=0.35, emis=((0.34, 0.95, 0.05), 0.0)), .3 if i == HELD else .12, 30, .006); mats.append(m)
        for k in range(n):
            bpy.ops.mesh.primitive_cylinder_add(vertices=72, radius=r * (1 - .03 * abs(k - n / 2)), depth=.058, location=(x + random.uniform(-.014, .014) + math.sin(kipp) * (k - (n - 1) / 2) * .072, y, z + (k - (n - 1) / 2) * .072))
            o = bpy.context.object; o.rotation_euler = (0, kipp, 0); o.data.materials.append(m); md = o.modifiers.new("f", "BEVEL"); md.width = .024; md.segments = 5; glatt(o)
    LAM = mat("Lamelle", (0.05, 0.22, 0.05), rau=0.5)
    for a, b, h in [(0, 1, 0), (0, 2, 0), (1, 3, 0), (2, 3, -.07), (2, 4, -.07), (1, 5, .07), (3, 6, .07), (3, 7, -.07), (5, 6, .07), (4, 7, -.07), (6, 8, .07), (7, 9, 0), (6, 9, 0), (7, 10, -.07), (9, 11, 0), (8, 11, 0)]:
        p, q = Vector(orte[a][:3]), Vector(orte[b][:3]); p.z += h; q.z += h; d = q - p
        bpy.ops.mesh.primitive_cube_add(size=1, location=(p + q) / 2 + Vector((0, 0.06, 0))); o = bpy.context.object; o.scale = (d.length, .20, .022); o.rotation_euler = d.to_track_quat("X", "Z").to_euler(); o.data.materials.append(LAM)
    grundl = licht("AREA", (-2.5, -5.5, 3.0), (0, 0, 0), 150, (0.78, 0.90, 1.0), groesse=3); licht("AREA", (3.5, 3.5, 2.5), (0, 0, 0), 220, (0.65, 0.85, 1.0), groesse=2)
    hx, hy, hz = orte[HELD][:3]; hl = licht("SPOT", (hx - .8, -3, hz + 2.6), (hx, hy, hz), 0, (1.0, .95, .75), groesse=.2); hl.data.spot_size = math.radians(16); hl.data.spot_blend = .8
    cam = kamera((0, -9, 0), (0, 0, 0), 50); cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 1.6; cam.data.clip_start = .001
    ST = [(Vector((0, 0, .02)), 6.3), (Vector((hx - .03, hy - .235, hz + .035)), .20)]
    def setze(f):
        flug(cam, f, ST, [(42, 86, lambda t: rein(t, 2.0))], Vector((-.12, -1, .22))); cam.location += (ST[0][0] - cam.location) * .02 * weich(f / 40.0) * (1 if f < 42 else 0 if f > 52 else (52 - f) / 10)
        h = weich((f - 26) / 22.0); hl.data.energy = 300 * h * (1 - .55 * weich((f - 62) / 20.0)); grundl.data.energy = 170 - 110 * h
        for i, m in enumerate(mats): m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = (.03 + .07 * h) if i == HELD else .03 * (1 - h)
    def namen():
        return bahnen(setze, {"Chloroplast": (12, 46, lambda: (.1, 0, -1.02))}) | {"_breite": [[f, .72 * (setze(f) or (cam.location - ST[0 if f < 42 else 1][0]).length) * .00122] for f in range(0, ENDE + 1, 4)]}
    return setze, namen


# ====================================================================== Szene 4: Molekül (1 Einheit = 0,1 nm)
def szene4():
    welt((0.30, 0.42, 0.50), 0.18); sc.view_settings.exposure = 0.0
    d = json.load(open(os.path.join(H, "chlorophyll.json"))); at = d["atome"]; bo = d["bindungen"]; P = [Vector(a[1:]) for a in at]; sy = [a[0] for a in at]; MG = sy.index("Mg")
    # Ring in die Bildebene legen (x-z), der lange Schwanz zeigt nach rechts unten
    N = [P[i] for i, s in enumerate(sy) if s == "N"]; nor = (N[0] - N[1]).cross(N[0] - N[2]).normalized(); fern = max(P, key=lambda p: p.length); x = (fern - nor * fern.dot(nor)).normalized(); y = nor.cross(x)
    M = Matrix((x, -nor, -y if False else y)); M = M if M.determinant() > 0 else Matrix((x, nor, y)); P = [M @ p for p in P]
    if sum(p.y for p in P) < 0: P = [Matrix.Rotation(math.pi, 3, "X") @ p for p in P]     # Schwanz nach hinten, Ring frei nach vorn
    ALT = {"C": ((.075, .085, .09), .30, .62), "H": ((.80, .84, .86), .35, .36), "O": ((.72, .035, .025), .30, .62), "N": ((.03, .12, .75), .30, .64), "Mg": ((.10, .62, .16), .22, 1.02)}
    MA = {s: mat("A" + s, f, rau=r) for s, (f, r, g) in ALT.items()}; MB = mat("Bindung", (.30, .33, .34), rau=.4)
    mg = MA["Mg"].node_tree.nodes["Principled BSDF"]; mg.inputs["Emission Color"].default_value = (.12, .9, .25, 1)
    def baue(name, seg, ringe, materialien, mb):
        # Kugeln und Stäbe aus je einer Vorlage, mit numpy vervielfältigt (schnell)
        def vorlage(mache):
            bm = bmesh.new(); mache(bm); v = np.array([p.co for p in bm.verts]); f = [[p.index for p in q.verts] for q in bm.faces]; bm.free(); return v, f
        reihen = list(materialien); me = bpy.data.meshes.new(name); V, F, nr, z = [], [], [], 0
        kv, kf = vorlage(lambda bm: bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=ringe, radius=1)); sv, sf = vorlage(lambda bm: bmesh.ops.create_cone(bm, cap_ends=False, segments=max(6, seg // 2), radius1=.17, radius2=.17, depth=1))
        teile = [(kv * ALT[s][2] + np.array(p), kf, reihen.index(s)) for p, s in zip(P, sy)]
        for i, j in bo:
            q = P[j] - P[i]; teile.append((sv * [1, 1, q.length] @ np.array(q.to_track_quat("Z", "Y").to_matrix()).T + np.array((P[i] + P[j]) / 2), sf, len(reihen)))
        for v, f, k in teile: V.append(v); F += [[x + z for x in q] for q in f]; nr += [k] * len(f); z += len(v)
        me.from_pydata(np.concatenate(V).tolist(), [], F)
        for s in reihen: me.materials.append(materialien[s])
        me.materials.append(mb); me.polygons.foreach_set("material_index", nr); me.polygons.foreach_set("use_smooth", [True] * len(nr)); me.update(); return me
    held = objekt("Molekuel", baue("Mol", 40, 20, MA, MB)); held.rotation_mode = "XYZ"
    # Viele weitere Moleküle dahinter, dunkelgrün und unscharf: der Farbstoff im grünen Stapel
    MD = {s: mat("D" + s, (.008, .050, .012), rau=.6) for s in ALT}; fern_me = baue("Fern", 12, 6, MD, MD["C"])
    for i in range(46):
        o = objekt("f", fern_me); o.location = (random.uniform(-62, 62), random.uniform(44, 86), random.uniform(-40, 40)); o.rotation_euler = [random.uniform(0, 6.28) for _ in range(3)]
    bpy.ops.mesh.primitive_plane_add(size=2, location=(0, 95, 0), rotation=(math.radians(90), 0, 0)); o = bpy.context.object; o.scale = (150, 90, 1); o.data.materials.append(leucht("Hg", (.003, .013, .006), 1))
    haupt = licht("AREA", (-26, -34, 34), (0, 0, 0), 26000, (1.0, .96, .88), groesse=14); licht("AREA", (30, 26, 22), (4, 0, 0), 42000, (.55, .95, .72), groesse=12); licht("AREA", (-34, 20, -16), (0, 0, 0), 16000, (.55, .80, 1.0), groesse=12)
    cam = kamera((0, -9, 0), (0, 0, 0), 50); cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = .55
    mitte = (Vector((min(p.x for p in P), 0, min(p.z for p in P))) + Vector((max(p.x for p in P), 0, max(p.z for p in P)))) / 2
    ST = [(mitte, 47.0), (Vector((0, 0, 0)), 5.0)]
    def setze(f):
        w = 1 - raus(f / 62.0, 3); held.rotation_euler = (math.radians(-14) * (1 - weich((f - 74) / 40.0)) + .10 * w, 0, math.radians(20) * (1 - weich((f - 74) / 40.0)) - 1.15 * w)
        flug(cam, f, ST, [(78, 128, lambda t: weich(t))], Vector((0, -1, .0)))
        g = weich((f - 72) / 40.0); haupt.data.energy = 26000 * (1 - .72 * g); mg.inputs["Emission Strength"].default_value = .04 + .10 * g
        cam.data.dof.aperture_fstop = .28 + .5 * g
    def namen():
        bpy.context.view_layer.update()
        weg = lambda p: held.matrix_world @ p
        return bahnen(setze, {"Molekül": (36, 80, lambda: weg(P[max(range(len(P)), key=lambda i: P[i].x)])), "Magnesium-Atom": (92, 120, lambda: weg(P[MG]))}) | {"_breite": [[f, .72 * (setze(f) or (cam.location - (mitte if f < 78 else Vector())).length) * 1e-10 * 1000] for f in range(0, ENDE + 1, 4)]}
    return setze, namen


setze, namen = {2: szene2, 3: szene3, 4: szene4}[SZENE]()
los(setze, ENDE, namen)
