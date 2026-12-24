"""Räumliche Zellen für die Animation (Blender): jede Figur dreht sich in N Bildern einmal, das Licht bleibt gleich.
    python3 raum.py ORDNER FIGUR PIXEL ERSTES LETZTES SCHRITT     Figuren: fremd passt ged teilung fress rot virus anti grund
    danach: python3 blatt.py ORDNER ../../assets/garden/bilder/impfung"""
import bpy, sys, math, os, numpy as np
from mathutils import Vector
from scipy.spatial import cKDTree
ORT, FIG, PX, A, B, S = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:7]); os.makedirs(ORT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; rng = np.random.default_rng(4)
def netz(name, V, F, m):
    me = bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set("co", V.astype("f").ravel()); k = len(F); n = F.shape[1]; me.loops.add(k * n); me.loops.foreach_set("vertex_index", F.ravel().astype("i4")); me.polygons.add(k); me.polygons.foreach_set("loop_start", np.arange(0, k * n, n, dtype="i4")); me.polygons.foreach_set("use_smooth", np.ones(k, bool)); me.materials.append(m); me.update(); me.validate(); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); return o
def kugel(stufe):
    import bmesh; b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=stufe, radius=1); b.verts.ensure_lookup_table(); V = np.array([v.co[:] for v in b.verts]); F = np.array([[v.index for v in f.verts] for f in b.faces]); b.free(); return V / np.linalg.norm(V, axis=1)[:, None], F
