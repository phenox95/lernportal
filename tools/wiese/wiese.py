#!/usr/bin/env python3
"""Wiese für werkzeuge/raeuber-beute (Blender als Python-Paket bpy).

Aufruf: python3 wiese.py <Ordner Texturen> <Ordner Modelle> <Ziel.png> [Breite] [Samples]
Gras, Bäume, Himmelslicht und Bodenbild von Poly Haven (CC0). 1 Einheit = 1 m, Kamera 3,2 m hoch.
Die Tiere setzt die Seite selbst ein (Fotos). Umrechnung Entfernung -> Bildhöhe steht am Ende in der Ausgabe.
"""
import sys, math, pathlib, numpy as np, bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
PH, PM, ZIEL = map(pathlib.Path, sys.argv[1:4]); B = int(sys.argv[4]) if len(sys.argv) > 4 else 1600; S = int(sys.argv[5]) if len(sys.argv) > 5 else 40
bpy.ops.wm.read_factory_settings(use_empty=True); sz = bpy.context.scene; r = np.random.default_rng(4)
huegel = lambda x, y: .25*math.sin(x*.05+1)*math.sin(y*.04)+max(0, y-60)*.018

# Boden
n = 160; xs, ys = np.linspace(-120, 120, n), np.linspace(-2, 160, n); v = [(x, y, huegel(x, y)) for y in ys for x in xs]
me = bpy.data.meshes.new("boden"); me.from_pydata(v, [], [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j) for i in range(n-1) for j in range(n-1)])
uv = me.uv_layers.new(); idx = np.empty(len(me.loops), int); me.loops.foreach_get("vertex_index", idx); va = np.array(v); uv.data.foreach_set("uv", (va[idx, :2]/3.1).ravel()); me.polygons.foreach_set("use_smooth", [True]*len(me.polygons))
m = bpy.data.materials.new("boden"); m.use_nodes = True; t = m.node_tree; e = next(x for x in t.nodes if x.type == "BSDF_PRINCIPLED"); im = t.nodes.new("ShaderNodeTexImage"); im.image = bpy.data.images.load(str(PH/"sparse_grass.jpg")); h = t.nodes.new("ShaderNodeHueSaturation"); h.inputs["Value"].default_value = .8
t.links.new(im.outputs[0], h.inputs["Color"]); t.links.new(h.outputs[0], e.inputs["Base Color"]); e.inputs["Roughness"].default_value = 1; me.materials.append(m); sz.collection.objects.link(bpy.data.objects.new("boden", me))

def modell(name, objekt, hell=1.4, satt=1.0, eins=False):
    with bpy.data.libraries.load(str(PM/name/f"{name}.blend"), link=False) as (q, z): z.objects = [o for o in q.objects if (o == objekt or (objekt.endswith("*") and o.startswith(objekt[:-1])))]
    aus = []
    for o in z.objects:
        if o.type != "MESH": continue
        d = o.data; k = np.empty(len(d.vertices)*3, np.float32); d.vertices.foreach_get("co", k); k = k.reshape(-1, 3); k -= [np.median(k[:, 0]), np.median(k[:, 1]), k[:, 2].min()]
        if eins: k /= k[:, 2].max()
        d.vertices.foreach_set("co", k.ravel()); d.update(); aus.append(d)
        for w in d.materials:
            if not w or not w.node_tree or w.get("fertig"): continue
            w["fertig"] = 1; t = w.node_tree; e = next((x for x in t.nodes if x.type == "BSDF_PRINCIPLED"), None)
            if not e or not e.inputs["Base Color"].links: continue
            q = e.inputs["Base Color"].links[0].from_socket; h = t.nodes.new("ShaderNodeHueSaturation"); h.inputs["Value"].default_value = hell; h.inputs["Saturation"].default_value = satt; t.links.new(q, h.inputs["Color"]); t.links.new(h.outputs[0], e.inputs["Base Color"])
    return aus
def setze(d, x, y, g, z=0):
    o = bpy.data.objects.new("i", d); sz.collection.objects.link(o); o.location = (x, y, huegel(x, y)+z); o.scale = (g,)*3; o.rotation_euler = (0, 0, r.uniform(0, 6.3))
gras = [modell("grass_medium_02", f"grass_medium_02_{q}", 1.5, 1.0, True)[0] for q in "cde"]
for i in range(5000):  # einzelne kräftige Büschel
    y = 3.2+42*r.uniform()**1.6; x = r.uniform(-1, 1)*(y*.75+2); setze(gras[i % len(gras)], x, y, r.uniform(.12, .3))
