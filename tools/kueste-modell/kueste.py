#!/usr/bin/env python3
"""Rendert die vier Küsten für werkzeuge/meeresspiegel/ (Blender als Python-Paket bpy).

Aufruf: python3 kueste.py <delta|steil|polder|atoll|klima> <Ordner mit Poly-Haven-Texturen> <Ausgabeordner> [Breite] [Samples] [Deichhöhe in m]
Umgebung: DREH dreht den Himmel (Grad), HELL Belichtung, NUR=0.24:0.46 rechnet nur einen Streifen der Breite.
Je Lauf rund 5 GB Speicher und 1 bis 4 Minuten, höchstens zwei gleichzeitig.
Ausgabe je Küste: <name>.png (Bild ohne Wasser, durchsichtiger Hintergrund) und <name>-h.npy (Höhe in m je Bildpunkt).
Pflanzen und Felsen sind 3D-Modelle von Poly Haven (CC0), das Licht kommt aus einem Himmelsfoto (HDRI). Ordner der Modelle: PHM.
Das Wasser malt die Seite selbst: Ein Bildpunkt liegt unter Wasser, wenn seine Höhe unter dem Wasserstand liegt.

Maßstab: 1 Einheit = 100 Zeichenpunkte der Seite, 1 m Höhe = 0,086 Einheiten (stark überhöht).
Kamera: ohne Fluchtpunkt, genau von vorn, 28 Grad geneigt. Bildhöhe v = z * cos(28) + y * sin(28).
"""
import sys, math, pathlib, numpy as np
from PIL import Image
from scipy import ndimage
import bpy

name, PH, AUS = sys.argv[1], pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3])
BREITE = int(sys.argv[4]) if len(sys.argv) > 4 else 1600
SAMPLES = int(sys.argv[5]) if len(sys.argv) > 5 else 48
DEICH = float(sys.argv[6]) if len(sys.argv) > 6 else 6.0
WEISS = name == "klima" and DEICH == 1  # Landschaft für werkzeuge/energiebilanz: 0 grün, 1 verschneit
import os; DREH, HELL = float(os.environ.get("DREH", 80)), float(os.environ.get("HELL", .3))
PHM = PH.parent/"phm"
M, TIEFE, WINKEL = .086, 2.7, math.radians(28)
rng = np.random.default_rng(7)

PROFIL = {"delta": [[0, -12], [150, -6], [260, 0], [900, 9]],
          "steil": [[0, -12], [250, -2], [306, 0], [314, 1.6], [350, 2.4], [374, 23], [420, 26], [900, 32]],
          "polder": [[0, -12], [200, -3], [270, 0], [300, DEICH], [330, DEICH], [360, -3], [420, -3], [500, -2.5], [900, -1.5]],
          "klima": [[0, -5], [230, -1.5], [290, 0], [420, 1.6], [900, 4]],
          "atoll": [[0, -20], [250, -4], [330, .4], [360, 1.4], [540, 1.6], [570, .4], [650, -4], [900, -20]]}[name]
HAUS = {"delta": [(320, .95), (420, 1.75), (520, .75), (640, 1.65), (760, .95)],
        "steil": [(332, .95), (402, 1.75), (430, .75), (490, 1.75), (560, .85)],
        "polder": [(420, .95), (500, 1.8), (580, .8), (660, 1.75), (760, .95)],
        "klima": [(400, .8), (490, 1.25), (590, .7)],
        "atoll": [(380, .42), (430, 1.0), (480, .45), (520, .85)]}[name]
BODEN = {"atoll": -22, "klima": -6.5}.get(name, -13.5)
VMIN = {"atoll": -1.80, "klima": -.5}.get(name, -1.12)
VMAX = {"delta": 2.75, "steil": 4.25, "polder": 2.65, "atoll": 1.95, "klima": 3.0}[name]
px, ph = np.array(PROFIL, float).T
profil = lambda x: np.interp(x, px, ph)

def rausch(form, sigma, saat=0):
    a = ndimage.gaussian_filter(np.random.default_rng(saat).standard_normal(form), sigma, mode="wrap")
    return a/a.std()

# ---------- Gelände ----------
NX, NY = 901, 271
X, Y = np.meshgrid(np.arange(NX, dtype=float), np.arange(NY, dtype=float))  # Zeichenpunkte
if name == "atoll":
    d = np.hypot(X-450, Y*.95)
    H = np.where(X < 450, profil(np.clip(450-d, 0, 900)), profil(np.clip(450+d, 0, 900)))
    H = np.where(Y < 1, profil(X), H)
else:
    welle = ndimage.gaussian_filter(np.random.default_rng(3).standard_normal(NY), 26); welle = welle/np.abs(welle).max()
    welle = (welle-welle[0])*np.clip(Y[:, 0]/60, 0, 1)
    ufer = np.exp(-((X-(300 if name != "polder" else 240))/150)**2)
    H = profil(X+welle[:, None]*{"delta": 34, "steil": 22, "polder": 10, "klima": 30}[name]*ufer)
if name == "klima":  # Gebirge hinten rechts
    berg = sum(h*np.clip(1-np.hypot((X-x)/b, (Y-y)/(b*.62)), 0, 1)**1.15 for x, y, h, b in ((725, 212, 17, 215), (600, 238, 8, 135), (872, 200, 14, 170), (800, 150, 5, 130)))
    H += berg*(1+rausch((NY, NX), 8, 5)*.05+rausch((NY, NX), 20, 6)*.16+rausch((NY, NX), 4, 8)*.015)
land = np.clip((H-.4)/1.5, 0, 1)
fein = rausch((NY, NX), 9, 1)*.12+rausch((NY, NX), 28, 2)*.2
if name == "steil":
    H += np.clip(H-2, 0, 6)/6*(rausch((NY, NX), 5, 5)*.25+rausch((NY, NX), 14, 6)*.45)*np.clip((30-H)/8, .25, 1)
vorn = np.clip(Y/12, 0, 1)
H += np.where(H > 0, fein*land, rausch((NY, NX), 12, 4)*.18)*vorn*(.4 if name in ("atoll", "polder") else 1)

