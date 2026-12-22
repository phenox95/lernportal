"""Szene 1 des Films „Vom Wald bis zum Atom“: Wald, Baum, Blatt. Alles in Metern, eine einzige Kamerafahrt.
Aufruf wie in film_teile.py. 24 B/s, 216 Bilder.
"""
import bpy, bmesh, math, os, random, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(0, os.path.join(H, "..", "film-fotosynthese"))
from film_teile import *
from wa_teile import *
from mathutils import Matrix, Vector, noise

ENDE = 215
sc = neu(); sc.render.use_persistent_data = True; sc.render.film_transparent = False
sc.cycles.adaptive_threshold = .05; sc.cycles.max_bounces = 2
random.seed(4); rng = np.random.default_rng(4)
SONNE = Vector((-0.62, 0.72, 0.36)).normalized()       # Richtung zur Sonne: hinten links, tief
NEBEL = (0.50, 0.50, 0.40)

# ---------- Himmel ----------
wn = sc.world.node_tree.nodes; wl = sc.world.node_tree.links; bg = wn["Background"]
tc = wn.new("ShaderNodeTexCoord"); dot = wn.new("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"; dot.inputs[1].default_value = SONNE
nrm = wn.new("ShaderNodeVectorMath"); nrm.operation = "NORMALIZE"; wl.new(tc.outputs["Generated"], nrm.inputs[0]); wl.new(nrm.outputs[0], dot.inputs[0])
rp = wn.new("ShaderNodeValToRGB"); e = rp.color_ramp.elements
e[0].position = 0.55; e[0].color = (0.30, 0.38, 0.42, 1); e[1].position = 1.0; e[1].color = (1.0, 0.80, 0.45, 1); k = e.new(0.88); k.color = (0.52, 0.52, 0.42, 1)
wl.new(dot.outputs["Value"], rp.inputs[0]); wl.new(rp.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = 0.95


def nebel(m, dichte=1 / 420.0):
    """Mischt je nach Entfernung zur Kamera Nebel dazu, am Boden dichter. Nur für Kamerastrahlen."""
    n = m.node_tree.nodes; l = m.node_tree.links; aus = n["Material Output"]; alt = aus.inputs[0].links[0].from_socket
    def ma(op, a, b=None):
        q = n.new("ShaderNodeMath"); q.operation = op
        for i, w in enumerate((a, b)):
            if w is None: continue
            if isinstance(w, (int, float)): q.inputs[i].default_value = w
            else: l.new(w, q.inputs[i])
        return q.outputs[0]
    cd = n.new("ShaderNodeCameraData"); ge = n.new("ShaderNodeNewGeometry"); sp = n.new("ShaderNodeSeparateXYZ"); l.new(ge.outputs["Position"], sp.inputs[0])
    boden = ma("ADD", 0.50, ma("MULTIPLY", 1.2, ma("EXPONENT", ma("MULTIPLY", sp.outputs[2], -1 / 9.0))))
    weg = ma("MAXIMUM", 0.0, ma("SUBTRACT", cd.outputs["View Distance"], 30.0))
    f = ma("SUBTRACT", 1.0, ma("EXPONENT", ma("MULTIPLY", ma("MULTIPLY", weg, boden), -dichte)))
    lp = n.new("ShaderNodeLightPath"); f = ma("MULTIPLY", f, lp.outputs["Is Camera Ray"])
    # zur Sonne hin heller und wärmer
    vm = n.new("ShaderNodeVectorMath"); vm.operation = "DOT_PRODUCT"; vm.inputs[1].default_value = -SONNE; l.new(ge.outputs["Incoming"], vm.inputs[0])
    r = n.new("ShaderNodeValToRGB"); q = r.color_ramp.elements; q[0].position = 0.55; q[0].color = (0.20, 0.27, 0.28, 1); q[1].position = 1.0; q[1].color = (0.95, 0.72, 0.36, 1)
    l.new(vm.outputs["Value"], r.inputs[0])
    em = n.new("ShaderNodeEmission"); l.new(r.outputs[0], em.inputs[0]); em.inputs[1].default_value = 0.80
    mx = n.new("ShaderNodeMixShader"); l.new(f, mx.inputs[0]); l.new(alt, mx.inputs[1]); l.new(em.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], aus.inputs[0])
    return m


def laub(name, a, b, durch, fein=0.5):
    """Laub: zwei Grüntöne nach Rauschen und Baum, halb durchscheinend."""
    m = bpy.data.materials.new(name); n = m.node_tree.nodes; l = m.node_tree.links; p = n["Principled BSDF"]
    tc = n.new("ShaderNodeTexCoord"); nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = fein; nz.inputs["Detail"].default_value = 3; l.new(tc.outputs["Object"], nz.inputs[0])
    oi = n.new("ShaderNodeObjectInfo"); ad = n.new("ShaderNodeMath"); ad.operation = "MULTIPLY_ADD"; ad.inputs[1].default_value = 0.55; l.new(oi.outputs["Random"], ad.inputs[0])
    su = n.new("ShaderNodeMath"); su.operation = "SUBTRACT"; l.new(nz.outputs["Fac"], su.inputs[0]); su.inputs[1].default_value = 0.27; l.new(su.outputs[0], ad.inputs[2])
    mi = n.new("ShaderNodeMix"); mi.data_type = "RGBA"; l.new(ad.outputs[0], mi.inputs["Factor"]); mi.inputs["A"].default_value = a + (1,); mi.inputs["B"].default_value = b + (1,)
    l.new(mi.outputs["Result"], p.inputs["Base Color"]); p.inputs["Roughness"].default_value = 0.5; p.inputs["Specular IOR Level"].default_value = 0.25
    tr = n.new("ShaderNodeBsdfTranslucent"); tr.inputs[0].default_value = durch + (1,)
    mx = n.new("ShaderNodeMixShader"); mx.inputs[0].default_value = 0.42; l.new(p.outputs[0], mx.inputs[1]); l.new(tr.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], n["Material Output"].inputs[0])
    return m


