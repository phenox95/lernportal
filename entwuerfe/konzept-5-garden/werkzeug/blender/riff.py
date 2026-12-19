"""Märchenriff für die Lärmampel (Aquarium) als eigene Blender-Renders. Ersetzt die KI-Bilder des Portals.

Aufruf:  python3 werkzeug/blender/riff.py hintergrund [samples]   -> /tmp/riff/riff-maerchen.png (1440 x 800)
         python3 werkzeug/blender/riff.py tiere [samples]         -> /tmp/riff/<tier>.png (freigestellt)
Danach:  python3 werkzeug/blender/riff_webp.py  (zuschneiden, WebP in bilder/aquarium/)

Stil: warm, weich, satt („Märchen“), aber ohne Figuren. Alles prozedural, keine Fremddateien.
Tiefe: Jedes Material mischt sich mit der Entfernung zur Kamera in die Wasserfarbe (Knoten „Kamera-Daten“),
so braucht es kein Volumen (auf der CPU zu langsam)."""
import math
import os
import random
import sys

import bpy
import bmesh
from mathutils import Vector

MODUS = sys.argv[1] if len(sys.argv) > 1 else "hintergrund"
SAMPLES = int(sys.argv[2]) if len(sys.argv) > 2 else 64
AUS = "/tmp/riff"
os.makedirs(AUS, exist_ok=True)
random.seed(7)

WASSER_TIEF = (0.02, 0.20, 0.36, 1)
WASSER_HELL = (0.36, 0.80, 0.82, 1)
NEBEL = (0.10, 0.45, 0.58, 1)


def leeren():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def rgb(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92) if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1,)


# ---------------------------------------------------------------- Materialien
def material(name, farbe, rau=0.55, nebel=True, glanz=0.0, emission=None, alpha=None, sss=0.0, farb_knoten=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    p = nt.nodes.new("ShaderNodeBsdfPrincipled")
    p.inputs["Roughness"].default_value = rau
    if "Specular IOR Level" in p.inputs:
        p.inputs["Specular IOR Level"].default_value = 0.3 + glanz
    if sss and "Subsurface Weight" in p.inputs:
        p.inputs["Subsurface Weight"].default_value = sss
        p.inputs["Subsurface Radius"].default_value = (0.3, 0.15, 0.1)
    if farb_knoten:
        farb_knoten(nt, p.inputs["Base Color"])
    else:
        p.inputs["Base Color"].default_value = farbe
    if emission:
        p.inputs["Emission Color"].default_value = emission[0]
        p.inputs["Emission Strength"].default_value = emission[1]
    if alpha is not None:
        p.inputs["Alpha"].default_value = alpha
    letzter = p.outputs[0]
    if nebel:
        cam = nt.nodes.new("ShaderNodeCameraData")
        tiefe = cam.outputs["View Distance"] if "View Distance" in cam.outputs else cam.outputs[1]
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.inputs[1].default_value = 6.0
        mr.inputs[2].default_value = 26.0
        mr.inputs[3].default_value = 0.0
        mr.inputs[4].default_value = 0.85
        nt.links.new(tiefe, mr.inputs[0])
        em = nt.nodes.new("ShaderNodeEmission")
        em.inputs[0].default_value = NEBEL
        em.inputs[1].default_value = 1.0
        mix = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(mr.outputs[0], mix.inputs[0])
        nt.links.new(letzter, mix.inputs[1])
        nt.links.new(em.outputs[0], mix.inputs[2])
        letzter = mix.outputs[0]
    nt.links.new(letzter, out.inputs[0])
    return m


def rampe(nt, ziel, stopps, koord="x", skala=1.0, konstant=True, rauschen=0.0):
    """Streifen: Objekt-Koordinate (x, y oder z) -> Farbrampe."""
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sep.inputs[0])
    wert = sep.outputs["XYZ".index(koord.upper())]
    if rauschen:
        noi = nt.nodes.new("ShaderNodeTexNoise")
        noi.inputs["Scale"].default_value = 3.0
        nt.links.new(tc.outputs["Object"], noi.inputs["Vector"])
        add = nt.nodes.new("ShaderNodeMath")
        add.operation = "MULTIPLY_ADD"
        add.inputs[1].default_value = rauschen
        nt.links.new(noi.outputs[0], add.inputs[0])
        nt.links.new(wert, add.inputs[2])
        wert = add.outputs[0]
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs[1].default_value = -skala
    mr.inputs[2].default_value = skala
    nt.links.new(wert, mr.inputs[0])
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.interpolation = "CONSTANT" if konstant else "EASE"
    els = cr.color_ramp.elements
    els[0].position, els[0].color = stopps[0]
    els[1].position, els[1].color = stopps[1]
    for pos, col in stopps[2:]:
        e = els.new(pos)
        e.color = col
    nt.links.new(mr.outputs[0], cr.inputs[0])
    nt.links.new(cr.outputs[0], ziel)
    return cr