fluss = np.zeros_like(H)
if name == "delta":
    for (y0, a, l, p, w) in ((135, 34, 95, .4, 11), (228, 18, 80, 2.2, 6)):
        mitte = y0+a*np.sin(X/l+p)*np.clip((X-200)/250, .2, 1)
        b = w*(1+np.clip((420-X)/170, 0, 1.2))
        fluss = np.maximum(fluss, np.clip(1.6-np.abs(Y-mitte)/b, 0, 1))
    fluss *= np.clip((X-215)/40, 0, 1)
    H = np.where(H > 0, np.maximum(H-1.0*fluss, np.minimum(H, -.35+.0*H)), H)
graben = np.zeros_like(H)
if name == "polder":
    for gx in (395, 540, 715, 850): graben = np.maximum(graben, np.clip(1.5-np.abs(X-gx)/3.2, 0, 1))
    for gy in (128, 236): graben = np.maximum(graben, np.clip(1.5-np.abs(Y-gy)/3.2, 0, 1)*(X > 392))
    H -= .55*graben*vorn
hof = np.zeros_like(H)
for hx, hy in HAUS:
    m = np.clip(1.7-np.maximum(np.abs(X-hx)/30, np.abs(Y-hy*100)/26), 0, 1)
    if name == "steil" and hx < 370: m = np.clip(3-2*np.maximum(np.abs(X-hx-2)/22, np.abs(Y-hy*100)/24), 0, 1)
    m = m*m*(3-2*m); H = H*(1-m)+profil(hx)*m; hof = np.maximum(hof, m)
hoehe = lambda x, y: float(ndimage.map_coordinates(H, [[y*100], [x*100]], order=1, mode="nearest")[0])
boden = lambda x, y: hoehe(x, y)*M  # in Einheiten der Szene