M_WALD = nebel(laub("Wald", (0.014, 0.050, 0.012), (0.050, 0.105, 0.022), (0.12, 0.24, 0.03), 0.35))
M_NADEL = nebel(laub("Nadel", (0.008, 0.030, 0.014), (0.018, 0.055, 0.022), (0.03, 0.08, 0.02), 0.6))
M_BUCHE = nebel(laub("Buche", (0.040, 0.120, 0.015), (0.105, 0.215, 0.030), (0.38, 0.62, 0.06), 0.45))
M_KERN = nebel(mat("Kern", (0.006, 0.016, 0.006), rau=1.0))
M_RINDE = nebel(mat("Rinde", (0.105, 0.095, 0.080), rau=0.9))
M_BODEN = nebel(mat("Boden", (0.030, 0.045, 0.016), rau=1.0))


def blaetter(name, P, N, gr, m):
    """Viele kleine Blätter (gefaltete Rauten) an den Punkten P mit Normalen N."""
    n = len(P); N = N / (np.linalg.norm(N, axis=1)[:, None] + 1e-9); z = rng.standard_normal((n, 3))
    A = np.cross(N, z); A /= np.linalg.norm(A, axis=1)[:, None] + 1e-9; B = np.cross(N, A); g = (gr * rng.uniform(0.7, 1.25, n))[:, None]
    V = np.stack([P - A * g * .5, P + B * g * .33 + N * g * .12, P + A * g * .5, P - B * g * .33 + N * g * .12], 1).reshape(-1, 3)
    i = np.arange(n)[:, None] * 4; F = np.concatenate([i + [0, 2, 1], i + [0, 3, 2]], 1).reshape(-1, 3)
    me = bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set("co", V.ravel()); me.loops.add(F.size); me.loops.foreach_set("vertex_index", F.ravel())
    me.polygons.add(len(F)); me.polygons.foreach_set("loop_start", np.arange(0, F.size, 3)); me.update(calc_edges=True); me.materials.append(m)
    return me


