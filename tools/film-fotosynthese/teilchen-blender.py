"""Detailreiche Fassung (Probe): BILD=quer|chl, Aufruf: python gewebe.py -- test SAMPLES BREITE 0 0 AUS"""
import bpy, bmesh, math, os, random, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from film_teile import *
from mathutils import Vector, noise, Matrix
from scipy.spatial import Voronoi
BILD = os.environ.get("BILD", "quer")
sc = neu(); random.seed(4); rng = np.random.default_rng(4)
sc.cycles.max_bounces = 6; sc.cycles.transmission_bounces = 4
sc.view_settings.look = "AgX - Base Contrast"
sc.render.film_transparent = False

def N(v, s=0.0): return noise.noise(Vector((v[0] + s, v[1] - s * .7, (v[2] if len(v) > 2 else 0) + s * 1.3)))

def stoff(name, c1, c2, rau=.45, bump=.3, skala=20, durch=0.0, dfarbe=None, coat=0.0, flecken=None, streuung=0.0, sss=0.0, alpha=None):
    """Organisches Material: Farbe aus zwei Rauschlagen, Feinstruktur als Relief, je Objekt etwas anders."""
    m = bpy.data.materials.new(name); n = m.node_tree.nodes; l = m.node_tree.links; b = n["Principled BSDF"]
    tc = n.new("ShaderNodeTexCoord"); oi = n.new("ShaderNodeObjectInfo")
    ad = n.new("ShaderNodeVectorMath"); ad.operation = "ADD"; sk = n.new("ShaderNodeVectorMath"); sk.operation = "SCALE"; cb = n.new("ShaderNodeCombineXYZ")
    for i in range(3): l.new(oi.outputs["Random"], cb.inputs[i])
    l.new(cb.outputs[0], sk.inputs[0]); sk.inputs["Scale"].default_value = 37; l.new(tc.outputs["Object"], ad.inputs[0]); l.new(sk.outputs[0], ad.inputs[1])
    def nz(s, d=6, r=.6):
        k = n.new("ShaderNodeTexNoise"); k.inputs["Scale"].default_value = s; k.inputs["Detail"].default_value = d; k.inputs["Roughness"].default_value = r; l.new(ad.outputs[0], k.inputs["Vector"]); return k.outputs["Fac"]
    def rampe(f, a, z, ca, cz):
        k = n.new("ShaderNodeValToRGB"); e = k.color_ramp.elements; e[0].position = a; e[1].position = z; e[0].color = (*ca, 1); e[1].color = (*cz, 1); l.new(f, k.inputs[0]); return k.outputs[0]
    grob, fein = nz(skala * .22), nz(skala, 8, .7)
    f = rampe(grob, .3, .7, c1, c2)
    if flecken:
        vo = n.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value = flecken[0]; l.new(ad.outputs[0], vo.inputs["Vector"])
        k = n.new("ShaderNodeMix"); k.data_type = "RGBA"; l.new(rampe(vo.outputs["Distance"], .12, .42, (1, 1, 1), (0, 0, 0)), k.inputs["Factor"]); l.new(f, k.inputs["A"]); k.inputs["B"].default_value = (*flecken[1], 1); f = k.outputs["Result"]
    if streuung:
        hs = n.new("ShaderNodeHueSaturation"); mr = n.new("ShaderNodeMapRange"); mr.inputs[3].default_value = 1 - streuung; mr.inputs[4].default_value = 1 + streuung; l.new(oi.outputs["Random"], mr.inputs[0]); l.new(mr.outputs[0], hs.inputs["Value"])
        m2 = n.new("ShaderNodeMapRange"); m2.inputs[3].default_value = .5 + .05 * streuung; m2.inputs[4].default_value = .5 - .05 * streuung; l.new(oi.outputs["Random"], m2.inputs[0]); l.new(m2.outputs[0], hs.inputs["Hue"]); l.new(f, hs.inputs["Color"]); f = hs.outputs[0]
    l.new(f, b.inputs["Base Color"]); l.new(rampe(fein, .3, .75, (rau - .15,) * 3, (rau + .2,) * 3), b.inputs["Roughness"])
    bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = .02
    l.new(fein, bp.inputs["Height"]); l.new(bp.outputs[0], b.inputs["Normal"])
    b.inputs["Coat Weight"].default_value = coat; b.inputs["Coat Roughness"].default_value = .12
    if sss: b.inputs["Subsurface Weight"].default_value = sss; b.inputs["Subsurface Radius"].default_value = (.05, .1, .02)
    aus = b.outputs[0]
    if durch:
        t = n.new("ShaderNodeBsdfTranslucent"); t.inputs[0].default_value = (*(dfarbe or c2), 1); l.new(bp.outputs[0], t.inputs["Normal"]); mx = n.new("ShaderNodeMixShader"); mx.inputs[0].default_value = durch; l.new(aus, mx.inputs[1]); l.new(t.outputs[0], mx.inputs[2]); aus = mx.outputs[0]
    if alpha is not None:
        t = n.new("ShaderNodeBsdfTransparent"); mx = n.new("ShaderNodeMixShader"); mx.inputs[0].default_value = alpha; l.new(t.outputs[0], mx.inputs[1]); l.new(aus, mx.inputs[2]); aus = mx.outputs[0]
    l.new(aus, n["Material Output"].inputs[0]); return m

def rund(poly, schrumpf, n=84, glaett=2):
    """Vieleck -> verkleinert, geglättet, gleichmäßig abgetastet."""
    p = np.array(poly, float); c = p.mean(0)
    for _ in range(glaett):
        q = np.roll(p, -1, 0); p = np.stack([.8 * p + .2 * q, .2 * p + .8 * q], 1).reshape(-1, 2)
    d = np.linalg.norm(np.roll(p, -1, 0) - p, axis=1); s = np.concatenate([[0], np.cumsum(d)]); pp = np.vstack([p, p[:1]])
    t = np.linspace(0, s[-1], n, endpoint=False); p = np.stack([np.interp(t, s, pp[:, k]) for k in (0, 1)], 1)
    tg = np.roll(p, -1, 0) - np.roll(p, 1, 0); tg /= np.linalg.norm(tg, axis=1)[:, None] + 1e-9; nr = np.stack([tg[:, 1], -tg[:, 0]], 1)
    if ((p - c) * nr).sum() < 0: nr = -nr
    return p - nr * schrumpf, nr