# ---------- Farben ----------
def tex(n, kachel, form):
    """Struktur einer Textur als Faktor um 1 (Farbe geben wir selbst vor)."""
    a = np.asarray(Image.open(PH/f"{n}.jpg").convert("L").resize((kachel, kachel)), float); a /= ndimage.gaussian_filter(a, kachel/8, mode="wrap")
    return np.tile(a, (form[0]//kachel+1, form[1]//kachel+1))[:form[0], :form[1]][..., None]
def f(s): return np.array([int(s[i:i+2], 16) for i in (1, 3, 5)], float)/255
def mix(a, b, m): return a*(1-m[..., None])+b*m[..., None]
R = 2.5; form = (int(NY*R), int(NX*R))
hoch = lambda a: ndimage.zoom(a, (form[0]/a.shape[0], form[1]/a.shape[1]), order=1)
Hh, Fh, Gh, Ho = hoch(H), hoch(fluss), hoch(graben), hoch(hof)
xx, yy = np.meshgrid(np.linspace(0, 900, form[1]), np.linspace(0, 270, form[0]))
n1, n2, n3 = rausch(form, 14, 11), rausch(form, 50, 12), rausch(form, 3, 13)
gras = mix(f("#75874A")*np.ones(form+(3,)), f("#9AA05E"), np.clip(.5+n1*.22+n2*.2, 0, 1))
gras = mix(gras, f("#5C7038"), np.clip(n3*.18+.1, 0, .5))*tex("sparse_grass", 300, form)**.7
sand = f("#DCC795")*tex("coast_sand_01", 260, form)**.8*(1+n1[..., None]*.02)
nass = f("#B49C6C")*tex("damp_sand", 260, form)
grund = mix(f("#CDBB8C")*np.ones(form+(3,)), f("#8E8B66"), np.clip(-Hh/9, 0, 1))*tex("aerial_beach_01", 420, form)**.6
farbe = gras.copy(); feld = np.zeros(form, bool); frucht = np.zeros(form, int)
def acker(maske, f1, f2, reihen, winkel=0):
    global farbe, feld
    feld |= maske; frucht[maske] = {"#CDB56A": 1, "#D3BC74": 1, "#6C8445": 2, "#788F4C": 2, "#C64B57": 3, "#E3B93A": 4}.get(f1, 0)
    s = .5+.5*np.sin((xx*math.cos(winkel)+yy*math.sin(winkel))*2*math.pi/reihen)
    t = mix(f(f1)*np.ones(form+(3,)), f(f2), s)*(1+n3[..., None]*.05)*tex("farm_soil", 220, form)**.4
    k = ndimage.gaussian_filter(maske.astype(float), 1.2); farbe = mix(farbe, t, k)
box = lambda a, b, c, d: (xx > a) & (xx < b) & (yy > c) & (yy < d)
if name == "delta":
    frei = Fh < .02
    acker(box(560, 700, 6, 66) & frei, "#CDB56A", "#B39A55", 7); acker(box(708, 893, 8, 60) & frei, "#6C8445", "#89A05C", 9)
    acker(box(455, 545, 105, 128) & frei, "#7C654B", "#927A5D", 6); acker(box(690, 893, 178, 206) & frei, "#D3BC74", "#BBA35C", 6)
    acker(box(380, 480, 8, 52) & frei, "#788F4C", "#8CA25D", 8); acker(box(810, 893, 70, 118) & frei, "#7C654B", "#927A5D", 7)
    acker(box(480, 600, 185, 215) & frei, "#6C8445", "#89A05C", 8)
if name == "polder":
    acker(box(400, 535, 5, 60), "#6C8445", "#89A05C", 8); acker(box(600, 708, 135, 160), "#CDB56A", "#B39A55", 6)
    acker(box(546, 640, 175, 230), "#C64B57", "#6F9136", 10); acker(box(640, 710, 175, 230), "#E3B93A", "#6F9136", 10)
    acker(box(722, 845, 8, 58), "#7C654B", "#927A5D", 7); acker(box(722, 845, 135, 230), "#D3BC74", "#BBA35C", 6)
    acker(box(400, 534, 134, 150), "#D3BC74", "#BBA35C", 6)
if name == "steil":
    acker(box(640, 780, 8, 90), "#CDB56A", "#B39A55", 7); acker(box(790, 893, 8, 120), "#6C8445", "#89A05C", 9)
    acker(box(600, 760, 130, 250), "#7C654B", "#927A5D", 8)
if name == "klima":
    acker(box(520, 640, 6, 48), "#CDB56A", "#B39A55", 7); acker(box(655, 780, 6, 44), "#6C8445", "#89A05C", 9); acker(box(790, 893, 6, 40), "#7C654B", "#927A5D", 6)
grenze = {"klima": .9, "delta": 1.0, "steil": 2.0, "polder": 1.6, "atoll": .95}[name]
s = np.clip((grenze+.35*n1*.6+.2*n3*.4-Hh)/.35, 0, 1)
if name == "polder": s = s*(xx < 300)
farbe = mix(farbe, sand, s)
farbe = mix(farbe, nass, np.clip((.35-Hh)/.3, 0, 1)*((xx < 330) | (name != "polder")))
farbe = mix(farbe, grund, np.clip((-.1-Hh)/.5, 0, 1)*((xx < 320) | (name != "polder")))
farbe = mix(farbe, f("#3E5E62")*np.ones(form+(3,)), np.clip((Fh-.35)/.2, 0, 1)*(Hh > -.6))
farbe = mix(farbe, f("#34504F")*np.ones(form+(3,)), np.clip((Gh-.45)/.2, 0, 1))
if name != "atoll":  # Weg zu den Häusern
    wy = {"klima": 100, "delta": 122, "steil": 125, "polder": 116}[name]+(8*np.sin(xx/60) if name != "polder" else 0)
    weg = np.clip(1.6-np.abs(yy-wy)/3.2, 0, 1)*(xx > {"klima": 345, "delta": 330, "steil": 385, "polder": 372}[name])
    for hx, hy in HAUS: weg = np.maximum(weg, np.clip(1.5-np.abs(xx-hx-6)/2.2, 0, 1)*(np.abs(yy-(hy*100+wy)/2) < abs(hy*100-wy)/2))
    farbe = mix(farbe, f("#B9AF9A")*tex("coral_mud_01", 150, form)**.4, np.clip(weg, 0, 1)*(Fh < .3))

if WEISS: farbe = mix(farbe, f("#D9E3EC")*(1+n1[..., None]*.02)*tex("coast_sand_01", 300, form)**.25, np.clip((Hh+.25)/.3, 0, 1)*(1-.12*feld))
# Schnittfläche vorn: Schichten folgen dem Gelände
FZ = 420; tz = np.linspace(BODEN, 34, FZ*3); fx = np.linspace(0, 900, form[1])
ob = np.interp(fx, np.arange(NX), H[0]); T = ob[None, :]-tz[:, None]
stoer = ndimage.zoom(rausch((60, 200), 3, 21), (len(tz)/60, len(fx)/200), order=1)[:len(tz), :len(fx)]*.35
schn = np.ones(T.shape+(3,))
if name == "steil":
    lagen = [(0, "#4B3A26"), (.9, "#8C6B45"), (2.2, "#B49B74"), (6, "#A08763"), (9.5, "#BFA983"), (14, "#8F7757"), (19, "#AD9570"), (25, "#7D6A51"), (32, "#95805F")]
elif name == "atoll":
    lagen = [(0, "#DCC795"), (1.6, "#D3C6A4"), (4, "#C9BFA6"), (8, "#B7AE99"), (13, "#A59C8A")]
else:
    lagen = [(0, "#4B3A26"), (.9, "#7C6040"), (2.4, "#C0A468"), (5, "#9A8B70"), (7.5, "#B8995F"), (11, "#80735F"), (16, "#A48C5E")]
ruhig = {"steil": 26-fx*0+(fx-900)*.006, "polder": np.full(len(fx), 0.)-fx*.0022, "atoll": ob, "delta": ob*.55+1, "klima": ob*.4+1}[name]  # tiefe Schichten liegen ruhiger als die Oberfläche
Tr = ruhig[None, :]-tz[:, None]
STRUKTUR = ["farm_soil", "dry_mud_field_001", "dense_sand", "sandy_gravel_02", "sand_03", "excavated_soil_wall", "sandy_gravel_02"] if name not in ("steil", "atoll") else ["farm_soil", "rock_face", "cliff_side", "rock_face_03", "cliff_side", "rock_face", "rock_face_03", "cliff_side", "rock_face"] if name == "steil" else ["dense_sand", "sandy_gravel_02", "coral_mud_01", "sandy_gravel_02", "coral_mud_01"]
for (t0, c), st in zip(lagen, STRUKTUR):
    tief = T if t0 < 2.3 or name == "atoll" else np.minimum(Tr, T*3)
    schn = mix(schn, (f(c)*.8+f(c).mean()*.2)*tex(st, 380 if name != "steil" else 620, T.shape)**1.1, np.clip((tief+stoer*min(1, t0/2)-t0)/.12, 0, 1))
if name in ("delta", "polder", "steil"):  # Meeresboden und Strand ohne Mutterboden
    schn = np.where((T < 1.2)[..., None] & ((ob < 1.1) & (fx < 335))[None, :, None], f("#C9B27C"), schn)
if name == "polder": schn = mix(schn, f("#8A7052")*tex("excavated_soil_wall", 380, T.shape), (((tz[:, None] > -.8) & (fx[None] > 268) & (fx[None] < 362) & (T > .7))).astype(float))
schn *= (1+.05*ndimage.zoom(rausch((60, 200), 6, 22), (len(tz)/60, len(fx)/200), order=1)[:len(tz), :len(fx)])[..., None]

# ---------- Szene ----------
bpy.ops.wm.read_factory_settings(use_empty=True)
sz = bpy.context.scene
def bild(a, n):
    a = np.clip(a, 0, 1); im = bpy.data.images.new(n, a.shape[1], a.shape[0], alpha=False)
    im.pixels.foreach_set(np.dstack([a, np.ones(a.shape[:2])]).astype(np.float32).ravel()); im.pack(); return im
def datei(n): return bpy.data.images.load(str(PH/f"{n}.jpg"))
def stoff(n, im=None, farbton=None, rau=.9, box=None, uv=True, beidseitig=False):
    m = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; b = next(x for x in t.nodes if x.type == "BSDF_PRINCIPLED")
    b.inputs["Roughness"].default_value = rau
    if farbton: b.inputs["Base Color"].default_value = (*[c**2.2 for c in f(farbton)], 1)
    if im:
        k = t.nodes.new("ShaderNodeTexImage"); k.image = im
        if box:
            c = t.nodes.new("ShaderNodeTexCoord"); mp = t.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (box,)*3
            k.projection = "BOX"; k.projection_blend = .2; t.links.new(c.outputs["Object"], mp.inputs[0]); t.links.new(mp.outputs[0], k.inputs[0])
        t.links.new(k.outputs[0], b.inputs["Base Color"])
    return m
def rauheit(m, staerke, weite=.02):
    """Leitet aus der Helligkeit der Farbe feine Unebenheiten ab."""
    t = m.node_tree; b = next(x for x in t.nodes if x.type == "BSDF_PRINCIPLED"); q = b.inputs["Base Color"].links[0].from_socket
    w = t.nodes.new("ShaderNodeRGBToBW"); u = t.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = staerke; u.inputs["Distance"].default_value = weite
    t.links.new(q, w.inputs[0]); t.links.new(w.outputs[0], u.inputs["Height"]); t.links.new(u.outputs[0], b.inputs["Normal"])
def netz(n, v, fl, mat, uv=None, glatt=False):
    me = bpy.data.meshes.new(n); me.from_pydata([], [], []) if False else None
    v = np.asarray(v, np.float32); fl = np.asarray(fl, np.int32); k = fl.shape[1]
    me.vertices.add(len(v)); me.vertices.foreach_set("co", v.ravel()); me.loops.add(fl.size); me.loops.foreach_set("vertex_index", fl.ravel())
    me.polygons.add(len(fl)); me.polygons.foreach_set("loop_start", np.arange(0, fl.size, k)); me.update(calc_edges=True)
    if uv is not None: me.uv_layers.new(name="uv").data.foreach_set("uv", np.asarray(uv, np.float32)[fl.ravel()].ravel())
    if glatt: me.polygons.foreach_set("use_smooth", np.ones(len(fl), bool))
    for q in (mat if isinstance(mat, list) else [mat]): me.materials.append(q)
    o = bpy.data.objects.new(n, me); sz.collection.objects.link(o); return o
def gitter(ny, nx):
    i = np.arange(ny*nx).reshape(ny, nx); return np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4)

ober = stoff("oben", bild(farbe, "oben"), rau=.95)
t = ober.node_tree; b = next(x for x in t.nodes if x.type == "BSDF_PRINCIPLED"); alt = b.inputs["Base Color"].links[0].from_socket  # Steilwand: Fels
if name in ("steil", "klima"):
    fels = stoff("fels", datei("marble_cliff_01"), box=.55); k = t.nodes.new("ShaderNodeTexImage"); k.image = datei("cliff_side"); k.projection = "BOX"; k.projection_blend = .3
    c = t.nodes.new("ShaderNodeTexCoord"); mp = t.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (.7, .7, .7)
    t.links.new(c.outputs["Object"], mp.inputs[0]); t.links.new(mp.outputs[0], k.inputs[0])
    hs = t.nodes.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = .55 if name == "steil" else .2; hs.inputs["Value"].default_value = 1.9; t.links.new(k.outputs[0], hs.inputs["Color"])
    g = t.nodes.new("ShaderNodeNewGeometry"); sp = t.nodes.new("ShaderNodeSeparateXYZ"); t.links.new(g.outputs["Normal"], sp.inputs[0])
    r = t.nodes.new("ShaderNodeMapRange"); r.inputs["From Min"].default_value = .72 if not WEISS else .36; r.inputs["From Max"].default_value = .5 if not WEISS else .22; t.links.new(sp.outputs["Z"], r.inputs["Value"])
    mx = t.nodes.new("ShaderNodeMixRGB"); t.links.new(r.outputs[0], mx.inputs[0]); t.links.new(alt, mx.inputs[1]); t.links.new(hs.outputs[0], mx.inputs[2]); t.links.new(mx.outputs[0], b.inputs["Base Color"])
rauheit(ober, .5)
blank = np.maximum(np.clip((Fh-.35)/.2, 0, 1)*(Hh > -.6), np.clip((Gh-.45)/.2, 0, 1)); feucht = np.clip((.5-Hh)/.5, 0, 1)*((xx < 330) | (name != "polder"))
ri = bild(np.repeat((.95-.45*feucht)[..., None]*(1-blank[..., None])+.06*blank[..., None], 3, -1), "rau"); ri.colorspace_settings.name = "Non-Color"
t = ober.node_tree; b = next(x for x in t.nodes if x.type == "BSDF_PRINCIPLED"); k = t.nodes.new("ShaderNodeTexImage"); k.image = ri; t.links.new(k.outputs[0], b.inputs["Roughness"])
V = np.stack([X/100, Y/100, H*M], -1).reshape(-1, 3)
netz("gelaende", V, gitter(NY, NX), ober, np.stack([X/900, Y/270], -1).reshape(-1, 2), True)
xs = np.arange(NX); zs = H[0]
def saeule(xw, yw, hw, m, u):
    v = np.vstack([np.stack([xw, yw, np.full(len(xw), BODEN*M)], -1), np.stack([xw, yw, hw*M], -1)]); q = len(xw); i = np.arange(q-1)
    w = np.vstack([np.stack([u, np.zeros(q)], -1), np.stack([u, (hw-BODEN)/(34-BODEN)], -1)]); netz("schnitt", v, np.stack([i, i+1, i+1+q, i+q], -1), m, w)
schnitt = stoff("schnitt", bild(schn, "schnitt"), rau=.95)
rauheit(schnitt, .8, .03)
saeule(xs/100, np.zeros(NX), zs, schnitt, xs/900); ys = np.arange(NY)
saeule(np.full(NY, 9.0), ys/100, H[:, -1], schnitt, np.full(NY, .999)); saeule(np.zeros(NY), ys/100, H[:, 0], schnitt, np.full(NY, .001)); saeule(xs/100, np.full(NX, 2.7), H[-1], schnitt, xs/900)

# Häuser
S = {k: stoff(k, datei(n), box=b) for k, n, b in (("putz", "white_plaster_02", 2.2), ("ziegel", "brick_wall_02", 5.5), ("schilf", "thatch_roof_angled", 3))}
def heller(m, v, s=1):
    t = m.node_tree; b = next(x for x in t.nodes if x.type == "BSDF_PRINCIPLED"); q = b.inputs["Base Color"].links[0].from_socket
    h = t.nodes.new("ShaderNodeHueSaturation"); h.inputs["Value"].default_value = v; h.inputs["Saturation"].default_value = s; t.links.new(q, h.inputs["Color"]); t.links.new(h.outputs[0], b.inputs["Base Color"])
heller(S["putz"], 2.0); heller(S["schilf"], 2.1); S["rahmen"] = stoff("rahmen", farbton="#F4F1E8", rau=.6); S["glas"] = stoff("glas", farbton="#2B3A44", rau=.12); S["tuer"] = stoff("tuer", farbton="#2F5D50", rau=.5); S["holz"] = stoff("holz", farbton="#8A6B48", rau=.8)
for k, n in (("dachrot", "clay_roof_tiles_02"), ("dachgrau", "grey_roof_tiles_02")): S[k] = stoff(k, datei(n), rau=.7); heller(S[k], 1.0, .95)
if WEISS: S["dachrot"] = S["dachgrau"] = stoff("schnee", farbton="#EEF3F7")
for k in ("putz", "ziegel", "schilf", "dachrot", "dachgrau"):
    if k in S and not (WEISS and k[:4] == "dach"): rauheit(S[k], .7, .012)
def quader(x0, x1, y0, y1, z0, z1, m):
    v = [(x, y, z) for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)]
    return netz("q", v, [(0, 1, 5, 4), (1, 3, 7, 5), (3, 2, 6, 7), (2, 0, 4, 6), (4, 5, 7, 6), (0, 2, 3, 1)], m)