def blaetter_fein(name, P, N, gr, m):
    """Wie blaetter(), aber mit runder Blattform: 8 Ecken, an der Mittelrippe gefaltet."""
    n = len(P); N = N / (np.linalg.norm(N, axis=1)[:, None] + 1e-9); z = rng.standard_normal((n, 3))
    A = np.cross(N, z); A /= np.linalg.norm(A, axis=1)[:, None] + 1e-9; B = np.cross(N, A); g = (gr * rng.uniform(0.7, 1.25, n))[:, None]
    form = [(-.5, 0), (-.30, .23), (.02, .30), (.32, .17), (.5, 0), (.32, -.17), (.02, -.30), (-.30, -.23)]
    V = np.stack([P + A * g * a + B * g * b + N * g * abs(b) * .35 for a, b in form], 1).reshape(-1, 3); i = np.arange(n)[:, None] * 8
    F = np.concatenate([i + list(t) for t in ((0, 4, 1), (1, 4, 2), (2, 4, 3), (0, 7, 4), (7, 6, 4), (6, 5, 4))], 1).reshape(-1, 3)
    me = bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set("co", V.ravel()); me.loops.add(F.size); me.loops.foreach_set("vertex_index", F.ravel())
    me.polygons.add(len(F)); me.polygons.foreach_set("loop_start", np.arange(0, F.size, 3)); me.update(calc_edges=True); me.materials.append(m)
    return me


def rohre(name, segm, m, seiten=7):
    """Äste als Kegelstümpfe: segm = [(a, b, ra, rb), ...]."""
    V, F = [], []
    w = np.linspace(0, 2 * np.pi, seiten, endpoint=False)
    for a, b, ra, rb in segm:
        d = np.array(b) - a; d = d / (np.linalg.norm(d) + 1e-9); h = np.array([0, 0, 1.0]) if abs(d[2]) < .9 else np.array([1.0, 0, 0]); u = np.cross(d, h); u /= np.linalg.norm(u); v = np.cross(d, u); s = len(V)
        for c, r in ((a, ra), (b, rb)):
            V += [tuple(np.array(c) + r * (math.cos(t) * u + math.sin(t) * v)) for t in w]
        F += [(s + i, s + (i + 1) % seiten, s + seiten + (i + 1) % seiten, s + seiten + i) for i in range(seiten)]
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); me.materials.append(m)
    for p in me.polygons: p.use_smooth = True
    return me


def zusammen(name, meshes):
    """Mehrere Netze zu einem Netz mit mehreren Materialien verbinden."""
    bm = bmesh.new(); ziel = bpy.data.meshes.new(name)
    for i, me in enumerate(meshes):
        a = len(bm.faces); bm.from_mesh(me); bm.faces.ensure_lookup_table(); ziel.materials.append(me.materials[0])
        for f in bm.faces[a:]: f.material_index = i
    bm.to_mesh(ziel); bm.free(); return ziel