def flecken(nt, ziel, grund, fleck, skala=8.0, schwelle=0.25):
    tc = nt.nodes.new("ShaderNodeTexCoord")
    vor = nt.nodes.new("ShaderNodeTexVoronoi")
    vor.feature = "F1"
    vor.inputs["Scale"].default_value = skala
    nt.links.new(tc.outputs["Object"], vor.inputs["Vector"])
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.interpolation = "CONSTANT"
    cr.color_ramp.elements[0].color = fleck
    cr.color_ramp.elements[1].position = schwelle
    cr.color_ramp.elements[1].color = grund
    nt.links.new(vor.outputs["Distance"], cr.inputs[0])
    nt.links.new(cr.outputs[0], ziel)


# ---------------------------------------------------------------- Formen
def objekt(name, mesh, mat=None):
    ob = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(ob)
    if mat:
        ob.data.materials.append(mat)
    return ob


def glatt(ob, stufen=2):
    m = ob.modifiers.new("glatt", "SUBSURF")
    m.levels = m.render_levels = stufen
    for p in ob.data.polygons:
        p.use_smooth = True


def kugel(name, r=1.0, seg=32, ringe=16, mat=None, ort=(0, 0, 0), skala=(1, 1, 1)):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=ringe, radius=r)
    bm.to_mesh(me)
    bm.free()
    ob = objekt(name, me, mat)
    ob.location = ort
    ob.scale = skala
    for p in me.polygons:
        p.use_smooth = True
    return ob


def flaeche(name, punkte, dicke=0.03, mat=None, glaetten=1):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    vs = [bm.verts.new(p) for p in punkte]
    bm.faces.new(vs)
    bm.to_mesh(me)
    bm.free()
    ob = objekt(name, me, mat)
    s = ob.modifiers.new("dicke", "SOLIDIFY")
    s.thickness = dicke
    s.offset = 0
    if glaetten:
        glatt(ob, glaetten)
    return ob


def kurve(name, punkte, radius=0.05, mat=None, verjuengen=True):
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = radius
    cu.bevel_resolution = 4
    cu.use_fill_caps = True
    sp = cu.splines.new("NURBS")
    sp.points.add(len(punkte) - 1)
    for i, p in enumerate(punkte):
        sp.points[i].co = (p[0], p[1], p[2], 1)
        sp.points[i].radius = (1.0 - 0.85 * i / max(1, len(punkte) - 1)) if verjuengen else 1.0
    sp.use_endpoint_u = True
    sp.order_u = min(4, len(punkte))
    ob = bpy.data.objects.new(name, cu)
    bpy.context.collection.objects.link(ob)
    if mat:
        cu.materials.append(mat)
    return ob


# ---------------------------------------------------------------- Kamera, Licht, Welt
def welt(transparent=False):
    sc = bpy.context.scene
    w = bpy.data.worlds.new("Wasser")
    sc.world = w
    w.use_nodes = True
    nt = w.node_tree
    bg = nt.nodes["Background"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].position = 0.35
    cr.color_ramp.elements[0].color = WASSER_TIEF
    cr.color_ramp.elements[1].position = 0.85
    cr.color_ramp.elements[1].color = WASSER_HELL
    nt.links.new(sep.outputs[2], cr.inputs[0])
    nt.links.new(cr.outputs[0], bg.inputs[0])
    bg.inputs[1].default_value = 1.0
    sc.render.film_transparent = transparent


def render_einstellen(b, h, samples):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = samples
    sc.cycles.use_denoising = True
    try:
        sc.cycles.denoiser = "OPENIMAGEDENOISE"
    except Exception:
        pass
    sc.cycles.max_bounces = 4
    sc.render.resolution_x = b
    sc.render.resolution_y = h
    sc.render.resolution_percentage = int(os.environ.get("RIFF_PROZENT", "100"))
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGBA"
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    if os.environ.get("RIFF_LINIEN", "1") == "1":
        # Umrisslinien wie bei den Tieren (fische.py), damit beide Teile im selben gezeichneten Stil sind
        sc.render.use_freestyle = True
        sc.render.line_thickness_mode = "ABSOLUTE"
        fs = bpy.context.view_layer.freestyle_settings
        ls = fs.linesets[0] if len(fs.linesets) else fs.linesets.new("Umriss")
        if ls.linestyle is None:
            ls.linestyle = bpy.data.linestyles.new("Linie")
        ls.select_by_visibility = True
        ls.visibility = "VISIBLE"
        ls.select_silhouette = True
        ls.select_border = False
        ls.select_crease = False
        ls.linestyle.color = (0.1, 0.16, 0.24)
        ls.linestyle.thickness = 2.0
        ls.linestyle.alpha = 0.75
    sc.render.threads_mode = "FIXED"
    sc.render.threads = os.cpu_count() or 4


def kamera(ort, ziel, linse=32, ortho=None):
    cd = bpy.data.cameras.new("Kamera")
    cd.lens = linse
    if ortho:
        cd.type = "ORTHO"
        cd.ortho_scale = ortho
    ob = bpy.data.objects.new("Kamera", cd)
    bpy.context.collection.objects.link(ob)
    ob.location = ort
    richtung = Vector(ziel) - Vector(ort)
    ob.rotation_euler = richtung.to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.camera = ob
    return ob