def haus(x, y, art):
    z = boden(x, y); b, t, w, d = .21, .15, .205, .16
    if art == "huette":
        z0 = z+.03
        for dx in (-.15, .15):
            for dy in (-.1, .1): quader(x+dx-.012, x+dx+.012, y+dy-.012, y+dy+.012, z-.03, z0, S["holz"])
        b, t, w, d = .18, .12, .13, .14; wand, dach = S["holz"], S["schilf"]
    else: z0, wand, dach = z-.02, S["ziegel" if art == "ziegel" else "putz"], S["dachgrau" if art == "grau" else "dachrot"]
    quader(x-b, x+b, y-t, y+t, z0, z0+w, wand)
    netz("giebel", [(x-b, y-t, z0+w), (x-b, y+t, z0+w), (x-b, y, z0+w+d), (x+b, y-t, z0+w), (x+b, y+t, z0+w), (x+b, y, z0+w+d)], [(0, 1, 2), (3, 5, 4)], wand)
    u, e = .035, .022
    for s in (-1, 1):
        fall = d/t*u
        v = np.array([(x-b-u, y+s*(t+u), z0+w-fall), (x+b+u, y+s*(t+u), z0+w-fall), (x+b+u, y, z0+w+d), (x-b-u, y, z0+w+d)]); o = v+[0, 0, e]
        netz("dach", np.vstack([o, v]), [(0, 1, 2, 3), (4, 5, 1, 0), (5, 6, 2, 1), (7, 4, 0, 3)], dach, np.array([(0, 0), (1.9, 0), (1.9, .85), (0, .85)]*2)*(1 if art != "grau" else .8))
    if art != "huette": quader(x+b*.45, x+b*.45+.05, y+.01, y+.06, z0+w+d*.5, z0+w+d+.07, S["ziegel"])
    yv = y-t
    tx = x-.02 if art != "huette" else x
    quader(tx-.032, tx+.032, yv-.008, yv, z0, z0+.115, S["tuer"])
    for wx in ((-.14, -.085, .075, .14) if art != "huette" else (-.11, .11)):
        zz = z0+.075; quader(x+wx-.028, x+wx+.028, yv-.006, yv, zz-.004, zz+.066, S["rahmen"]); quader(x+wx-.021, x+wx-.002, yv-.009, yv-.005, zz+.004, zz+.058, S["glas"]); quader(x+wx+.002, x+wx+.021, yv-.009, yv-.005, zz+.004, zz+.058, S["glas"])