def zelle(poly, y0, tief, wand, mw, mi, saat, schrumpf=.012, wellig=.012, form=1.0):
    p, nr = rund(poly, schrumpf); n = len(p)
    p = p + nr * np.array([N((x * 3, z * 3), saat) * wellig * 2.2 + N((x * 14, z * 14), saat) * wellig * .5 for x, z in p])[:, None]
    ymax = tief; stufen = [(-.55 * wand, ymax * .97, 0), (0, ymax * .72, 0), (0, .03, 0), (-.18 * wand, .004, 0), (-.5 * wand, -.004, 0), (-.82 * wand, .004, 0), (-wand, .03, 1)]
    for k in range(1, 7):
        a = k / 6 * math.pi / 2; stufen.append((-wand - form * tief * .55 * (1 - math.cos(a)) , .03 + tief * .62 * math.sin(a), 1))
    r0 = np.abs(p - p.mean(0)).min(0).min() if False else None
    bm = bmesh.new(); R = []
    c = p.mean(0); rad = np.linalg.norm(p - c, axis=1).min()
    for off, y, _ in stufen:
        off = max(off, -.78 * rad); ring = []
        for i in range(n):
            q = p[i] + nr[i] * off; j = N((q[0] * 9, y * 9, q[1] * 9), saat) * .014 + (N((q[0] * 30, 3, q[1] * 30), saat) * .010 if y < .02 else 0)
            ring.append(bm.verts.new((q[0], y0 + y + j, q[1])))
        R.append(ring)
    for s, (a, b) in enumerate(zip(R, R[1:])):
        for i in range(n): bm.faces.new([a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]]).material_index = stufen[s + 1][2]
    m = bm.verts.new((c[0], y0 + stufen[-1][1] + .02, c[1]))
    for i in range(n): bm.faces.new([R[-1][i], R[-1][(i + 1) % n], m]).material_index = 1
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new("Z"); bm.to_mesh(me); bm.free()
    o = objekt("Z", me, mw); o.data.materials.append(mi); glatt(o); return p, nr

def klumpen(r, s, stauch=(1, 1, 1), sub=4, rauh=.16):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1)
    for v in bm.verts:
        k = 1 + rauh * N(v.co * 1.1, s) + rauh * .35 * N(v.co * 3.2, s); v.co = Vector((v.co.x * k * stauch[0], v.co.y * k * stauch[1], v.co.z * k * stauch[2])) * r
    me = bpy.data.meshes.new("K"); bm.to_mesh(me); bm.free()
    for f in me.polygons: f.use_smooth = True
    return me

def setz(me, m, ort, rot=None, gr=1.0):
    if not me.materials: me.materials.append(m)
    o = bpy.data.objects.new("i", me); sc.collection.objects.link(o); o.location = ort
    if rot is not None: o.rotation_euler = rot
    o.scale = (gr,) * 3 if isinstance(gr, (int, float)) else gr; return o

def abschluss(ort, ziel, linse, blende, fokus=None):
    cam = kamera(ort, ziel, linse); cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = blende
    cam.data.dof.focus_distance = (Vector(fokus or ziel) - Vector(ort)).length; return cam

def zeichen():
    """Zeichen wie in Stunde 13, aber aus glaubhaftem Material: matt, leicht uneben, alle verschieden."""
    def form(me, k, s):
        for v in me.vertices: v.co = v.co * (1 + k * N(v.co * (1.2 / max(1e-6, v.co.length)), s))
        for f in me.polygons: f.use_smooth = True
        return me
    ku, tr = [], []
    for s in range(3):
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.7); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.3, segments=4, affect="EDGES", profile=.6); me = bpy.data.meshes.new("w"); bm.to_mesh(me); bm.free(); ku.append(form(me, .10, s * 4))
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=24, radius=1)
        for v in bm.verts:
            t = math.acos(max(-1, min(1, v.co.z))); q = math.sin(t / 2) ** 1.4; v.co = Vector((v.co.x * q, v.co.y * q, v.co.z * 1.25))
        me = bpy.data.meshes.new("t"); bm.to_mesh(me); bm.free(); tr.append(form(me, .06, s * 4))
    MK = stoff("CO2", (.40, .40, .39), (.58, .58, .56), .6, .5, 3, 0, None, .1)
    MW = mat("H2O", (.16, .46, .80), rau=.04); b = MW.node_tree.nodes["Principled BSDF"]; b.inputs["Transmission Weight"].default_value = .55; b.inputs["IOR"].default_value = 1.33; b.inputs["Coat Weight"].default_value = .6
    return ku, tr, MK, MW

def stoffe_quer():
    ku, tr, MK, MW = zeichen(); q = random.Random(2)
    for x, z in [(.76, -2.02), (.73, -1.70), (.80, -1.36), (.66, -1.05), (.74, -.74), (.60, -.44), (.70, -.16)]: setz(q.choice(ku), MK, (x + q.uniform(-.05, .05), q.uniform(-.06, .05), z), [q.uniform(0, 3) for _ in "xyz"], q.uniform(.040, .047))
    for x, z in [(-1.95, -.50), (-1.62, -.28), (-1.28, .02), (-.92, .26), (-.50, .42), (-.05, .55), (.34, .60)]: setz(q.choice(tr), MW, (x, q.uniform(-.10, -.04), z), (q.uniform(-.2, .2), q.uniform(-.4, .4), 0), q.uniform(.048, .056))

