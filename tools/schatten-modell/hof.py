#!/usr/bin/env python3
"""Rendert den runden Schulhof für werkzeuge/schatten/ (Blender als Python-Paket bpy), ohne Schatten von einem Stab.

Aufruf: python3 hof.py <Ordner mit Poly-Haven-Texturen> <Ausgabedatei.png> [Breite] [Samples]
Blick von Norden nach Süden, ohne Fluchtpunkt, 25 Grad geneigt: Osten ist links. Bild: 8 breit, v von -1.9 bis 3.3 (Seitenverhältnis 8 zu 5,2).
Bildpunkt eines Orts (o nach Osten, n nach Norden, z hoch): u = -o, v = z * cos(25) - n * sin(25). Stab, Schatten und Sonne malt die Seite.
"""
import sys, math, pathlib, numpy as np, bpy
PH, AUS = pathlib.Path(sys.argv[1]), sys.argv[2]
BREITE = int(sys.argv[3]) if len(sys.argv) > 3 else 1600; SAMPLES = int(sys.argv[4]) if len(sys.argv) > 4 else 64
W = math.radians(25); R, RP = 3.55, 2.75  # Scheibe, gepflasterter Kreis
bpy.ops.wm.read_factory_settings(use_empty=True); sz = bpy.context.scene; r = np.random.default_rng(4)
def stoff(n, farbe=None, bild=None, mass=1, hell=1, satt=1, rau=.9):
    m = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; b = next(x for x in t.nodes if x.type == "BSDF_PRINCIPLED"); b.inputs["Roughness"].default_value = rau
    if farbe: b.inputs["Base Color"].default_value = (*[(int(farbe[i:i+2], 16)/255)**2.2 for i in (1, 3, 5)], 1)
    if bild:
        k = t.nodes.new("ShaderNodeTexImage"); k.image = bpy.data.images.load(str(PH/f"{bild}.jpg")); k.projection = "BOX"; k.projection_blend = .2
        c = t.nodes.new("ShaderNodeTexCoord"); p = t.nodes.new("ShaderNodeMapping"); p.inputs["Scale"].default_value = (mass,)*3; t.links.new(c.outputs["Object"], p.inputs[0]); t.links.new(p.outputs[0], k.inputs[0])
        h = t.nodes.new("ShaderNodeHueSaturation"); h.inputs["Value"].default_value = hell; h.inputs["Saturation"].default_value = satt; t.links.new(k.outputs[0], h.inputs["Color"]); t.links.new(h.outputs[0], b.inputs["Base Color"])
    return m
def netz(n, v, f, m, glatt=False):
    me = bpy.data.meshes.new(n); me.from_pydata(np.asarray(v, float).tolist(), [], [list(map(int, x)) for x in f]); me.update(); me.materials.append(m)
    if glatt: me.polygons.foreach_set("use_smooth", np.ones(len(f), bool))
    o = bpy.data.objects.new(n, me); sz.collection.objects.link(o); return o
def ring(r0, r1, z0, z1, m, k=256):  # Kreisring oder Mantel
    w = np.linspace(0, 2*np.pi, k, endpoint=False); c = np.stack([np.cos(w), np.sin(w)], -1)
    v = np.vstack([np.hstack([c*r0, np.full((k, 1), z0)]), np.hstack([c*r1, np.full((k, 1), z1)])]); i = np.arange(k); j = (i+1) % k
    return netz("ring", v, np.stack([i, i+k, j+k, j], -1), m)
pflaster = stoff("pflaster", bild="square_concrete_pavers", mass=.5, hell=1.45, satt=.7); kante = stoff("kante", bild="square_concrete_pavers", mass=1.7, hell=.95, satt=.4)
rasen = stoff("rasen", bild="sparse_grass", mass=.7, hell=1.5, satt=1.1); erde = stoff("erde", bild="excavated_soil_wall", mass=.6, hell=1.3)
ring(0, RP, 0, 0, pflaster); ring(RP, RP+.07, .012, .012, kante); ring(RP, RP, 0, .012, kante); ring(RP+.07, R, .0, .0, rasen); ring(R, R*.985, 0, -.3, erde)
halme = [stoff(f"h{i}", c) for i, c in enumerate(("#66853C", "#86A24C", "#A3B25A"))]
n = 120000; q = np.sqrt(r.uniform((RP+.08)**2, (R-.01)**2, n)); a = r.uniform(0, 2*np.pi, n); p = np.stack([q*np.cos(a), q*np.sin(a), 0*a], -1); d = r.uniform(0, 6.28, n)
br = np.stack([np.cos(d), np.sin(d), 0*d], -1)*.0045; h = np.stack([r.normal(size=n)*.012, r.normal(size=n)*.012, r.uniform(.03, .065, n)], -1)
for i in range(3):
    s = slice(i, None, 3); m = len(p[s]); netz("gras", np.stack([p[s]-br[s], p[s]+br[s], p[s]+h[s]], 1).reshape(-1, 3), np.arange(3*m).reshape(-1, 3), halme[i])
bl = [stoff("gelb", "#F0C83C"), stoff("weiss", "#F6F3EA")]; k = 260; q = np.sqrt(r.uniform((RP+.12)**2, (R-.05)**2, k)); a = r.uniform(0, 6.28, k)  # Blumen
for i in range(2):
    v, f = [], []
    for x, y in zip((q*np.cos(a))[i::2], (q*np.sin(a))[i::2]):
        w = np.linspace(0, 6.28, 6, endpoint=False); j = len(v); v += [(x+.013*math.cos(c), y+.013*math.sin(c), .062) for c in w]; f.append(range(j, j+6))
    netz("blume", v, f, bl[i])
cam = bpy.data.cameras.new("k"); cam.type = "ORTHO"; cam.ortho_scale = 8; ko = bpy.data.objects.new("k", cam); sz.collection.objects.link(ko); sz.camera = ko
vm = .7; auf = np.array([0, -math.sin(W), math.cos(W)]); hin = np.array([0, -math.cos(W), -math.sin(W)]); ko.location = auf*vm-hin*20; ko.rotation_euler = (math.pi/2-W, 0, math.pi)
l = bpy.data.lights.new("s", "SUN"); l.energy = 2.6; l.angle = .5; l.color = (1, .97, .9); lo = bpy.data.objects.new("s", l); lo.rotation_euler = (math.radians(25), 0, math.radians(10)); sz.collection.objects.link(lo)
w = bpy.data.worlds.new("w"); sz.world = w; w.use_nodes = True; g = next(x for x in w.node_tree.nodes if x.type == "BACKGROUND"); g.inputs[0].default_value = (.75, .84, .95, 1); g.inputs[1].default_value = .8
sz.render.engine = "CYCLES"; c = sz.cycles; c.device = "CPU"; c.samples = SAMPLES; c.use_denoising = True; c.max_bounces = 3; sz.render.film_transparent = True
sz.view_settings.view_transform = "Standard"; sz.render.resolution_x = BREITE; sz.render.resolution_y = round(BREITE*5.2/8); sz.render.image_settings.color_mode = "RGBA"; sz.render.filepath = AUS; bpy.ops.render.render(write_still=True)