arten = {"atoll": ["huette"]*4, "polder": ["ziegel", "rot", "ziegel", "grau", "rot"], "steil": ["grau", "rot", "ziegel", "rot", "grau"]}.get(name, ["rot", "ziegel", "grau", "rot", "ziegel"])
for (hx, hy), a in zip(HAUS, arten): haus(hx/100, hy, a)

# Pflanzen: Kronen aus vielen kleinen Blättern
def blaetter(p, gr, saat):
    r = np.random.default_rng(saat); n = len(p); a = r.normal(size=(n, 3)); a /= np.linalg.norm(a, axis=1)[:, None]; b = np.cross(a, r.normal(size=(n, 3))); b /= np.linalg.norm(b, axis=1)[:, None]
    g = (gr*r.uniform(.6, 1.3, n))[:, None]; v = np.stack([p-a*g, p+b*g*.6, p+a*g, p-b*g*.6], 1).reshape(-1, 3); return v, np.arange(4*n).reshape(-1, 4)
gruen = [stoff(f"laub{i}", farbton=c, rau=.75) for i, c in enumerate(("#4C6236", "#66793F", "#40552F", "#808A4A") if not WEISS else ("#D9E1E4", "#E9EFF2", "#A9B8B4", "#DDE5E8"))]
stamm = stoff("stamm", farbton="#5E4A35")
def rohr(p, r, m, k=7):
    p = np.asarray(p, float); w = np.linspace(0, 2*np.pi, k, endpoint=False); v = np.concatenate([q+np.stack([np.cos(w)*s, np.sin(w)*s, 0*w], -1) for q, s in zip(p, r)])
    fl = [(i*k+j, i*k+(j+1) % k, (i+1)*k+(j+1) % k, (i+1)*k+j) for i in range(len(p)-1) for j in range(k)]; return netz("rohr", v, fl, m, glatt=True)