def molekuele():
    """Teilchen-Modelle (Kalottenmodelle): Kohlenstoff dunkelgrau, Sauerstoff rot, Wasserstoff weiß. Form und Winkel berechnet (RDKit)."""
    import json
    daten = json.load(open('molekuele.json')); RAD = {"C": 1.0, "O": .92, "H": .66}
    M = {"C": stoff("At_C", (.030, .032, .035), (.075, .078, .082), .48, .22, 5, 0, None, .25), "O": stoff("At_O", (.50, .018, .012), (.68, .040, .025), .42, .22, 5, 0, None, .3, None, 0, .15), "H": stoff("At_H", (.70, .69, .65), (.86, .85, .80), .45, .22, 5, 0, None, .25, None, 0, .2)}
    erg = {}
    for name, atome in daten.items():
        p = np.array([a[1:] for a in atome]); p -= p.mean(0); vt = np.linalg.svd(p.T @ p)[2]; vt[2] *= np.sign(np.linalg.det(vt)); p = p @ vt.T; teile = bmesh.new()
        slot = {"C": 0, "O": 1, "H": 2}
        for (el, *_), q in zip(atome, p):
            b2 = bmesh.new(); bmesh.ops.create_icosphere(b2, subdivisions=4, radius=1)
            for v in b2.verts: v.co = v.co * RAD[el] * (1 + .018 * N(v.co * 2.2, q[0] * 5)) + Vector(q)
            for f in b2.faces: f.material_index = slot[el]; f.smooth = True
            me = bpy.data.meshes.new("a"); b2.to_mesh(me); b2.free(); teile.from_mesh(me)
        me = bpy.data.meshes.new(name); teile.to_mesh(me); teile.free()
        for k in "COH": me.materials.append(M[k])
        erg[name] = me
    return erg

def setz_mol(me, ort, rot, gr):
    o = bpy.data.objects.new("m", me); sc.collection.objects.link(o); o.location = ort; o.rotation_euler = rot; o.scale = (gr,) * 3; return o

def stoffe_chl():
    mo = molekuele(); q = random.Random(8); G = .118; kip = lambda: (q.uniform(-.7, .7), q.uniform(-1.2, 1.2), q.uniform(-.5, .5))
    for x, z in [(-2.62, 1.22), (-3.12, .98), (-2.72, .66), (-3.38, .52), (-2.92, .22), (-3.52, 1.42)]: setz_mol(mo["h2o"], (x * .94, q.uniform(-.35, .1), z), (math.pi / 2 + q.uniform(-.3, .3), q.uniform(-1.2, 1.2), q.uniform(-.3, .3)), G)
    for x, z in [(-2.72, -.34), (-3.36, -.28), (-2.86, -.82), (-3.46, -.80), (-2.62, -1.24), (-3.22, -1.34)]: setz_mol(mo["co2"], (x * .94, q.uniform(-.35, .1), z), kip(), G)
    for x, z in [(2.62, .95), (3.10, 1.22), (3.30, .72), (2.80, .42), (3.46, .22), (2.98, -.02)]: setz_mol(mo["o2"], (x * .94, q.uniform(-.35, .1), z), kip(), G)
    setz_mol(mo["zucker"], (2.86, -.3, -1.06), (math.pi / 2 - .25, .25, .1), G * 1.06)

def mol():
    sc.render.film_transparent = True; welt((.80, .85, .90), .7); stoffe_chl()
    licht("SUN", (-2.6, -3.6, 5), (0, 0, 0), 3.4, (1.0, .97, .92), winkel=8); licht("AREA", (5, -6, 1), (0, 0, 0), 260, (.92, .96, 1.0), groesse=5)
    cam = kamera((0, -10.2, 0), (0, 0, 0), 50)