# ---------- Waldbäume: 5 Laubbäume, 2 Nadelbäume, viele Kopien ----------
def laubbaum(nr, je=560, gr=.36, fein=2):
    hoch = 18 + 1.3 * nr; lappen = []
    for i in range(26):
        w = i * 2.4 + rng.uniform(-.5, .5); r = 3.9 * math.sqrt(rng.uniform(0, 1)); z = hoch - 1.4 - 0.30 * r ** 1.6 - rng.uniform(0, 8.5) * (r / 3.9)
        lappen.append((np.array([r * math.cos(w), r * math.sin(w), z]), rng.uniform(1.0, 2.3)))
    P, N = [], []
    for c, r in lappen:
        d = rng.standard_normal((je, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; d[:, 2] = np.where(d[:, 2] < -.4, -d[:, 2], d[:, 2])
        P.append(c + d * r * rng.uniform(0.72, 1.22, (je, 1)) * [1, 1, .8]); N.append(d + rng.standard_normal((je, 3)) * .55)
    netze = [blaetter("L", np.concatenate(P), np.concatenate(N), gr, M_WALD)]
    bm = bmesh.new()
    for c, r in lappen:
        x = bmesh.ops.create_icosphere(bm, subdivisions=fein, radius=r * .72); [setattr(v, "co", Vector((v.co.x, v.co.y, v.co.z * .8)) + Vector(c)) for v in x["verts"]]
    kern = bpy.data.meshes.new("K"); bm.to_mesh(kern); bm.free(); kern.materials.append(M_KERN)
    return zusammen("Laubbaum%d" % nr, netze + [kern, rohre("S", [((0, 0, -1), (0, 0, hoch - 4), .28, .18)], M_RINDE)])


def nadelbaum(nr, aeste=330, gr=.50):
    """Fichte: viele Äste mit eigener Höhe, Länge und Richtung, nach außen hängend."""
    hoch = 23 + 3 * nr; P, N, S = [], [], [((0, 0, -1), (0, 0, hoch), .26, .03)]
    for i in range(aeste):
        t = rng.uniform(0.01, 1) ** .72; w = i * 2.4 + rng.uniform(-.4, .4); L_ = (.25 + 3.1 * t) * rng.uniform(.62, 1.15); z = hoch - t * (hoch - 3.5); k = int(10 + 24 * t)
        q = rng.uniform(.12, 1, k) ** .7; r = q * L_; br = rng.normal(0, .17, k) * (1.15 - q) * (.5 + t)
        P.append(np.stack([r * math.cos(w) - br * math.sin(w), r * math.sin(w) + br * math.cos(w), z + .10 * r - .11 * r ** 2 + rng.normal(0, .07, k)], 1))
        N.append(np.stack([np.full(k, math.cos(w) * .35), np.full(k, math.sin(w) * .35), np.ones(k)], 1) + rng.standard_normal((k, 3)) * .35)
    return zusammen("Nadelbaum%d" % nr, [blaetter("N", np.concatenate(P), np.concatenate(N), gr, M_NADEL), rohre("S", S, M_RINDE)])


def hoehe(x, y):
    d = math.hypot(x, y); g = 16 * noise.noise(Vector((x / 210, y / 210, 3.3))) + 34 * weich((y - 160) / 700.0) - 4
    return g * weich((d - 25) / 90.0)


def gruppe(nadel):
    """Weit weg reichen grobe Bäume: 16 Bäume als ein Netz, das spart Zeit."""
    bm = bmesh.new(); ziel = bpy.data.meshes.new("Gruppe")
    for i in range(16):
        art = rng.random() < nadel; me = GROB[5 + int(rng.integers(2)) if art else int(rng.integers(5))]; s = rng.uniform(.82, 1.18); w = rng.uniform(0, 6.28); a = len(bm.verts); bm.from_mesh(me); bm.verts.ensure_lookup_table()
        ort = Vector(((i % 4 - 1.5) * 7.6 + rng.uniform(-2.2, 2.2), (i // 4 - 1.5) * 7.6 + rng.uniform(-2.2, 2.2), 0)); M = Matrix.Translation(ort) @ Matrix.Rotation(w, 4, "Z") @ Matrix.Scale(s, 4)
        bmesh.ops.transform(bm, matrix=M, verts=bm.verts[a:])
        neu_ = {f for v in bm.verts[a:] for f in v.link_faces}
        for f in neu_: f.material_index = {0: 1 if art else 0, 1: 3 if art else 2, 2: 3}[f.material_index]
    bm.to_mesh(ziel); bm.free()
    for m in (M_WALD, M_NADEL, M_KERN, M_RINDE): ziel.materials.append(m)
    return ziel


def nadelanteil(x, y): return noise.noise(Vector((x / 75, y / 75, 8.8))) > 0.17


VAR = [laubbaum(i) for i in range(5)] + [nadelbaum(i) for i in range(2)]
GROB = [laubbaum(i, 45, 1.15, 1) for i in range(5)] + [nadelbaum(i, 90, .95) for i in range(2)]
GRUPPEN = {True: [gruppe(.95) for _ in range(3)], False: [gruppe(.05) for _ in range(4)]}
AUGE = Vector((-52, -292, 74)); FERN = 250
schritt = 7.6; gesetzt = 0
for iy in range(-34, 60):
    for ix in range(-95, 96):
        x = (ix + (iy % 2) * .5) * schritt + rng.uniform(-2.3, 2.3); y = iy * schritt * .9 + rng.uniform(-2.3, 2.3)
        if y > FERN or math.hypot(x, y) < 14.0: continue               # kleine Lichtung um die Buche
        klein = y < 0 and abs(x - 0.11 * y) < (17 if -75 < y < -22 else 11) + 0.05 * -y and y > -110      # zur Kamera hin nur junge Bäume, der Blick auf die Buche bleibt frei
        if klein and y > -62 and abs(x - .09 * y) < 6.5: continue      # freier Blick auf den Stamm
        if abs(x - .18 * y) > 62 + (y + 300) * .43: continue
        me = VAR[5 + int(rng.integers(2))] if nadelanteil(x, y) and not klein or rng.random() < .05 else VAR[int(rng.integers(5))]
        o = bpy.data.objects.new("B", me); sc.collection.objects.link(o); s = rng.uniform(.82, 1.18) * (0.9 if math.hypot(x, y) < 40 else 1) * (rng.uniform(.28, .42) if klein else 1)
        o.location = (x, y, hoehe(x, y)); o.scale = (s * rng.uniform(.9, 1.15), s * rng.uniform(.9, 1.15), s); o.rotation_euler = (0, 0, rng.uniform(0, 6.28)); gesetzt += 1
for iy in range(38):
    for ix in range(-28, 29):
        x = ix * 29.5 + rng.uniform(-2, 2); y = FERN + 14 + iy * 28 + rng.uniform(-2, 2)
        if abs(x - .18 * y) > 80 + (y + 300) * .43: continue
        o = bpy.data.objects.new("G", GRUPPEN[nadelanteil(x, y)][int(rng.integers(3))]); sc.collection.objects.link(o); o.location = (x, y, hoehe(x, y) - .6)
        o.rotation_euler = (0, 0, math.pi / 2 * int(rng.integers(4))); gesetzt += 1
bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=90, y_segments=110, size=1)
for v in bm.verts:
    v.co = Vector((v.co.x * 1000, 550 + v.co.y * 900, 0)); v.co.z = hoehe(v.co.x, v.co.y)
me = bpy.data.meshes.new("Boden"); bm.to_mesh(me); bm.free(); glatt(objekt("Boden", me, M_BODEN))


# ---------- Die Buche: Äste wachsen zu Zielpunkten in der Krone (Space Colonization) ----------
def huellen_r(z):
    t = (z - 4.2) / 21.0; return 0 if t <= 0 or t >= 1 else 9.4 * math.sin(math.pi * t ** 0.72) ** 0.62


ziele = []
while len(ziele) < 2600:
    z = rng.uniform(4.4, 25.1); r = huellen_r(z); w = rng.uniform(0, 6.28); q = math.sqrt(rng.uniform(.12, 1)) * r * (1 + .13 * noise.noise(Vector((math.cos(w) * 2, math.sin(w) * 2, z / 3))))
    ziele.append((q * math.cos(w), q * math.sin(w), z))
ziele = np.array(ziele); kn = [np.array([0.05 * math.sin(i * .7), 0.05 * math.cos(i * .5), i * .5]) for i in range(-2, 12)]; el = [-1] + list(range(len(kn) - 1)); lebt = np.ones(len(ziele), bool)
for runde in range(90):
    K = np.array(kn); T = ziele[lebt]
    if not len(T): break
    d = np.linalg.norm(T[:, None] - K[None], axis=2); nah = d.argmin(1); dm = d.min(1); neu_ = 0
    for j in np.unique(nah[dm < 7]):
        v = (T[(nah == j) & (dm < 7)] - K[j]); v = (v / np.linalg.norm(v, axis=1)[:, None]).sum(0); v = v / (np.linalg.norm(v) + 1e-6) + [0, 0, .10] + rng.normal(0, .12, 3); v /= np.linalg.norm(v)
        p = K[j] + v * .5
        if np.min(np.linalg.norm(K - p, axis=1)) > .2: kn.append(p); el.append(int(j)); neu_ += 1
    K = np.array(kn); idx = np.where(lebt)[0]; d = np.linalg.norm(ziele[idx][:, None] - K[None], axis=2).min(1); lebt[idx[d < .75]] = False
    if not neu_: break
K = np.array(kn); last = np.zeros(len(K))
for i in range(len(K) - 1, -1, -1):
    if last[i] == 0: last[i] = .010 ** 2.25
    if el[i] >= 0: last[el[i]] += last[i]
R = last ** (1 / 2.25); R = R * (0.46 / R[0])
objekt("BucheHolz", rohre("BH", [(K[el[i]], K[i], min(R[el[i]], R[i] * 1.6), R[i]) for i in range(1, len(K))], M_RINDE))
enden = np.where(R < .055)[0]; je = 95
P = np.repeat(K[enden], je, 0) + rng.normal(0, .40, (len(enden) * je, 3)) * [1, 1, .7]
aussen = P - [0, 0, 11]; N = aussen / np.linalg.norm(aussen, axis=1)[:, None] * .5 + [0, 0, .9] + rng.standard_normal(P.shape) * .5
BLATT_O = Vector((1.6, -9.35, 12.2))       # hier hängt das Blatt, zu dem wir fahren
frei = np.linalg.norm(P - np.array(BLATT_O), axis=1) > .55
vorn = ~((np.abs(P[:, 0] - BLATT_O.x + .1 * (P[:, 1] - BLATT_O.y)) < .8) & (np.abs(P[:, 2] - BLATT_O.z) < .6) & (P[:, 1] < BLATT_O.y + .3))
objekt("BucheLaub", blaetter_fein("BL", P[frei & vorn], N[frei & vorn], 0.19, M_BUCHE))
print("Bäume", gesetzt, "Knoten", len(K), "Blätter", len(P))

# ---------- Zweig mit genauen Blättern ----------
LB = 0.082                               # Blattlänge 8,2 cm


def blatt_bild():
    W, H_ = 2400, 1500; u = np.linspace(0, 1, W, dtype="float32")[None].repeat(H_, 0); v = np.linspace(-1, 1, H_, dtype="float32")[:, None].repeat(W, 1); av = np.abs(v)
    haupt = np.exp(-(av / (0.034 * (1.12 - u))) ** 2)
    s = (u - 0.27 * av) * 9.2 + np.where(v > 0, 0.0, 0.5); d = np.abs(s - np.round(s)); seite = np.exp(-(d / (0.050 * (1.2 - 0.75 * av))) ** 2) * np.clip(1.25 - av, 0, 1) * (u > .03)
    from PIL import Image
    from scipy.spatial import cKDTree
    k = 2; q = np.stack([u[::k, ::k].ravel() * 1.7, v[::k, ::k].ravel()], 1)
    def netz(n, br):
        dd = cKDTree(rng.random((n, 2)) * [1.7, 2] - [0, 1]).query(q, k=2)[0]; b = np.exp(-((dd[:, 1] - dd[:, 0]) / br) ** 2).reshape(u[::k, ::k].shape)
        return np.asarray(Image.fromarray((b * 255).astype("uint8")).resize((W, H_), Image.BILINEAR)) / 255.0
    ader = np.clip(haupt + .85 * seite + .20 * netz(1500, .010) + .13 * netz(12000, .005), 0, 1)
    im = bpy.data.images.new("Adern", W, H_, is_data=True); px = np.ones((H_, W, 4), "float32"); px[..., 0] = px[..., 1] = px[..., 2] = ader; im.pixels.foreach_set(px.ravel()); im.update(); im.pack(); return im


def blatt_punkt(u, v):
    """Buchenblatt: eiförmig, gewellter Rand, zwischen den Seitenadern leicht gewölbt."""
    w = .31 * (math.sin(math.pi * u ** .86) ** .74) * (1 + .018 * math.cos(2 * math.pi * ((u - .27) * 9.2 + (0 if v > 0 else .5))))
    s = (u - .27 * abs(v)) * 9.2 + (0 if v > 0 else .5)
    z = .07 * math.sin(u * 2.7) - .16 * max(0, u - .6) ** 1.6 + .13 * abs(v) ** 1.4 * w - .0075 * math.cos(2 * math.pi * s) * min(1, abs(v) * 3) + .006 * math.sin(u * 30) * abs(v) ** 4
    return Vector((u, v * w, z)) * LB


NU, NV = 130, 56; bm = bmesh.new(); uvl = bm.loops.layers.uv.new("UVMap")
g = [[bm.verts.new(blatt_punkt(.002 + .996 * i / NU, -1 + 2 * j / NV)) for j in range(NV + 1)] for i in range(NU + 1)]
for i in range(NU):
    for j in range(NV):
        f = bm.faces.new([g[i][j], g[i + 1][j], g[i + 1][j + 1], g[i][j + 1]]); f.smooth = True
        for lp, (a, b) in zip(f.loops, [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]): lp[uvl].uv = (a / NU, b / NV)
bme = bpy.data.meshes.new("Blatt"); bm.to_mesh(bme); bm.free()
m = bpy.data.materials.new("Blatt"); n = m.node_tree.nodes; l = m.node_tree.links; b = n["Principled BSDF"]
tx = n.new("ShaderNodeTexImage"); tx.image = blatt_bild(); nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 60; nz.inputs["Detail"].default_value = 5; tc = n.new("ShaderNodeTexCoord"); l.new(tc.outputs["Object"], nz.inputs[0])


def misch(fa, a, bb):
    k = n.new("ShaderNodeMix"); k.data_type = "RGBA"; l.new(fa, k.inputs["Factor"])
    for nm, w in (("A", a), ("B", bb)):
        if isinstance(w, tuple): k.inputs[nm].default_value = w + (1,)
        else: l.new(w, k.inputs[nm])
    return k.outputs["Result"]


l.new(misch(tx.outputs[0], misch(nz.outputs["Fac"], (.022, .10, .012), (.055, .20, .025)), (.20, .36, .09)), b.inputs["Base Color"])
b.inputs["Roughness"].default_value = .45; b.inputs["Specular IOR Level"].default_value = .35
bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .5; bp.inputs["Distance"].default_value = .0005; bp.invert = True; l.new(tx.outputs[0], bp.inputs["Height"]); l.new(bp.outputs[0], b.inputs["Normal"])
du = n.new("ShaderNodeBsdfTranslucent"); l.new(misch(tx.outputs[0], (.20, .52, .03), (.72, .88, .26)), du.inputs[0]); mx = n.new("ShaderNodeMixShader"); mx.inputs[0].default_value = .5
l.new(b.outputs[0], mx.inputs[1]); l.new(du.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], n["Material Output"].inputs[0]); bme.materials.append(m)
M_ZW = mat("Zweig", (.085, .055, .035), rau=.7)
# Zweig: läuft von hinten rechts oben zum Blatt, Blätter wechselständig
Z0 = BLATT_O + Vector((.62, .75, .34)); Z1 = BLATT_O + Vector((-.045, .012, .020)); zweig = [Z0.lerp(Z1, t) + Vector((0, 0, .06 * math.sin(math.pi * t))) + Vector((.012 * math.sin(t * 40), 0, .010 * math.cos(t * 33))) * (1 - t) for t in [i / 22 for i in range(23)]]
objekt("Zweig", rohre("Zw", [(np.array(zweig[i]), np.array(zweig[i + 1]), .0052 - .00018 * i, .0052 - .00018 * (i + 1)) for i in range(22)], M_ZW, 9))
halter = bpy.data.objects.new("Halter", None); sc.collection.objects.link(halter); halter.location = Z1
held = objekt("Held", bme); held.parent = halter; held.location = (.008, 0, 0)
objekt("Stiel", rohre("St", [((0, 0, 0), (.009, 0, .0005), .0010, .0007)], M_ZW)).parent = halter
kopien = []
for i in range(2, 22):
    for s in ((-1, 1) if i < 19 else ((1,) if i % 2 else (-1,))):
        o = objekt("Bl", bme); o.location = zweig[i]; gr = rng.uniform(.8, 1.12); o.scale = (gr,) * 3
        o.rotation_euler = (rng.uniform(-.5, .5) + .75, rng.uniform(-.1, .45), math.radians(180 + 40) + s * rng.uniform(.7, 1.3)); kopien.append((o, o.rotation_euler.copy(), rng.uniform(0, 6)))
        if (o.location - BLATT_O).length < .17: o.location += Vector((.06, .10, .05))

# ---------- Licht ----------
so = licht("SUN", SONNE * 100, (0, 0, 0), 7.5, (1.0, .84, .60), winkel=1.2)
licht("SUN", (-40, -60, 80), (0, 0, 0), 1.5, (.70, .84, 1.0), winkel=40)
strahler = licht("SPOT", SONNE * 70 + Vector((0, 0, 14)), (0, 0, 13), 260000, (1.0, .86, .55), groesse=2.0); strahler.data.spot_size = math.radians(17); strahler.data.spot_blend = .6
blatt_l = licht("AREA", BLATT_O + Vector((-.35, .55, .10)), BLATT_O, 1.5, (1.0, .95, .75), groesse=.25)
blatt_v = licht("AREA", BLATT_O + Vector((-.5, -.6, .5)), BLATT_O, .35, (.75, .88, 1.0), groesse=.4)

# ---------- Kamera ----------
cam = kamera((0, -9, 5), (0, 0, 0), 50); cam.data.clip_start = .0005; cam.data.clip_end = 3000; cam.data.dof.use_dof = True
halter.rotation_euler = (math.radians(58), math.radians(6), math.radians(4)); bpy.context.view_layer.update()
BLATT_M = halter.matrix_world @ (Vector((.008, 0, 0)) + blatt_punkt(.5, 0)); BLATT_Z = halter.matrix_world @ (Vector((.008, 0, 0)) + blatt_punkt(.545, -.36))
BAUM_M = Vector((0.0, 0, 13.0)); WALD_M = Vector((2, 0, 21))
D_WALD, D_BAUM, D_BLATT, D_TIEF = 300.0, 76.0, .235, .0042
R_WALD = (AUGE - WALD_M).normalized(); R_BAUM = Vector((-.09, -1, .035)).normalized(); R_BLATT = Vector((-.10, -1, .16)).normalized()


def setze(f):
    # Entfernung läuft logarithmisch: jede Stufe wirkt gleich schnell. Vor jedem Flug ein kleiner Zug zurück.
    zug = lambda a, b: .035 * weich((f - a) / (b - a) / .8) * (1 - weich((f - b) / 10.0))
    p1 = fahrt((f - 50) / 56.0); p2 = fahrt((f - 124) / 48.0); p3 = rein((f - 190) / 26.0, 2.2)
    L = math.log(D_WALD) + (math.log(D_BAUM) - math.log(D_WALD)) * p1 + (math.log(D_BLATT) - math.log(D_BAUM)) * p2 + (math.log(D_TIEF) - math.log(D_BLATT)) * p3
    D = math.exp(L + zug(38, 50) + zug(112, 124) + zug(178, 190)) * (1 - .018 * weich(f / 60.0))
    if f <= 124: z = WALD_M.lerp(BAUM_M, p1); r = R_WALD.lerp(R_BAUM, weich(p1)).normalized()
    else:
        w = max(0, min(1, (D - D_BLATT) / (D_BAUM - D_BLATT))); z = BLATT_M.lerp(BAUM_M, w); r = R_BAUM.lerp(R_BLATT, p2).normalized()
    if f >= 178:
        w = max(0, min(1, (D - D_TIEF) / (D_BLATT - D_TIEF))) if p3 > 0 else 1.0; z = BLATT_Z.lerp(BLATT_M, w)
    richte(cam, z + r * D, z)
    cam.data.dof.focus_distance = D; cam.data.dof.aperture_fstop = 5.6 if D > 2 else (2.4 if D > .1 else 2.4 + (.1 - D) * 90)
    # ein Windhauch, das Blatt schwingt nach der Ankunft aus
    h = .085 * math.exp(-max(0, f - 150) / 17.0) * math.sin((f - 150) * .34) if f > 140 else 0.0
    halter.rotation_euler = (math.radians(58) + h, math.radians(6) + .6 * h, math.radians(4))
    for o, r0, ph in kopien: o.rotation_euler = (r0.x + .06 * math.sin(f * .16 + ph) * math.exp(-max(0, f - 150) / 40.0), r0.y, r0.z)
    strahler.data.energy = 260000 * (1 + 1.4 * (1 - p1))       # im Wald muss die eine Buche auffallen
    # am Ende wird es dunkel: wir tauchen ein
    sc.view_settings.exposure = .42 - .10 * p2 - 1.1 * rein((f - 196) / 19.0, 1.5)


def breite(f):
    setze(f); return (cam.location - (BLATT_M if f > 124 else BAUM_M)).length * .72


def namen():
    return bahnen(setze, {"Wald": (8, 46, lambda: (-34, 60, 24)), "Baum": (94, 124, lambda: (7.6, 0, 19.5)), "Blatt": (166, 192, lambda: halter.matrix_world @ blatt_punkt(.62, .8))}) | {"_breite": [[f, breite(f)] for f in range(0, ENDE + 1, 4)]}


los(setze, ENDE, namen)