def modell(n, objekt, hell=1.35, satt=1.0, ton=.5):
    """Lädt ein Poly-Haven-Modell, stellt es auf den Boden und macht es 1 Einheit hoch."""
    with bpy.data.libraries.load(str(PHM/n/f"{n}.blend"), link=False) as (q, z): z.objects = [o for o in q.objects if o == objekt]
    o = z.objects[0]; me = o.data; k = np.empty(len(me.vertices)*3, np.float32); me.vertices.foreach_get("co", k); k = k.reshape(-1, 3)
    k -= [np.median(k[:, 0]), np.median(k[:, 1]), k[:, 2].min()]; k /= k[:, 2].max(); me.vertices.foreach_set("co", k.ravel()); me.update()
    for m in me.materials:
        if not m or not m.node_tree or m.get("fertig"): continue
        m["fertig"] = 1; t = m.node_tree; e = next((x for x in t.nodes if x.type == "BSDF_PRINCIPLED"), None)
        if not e or not e.inputs["Base Color"].links: continue
        q = e.inputs["Base Color"].links[0].from_socket; h = t.nodes.new("ShaderNodeHueSaturation"); h.inputs["Value"].default_value = hell; h.inputs["Saturation"].default_value = satt; h.inputs["Hue"].default_value = ton; t.links.new(q, h.inputs["Color"]); q = h.outputs[0]
        if WEISS and "trunk" not in m.name and "boulder" not in m.name:
            mx = t.nodes.new("ShaderNodeMixRGB"); mx.inputs[0].default_value = .72; mx.inputs[2].default_value = (.78, .84, .9, 1); t.links.new(q, mx.inputs[1]); q = mx.outputs[0]
        t.links.new(q, e.inputs["Base Color"])
    return me
def setzen(me, x, y, g, w, z=0):
    o = bpy.data.objects.new("m", me); sz.collection.objects.link(o); o.location = (x, y, boden(x, y)+z); o.scale = (g,)*3; o.rotation_euler = (0, 0, w); return o
if name != "atoll": BAUM = [modell("island_tree_02", "island_tree_02_LOD0", 1.7, 1.15, .49), modell("tree_small_02", "tree_small_02_LOD1", 1.6, 1.05), modell("jacaranda_tree", "jacaranda_tree_LOD1", 1.7, 1.1)]
BUSCH = [modell("searsia_burchellii", f"searsia_burchellii_{q}_LOD0", 1.7, 1.15) for q in ("small", "medium")]
def baum(x, y, g, i):
    if name == "klima" and boden(x, y) > 6.5*M: return  # Baumgrenze
    setzen(BAUM[i*7 % 3], x, y, g*1.25, i*2.4, -.09*g if i*7 % 3 == 0 else -.01)
def busch(x, y, g, i):
    if name == "klima" and boden(x, y) > 9*M: return
    setzen(BUSCH[i % 2], x, y, g*2.6, i*1.7, -.005)
def palme(x, y, g, i):
    z = boden(x, y); r = np.random.default_rng(500+i); nx, ny = r.normal(size=2)*.13*g; s = np.linspace(0, 1, 8)
    pf = np.stack([x+nx*s**2, y+ny*s**2, z-.02+g*s], -1); rohr(pf, .022*g+.012*g*(1-s), stamm); k = pf[-1]; P, Fl = [], []
    for w in np.linspace(0, 2*np.pi, 17, endpoint=False)+r.uniform(0, .4):
        l = g*r.uniform(.45, .6); hub = r.uniform(.05, .3)
        for q in np.linspace(.08, 1, 46):
            c = k+np.array([math.cos(w)*l*q, math.sin(w)*l*q, l*(hub*q*2-.95*q*q)]); br = l*.22*math.sin(math.pi*min(1, q*.85+.12))
            for se in (-1, 1):
                a = np.array([-math.sin(w)*se*br+math.cos(w)*br*.5, math.cos(w)*se*br+math.sin(w)*br*.5, -br*.45]); t2 = np.array([math.cos(w), math.sin(w), 0])*l*.0095
                j = len(P); P += [c-t2, c+t2, c+a]; Fl.append((j, j+1, j+2))
    netz("wedel", P, Fl, gruen[i % 2])
frei = lambda x, y, a=34: all(max(abs(x-hx), abs(y-hy*100)*1.1) > a for hx, hy in HAUS)
def streuen(n, x0, x1, y0, y1, hmin, saat, f, a=34):
    r = np.random.default_rng(saat); k = i = 0
    while k < n and i < 4000:
        i += 1; x, y = r.uniform(x0, x1), r.uniform(y0, y1); ix, iy = int(min(y*R, form[0]-1)), int(min(x*R, form[1]-1))
        if hoehe(x/100, y/100) < hmin or not frei(x, y, a) or Fh[ix, iy] > .05 or Gh[ix, iy] > .05 or feld[ix, iy]: continue
        f(x/100, y/100, r, k); k += 1
if name == "atoll":
    streuen(8, 335, 565, 62, 125, 1.0, 1, lambda x, y, r, i: palme(x, y, r.uniform(.6, .8), i), 24); streuen(3, 345, 555, 10, 40, 1.0, 4, lambda x, y, r, i: palme(x, y, r.uniform(.5, .62), i+20), 26); streuen(26, 340, 560, 8, 120, 1.0, 2, lambda x, y, r, i: busch(x, y, r.uniform(.03, .06), i), 25)