def leicht_teile():
    """Einfache Zeichen für Klasse 7. T = Teilchen (eine Farbe je Stoff), A = Alltag (Blase, Tropfen, Zuckerstück)."""
    m = lambda n, a, b, sss=.12: stoff(n, a, b, .42, .18, 5, 0, None, .25, None, 0, sss * .3)
    BL = m("sO2", (.01, .13, .55), (.02, .20, .68)); GR = m("sCO2", (.05, .055, .06), (.09, .095, .10)); GR2 = m("sCO2b", (.30, .31, .32), (.40, .41, .42)); TU = m("sH2O", (.0, .27, .33), (.01, .36, .42)); TU2 = m("sH2Ob", (.35, .72, .76), (.48, .82, .85)); OR = m("sZ", (.85, .22, .005), (.95, .32, .01))
    HELL = mat("hell", (.98, .98, .95), rau=.6, emis=((1, 1, 1), .55)); DUNKEL = mat("dunkel", (.012, .03, .02), rau=.6)
    def glas(n, f, tr, rand):
        """Blase: innen fast durchsichtig, Rand kräftig."""
        k = bpy.data.materials.new(n); nt = k.node_tree; no = nt.nodes; l = nt.links; b = no["Principled BSDF"]; b.inputs["Base Color"].default_value = (*f, 1); b.inputs["Roughness"].default_value = .12; b.inputs["Coat Weight"].default_value = 1
        lw = no.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value = .5; rp = no.new("ShaderNodeValToRGB"); e = rp.color_ramp.elements; e[0].position = .30; e[0].color = (tr,) * 3 + (1,); e[1].position = .85; e[1].color = (rand,) * 3 + (1,)
        t = no.new("ShaderNodeBsdfTransparent"); mx = no.new("ShaderNodeMixShader"); l.new(lw.outputs["Facing"], rp.inputs[0]); l.new(rp.outputs[0], mx.inputs[0]); l.new(t.outputs[0], mx.inputs[1]); l.new(b.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], no["Material Output"].inputs[0]); return k
    B1 = glas("bO2", (.20, .55, .95), .55, 1); B2 = glas("bCO2", (.10, .11, .12), .72, 1)
    kug = klumpen(1, 3, (1, 1, 1), 5, .012)
    def ball(x, y, z, r, ma):
        me = kug.copy(); me.materials.clear(); me.materials.append(ma); o = bpy.data.objects.new("b", me); sc.collection.objects.link(o); o.location = (x, y, z); o.scale = (r,) * 3; return o
    TX = []
    def text(t, x, y, z, g, ma):
        TX.append([t, x, z, g, ma.name.split(".")[0]]); return
        c = bpy.data.curves.new("t", "FONT"); c.body = t; c.font = F; c.size = g; c.align_x = "CENTER"; c.align_y = "CENTER"; c.extrude = .004 * g; o = bpy.data.objects.new("t", c); sc.collection.objects.link(o); o.location = (x, y, z); o.rotation_euler = (math.pi / 2, 0, 0); o.data.materials.append(ma); o.visible_shadow = False
    ku, tr, _, _ = zeichen()
    def zeig(art, st, x, z, g):
        """art T oder A, st = Stoff, g = Größe."""
        P = lambda dx, dz, r, ma, dy=0: ball(x + dx * g, dy * g, z + dz * g, r * g, ma)
        if art == "T":
            if st == "o2": P(-.52, 0, .68, BL); P(.52, 0, .68, BL); text("O₂", x, -.86 * g, z, .95 * g, HELL)
            if st == "co2": P(-.98, 0, .56, GR2, .1); P(.98, 0, .56, GR2, .1); P(0, 0, .78, GR); text("CO₂", x, -.92 * g, z, .74 * g, HELL)
            if st == "h2o": P(-.62, -.52, .40, TU2, .05); P(.62, -.52, .40, TU2, .05); P(0, .1, .80, TU); text("H₂O", x, -.90 * g, z + .1 * g, .74 * g, HELL)
            if st == "kugel": P(0, 0, .72, OR)
            if st == "rest": P(0, 0, .40, TU2)
            if st == "zucker":
                for k in range(6): w = math.pi / 6 + k * math.pi / 3; P(1.08 * math.cos(w), 1.08 * math.sin(w), .72, OR)
                text("Zucker", x, -.95 * g, z, .86 * g, DUNKEL)
        else:
            if st == "o2": P(0, 0, .92, B1); text("O₂", x, -1.05 * g, z, .95 * g, DUNKEL)
            if st == "co2": P(0, 0, .92, B2); text("CO₂", x, -1.05 * g, z, .82 * g, HELL)
            if st == "h2o":
                me = tr[0].copy(); me.materials.append(TU); o = bpy.data.objects.new("d", me); sc.collection.objects.link(o); o.location = (x, 0, z); o.scale = (.95 * g,) * 3; text("H₂O", x, -1.02 * g, z - .28 * g, .66 * g, HELL)
            if st == "zucker":
                me = klumpen(1, 5, (1, 1, 1), 2, .01); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=2); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.14, segments=3, affect="EDGES", profile=.5); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=6, use_grid_fill=True)
                for v in bm.verts: v.co = Vector((v.co.x * 1.5, v.co.y * .7, v.co.z * .95)) + Vector((N(v.co * 9, 1), N(v.co * 9, 2), N(v.co * 9, 3))) * .05
                me = bpy.data.meshes.new("z"); bm.to_mesh(me); bm.free(); ZU = stoff("Zuckerstueck", (.80, .78, .72), (.95, .94, .90), .5, 1.0, 14, .2, (1, 1, .95), .2, None, 0, .3); me.materials.append(ZU); o = bpy.data.objects.new("z", me); sc.collection.objects.link(o); o.location = (x, .1 * g, z); o.scale = (g,) * 3; o.rotation_euler = (.12, 0, -.10); text("Zucker", x, -.90 * g, z, .80 * g, DUNKEL)
    zeig.TX = TX; return zeig

def licht_mol():
    sc.render.film_transparent = True; sc.view_settings.look = "AgX - Medium High Contrast"; sc.view_settings.exposure = -.35; welt((.80, .85, .90), .55); licht("SUN", (-2.6, -4.6, 5), (0, 0, 0), 3.4, (1.0, .97, .92), winkel=8); licht("AREA", (5, -6, 1), (0, 0, 0), 260, (.92, .96, 1.0), groesse=5)

def karte():
    zeig = leicht_teile(); licht_mol(); art = os.environ["ART"]
    for st, x, g in ((("kugel", -2.0, .78), ("rest", 1.0, .72)) if os.environ.get("EINZELN") else (("co2", -4.0, .72), ("h2o", -1.45, .72), ("o2", .85, .72), ("zucker", 3.75, .78))): zeig(art, st, x, 0, g)
    cam = kamera((0, -20, 0), (0, 0, 0), 62); sc.render.resolution_y = int(RES * .26); import json; json.dump(zeig.TX, open(AUS + "/tx.json", "w"))

def leicht():
    zeig = leicht_teile(); licht_mol(); art = os.environ["ART"]; q = random.Random(4); j = lambda: q.uniform(-.05, .05)
    for x, z in [(-3.18, 1.55), (-2.52, 1.45), (-3.22, .95), (-2.62, .82), (-3.12, .36), (-2.90, -.10)]: zeig(art, "h2o", x + j(), z + j(), .20)
    for x, z in [(-3.14, -.62), (-2.48, -.72), (-3.10, -1.10), (-2.42, -1.20), (-3.14, -1.58), (-2.46, -1.66)]: zeig(art, "co2", x + j(), z + j(), .19)
    for x, z in [(2.48, 1.50), (3.12, 1.60), (2.66, 1.02), (3.24, .98), (2.82, .50), (3.20, .08)]: zeig(art, "o2", x + j(), z + j(), .215)
    zeig(art, "zucker", 2.86, -1.12, .30 if art == "T" else .34); import json; json.dump(zeig.TX, open(AUS + "/tx.json", "w"))
    kamera((0, -20, 0), (0, 0, 0), 98)