def licht(art, ort, energie, farbe=(1, 1, 1), groesse=1.0, ziel=(0, 0, 0)):
    ld = bpy.data.lights.new(art, art)
    ld.energy = energie
    ld.color = farbe
    if art == "AREA":
        ld.size = groesse
    if art == "SUN":
        ld.angle = math.radians(groesse)
    ob = bpy.data.objects.new(art, ld)
    bpy.context.collection.objects.link(ob)
    ob.location = ort
    ob.rotation_euler = (Vector(ziel) - Vector(ort)).to_track_quat("-Z", "Y").to_euler()
    return ob


# ================================================================ Hintergrund
def sand_farbe(nt, ziel):
    """Sand mit Lichtnetz (Kaustik) aus einer Voronoi-Kante."""
    tc = nt.nodes.new("ShaderNodeTexCoord")
    vor = nt.nodes.new("ShaderNodeTexVoronoi")
    vor.feature = "DISTANCE_TO_EDGE"
    vor.inputs["Scale"].default_value = 1.6
    nt.links.new(tc.outputs["Object"], vor.inputs["Vector"])
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].position = 0.0
    cr.color_ramp.elements[0].color = rgb("#e8d09c")
    cr.color_ramp.elements[1].position = 0.05
    cr.color_ramp.elements[1].color = rgb("#cfae78")
    nt.links.new(vor.outputs["Distance"], cr.inputs[0])
    nt.links.new(cr.outputs[0], ziel)


def sand():
    me = bpy.data.meshes.new("Sand")
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=120, y_segments=80, size=1)
    for v in bm.verts:
        v.co.x *= 22
        v.co.y = v.co.y * 17 + 3
        x, y = v.co.x, v.co.y
        v.co.z = 0.25 * math.sin(x * 0.7 + y * 0.3) + 0.15 * math.sin(x * 1.9 - y * 1.1) + 0.04 * math.sin(x * 6 + y * 2) \
            + max(0, (y - 6) * 0.12)
    bm.to_mesh(me)
    bm.free()
    m = material("Sand", None, rau=0.9, farb_knoten=sand_farbe)
    ob = objekt("Sand", me, m)
    for p in me.polygons:
        p.use_smooth = True
    return ob


def fels(name, ort, groesse, farbe, seed):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=4, radius=1)
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, 6) for _ in range(6)]
    for v in bm.verts:
        p = v.co.copy()
        d = 1 + 0.18 * math.sin(p.x * 3 + ph[0]) * math.cos(p.y * 2.5 + ph[1]) + 0.1 * math.sin(p.z * 5 + ph[2]) \
            + 0.05 * math.sin(p.x * 9 + p.y * 7 + ph[3])
        v.co = p * d
        if v.co.z < -0.2:
            v.co.z = -0.2 + (v.co.z + 0.2) * 0.2
    bm.to_mesh(me)
    bm.free()
    mat = material(name, None, rau=0.85,
                   farb_knoten=lambda nt, z: rampe(nt, z, [(0.0, rgb(farbe[0])), (1.0, rgb(farbe[1]))], koord="z", skala=1.0,
                                                   konstant=False, rauschen=0.35))
    ob = objekt(name, me, mat)
    ob.location = ort
    ob.scale = groesse
    ob.rotation_euler = (0, 0, rnd.uniform(0, 6))
    for p in me.polygons:
        p.use_smooth = True
    return ob


def ast_koralle(name, ort, farbe, hoehe=1.6, seed=1, dicke=0.09):
    rnd = random.Random(seed)
    mat = material(name, rgb(farbe), rau=0.6, sss=0.15)
    teile = []

    def zweig(start, richtung, laenge, r, tiefe):
        punkte = [start]
        p = Vector(start)
        d = Vector(richtung).normalized()
        for _ in range(4):
            d = (d + Vector((rnd.uniform(-.25, .25), rnd.uniform(-.25, .25), 0.15))).normalized()
            p = p + d * (laenge / 4)
            punkte.append(tuple(p))
        teile.append(kurve(name + "-z", punkte, radius=r, mat=mat, verjuengen=tiefe >= 2))
        if tiefe < 2:
            for _ in range(rnd.choice((2, 3))):
                k = rnd.randint(2, 4)
                nd = (d + Vector((rnd.uniform(-.9, .9), rnd.uniform(-.9, .9), 0.3))).normalized()
                zweig(punkte[k], nd, laenge * 0.62, r * 0.72, tiefe + 1)

    for _ in range(3):
        zweig(ort, (rnd.uniform(-.4, .4), rnd.uniform(-.4, .4), 1), hoehe, dicke, 0)
    # Spitzen hell: kleine Kugeln
    return teile


def hirn_koralle(name, ort, r, farbe):
    def fk(nt, ziel):
        tc = nt.nodes.new("ShaderNodeTexCoord")
        wv = nt.nodes.new("ShaderNodeTexWave")
        wv.wave_type = "RINGS"
        wv.inputs["Scale"].default_value = 3.0
        wv.inputs["Distortion"].default_value = 9.0
        nt.links.new(tc.outputs["Object"], wv.inputs["Vector"])
        cr = nt.nodes.new("ShaderNodeValToRGB")
        cr.color_ramp.elements[0].color = rgb(farbe[0])
        cr.color_ramp.elements[1].color = rgb(farbe[1])
        nt.links.new(wv.outputs["Fac"], cr.inputs[0])
        nt.links.new(cr.outputs[0], ziel)
    mat = material(name, None, rau=0.7, farb_knoten=fk)
    ob = kugel(name, r=r, mat=mat, ort=ort, skala=(1, 1, 0.62))
    return ob