else:
    x0, h0 = {"delta": (350, 1.4), "steil": (400, 18), "polder": (375, -9), "klima": (370, 1)}[name]
    streuen(9, x0, 890, 225, 262, h0, 1, lambda x, y, r, i: baum(x, y, r.uniform(.42, .6), i)); streuen(9, x0+20, 890, 66, 104, h0, 2, lambda x, y, r, i: baum(x, y, r.uniform(.3, .42), i+20))
    streuen(8, x0+20, 890, 128, 215, h0, 5, lambda x, y, r, i: baum(x, y, r.uniform(.34, .48), i+40))
    streuen(45, x0, 895, 8, 262, h0, 3, lambda x, y, r, i: busch(x, y, r.uniform(.03, .06), i))
if name == "klima": streuen(26, 430, 890, 20, 250, 2.2, 7, lambda x, y, r, i: baum(x, y, r.uniform(.22, .34), i+70) if boden(x, y) < 9*M else None, 26)
if name == "delta": streuen(60, 285, 400, 5, 262, .5, 9, lambda x, y, r, i: busch(x, y, r.uniform(.02, .04), i+60), 30)
# Gras: einzelne Halme
halme = [stoff(f"halm{i}", farbton=c, rau=.7) for i, c in enumerate(("#6B8540", "#8A9C52", "#A9A768"))]
if not WEISS and feld.any():  # Feldfrüchte: Halme in Reihen, Farbe vom Feld
    r = np.random.default_rng(6); n = 420000; gx, gy = r.uniform(2, 898, n), r.uniform(2, 268, n); ix, iy = (gy*R).astype(int).clip(0, form[0]-1), (gx*R).astype(int).clip(0, form[1]-1); ja = feld[ix, iy] & (r.uniform(size=n) < .75)
    gx, gy, ix, iy = gx[ja], gy[ja], ix[ja], iy[ja]; c = farbe[ix, iy]; fr = frucht[ix, iy]; bunt = c[:, 0] > c[:, 1]*1.1
    arten_f = {"weizen": (fr == 1, "#D8C68F", .05), "gruen": (fr == 2, "#8A9F5A", .03), "rot": ((fr == 3) & bunt, "#B8485A", .036), "gelb": ((fr == 4) & bunt, "#E6BE45", .036), "blatt": ((fr > 2) & ~bunt, "#6F8A4A", .026)}
    for ma, fa, ho in arten_f.values():
        q = np.where(ma)[0]
        if len(q) < 50: continue
        p = np.stack([gx[q]/100, gy[q]/100, Hh[ix[q], iy[q]]*M], -1); a = r.uniform(0, 6.28, len(q)); br = np.stack([np.cos(a), np.sin(a), 0*a], -1)*.0028; h = np.stack([r.normal(size=len(q))*.006, r.normal(size=len(q))*.006, ho*r.uniform(.7, 1.1, len(q))], -1)
        netz("korn", np.stack([p-br, p+br, p+h+br*.8, p+h-br*.8], 1).reshape(-1, 3), np.arange(4*len(q)).reshape(-1, 4), stoff("korn", farbton=fa, rau=.7))
r = np.random.default_rng(5); n = 260000; gx, gy = r.uniform(1, 899, n), r.uniform(1, 268, n); ix, iy = (gy*R).astype(int).clip(0, form[0]-1), (gx*R).astype(int).clip(0, form[1]-1); c = farbe[ix, iy]
ja = (c[:, 1] > c[:, 0]*1.02) & (c[:, 1] > c[:, 2]*1.25) & (Hh[ix, iy] > (-9 if name == "polder" else grenze)) & (Fh[ix, iy] < .1); gx, gy, zh = gx[ja]/100, gy[ja]/100, Hh[ix, iy][ja]*M; n = len(gx)
p = np.stack([gx, gy, zh], -1); a = r.uniform(0, 6.28, n); br = np.stack([np.cos(a), np.sin(a), 0*a], -1)*.0022; h = np.stack([r.normal(size=n)*.008, r.normal(size=n)*.008, r.uniform(.01, .034, n)], -1)
if n: 
    for i in range(3): w = slice(i, None, 3); m = len(p[w]); netz("gras", np.stack([p[w]-br[w], p[w]+br[w], p[w]+h[w]], 1).reshape(-1, 3), np.arange(3*m).reshape(-1, 3), halme[i])
if name in ("steil", "atoll", "delta", "klima"):
    FELS = [modell("namaqualand_boulder_03", "namaqualand_boulder_03_LOD1", 1.0, .5), modell("namaqualand_boulder_05", "namaqualand_boulder_05_LOD1", 1.0, .5), modell("namaqualand_boulders_01", "namaqualand_boulders_01_a_LOD1", 1.0, .5)]
    r = np.random.default_rng(12); n, x0, x1, g0, g1 = {"steil": (70, 255, 318, .02, .09), "delta": (16, 215, 262, .012, .035), "klima": (22, 240, 300, .015, .05), "atoll": (26, 270, 335, .012, .04)}[name]
    for i in range(n):
        x, y = r.uniform(x0, x1), r.uniform(8, 262)
        if name == "atoll":
            w = r.uniform(.15, math.pi-.15); q = r.uniform(112, 150); x, y = 450-q*math.cos(w), q*math.sin(w)/.95
        if y < 262: setzen(FELS[i % 3], x/100, y/100, r.uniform(g0, g1), r.uniform(0, 6), -.006)
if name in ("delta", "atoll", "polder", "klima") and not WEISS:  # Strandhafer
    HAFER = [modell("grass_medium_02", f"grass_medium_02_{q}", 1.5, .9, .48) for q in "cde"]; r = np.random.default_rng(13)
    for i in range(1500):
        x, y = r.uniform(255, 420) if name != "atoll" else r.uniform(330, 570), r.uniform(4, 264); h = hoehe(x/100, y/100)
        if grenze-.25 < h < grenze+(.9 if name != "polder" else 1.2) and x < (292 if name == "polder" else 900) and frei(x, y, 22): setzen(HAFER[i % 3], x/100, y/100, r.uniform(.03, .06), r.uniform(0, 6))