def punkte(n, zit=.0): i = np.arange(n) + .5; p = np.arccos(1 - 2 * i / n); t = math.pi * (1 + 5 ** .5) * i; u = np.stack([np.cos(t) * np.sin(p), np.sin(t) * np.sin(p), np.cos(p)], 1) + rng.normal(0, zit, (n, 3)); return u / np.linalg.norm(u, axis=1)[:, None]
def mat(name, f1, f2, sk, rau=.5, haut=.3, rand=.35, randf=(1, .98, .94), beule=.4, dist=.03):
    """Farbe mit feinem Muster, etwas Licht im Inneren, heller Rand wie im Elektronenmikroskop"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nd = m.node_tree.nodes; l = m.node_tree.links; b = nd.get("Principled BSDF"); b.inputs["Roughness"].default_value = rau; b.inputs["Subsurface Weight"].default_value = haut; b.inputs["Subsurface Radius"].default_value = (1, .7, .5); b.inputs["Subsurface Scale"].default_value = .15; b.inputs["Specular IOR Level"].default_value = .4
    no = nd.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = sk; no.inputs["Detail"].default_value = 8; g = nd.new("ShaderNodeTexCoord"); l.new(g.outputs["Object"], no.inputs["Vector"]); r = nd.new("ShaderNodeValToRGB"); e = r.color_ramp.elements; e[0].position, e[1].position = .36, .64; e[0].color, e[1].color = (*f1, 1), (*f2, 1); l.new(no.outputs["Fac"], r.inputs[0])
    lw = nd.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = .28; mu = nd.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu.inputs[1].default_value = rand; l.new(lw.outputs["Facing"], mu.inputs[0]); mx = nd.new("ShaderNodeMix"); mx.data_type = "RGBA"; l.new(mu.outputs[0], mx.inputs[0]); l.new(r.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (*randf, 1); l.new(mx.outputs[2], b.inputs["Base Color"])
    bu = nd.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = beule; bu.inputs["Distance"].default_value = dist; l.new(no.outputs["Fac"], bu.inputs["Height"]); l.new(bu.outputs[0], b.inputs["Normal"]); return m
def welle(u, k, n=5, s=1.):
    r = np.random.default_rng(k); f = 0
    for _ in range(n): d = r.normal(size=3); f = f + np.sin((u @ d) * 2.2 * s + r.uniform(0, 6.28)) / n
    return f
def zotten(U, n, breit, k):                                 # kurze Fortsätze auf der Haut weißer Blutzellen
    r = np.random.default_rng(k); q = r.normal(size=(n, 3)); q /= np.linalg.norm(q, axis=1)[:, None]; d, i = cKDTree(q).query(U, 2); h = r.uniform(.45, 1, n); return np.maximum(h[i[:, 0]] * np.exp(-(d[:, 0] / breit) ** 4), h[i[:, 1]] * np.exp(-(d[:, 1] / breit) ** 4))
def basis(z, w): z = z / np.linalg.norm(z); a = np.cross(z, [0, 1, .3]); a /= np.linalg.norm(a); b = np.cross(z, a); c, s = math.cos(w), math.sin(w); return np.array([a * c + b * s, -a * s + b * c, z])
AKP = np.loadtxt(os.path.join(os.path.dirname(os.path.abspath(__file__)), "antikoerper-punkte.txt"))      # gemessene Form 1IGT (Protein Data Bank, CC0), jedes 7. Atom, Fuß nach -z
def ypsilon(gr, fein=8, r=.115): p = AKP[::fein]; return np.concatenate([p, np.full((len(p), 1), r)], 1) * gr
KV, KF = kugel(1 if FIG != "virus" else 2)
def kugelhaufen(name, T, m):                                # viele kleine Kugeln als ein Netz
    V = (T[:, None, :3] + KV[None] * T[:, 3][:, None, None]).reshape(-1, 3); F = (KF[None] + np.arange(len(T))[:, None, None] * len(KV)).reshape(-1, 3); return netz(name, V, F, m)
BLAU = ((.012, .06, .24), (.03, .12, .36)); wurzel = bpy.data.objects.new("Wurzel", None); sc.collection.objects.link(wurzel)
def an(*o):
    for x in o: x.parent = wurzel
def rezeptoren(n, r, gr):
    T = [];
    for z in punkte(n, .10 if n > 8 else .05): t = ypsilon(gr); M = basis(z, rng.uniform(0, 6.28)); T.append(np.concatenate([(t[:, :3] + [0, 0, .86 * gr]) @ M + z * r, t[:, 3:]], 1))
    return np.concatenate(T)
rahmen = 2.5; N = 36; setze = None; saemtlich = 48
ZF = {"fremd": ((.23, .19, .16), (.42, .37, .31)), "passt": ((.05, .16, .36), (.15, .32, .56)), "ged": ((.05, .16, .36), (.15, .32, .56))}
def lymph(U, k): return 1 + .035 * welle(U, k, 6, 1.3) + .014 * welle(U, k + 5, 8, 4) + .100 * zotten(U, 760, .036, k)
if FIG in ZF:
    U, F = kugel(7); an(netz("Zelle", U * lymph(U, {"fremd": 3, "passt": 8, "ged": 8}[FIG])[:, None], F, mat("Zelle", *ZF[FIG], 5)))
    if FIG != "fremd": an(kugelhaufen("Rezeptor", rezeptoren(9 if FIG == "passt" else 26, 1.0, .25), mat("Blau", *BLAU, 9, .4, .15, .2)))
    rahmen = 2.95
elif FIG == "teilung":                                      # eine Zelle schnürt sich ein, es werden zwei
    U, F = kugel(7); hx = [zotten(U, 760, .036, k) for k in (8, 9)]; hw = [welle(U, k, 6, 1.3) for k in (8, 9)]; mz, mb = mat("Zelle", *ZF["passt"], 5), mat("Blau", *BLAU, 9, .4, .15, .2); ob = [netz("H%d" % i, U, F, mz) for i in (0, 1)]; an(*ob); RI = [(i, z, rng.uniform(0, 6.28)) for i in (0, 1) for z in punkte(9, .05) if z[0] * (1 if i else -1) > -.55]; rahmen = 4.6; N = 24; rez = [None]
    def setze(f):
        t = f / (N - 1); c = 1.0 * t ** 1.25; r = (1 / (1 + min(1, c) * .75 + max(0, .0))) ** .333 if c < 1 else .80; r = max(.80, r); k = .55 * (1 - t) ** 1.0 + .001; stuecke = []
        def sdf(P): a = np.linalg.norm(P - [c * .86, 0, 0], axis=-1) - r; b = np.linalg.norm(P + [c * .86, 0, 0], axis=-1) - r; h = np.clip(.5 + .5 * (b - a) / k, 0, 1); q = b * (1 - h) + a * h - k * h * (1 - h); furche = .42 * math.sin(math.pi * min(1, t * 1.15)) ** 2 * np.exp(-(P[..., 0] / .22) ** 2); return q + furche * (t > 0) * .9
        def lage(i, D):
            s = 1 if i else -1; m = np.array([s * c * .86, 0, 0]); lo = np.zeros(len(D)); hi = np.full(len(D), 2.4)
            for _ in range(22): mi = (lo + hi) / 2; q = np.maximum(sdf(m + D * mi[:, None]), -s * (m[0] + D[:, 0] * mi)); lo, hi = np.where(q < 0, mi, lo), np.where(q < 0, hi, mi)
            return m, lo
        for i in (0, 1): m, l = lage(i, U); V = m + U * (l * (1 + .035 * hw[i] + .100 * hx[i] * r))[:, None]; ob[i].data.vertices.foreach_set("co", V.astype("f").ravel()); ob[i].data.update()
        if rez[0]: bpy.data.objects.remove(rez[0])
        T = []
        for i, z, w in RI: m, l = lage(i, z[None]); y = ypsilon(.25 * (.85 + .15 * r)); T.append(np.concatenate([(y[:, :3] + [0, 0, .215]) @ basis(z, w) + m + z * l[0], y[:, 3:]], 1))
        rez[0] = kugelhaufen("Rez", np.concatenate(T), mb); an(rez[0]); wurzel.rotation_euler = (.25 * math.sin(t * 3), 0, 0)
elif FIG == "fress":                                        # große Fresszelle: krause Falten auf der Haut, dünne Fortsätze, die langsam tasten
    U, F = kugel(7); mf = mat("Fress", (.25, .085, .075), (.47, .22, .16), 5, .5, .3, .5, (.95, .74, .62)); o = netz("Fress", U, F, mf); an(o); r = np.random.default_rng(6); N = 48; rahmen = 4.1; R3 = [(r.normal(size=(3, 3)) * 1.9, r.uniform(0, 6.28, 3), r.integers(1, 3, 3)) for _ in range(3)]
    AR = [(z, r.uniform(.4, 1), r.uniform(0, 6.28), r.uniform(.30, .48)) for z in punkte(9, .3)]; FI = [(z, r.uniform(.22, .60), r.uniform(0, 6.28), np.clip(r.normal(size=3), -1, 1), r.uniform(.011, .017)) for z in punkte(95, .22)]; zo = zotten(U, 900, .030, 5); ST = [None]
    def form(U, w):
        q = .94 + .05 * welle(U, 3, 5, 1.4)
        for z, h, p, b in AR: d = np.arccos(np.clip(U @ z, -1, 1)); q = q + (.40 + .13 * math.sin(w + p)) * h * np.exp(-(d / b) ** 2)
        for k, (M_, p, n) in enumerate(R3):                 # krause Falten: schmale Kämme eines verbogenen Musters
            x = U @ M_[0] * (1.5 + k * .5) + 1.1 * np.sin(U @ M_[1] * 1.6 + p[1] + .35 * np.sin(w * n[0] + p[0])) + .5 * np.sin(U @ M_[2] * 3.2 + p[2]); stark = np.clip(.5 + .9 * np.sin(U @ M_[2] * 1.3 + p[0]), 0, 1); q = q + (.17 - .03 * k) * stark * np.exp(-(np.sin(x * 1.5) / .20) ** 2)
        return q
    def setze(f):
        w = f / N * 2 * math.pi; V = U * (form(U, w) + .035 * zo)[:, None] * [1.12, .95, 1]; o.data.vertices.foreach_set("co", V.astype("f").ravel()); o.data.update()
        if ST[0]: bpy.data.objects.remove(ST[0])
        T = []
        for z, l, p, kr, d in FI: t = np.linspace(-.1, 1, 190)[:, None]; b = kr - z * (kr @ z); q = z * form(z[None], w)[0] * .97 + z * t * l + b * .30 * np.maximum(t, 0) ** 2 * l * 2 * (1 + .6 * math.sin(w + p)) + np.cross(z, kr) * .03 * np.sin(t * 5 + w + p) * np.maximum(t, 0); T.append(np.concatenate([q * [1.12, .95, 1], d * (1.5 - .75 * np.clip(t, 0, 1) + 1.6 * np.exp(-np.maximum(t + .1, 0) * 9))], 1))
        ST[0] = kugelhaufen("Fort", np.concatenate(T), mf); an(ST[0]); wurzel.rotation_euler = (.12 * math.sin(w), .15 * math.cos(w), .06 * math.sin(w))
elif FIG == "rot":
    U, F = kugel(6); q = np.sqrt(U[:, 0] ** 2 + U[:, 1] ** 2); V = np.stack([U[:, 0], U[:, 1], np.sign(U[:, 2]) * np.sqrt(np.clip(1 - q ** 2, 0, 1)) * (.81 + 7.83 * q ** 2 - 4.39 * q ** 4) * .5 / 3.91], 1) * (1 + .04 * welle(U, 2, 5))[:, None]; an(netz("Rot", V, F, mat("Rot", (.42, .035, .022), (.55, .06, .035), 4, .42, .35, .25, (1, .6, .5), .2, .02))); rahmen = 2.35
elif FIG == "virus":                                        # Kugel mit Stacheln: zwei Sorten Eiweiß, für die Größe am Bildschirm vergrößert
    U, F = kugel(6); an(netz("Huelle", U * (.76 * (1 + .03 * welle(U, 3, 6, 2)))[:, None], F, mat("Huelle", (.36, .23, .07), (.56, .40, .16), 8, .55, .3, .3))); T = [[], []]
    for j, z in enumerate(punkte(74, .05)):
        M_ = basis(z, rng.uniform(0, 6.28))
        if j % 3: p = np.array([(0, 0, .80, .028), (0, 0, .85, .028), (.045, .02, .925, .058), (-.045, .02, .925, .058), (0, -.045, .93, .058), (0, .03, .975, .045)])
        else: p = np.array([(0, 0, .79, .036), (0, 0, .84, .044), (.02, 0, .89, .050), (-.02, 0, .90, .046)])
        T[0 if j % 3 else 1].append(np.concatenate([p[:, :3] @ M_, p[:, 3:]], 1))
    an(kugelhaufen("H", np.concatenate(T[0]), mat("H", (.38, .03, .012), (.52, .06, .025), 9, .45, .15, .15)), kugelhaufen("F", np.concatenate(T[1]), mat("F", (.62, .20, .02), (.75, .30, .04), 9, .45, .15, .15))); rahmen = 2.15
elif FIG == "anti": an(kugelhaufen("A", ypsilon(1., 1, .062), mat("A", (.015, .08, .30), (.04, .16, .44), 6, .42, .2, .3, (.8, .9, 1), .3, .03))); rahmen = 2.4; N = 24
elif FIG == "grund":                                        # Innenwand eines Blutgefäßes: flache Zellen mit gewölbtem Kern
    x, y = np.meshgrid(np.linspace(-3.6, 3.6, 1100), np.linspace(-2.6, 2.6, 800), indexing="ij"); q = rng.uniform((-3.9, -2.9), (3.9, 2.9), (400, 2)); g = []
    for p in q:
        if all(((p[0] - o[0]) / 1.15) ** 2 + ((p[1] - o[1]) / .5) ** 2 > 1 for o in g): g.append(p)
    g = np.array(g); wx = x + .12 * np.sin(y * 4 + x) + .05 * np.sin(y * 11); wy = y + .07 * np.sin(x * 3.1) + .04 * np.sin(x * 9 + y * 3); d, i = cKDTree(g * [1, 2.3]).query(np.stack([wx.ravel(), wy.ravel() * 2.3], 1), 2); d = d.reshape(*x.shape, 2); m = g[i[:, 0]].reshape(*x.shape, 2); rand = np.exp(-((d[..., 1] - d[..., 0]) / .07) ** 2); kern = np.exp(-(((wx - m[..., 0]) / .23) ** 2 + ((wy - m[..., 1]) / .12) ** 2) ** 1.5)
    z = .13 * kern - .055 * rand + .02 * np.sin(x * 7 + 3 * np.sin(y * 5)) - .9; a, b = x.shape; j = np.arange(a * b).reshape(a, b); netz("Wand", np.stack([x, y, z], -1).reshape(-1, 3), np.stack([j[:-1, :-1], j[1:, :-1], j[1:, 1:], j[:-1, 1:]], -1).reshape(-1, 4), mat("Wand", (.52, .27, .20), (.70, .43, .32), 2.4, .6, .3, .1, (1, .9, .8), .5, .03)); rahmen = 5.4; N = 1
wo = bpy.data.worlds.new("W"); sc.world = wo; wo.use_nodes = True; bg = wo.node_tree.nodes.get("Background") or wo.node_tree.nodes.new("ShaderNodeBackground"); bg.inputs[0].default_value = (.95, .93, .90, 1); bg.inputs[1].default_value = .30
if not [n for n in wo.node_tree.nodes if n.type == "OUTPUT_WORLD"]: wo.node_tree.links.new(bg.outputs[0], wo.node_tree.nodes.new("ShaderNodeOutputWorld").inputs[0])
def licht(p, g, e, f): d = bpy.data.lights.new("L", "AREA"); d.size = g; d.energy = e; d.color = f; o = bpy.data.objects.new("L", d); sc.collection.objects.link(o); o.location = p; o.rotation_euler = (-Vector(p)).to_track_quat("-Z", "Y").to_euler()
licht((-4.5, 5.5, 6), 2., 640, (1, .97, .92)); licht((6, -4, 2), 5, 120, (.86, .92, 1))
ca = bpy.data.cameras.new("K"); k = bpy.data.objects.new("K", ca); sc.collection.objects.link(k); sc.camera = k; k.location = (0, 0, 12); ca.type = "ORTHO"; ca.ortho_scale = rahmen
sc.render.engine = "CYCLES"; c = sc.cycles; c.device = "CPU"; c.samples = 40; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.use_denoising = True; c.max_bounces = 4; sc.render.use_persistent_data = True; sc.render.film_transparent = True; sc.render.threads_mode = "FIXED"; sc.render.threads = int(os.environ.get("KERNE", "2"))
sc.render.resolution_x = PX; sc.render.resolution_y = PX if FIG not in ("teilung", "grund") else PX * 5 // 8; sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; sc.view_settings.exposure = .1; sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"
KI = {"rot": .95, "anti": .35, "virus": .4}.get(FIG, .45)
for f in range(A, min(B, N), S):
    if setze: setze(f)
    elif FIG != "grund":                                    # Drehung um eine schräge Achse, nach N Bildern wieder am Anfang
        from mathutils import Quaternion
        wurzel.rotation_mode = "QUATERNION"; wurzel.rotation_quaternion = Quaternion(Vector((math.sin(KI), math.cos(KI), .35)).normalized(), 2 * math.pi * f / N) @ Quaternion((1, 0, 0), .5)
    sc.render.filepath = "%s/%s-%02d.png" % (ORT, FIG, f); bpy.ops.render.render(write_still=True)