def nah():
    welt((.55, .65, .52), .5); mo = molekuele(); mo_ = [("co2", -3.55, (.25, .18, .3)), ("h2o", -1.45, (math.pi / 2, .35, 0)), ("o2", .45, (.2, -.35, .35)), ("zucker", 3.0, (math.pi / 2 - .25, .2, .1))]
    for n, x, ro in mo_: setz_mol(mo[n], (x, 0, 0), ro, .37)
    PM = stoff("Blase", (.5, .56, .34), (.66, .70, .46), .3, .2, 8, .5, None, .5, None, .3); pt = klumpen(1, 5, (1, 1, 1), 3, .2); q = random.Random(3)
    for _ in range(260): setz(pt, PM, (q.uniform(-9, 9), q.uniform(1.5, 9), q.uniform(-5, 5)), None, q.uniform(.02, .09))
    C = stoff("Chl", (.07, .20, .03), (.15, .33, .06), .75, .5, 5, .35, (.22, .5, .06), 0, None, .25)
    for x, z in ((-6, 2.6), (2, -4.2), (8, 2.2)): setz(klumpen(1, x, (1.5, .9, .7), 5, .12), C, (x, 7.5, z), (.2, x * .1, 0), 2.1)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 13, 0), rotation=(math.radians(90), 0, 0)); g = bpy.context.object; g.scale = (60, 40, 1); g.data.materials.append(stoff("Plasma", (.16, .25, .07), (.38, .47, .19), .9, 0, 1.1))
    licht("SUN", (-2.6, -2.6, 5), (0, 0, 0), 3.6, (1.0, .94, .80), winkel=6); licht("AREA", (5, -6, 1), (0, 0, 0), 420, (.90, .96, 1.0), groesse=5); licht("AREA", (0, 7, 6), (0, 0, 0), 600, (.95, 1.0, .8), groesse=5)
    abschluss((0, -13, .9), (0, 0, 0), 48, .12, (0, -.3, 0))