if name == "polder":  # Schafe auf dem Deich, Windräder dahinter
    wolle, kopf = stoff("wolle", farbton="#EFEADD"), stoff("kopf", farbton="#3A332C")
    def kugel(p, s, m):
        u, v = np.meshgrid(np.linspace(0, 2*np.pi, 13), np.linspace(0, np.pi, 8)); netz("kugel", np.stack([p[0]+s[0]*np.cos(u)*np.sin(v), p[1]+s[1]*np.sin(u)*np.sin(v), p[2]+s[2]*np.cos(v)], -1).reshape(-1, 3), gitter(8, 13), m, glatt=True)
    for sx, sy in ((316, 40), (309, 66), (321, 98), (313, 150), (318, 172), (308, 205)):
        z = boden(sx/100, sy/100); kugel((sx/100, sy/100, z+.034), (.034, .02, .021), wolle); kugel((sx/100-.036, sy/100, z+.044), (.012, .009, .012), kopf)
        for dx in (-.018, .018): quader(sx/100+dx-.003, sx/100+dx+.003, sy/100-.003, sy/100+.003, z, z+.02, kopf)
    weiss = stoff("mast", farbton="#F2F2EE", rau=.4)
    for k, (wx, wy, g) in enumerate(((6.9, 2.45, .95), (8.35, 2.5, .95), (5.45, 2.5, .95))):
        z = boden(wx, wy); rohr([(wx, wy, z), (wx, wy, z+g)], [.02, .011], weiss); quader(wx-.013, wx+.013, wy-.05, wy+.02, z+g-.01, z+g+.02, weiss)
        for j in range(3):
            w = k*.7+j*2*math.pi/3+.35; e, q = np.array([math.sin(w), 0, math.cos(w)]), np.array([math.cos(w), 0, -math.sin(w)]); o = np.array([wx, wy-.055, z+g+.005]); netz("blatt", [o-q*.006, o+q*.012, o+e*.17+q*.013, o+e*.46, o+e*.17-q*.003], [(0, 1, 2, 3, 4)], weiss)

# ---------- Licht, Kamera, Rechnen ----------
hoehe_v = VMAX-VMIN; sz.render.resolution_x = BREITE; sz.render.resolution_y = round(BREITE*hoehe_v/9)
k = bpy.data.cameras.new("k"); k.type = "ORTHO"; k.ortho_scale = 9; k.clip_end = 100; ko = bpy.data.objects.new("k", k); sz.collection.objects.link(ko); sz.camera = ko
vm = (VMAX+VMIN)/2; auf = np.array([0, math.sin(WINKEL), math.cos(WINKEL)]); hin = np.array([0, math.cos(WINKEL), -math.sin(WINKEL)])
ko.location = np.array([4.5, 0, 0])+auf*vm-hin*20; ko.rotation_euler = (math.pi/2-WINKEL, 0, 0)
w = bpy.data.worlds.new("w"); sz.world = w; w.use_nodes = True; t = w.node_tree; hg = next(x for x in t.nodes if x.type == "BACKGROUND"); e = t.nodes.new("ShaderNodeTexEnvironment"); e.image = bpy.data.images.load(str(PH/"kloofendal_38d_partly_cloudy_puresky_4k.hdr"))
c = t.nodes.new("ShaderNodeTexCoord"); mp = t.nodes.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value = (0, 0, math.radians(DREH)); t.links.new(c.outputs["Generated"], mp.inputs[0]); t.links.new(mp.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], hg.inputs[0]); hg.inputs[1].default_value = 1.0
sz.render.engine = "CYCLES"; cy = sz.cycles; cy.device = "CPU"; cy.samples = SAMPLES; cy.use_denoising = True; cy.max_bounces = 4; sz.render.film_transparent = True
sz.view_settings.view_transform = "AgX"; sz.view_settings.look = "AgX - Medium High Contrast"; sz.view_settings.exposure = HELL; sz.render.image_settings.file_format = "PNG"; sz.render.image_settings.color_mode = "RGBA"
if os.environ.get("NUR"):  # nur ein Streifen der Breite, z. B. 0.24:0.46
    sz.render.use_border = True; sz.render.border_min_x, sz.render.border_max_x = map(float, os.environ["NUR"].split(":")); sz.render.border_min_y, sz.render.border_max_y = 0, 1
AUS.mkdir(exist_ok=True, parents=True); sz.render.filepath = str(AUS/f"{name}.png"); bpy.ops.render.render(write_still=True)
# Höhe je Bildpunkt: gleiche Szene, leuchtet mit ihrer Höhe
m = bpy.data.materials.new("hoehe"); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); g = t.nodes.new("ShaderNodeNewGeometry"); sp = t.nodes.new("ShaderNodeSeparateXYZ"); a = t.nodes.new("ShaderNodeMath"); a.operation = "ADD"; a.inputs[1].default_value = 5
e = t.nodes.new("ShaderNodeEmission"); o = t.nodes.new("ShaderNodeOutputMaterial"); t.links.new(g.outputs["Position"], sp.inputs[0]); t.links.new(sp.outputs["Z"], a.inputs[0]); t.links.new(a.outputs[0], e.inputs["Color"]); t.links.new(e.outputs[0], o.inputs[0])
sz.view_layers[0].material_override = m; cy.samples = 1; cy.use_denoising = False; cy.pixel_filter_type = "BOX"; cy.filter_width = .01; hg.inputs[1].default_value = 0; cy.max_bounces = 0
sz.render.image_settings.file_format = "OPEN_EXR"; sz.render.image_settings.color_depth = "32"; sz.render.filepath = str(AUS/f"{name}-h.exr"); bpy.ops.render.render(write_still=True)
im = bpy.data.images.load(str(AUS/f"{name}-h.exr")); a = np.empty(len(im.pixels), np.float32); im.pixels.foreach_get(a); a = a.reshape(im.size[1], im.size[0], 4)[::-1]
np.save(AUS/f"{name}-h.npy", np.where(a[..., 3] > .5, (a[..., 0]-5)/M, np.nan).astype(np.float32)); print("fertig", name, a.shape)