# Halme: dicht vorn, hinten breiter statt mehr
def halme(n, farbe, y0, y1, breit, hoch, saat):
    q = np.random.default_rng(saat); y = y0+(y1-y0)*q.uniform(size=n)**1.35; x = q.uniform(-1, 1, n)*(y*.75+2); fleck = np.sin(x*.9+np.sin(y*.7)*2)*np.sin(y*.55+x*.2)
    z = np.vectorize(huegel)(x, y); p = np.stack([x, y, z-.01], -1); w = q.uniform(0, 6.28, n); br = np.stack([np.cos(w), np.sin(w), 0*w], -1)*(breit*(1+y/14))[:, None]
    hh = hoch*q.uniform(.45, 1.15, n)*(1+.35*fleck); h = np.stack([q.normal(size=n)*.35*hh, q.normal(size=n)*.35*hh, hh], -1)
    v = np.stack([p-br, p+br, p+h*.6+br*.7, p+h, p+h*.6-br*.7], 1).reshape(-1, 3); me = bpy.data.meshes.new("halme"); me.vertices.add(len(v)); me.vertices.foreach_set("co", v.astype(np.float32).ravel())
    me.loops.add(5*n); me.loops.foreach_set("vertex_index", np.arange(5*n)); me.polygons.add(n); me.polygons.foreach_set("loop_start", np.arange(0, 5*n, 5)); me.update(calc_edges=True)
    f = [int(farbe[i:i+2], 16)/255 for i in (1, 3, 5)]; m = bpy.data.materials.new("halm"); m.use_nodes = True; e = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED"); e.inputs["Base Color"].default_value = (*[c**2.2 for c in f], 1); e.inputs["Roughness"].default_value = .65; e.inputs["Transmission Weight"].default_value = .15
    me.materials.append(m); sz.collection.objects.link(bpy.data.objects.new("halme", me))
for i, (f, n) in enumerate((("#6E8F3C", 190000), ("#88A24C", 170000), ("#A8AE62", 90000), ("#557A33", 130000), ("#C9BF86", 26000))): halme(n, f, 3, 85, .0035, .17 if i < 4 else .3, i)
baum = [modell("island_tree_02", "island_tree_02_LOD0", 1.7, 1.1, True)[0], modell("tree_small_02", "tree_small_02_LOD1", 1.6, 1, True)[0], modell("jacaranda_tree", "jacaranda_tree_LOD1", 1.7, 1, True)[0]]
busch = [modell("searsia_burchellii", f"searsia_burchellii_{q}_LOD0", 1.7, 1.1, True)[0] for q in ("small", "medium")]
for i in range(230): setze(baum[i % 3], r.uniform(-85, 85), r.uniform(88, 118), r.uniform(6, 11), -.4)
for i in range(420): setze(busch[i % 2], r.uniform(-85, 85), r.uniform(82, 90), r.uniform(1.5, 3.4), -.1)
for i, (x, y, g) in enumerate(((-24, 48, 8.5), (30, 56, 9.5), (-38, 66, 9))): setze(baum[i], x, y, g, -.3)

k = bpy.data.cameras.new("k"); k.lens = 34; ko = bpy.data.objects.new("k", k); sz.collection.objects.link(ko); sz.camera = ko; ko.location = (0, 0, 3.2); ko.rotation_euler = (math.radians(90-6.2), 0, 0); k.clip_end = 500
sz.render.resolution_x, sz.render.resolution_y = B, round(B*260/640)
w = bpy.data.worlds.new("w"); sz.world = w; w.use_nodes = True; t = w.node_tree; hg = next(x for x in t.nodes if x.type == "BACKGROUND"); e = t.nodes.new("ShaderNodeTexEnvironment"); e.image = bpy.data.images.load(str(PH/"kloofendal_38d_partly_cloudy_puresky_4k.hdr"))
c = t.nodes.new("ShaderNodeTexCoord"); mp = t.nodes.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value = (0, 0, math.radians(80)); t.links.new(c.outputs["Generated"], mp.inputs[0]); t.links.new(mp.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], hg.inputs[0])
sz.render.engine = "CYCLES"; cy = sz.cycles; cy.device = "CPU"; cy.samples = S; cy.use_denoising = True; cy.max_bounces = 4
sz.view_settings.view_transform = "AgX"; sz.view_settings.look = "AgX - Medium High Contrast"; sz.view_settings.exposure = .75; sz.render.image_settings.file_format = "PNG"; sz.render.filepath = str(ZIEL)
bpy.context.view_layer.update()
for y in (5, 6, 8, 10, 14, 20, 30):
    a, b = (world_to_camera_view(sz, ko, Vector((0, y, huegel(0, y)+q))) for q in (0, 1)); print(f"{y} m: Boden bei {1-a.y:.3f} der Bildhöhe, 1 m hoch = {b.y-a.y:.3f}")
bpy.ops.render.render(write_still=True)