def faecher(name, ort, b, h, farbe, drehung=0.0):
    """Gorgonie: Netz aus Voronoi-Kanten, Rest durchsichtig."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = rgb(farbe)
    p.inputs["Roughness"].default_value = 0.7
    tc = nt.nodes.new("ShaderNodeTexCoord")
    vor = nt.nodes.new("ShaderNodeTexVoronoi")
    vor.feature = "DISTANCE_TO_EDGE"
    vor.inputs["Scale"].default_value = 11.0
    nt.links.new(tc.outputs["Object"], vor.inputs["Vector"])
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.interpolation = "CONSTANT"
    cr.color_ramp.elements[0].color = (1, 1, 1, 1)
    cr.color_ramp.elements[1].position = 0.1
    cr.color_ramp.elements[1].color = (0, 0, 0, 1)
    nt.links.new(vor.outputs["Distance"], cr.inputs[0])
    nt.links.new(cr.outputs[0], p.inputs["Alpha"])
    punkte = []
    for i in range(25):
        a = math.pi * i / 24
        rr = 1 + 0.12 * math.sin(i * 1.7)
        punkte.append((math.cos(a) * b / 2 * rr, 0, math.sin(a) * h * rr))
    ob = flaeche(name, [(0, 0, 0)] + punkte, dicke=0.02, mat=m, glaetten=0)
    ob.location = ort
    ob.rotation_euler = (0, 0, drehung)
    # Stamm
    kurve(name + "-stamm", [ort, (ort[0], ort[1], ort[2] + h * 0.3)], radius=0.05, mat=material(name + "s", rgb(farbe)))
    return ob


def roehren(name, ort, farbe, n=4, seed=3):
    rnd = random.Random(seed)
    def fk(nt, ziel):
        rampe(nt, ziel, [(0.0, rgb(farbe[0])), (1.0, rgb(farbe[1]))], koord="z", skala=1.2, konstant=False)
    mat = material(name, None, rau=0.6, sss=0.1, farb_knoten=fk)
    for i in range(n):
        h = rnd.uniform(0.7, 1.6)
        me = bpy.data.meshes.new(name)
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=False, segments=24, radius1=0.2, radius2=0.26, depth=h)
        bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=0.05)
        bm.to_mesh(me)
        bm.free()
        ob = objekt(name, me, mat)
        ob.location = (ort[0] + rnd.uniform(-.4, .4), ort[1] + rnd.uniform(-.3, .3), ort[2] + h / 2)
        ob.rotation_euler = (rnd.uniform(-.2, .2), rnd.uniform(-.2, .2), 0)
        glatt(ob, 1)


def anemone(name, ort, farbe, n=40, seed=5):
    rnd = random.Random(seed)
    def fk(nt, ziel):
        rampe(nt, ziel, [(0.0, rgb(farbe[0])), (0.55, rgb(farbe[0])), (1.0, rgb(farbe[1]))], koord="z", skala=0.6, konstant=False)
    mat = material(name, None, rau=0.5, sss=0.3, farb_knoten=fk)
    kugel(name + "-fuss", r=0.35, mat=material(name + "f", rgb(farbe[0])), ort=ort, skala=(1, 1, 0.6))
    for i in range(n):
        a = rnd.uniform(0, 2 * math.pi)
        rr = rnd.uniform(0, 0.3)
        s = (ort[0] + math.cos(a) * rr, ort[1] + math.sin(a) * rr, ort[2] + 0.15)
        d = Vector((math.cos(a) * 0.5, math.sin(a) * 0.5, 1)).normalized()
        l = rnd.uniform(0.5, 0.8)
        pts = [s]
        p = Vector(s)
        for k in range(3):
            d = (d + Vector((rnd.uniform(-.3, .3), rnd.uniform(-.3, .3), 0.1))).normalized()
            p = p + d * l / 3
            pts.append(tuple(p))
        ob = kurve(name, pts, radius=0.035, mat=mat)
        # Wichtig: Objektkoordinaten der Rampe beziehen sich auf jede Kurve selbst
        ob.location = (0, 0, 0)


def seegras(name, ort, farbe, n=6, hoehe=2.6, seed=9):
    rnd = random.Random(seed)
    mat = material(name, rgb(farbe), rau=0.6, sss=0.2)
    for i in range(n):
        x0 = ort[0] + rnd.uniform(-.5, .5)
        y0 = ort[1] + rnd.uniform(-.3, .3)
        h = hoehe * rnd.uniform(0.6, 1.1)
        ph = rnd.uniform(0, 6)
        pts = [(x0 + 0.25 * math.sin(ph + k * 0.9), y0, ort[2] + h * k / 6) for k in range(7)]
        ob = kurve(name, pts, radius=0.06, mat=mat)
        ob.data.bevel_depth = 0.07
        # flaches Band statt Rohr
        ob.scale = (1, 0.35, 1)


def strahlen():
    m = bpy.data.materials.new("Strahl")
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs[0].default_value = (0.85, 1.0, 0.92, 1)
    em.inputs[1].default_value = 0.3
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].color = (0, 0, 0, 1)
    cr.color_ramp.elements[0].position = 0.15
    cr.color_ramp.elements[1].color = (0.22, 0.22, 0.22, 1)
    nt.links.new(sep.outputs[1], cr.inputs[0])
    add = nt.nodes.new("ShaderNodeAddShader")
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(cr.outputs[0], mix.inputs[0])
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(em.outputs[0], add.inputs[0])
    nt.links.new(tr.outputs[0], add.inputs[1])
    nt.links.new(add.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs[0])
    for i, (x, w, neig) in enumerate([(-6, 1.2, 0.35), (-1.5, 2.0, 0.3), (3.5, 1.4, 0.25), (8, 1.0, 0.3)]):
        ob = flaeche("Strahl%d" % i, [(-w / 2, 0, 0), (w / 2, 0, 0), (w * 0.9, 0, 12), (-w * 0.9, 0, 12)], dicke=0.001, mat=m, glaetten=0)
        ob.location = (x, 7 - i * 0.5, 0)
        ob.rotation_euler = (0, neig, 0)
        ob.visible_shadow = False


def blasen():
    m = material("Blase", (1, 1, 1, 1), rau=0.05, nebel=False, emission=((0.8, 1, 1, 1), 0.6), alpha=0.35)
    rnd = random.Random(11)
    for i in range(14):
        x = rnd.choice((-5.6, 4.2)) + rnd.uniform(-.3, .3)
        z = rnd.uniform(1.5, 7.5)
        kugel("Blase", r=rnd.uniform(0.04, 0.1), seg=12, ringe=8, mat=m, ort=(x + 0.2 * math.sin(z * 2), -1.5, z))


def hintergrund():
    leeren()
    welt()
    render_einstellen(1440, 800, SAMPLES)
    kamera((0, -13.5, 1.5), (0, 4, 2.9), linse=30)
    licht("SUN", (2, -3, 12), 3.2, farbe=(1.0, 0.96, 0.85), groesse=8, ziel=(0, 2, 0))
    licht("AREA", (0, -10, 6), 250, farbe=(0.6, 0.9, 1.0), groesse=14, ziel=(0, 2, 1))
    sand()
    strahlen()
    # hinten: Felsenkette im Nebel
    for i, x in enumerate((-9, -5, -1.5, 2, 5.5, 9.5)):
        fels("FelsH%d" % i, (x, 13 + (i % 2) * 2, 0.2), (2.6, 1.8, 2.2 + (i % 3) * 0.6), ("#5a4a7a", "#8e7ab0"), 20 + i)
    # links: großer Fels mit Höhle und Korallen
    fels("FelsL", (-7.2, 1.5, 0), (2.4, 1.6, 2.3), ("#6a4f74", "#b38ab2"), 3)
    fels("FelsL2", (-5.2, 0.5, 0), (1.3, 1.0, 1.0), ("#5f5a80", "#a296c4"), 4)
    hirn_koralle("Hirn1", (-6.8, -0.4, 1.9), 0.75, ("#c9d36a", "#8aa33a"))
    ast_koralle("AstL", (-7.6, 0.6, 2.0), "#ff8a6b", hoehe=1.8, seed=2, dicke=0.11)
    anemone("AnemL", (-5.0, -0.8, 0.9), ("#ffb3c7", "#ff5d8f"), seed=4)
    seegras("GrasL", (-8.8, 0.0, 0), "#3fa86b", n=7, hoehe=3.4, seed=12)
    # rechts: Fels, Röhren, Fächer
    fels("FelsR", (7.4, 1.8, 0), (2.3, 1.7, 2.6), ("#5a4f7c", "#9c8cc0"), 6)
    roehren("RoehreR", (6.0, 0.0, 0.2), ("#e36a2e", "#ffb15c"), n=4, seed=8)
    faecher("FaecherR", (8.0, 1.5, 2.4), 2.4, 1.9, "#c8304f", drehung=0.15)
    hirn_koralle("Hirn2", (8.6, -0.3, 0.5), 0.6, ("#7fc7c0", "#3c8f9a"))
    seegras("GrasR", (9.2, 0.6, 0), "#4cb36f", n=6, hoehe=3.0, seed=13)
    # Mitte: kleine Gruppen, freie Fläche zum Schwimmen
    ast_koralle("AstM", (-1.8, 2.5, 0.1), "#ff9f7a", hoehe=1.4, seed=5, dicke=0.08)
    hirn_koralle("Hirn3", (1.6, 1.2, 0.15), 0.5, ("#f0c75e", "#c98f2a"))
    anemone("AnemM", (3.2, 2.6, 0.2), ("#d7b3ff", "#9b59d0"), n=34, seed=6)
    roehren("RoehreM", (-3.6, 4.0, 0.2), ("#8f5bd8", "#c8a2ff"), n=3, seed=10)
    faecher("FaecherH", (0.4, 6.5, 0.4), 3.0, 2.4, "#e0607e", drehung=-0.1)
    seegras("GrasM", (-0.6, 5.0, 0.2), "#3a9a63", n=5, hoehe=2.4, seed=14)
    # Vordergrund: Ecken füllen, Mitte frei
    ast_koralle("AstVL", (-5.6, -3.2, 0.1), "#ff6f61", hoehe=1.8, seed=21, dicke=0.11)
    hirn_koralle("HirnVL", (-4.6, -4.4, 0.0), 0.55, ("#ffb36b", "#e07b39"))
    anemone("AnemVR", (5.4, -3.8, 0.1), ("#fff0a8", "#ff9f1c"), n=46, seed=22)
    ast_koralle("AstVR", (6.6, -2.8, 0.1), "#b388ff", hoehe=1.6, seed=23, dicke=0.1)
    seegras("GrasVR", (7.6, -3.0, 0), "#2f9a5f", n=5, hoehe=2.6, seed=24)
    roehren("RoehreVL", (-7.4, -2.6, 0.1), ("#3fb6c8", "#9be7ef"), n=3, seed=25)
    # Muscheln und Seesterne
    stern_mat = material("Stern", rgb("#ff7043"), rau=0.7)
    for (x, y, rot) in ((0.4, -1.6, 0.4), (4.4, -1.0, 1.2)):
        pts = []
        for k in range(10):
            a = math.pi * 2 * k / 10 + rot
            rr = 0.42 if k % 2 == 0 else 0.17
            pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr, 0.06))
        flaeche("Seestern", pts, dicke=0.08, mat=stern_mat, glaetten=1)
    blasen()
    bpy.context.scene.render.filepath = os.path.join(AUS, "riff-maerchen.png")
    bpy.ops.render.render(write_still=True)


# ================================================================ Tiere
def fisch_koerper(name, mat, laenge=1.0, hoehe=0.6, breite=0.32, spitz=0.55):
    me = bpy.data.meshes.new(name)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=20, radius=1)
    for v in bm.verts:
        x = v.co.x
        f = 1.0 if x > 0 else (1 + spitz * x) ** 1.2 if (1 + spitz * x) > 0 else 0.05
        v.co.y *= breite * f
        v.co.z *= hoehe * f
        v.co.x *= laenge
        if x > 0.6:   # Maul etwas spitzer
            v.co.z *= 1 - (x - 0.6) * 0.5
    bm.to_mesh(me)
    bm.free()
    ob = objekt(name, me, mat)
    for p in me.polygons:
        p.use_smooth = True
    global KOERPER
    KOERPER = ob
    return ob


KOERPER = None


def oberflaeche_y(x, z):
    """Vorderste Stelle des Körpers (zur Kamera hin) bei x/z, per Strahl."""
    bpy.context.view_layer.update()
    ok, ort, *_ = KOERPER.ray_cast(Vector((x, -5, z)), Vector((0, 1, 0)))
    return ort.y if ok else -0.2


def auge(x, z, r, y=None):
    weiss = material("Auge", (0.95, 0.95, 0.92, 1), rau=0.2, nebel=False)
    schwarz = material("Pupille", (0.01, 0.01, 0.02, 1), rau=0.1, nebel=False, glanz=0.5)
    y = oberflaeche_y(x, z) + r * 0.45 if y is None else y
    kugel("Auge", r=r, mat=weiss, ort=(x, y, z))
    kugel("Pupille", r=r * 0.58, mat=schwarz, ort=(x + r * 0.18, y - r * 0.62, z))
    glanz = material("Glanz", (1, 1, 1, 1), nebel=False, emission=((1, 1, 1, 1), 2.0))
    kugel("Glanzpunkt", r=r * 0.18, seg=12, ringe=8, mat=glanz, ort=(x + r * 0.32, y - r * 0.95, z + r * 0.25))


def flosse(name, pts, mat, dicke=0.03):
    """Flossen liegen hinter dem Körper (y > 0). Der Ansatz wird in den Körper verlängert,
    damit keine Flosse frei schwebt; der freie Rand ragt etwas weiter heraus."""
    if name == "Schwanz":
        neu = [((x * 1.15 if x < -0.85 else -0.55), z * 1.2) for x, z in pts]
    else:
        aussen = [(x, z * 1.22) for x, z in pts]
        neu = aussen + [(pts[-1][0], pts[-1][1] * 0.25), (pts[0][0], pts[0][1] * 0.25)]
    return flaeche(name, [(x, 0.06, z) for x, z in neu], dicke=dicke, mat=mat, glaetten=2)


def tier_szene():
    leeren()
    welt(transparent=True)
    render_einstellen(960, 534, SAMPLES)
    kamera((-0.1, -10, 0), (-0.1, 0, 0), ortho=4.2)
    licht("AREA", (1.5, -5, 4), 900, farbe=(1.0, 0.97, 0.9), groesse=5, ziel=(0, 0, 0))
    licht("AREA", (-3, -4, -2), 250, farbe=(0.6, 0.9, 1.0), groesse=4, ziel=(0, 0, 0))


def mat_streifen(name, stopps, koord="x", skala=1.0, rau=0.45, konstant=True):
    return material(name, None, rau=rau, nebel=False, sss=0.05,
                    farb_knoten=lambda nt, z: rampe(nt, z, stopps, koord=koord, skala=skala, konstant=konstant))


def clownfisch():
    O, W, S = rgb("#ff7a1a"), rgb("#fbfbf5"), rgb("#141414")
    k = mat_streifen("Clown", [(0.0, O), (0.15, S), (0.17, W), (0.26, S), (0.28, O), (0.46, S), (0.48, W), (0.58, S), (0.6, O),
                               (0.74, S), (0.76, W), (0.84, S), (0.86, O)], skala=1.05)
    fisch_koerper("Clown", k, 1.0, 0.52, 0.3)
    fl = mat_streifen("ClownF", [(0.0, S), (0.12, O)], koord="x", skala=1.8, konstant=False)
    flosse("Schwanz", [(-0.8, 0), (-1.35, 0.45), (-1.25, 0), (-1.35, -0.45)], fl)
    flosse("Rücken", [(0.35, 0.4), (-0.1, 0.72), (-0.55, 0.58), (-0.75, 0.3)], fl)
    flosse("Bauch", [(0.1, -0.4), (-0.2, -0.68), (-0.45, -0.35)], fl)
    auge(0.68, 0.12, 0.1)


def riffbarsch():
    V, B = rgb("#5a3cc8"), rgb("#2ad1e0")
    k = mat_streifen("Barsch", [(0.0, V), (1.0, rgb("#7b5cf0"))], koord="z", konstant=False)
    fisch_koerper("Barsch", k, 1.0, 0.5, 0.28)
    fl = mat_streifen("BarschF", [(0.0, rgb("#ffd23f")), (0.6, rgb("#ffd23f")), (1.0, V)], koord="x", skala=1.5, konstant=False)
    flosse("Schwanz", [(-0.8, 0), (-1.45, 0.5), (-1.2, 0), (-1.45, -0.5)], fl)
    flosse("Rücken", [(0.3, 0.42), (-0.6, 0.62), (-0.85, 0.3)], mat_streifen("BarschR", [(0.0, V), (1.0, B)], koord="z", konstant=False))
    flosse("Bauch", [(0.0, -0.4), (-0.3, -0.65), (-0.55, -0.35)], fl)
    auge(0.68, 0.12, 0.1)


def falterfisch():
    G, S, W = rgb("#ffd21f"), rgb("#1a1a1a"), rgb("#fff8e0")
    k = mat_streifen("Falter", [(0.0, G), (0.66, S), (0.76, W), (0.8, G)], skala=1.0)
    fisch_koerper("Falter", k, 0.85, 0.82, 0.25, spitz=0.45)
    fl = material("FalterF", G, rau=0.4, nebel=False)
    flosse("Schwanz", [(-0.75, 0), (-1.15, 0.38), (-1.15, -0.38)], fl)
    flosse("Rücken", [(0.35, 0.65), (-0.2, 0.98), (-0.75, 0.6)], mat_streifen("FalterR", [(0.0, S), (0.3, G)], koord="x", skala=0.8))
    flosse("Bauch", [(0.2, -0.65), (-0.3, -0.9), (-0.7, -0.5)], fl)
    auge(0.6, 0.12, 0.085)
    # Schnauze
    kurve("Maul", [(0.8, 0, -0.02), (1.0, 0, -0.04)], radius=0.05, mat=material("Maul", G, nebel=False), verjuengen=False)


def kugelfisch():
    def fk(nt, ziel):
        flecken(nt, ziel, rgb("#d9b46a"), rgb("#5b4a2c"), skala=9.0, schwelle=0.22)
    k = material("Kugel", None, rau=0.5, nebel=False, farb_knoten=fk)
    fisch_koerper("Kugel", k, 0.85, 0.72, 0.62, spitz=0.3)
    bauch = material("Bauch", rgb("#fff3d6"), rau=0.5, nebel=False)
    kugel("Bauch", r=1, mat=bauch, ort=(0.05, -0.08, -0.25), skala=(0.7, 0.55, 0.45))
    fl = material("KugelF", rgb("#e8c47a"), rau=0.4, nebel=False)
    flosse("Schwanz", [(-0.7, 0), (-1.05, 0.3), (-1.05, -0.3)], fl)
    flosse("Rücken", [(-0.3, 0.6), (-0.5, 0.85), (-0.7, 0.45)], fl)
    auge(0.55, 0.22, 0.13)


def kaiserfisch():
    B, G = rgb("#1f4fb5"), rgb("#ffd23f")
    def fk(nt, ziel):
        tc = nt.nodes.new("ShaderNodeTexCoord")
        wv = nt.nodes.new("ShaderNodeTexWave")
        wv.wave_type = "BANDS"
        wv.bands_direction = "DIAGONAL"
        wv.inputs["Scale"].default_value = 2.2
        wv.inputs["Distortion"].default_value = 1.5
        nt.links.new(tc.outputs["Object"], wv.inputs["Vector"])
        cr = nt.nodes.new("ShaderNodeValToRGB")
        cr.color_ramp.interpolation = "CONSTANT"
        cr.color_ramp.elements[0].color = B
        cr.color_ramp.elements[1].position = 0.78
        cr.color_ramp.elements[1].color = G
        nt.links.new(wv.outputs["Fac"], cr.inputs[0])
        nt.links.new(cr.outputs[0], ziel)
    k = material("Kaiser", None, rau=0.4, nebel=False, farb_knoten=fk)
    fisch_koerper("Kaiser", k, 0.95, 0.66, 0.26, spitz=0.45)
    fl = material("KaiserF", G, rau=0.4, nebel=False)
    flosse("Schwanz", [(-0.8, 0), (-1.25, 0.42), (-1.25, -0.42)], fl)
    flosse("Rücken", [(0.3, 0.55), (-0.5, 0.82), (-1.0, 0.35)], material("KaiserR", B, rau=0.4, nebel=False))
    flosse("Bauch", [(0.2, -0.55), (-0.5, -0.8), (-1.0, -0.35)], material("KaiserB", B, rau=0.4, nebel=False))
    auge(0.66, 0.14, 0.095)


def fahnenbarsch():
    O, P = rgb("#ff7f50"), rgb("#ff4d8d")
    k = mat_streifen("Fahne", [(0.0, P), (1.0, rgb("#ffb36b"))], koord="z", konstant=False)
    fisch_koerper("Fahne", k, 1.05, 0.42, 0.24, spitz=0.6)
    fl = material("FahneF", P, rau=0.4, nebel=False)
    flosse("Schwanz", [(-0.85, 0), (-1.5, 0.55), (-1.2, 0), (-1.5, -0.55)], fl)
    flosse("Rücken", [(0.4, 0.35), (0.15, 0.95), (0.0, 0.5), (-0.8, 0.3)], fl)
    flosse("Bauch", [(0.1, -0.35), (-0.25, -0.62), (-0.5, -0.3)], fl)
    auge(0.75, 0.1, 0.09)
    # gelber Streifen vom Auge
    kurve("Streifen", [(0.7, -0.27, 0.0), (0.3, -0.26, -0.12), (0.0, -0.22, -0.16)], radius=0.035,
          mat=material("Gelb", rgb("#ffd23f"), nebel=False), verjuengen=True)


def qualle():
    m = bpy.data.materials.new("Qualle")
    m.use_nodes = True
    nt = m.node_tree
    p = nt.nodes["Principled BSDF"]
    p.inputs["Base Color"].default_value = rgb("#ffb3e0")
    p.inputs["Roughness"].default_value = 0.25
    p.inputs["Alpha"].default_value = 0.75
    p.inputs["Emission Color"].default_value = rgb("#ff9ad5")
    p.inputs["Emission Strength"].default_value = 0.45
    me = bpy.data.meshes.new("Schirm")
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=20, radius=1)
    for v in list(bm.verts):        # Halbkugel nach +x, Rand gewellt
        if v.co.x < 0.05:
            v.co.x = 0.05 - 0.06 * (1 + math.sin(math.atan2(v.co.z, v.co.y) * 8)) * 0.5
    bm.to_mesh(me)
    bm.free()
    ob = objekt("Schirm", me, m)
    ob.scale = (0.75, 0.65, 0.85)
    ob.location = (0.45, 0, 0)
    for pp in me.polygons:
        pp.use_smooth = True
    innen = material("Innen", rgb("#ff6fb8"), rau=0.3, nebel=False, emission=(rgb("#ff6fb8"), 0.8))
    for k, zz in enumerate((-0.22, 0.0, 0.22)):
        kugel("Ring", r=0.09, seg=16, ringe=8, mat=innen, ort=(0.62, -0.25, zz), skala=(1, 0.5, 1))
    tm = material("Tentakel", rgb("#ff8fc8"), rau=0.3, nebel=False, alpha=0.8, emission=(rgb("#ff8fc8"), 0.35))
    for i in range(9):
        z0 = -0.5 + i * 0.125
        pts = [(0.48, 0.05, z0)]
        for k in range(1, 7):
            pts.append((0.48 - k * 0.19, 0.05, z0 * (1 - k * 0.06) + 0.07 * math.sin(k * 1.2 + i * 0.8)))
        kurve("Tentakel", pts, radius=0.045 if i % 3 == 1 else 0.025, mat=tm)
    # Mundarme, dicker und kürzer
    am = material("Arm", rgb("#ffc2e6"), rau=0.3, nebel=False, alpha=0.85, emission=(rgb("#ffc2e6"), 0.3))
    for i, z0 in enumerate((-0.12, 0.12)):
        pts = [(0.45, 0.0, z0)] + [(0.45 - k * 0.17, 0.0, z0 + 0.1 * math.sin(k * 1.5 + i * 2)) for k in range(1, 5)]
        kurve("Mundarm", pts, radius=0.07, mat=am)


TIERE = {"clownfisch": clownfisch, "riffbarsch": riffbarsch, "falterfisch": falterfisch, "kugelfisch": kugelfisch,
         "kaiserfisch": kaiserfisch, "fahnenbarsch": fahnenbarsch, "qualle": qualle}

if MODUS == "hintergrund":
    hintergrund()
elif MODUS == "tiere":
    nur = sys.argv[3:] or list(TIERE)
    for name in nur:
        tier_szene()
        TIERE[name]()
        bpy.context.scene.render.filepath = os.path.join(AUS, name + ".png")
        bpy.ops.render.render(write_still=True)
print("fertig", MODUS)