def quer():
    welt((.55, .68, .72), .32)
    W = stoff("Wand", (.44, .55, .22), (.62, .68, .36), .42, .35, 38, .45, (.62, .78, .26), .35)
    I = stoff("Innen", (.22, .34, .10), (.36, .47, .17), .5, .25, 22, .45, (.40, .62, .14), .25)
    WE = stoff("WandE", (.66, .68, .46), (.80, .79, .60), .35, .3, 40, .5, (.85, .88, .62), .5); IE = stoff("InnenE", (.48, .54, .36), (.62, .66, .46), .4, .2, 25, .5, (.72, .80, .50), .4)
    C = stoff("Chl", (.035, .17, .012), (.10, .30, .03), .38, .45, 7, .22, (.16, .5, .03), .45, (4.2, (.012, .075, .008)), .45)
    K = stoff("Kern", (.20, .29, .10), (.34, .43, .16), .55, .5, 9, .5, (.7, .7, .4), .3)
    XY = stoff("Holz", (.44, .33, .17), (.66, .55, .32), .5, .5, 45, .3, (.7, .55, .3), .1); XI = stoff("HolzI", (.12, .11, .07), (.22, .20, .12), .5, .5, 40, 0)
    PH = stoff("Sieb", (.50, .55, .30), (.66, .66, .42), .45, .3, 40, .4, None, .3); PI = stoff("SiebI", (.26, .31, .14), (.38, .42, .20), .5, .3, 30, .2)
    chl = [klumpen(1, s * 7.7, (1.25, 1.0, .55), 3, .22) for s in range(8)]
    def fuell(p, nr, y0, tief, dichte=1.0, wand=.03, gr=.058):
        s = random.uniform(0, 3); n = len(p); um = np.linalg.norm(np.roll(p, -1, 0) - p, axis=1).sum()
        for lage in range(3):
            for k in range(int(um / (gr * 2.5) * dichte)):
                if random.random() < .22: continue
                i = random.randrange(n); q = p[i] - nr[i] * (wand + gr * .55 + tief * .5 * (lage / 3) ** 2.2 * .55); y = y0 + .05 + tief * (.04 + .20 * lage) + random.uniform(0, .06)
                w = math.atan2(nr[i][1], nr[i][0])
                e = (random.uniform(-.3, .3), math.pi / 2 - w + random.uniform(-.45, .45), random.uniform(-.4, .4) + (.5 * lage))
                setz(random.choice(chl), C, (q[0], y, q[1]), e, gr * random.uniform(.72, 1.18))
        c = p.mean(0); ext = (p.max(0) - p.min(0)) / 2
        for k in range(int(ext[0] * ext[1] / (gr * gr) * .16 * dichte)):
            q = c + (rng.random(2) * 2 - 1) * ext * .62; setz(random.choice(chl), C, (q[0], y0 + tief * .60 + random.uniform(-.05, .0), q[1]), (math.pi / 2 + random.uniform(-.5, .5), random.uniform(0, 3), 0), gr * random.uniform(.7, 1.1))
    def kasten(x0, x1, z0, z1, j=.05, bauch=.0):
        m = (z0 + z1) / 2; r = lambda: random.uniform(-j, j)
        return [(x0 + r() + .05, z0 + r()), (x1 + r() - .05, z0 + r()), (x1 + bauch + r() * .4, m + r()), (x1 + r() * .5, z1 + r() * .4), (x0 + r() * .5, z1 + r() * .4), (x0 - bauch + r() * .4, m + r())]
    # Drei Tiefenlagen, die hinteren verdeckt und unscharf
    for lage, y0 in enumerate((0.0, .62, 1.25)):
        x = -4.3 + .21 * lage
        while x < 4.2:                                  # Palisadengewebe
            b = random.uniform(.36, .54); z0 = random.uniform(.02, .34); z1 = 1.72 + random.uniform(-.04, .04)
            if random.random() < .30:                   # manche Säulen bestehen aus zwei Zellen
                t = random.uniform(.8, 1.1); teile = [(z0, t - .01), (t + .01, z1)]
            else: teile = [(z0, z1)]
            for a, e in teile:
                p, nr = zelle(kasten(x, x + b, a, e, .03, .012), y0 + random.uniform(-.03, .05), .5, .026, W, I, random.uniform(0, 90))
                if lage < 2: fuell(p, nr, y0, .5, 1.25 if lage == 0 else .6)
                if lage == 0 and random.random() < .3: setz(klumpen(1, x * 3, (1, .8, 1.1), 3, .1), K, (x + b * .5, .24, random.uniform(a + .3, e - .3)), None, .085)
            x += b + random.uniform(.0, .035)
        x = -4.4 - .3 * lage                            # obere Epidermis
        while x < 4.2:
            b = random.uniform(.55, .95); zelle([(x, 1.78), (x + b, 1.77), (x + b - .02, 2.02), (x + b * .7, 2.12 + random.uniform(-.02, .03)), (x + b * .3, 2.12), (x + .02, 2.03)], y0, .5, .034, WE, IE, random.uniform(0, 90)); x += b
        pts = []                                        # Schwammgewebe: unregelmäßig, mit Hohlräumen
        for _ in range(6000):
            q = (random.uniform(-4.2, 4.2), random.uniform(-1.45, .05))
            if all(math.hypot(q[0] - a, (q[1] - c_) * 1.25) > .50 for a, c_ in pts): pts.append(q)
        rand_ = [(x_, z_) for x_ in np.arange(-5.5, 5.5, .5) for z_ in (-2.2, .7)] + [(s * 4.9, z_) for s in (-1, 1) for z_ in np.arange(-2, .7, .5)]
        V = Voronoi(np.array(pts + rand_))
        for i, (cx, cz) in enumerate(pts):
            if lage < 2 and abs(cx - .75) < .26 + .22 * (cz + 1.5) and cz < -.35: continue     # Hohlraum über der Spaltöffnung
            if lage == 0 and math.hypot((cx + 1.75) / 1.05, (cz + .62) / .82) < 1: continue       # Platz für das Leitbündel
            reg = V.regions[V.point_region[i]]
            if -1 in reg: continue
            pg = V.vertices[reg]; w = np.arctan2(pg[:, 1] - cz, pg[:, 0] - cx); pg = pg[np.argsort(w)]; pg = np.clip(pg, [-9, -1.55], [9, .2])
            # Arme: abwechselnd eingezogen, so entstehen Lücken
            q = []
            for a, b_ in zip(pg, np.roll(pg, -1, 0)):
                m = (a + b_) / 2; q += [a + (np.array([cx, cz]) - a) * random.uniform(.16, .46), m + (np.array([cx, cz]) - m) * random.uniform(-.02, .14)]
            p, nr = zelle(q, y0 + random.uniform(-.06, .16), .42, .024, W, I, random.uniform(0, 90), .006, .02)
            if lage < 2: fuell(p, nr, y0 + .05, .42, .8 if lage == 0 else .5)
        for a, e in ((-4.4, .50), (1.0, 4.3)):          # untere Epidermis
            x = a
            while x < e - .05:
                b = min(random.uniform(.5, .85), e - x); b = e - x if e - x - b < .3 else b
                zelle([(x, -1.62), (x + b, -1.61), (x + b, -1.80), (x + b * .6, -1.90), (x + b * .3, -1.90), (x, -1.82)], y0, .5, .03, WE, IE, random.uniform(0, 90)); x += b
        if lage == 0:
            for s in (-1, 1):                           # Schließzellen mit verdickter Innenwand
                p, nr = zelle([(.75 + s * .055, -1.62), (.75 + s * .05, -1.75), (.75 + s * .10, -1.88), (.75 + s * .22, -1.86), (.75 + s * .25, -1.72), (.75 + s * .16, -1.60)], -.03, .4, .034, W, I, 7 + s, .002)
                fuell(p, nr, -.02, .3, .8, gr=.036)
    # Leitbündel: Scheide, Gefäße, Siebteil, dicht gepackt
    LB = np.array([-1.75, -.62]); pts = []; pr = []
    for _ in range(9000):
        w, r = random.uniform(0, 6.283), math.sqrt(random.random()); q = np.array([math.cos(w) * .86 * r, math.sin(w) * .66 * r])
        oben = q[1] > -.05; ab = .165 if oben and abs(q[0]) < .6 and r < .75 else .085
        if r > .84: ab = .15
        if all(np.hypot(*(q - a)) > (ab + b_) / 2 * 1.02 for a, b_ in zip(pts, pr)): pts.append(q); pr.append(ab)
    ring = [np.array([math.cos(w) * 1.0, math.sin(w) * .8]) for w in np.linspace(0, 6.283, 30)[:-1]]
    V = Voronoi(np.array(pts + ring))
    for i, q in enumerate(pts):
        reg = V.regions[V.point_region[i]]
        if -1 in reg: continue
        pg = V.vertices[reg] + LB; w = np.arctan2(pg[:, 1] - LB[1] - q[1], pg[:, 0] - LB[0] - q[0]); pg = pg[np.argsort(w)]; r = math.hypot(q[0] / .86, q[1] / .66); xyl = pr[i] > .16
        zelle(pg, -.02 + random.uniform(-.015, .015), .5, .030 if xyl else .016, XY if xyl else (W if r > .84 else PH), XI if xyl else (I if r > .84 else PI), i, .003, .006, form=.12 if xyl else .5)
    # Wachsschicht oben
    ob = [(x, 2.17 + .035 * N((x * 2.2, 0), 3) + .012 * N((x * 11, 0), 5)) for x in np.linspace(-5, 5, 300)]; un = [(x, 2.09 + .02 * N((x * 2.2, 0), 8)) for x, _ in ob]
    o = profil("Wachs", ob, un, -.01, 1.8, stoff("Wachs", (.72, .70, .46), (.86, .82, .60), .25, .25, 30, .5, (.95, .9, .6), .8)); 
    # dahinter weiteres Gewebe als unscharfer, heller Grund statt Schwarz
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 2.1, .1), rotation=(math.radians(90), 0, 0)); g = bpy.context.object; g.scale = (14, 3.9, 1); g.data.materials.append(stoff("Grund", (.05, .10, .02), (.14, .24, .05), .7, 0, 9))
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 9, 0), rotation=(math.radians(90), 0, 0)); g = bpy.context.object; g.scale = (60, 30, 1); g.data.materials.append(stoff("Luft", (.42, .52, .46), (.62, .68, .56), .9, 0, 1.2))
    licht("SUN", (-2.2, -2.0, 6), (0, 0, 0), 5.2, (1.0, .92, .76), winkel=3); licht("AREA", (3.5, -5, 2.0), (0, 0, 0), 300, (.86, .93, 1.0), groesse=4); licht("AREA", (0, 5, 5), (0, .5, .5), 420, (1.0, .97, .80), groesse=4)
    stoffe_quer(); sc.view_settings.exposure = .22; sc.view_settings.look = "AgX - Medium High Contrast"
    abschluss((.25, -7.5, .55), (0, 0, .13), 36, .20, (0, .05, .1))

def chloro():
    welt((.50, .62, .55), .34)
    H = stoff("Huelle", (.26, .40, .12), (.40, .54, .20), .35, .35, 16, .5, (.46, .66, .16), .55); S = stoff("Stroma", (.34, .46, .17), (.48, .58, .25), .5, .7, 24, .35, (.26, .46, .08), .25)
    G = [stoff("Gran%d" % i, a, b, .36, .28, 26, .28, (.20, .62, .04), .35, None, .28) for i, (a, b) in enumerate([((.030, .17, .010), (.07, .26, .02)), ((.045, .20, .012), (.10, .30, .03))])]
    LA = stoff("Lamelle", (.06, .20, .02), (.12, .30, .04), .4, .3, 20, .4, (.25, .6, .06), .3); ST = stoff("Staerke", (.40, .42, .22), (.54, .55, .32), .65, .5, 14, .35, (.8, .8, .5), 0, None, .08); FT = stoff("Fett", (.42, .34, .08), (.58, .48, .14), .25, .1, 10, .2, None, .6, None, .2)
    C = stoff("Chl", (.07, .20, .03), (.15, .33, .06), .75, .5, 9, .35, (.22, .5, .06), 0, None, .25); WA = stoff("Wand", (.46, .55, .24), (.64, .68, .38), .45, .6, 14, .5, (.62, .78, .26), .3)
    RX, RY, RZ = 2.25, 1.05, .98
    bieg = lambda x: .20 * math.cos(x * .85 + .2) - .12
    def verz(co, s):
        w = math.atan2(co.z / RZ, co.x / RX); k = 1 + .06 * N((math.cos(w) * 1.7, math.sin(w) * 1.7, 2), s) + .012 * N(co * 5, s); return Vector((co.x * k, co.y, co.z * k + bieg(co.x)))
    def halb(k, m, d, vor):
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=200, v_segments=100, radius=1); bmesh.ops.rotate(bm, verts=bm.verts, matrix=Matrix.Rotation(math.pi / 2, 3, "X"))
        for v in bm.verts: v.co = Vector((v.co.x * RX * k, v.co.y * RY * k, v.co.z * RZ * k))
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, vor, 0), plane_no=(0, -1, 0), clear_outer=True)
        me = bpy.data.meshes.new("h"); bm.to_mesh(me); bm.free(); o = objekt("h", me, m); md = o.modifiers.new("s", "SOLIDIFY"); md.thickness = d; md.offset = -1; bv = o.modifiers.new("b", "BEVEL"); bv.width = d * .4; bv.segments = 2; bv.limit_method = "ANGLE"
        bpy.context.view_layer.objects.active = o
        for q in ("s", "b"): bpy.ops.object.modifier_apply(modifier=q)
        for v in o.data.vertices: v.co = verz(v.co, 3.3) + Vector((0, .035 * N(v.co * 3, 6) + .012 * N(v.co * 12, 2), 0))
        glatt(o)
    halb(1.0, H, .024, 0); halb(.968, H, .022, .01); halb(.935, S, .03, .06)
    # Grana: viele, verschieden groß, Scheiben ungleich
    sch = []
    for s in range(14):
        bm = bmesh.new(); n = 34; R = []
        for r, z in ((0, .5), (.80, .5), (.95, .30), (1, 0), (.95, -.30), (.80, -.5), (0, -.5)):
            R.append([bm.verts.new((r * math.cos(6.2832 * i / n) * (1 + .13 * N((math.cos(6.2832 * i / n) * 1.6, math.sin(6.2832 * i / n) * 1.6), s * 5.1)), r * math.sin(6.2832 * i / n) * (1 + .13 * N((math.cos(6.2832 * i / n) * 1.6, math.sin(6.2832 * i / n) * 1.6), s * 5.1)), z)) for i in range(n)])
        for a, b in zip(R, R[1:]):
            for i in range(n): bm.faces.new([a[i], b[i], b[(i + 1) % n], a[(i + 1) % n]])
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new("s"); bm.to_mesh(me); bm.free()
        for f in me.polygons: f.use_smooth = True
        me.materials.append(G[s % 2]); sch.append(me)
    stae = [(-.62, .32, -.28, .22, .1), (.80, .36, .24, .25, .1)]
    for x, y, z, a, b in stae: setz(klumpen(1, x * 9, (1, .7, .46), 4, .10), ST, (x, y - .05, z + bieg(x)), (0, random.uniform(-.15, .15), 0), a)
    gr = []
    for _ in range(6000):
        x, z = random.uniform(-2.0, 2.0), random.uniform(-.80, .80); r = random.uniform(.12, .20)
        if (x / 1.93) ** 2 + (z / .74) ** 2 > 1: continue
        if any(((x - a) / (h + .13)) ** 2 + ((z - c_) / (.46 * h + .15)) ** 2 < 1 for a, _, c_, h, _ in stae): continue
        if all(abs(x - a) > (r + q) * .92 or abs(z - c_) > .275 for a, _, c_, q, _ in gr): gr.append((x, random.uniform(.10, .34), z, r, random.randint(5, 11)))
    D = .0235
    for x, y, z, r, n in gr:
        k = -math.atan(.17 * -math.sin(x * .85 + .2)) if False else .17 * math.sin(x * .85 + .2) + random.uniform(-.09, .09); n = min(n, 11)
        for i in range(n):
            t = (i - (n - 1) / 2) * D; o = setz(random.choice(sch), G[0], (x + math.sin(k) * t + random.uniform(-.008, .008), y, z + bieg(x) + math.cos(k) * t), (random.uniform(-.03, .03), k, random.uniform(0, 6)), None or (r * random.uniform(.90, 1.06), r * random.uniform(.90, 1.06), D * .80))
    # Lamellen: dünne, gewellte Häute, die Stapel verbinden
    for i, (x, y, z, r, n) in enumerate(gr):
        nb = sorted((g for g in gr if g[0] > x + .12), key=lambda g: math.hypot(g[0] - x, 2.4 * (g[2] - z)))[:2]
        for x2, y2, z2, r2, n2 in nb:
            if math.hypot(x2 - x, z2 - z) > .85: continue
            for q in range(random.randint(2, 3)):
                za, zb = z + random.uniform(-.4, .4) * min(n, 11) * D, z2 + random.uniform(-.4, .4) * min(n2, 11) * D; bm = bmesh.new(); vs = []
                for a in range(13):
                    t = a / 12; X = x + (x2 - x) * t; Z = za + (zb - za) * (t * t * (3 - 2 * t)) + bieg(X) + .02 * N((X * 4, q, z * 9), 2); Y = y + (y2 - y) * t
                    vs.append([bm.verts.new((X, Y - .085 + .19 * b + .015 * N((X * 5, b, q), i), Z + .006 * N((X * 9, b * 3), q))) for b in np.linspace(0, 1, 5)])
                for a in range(12):
                    for b in range(4): bm.faces.new([vs[a][b], vs[a + 1][b], vs[a + 1][b + 1], vs[a][b + 1]])
                me = bpy.data.meshes.new("l"); bm.to_mesh(me); bm.free(); o = objekt("l", me, LA); md = o.modifiers.new("s", "SOLIDIFY"); md.thickness = .007; glatt(o)
    f_ = klumpen(1, 3, (1, 1, 1), 2, .05); k_ = klumpen(1, 8, (1, 1, 1), 1, .2); R_ = stoff("Korn", (.20, .28, .10), (.30, .38, .16), .5, .1, 10, .2, None, .2, None, .4)
    for _ in range(2600):
        x, z = random.uniform(-2.0, 2.0), random.uniform(-.85, .85)
        if (x / 2.0) ** 2 + (z / .82) ** 2 > 1: continue
        if random.random() < .022: setz(f_, FT, (x, random.uniform(.08, .28), z + bieg(x)), None, random.uniform(.022, .045))
        else: setz(k_, R_, (x, random.uniform(.10, .55), z + bieg(x)), None, random.uniform(.007, .014))
    # Umgebung: Zellplasma, Nachbar-Chloroplasten, Zellwand, unscharf
    me = [klumpen(1, s * 3.1, (1.45, .9, .62), 5, .12) for s in range(4)]
    for x, y, z, g, w in [(-5.4, 5.2, 2.6, 1.5, .35), (.6, 5.8, 3.4, 1.6, -.15), (5.2, 5.0, 2.3, 1.5, .5), (4.9, 5.4, -1.5, 1.5, -.3), (-5.6, 5.0, -1.3, 1.5, -.35), (-.6, 5.6, -2.6, 1.6, .1)]: setz(random.choice(me), C, (x, y, z), (.2, w, .2), g)
    ob = [(x, -3.6 + .10 * N((x * .8, 0), 4) + .02 * N((x * 6, 0), 2)) for x in np.linspace(-9, 9, 200)]; profil("Wand", ob, [(x, z - .5) for x, z in ob], .2, 7, WA)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 8.5, 0), rotation=(math.radians(90), 0, 0)); g = bpy.context.object; g.scale = (40, 20, 1); g.data.materials.append(stoff("Plasma", (.16, .25, .07), (.38, .47, .19), .9, 0, 1.1))
    pt = klumpen(1, 5, (1, 1, 1), 2, .25); PM = stoff("Blase", (.5, .56, .34), (.66, .70, .46), .3, .2, 8, .5, None, .5, None, .3)
    for _ in range(420): setz(pt, PM, (random.uniform(-5, 5), random.uniform(.9, 5), random.uniform(-1.7, 3)), (random.random() * 3,) * 3, random.uniform(.008, .032))
    licht("SUN", (-2.6, -2.6, 5), (0, 0, 0), 4.6, (1.0, .92, .74), winkel=4); licht("AREA", (4, -4, 1), (0, 0, 0), 620, (.90, .96, 1.0), groesse=4); licht("AREA", (0, 4.5, 4.5), (0, 0, 0), 380, (.95, 1.0, .75), groesse=4)
    stoffe_chl(); sc.view_settings.exposure = .12; sc.view_settings.look = "AgX - Medium High Contrast"
    abschluss((0, -10.2, 1.95), (0, 0, .0), 50, .11, (0, .06, .05))

{"quer": quer, "chl": chloro, "nah": nah, "mol": mol, "karte": karte, "leicht": leicht}[BILD]()
los(lambda f: None, 0)
