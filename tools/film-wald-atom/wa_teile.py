"""Gemeinsame Teile des Films „Vom Wald bis zum Atom“: Bewegung, Lage der Namen, aufgeschnittene Zellen."""
import bpy, bmesh, math
from mathutils import Vector, noise
from film_teile import objekt, glatt, lage, weich


def raus(t, p=3):
    t = min(max(t, 0.0), 1.0); return 1 - (1 - t) ** p


def rein(t, p=3):
    t = min(max(t, 0.0), 1.0); return t ** p


def fahrt(t):
    """Kamerafahrt: langsam an, lange sanft ab."""
    t = min(max(t, 0.0), 1.0); return weich(t ** 0.80)


def bahnen(setze, ziele):
    """Lage der Namen über die Zeit: {Name: [[Bild, x %, y %], ...]}, alle 4 Bilder."""
    erg = {}
    for name, (a, b, wo) in ziele.items():
        erg[name] = []
        for f in list(range(a, b, 4)) + [b]:
            setze(f); bpy.context.view_layer.update(); erg[name].append([f] + lage(tuple(wo())))
    return erg


def schale(name, umriss, mw, mi, y0=0.0, tief=0.9, rand=0.05, boden=0.32):
    """Aufgeschnittene Zelle: Umriss (x, z) als Schale, vorn offen (y0), mit runder Zellwand und Boden."""
    n = len(umriss); c = Vector((sum(p[0] for p in umriss) / n, sum(p[1] for p in umriss) / n)); nor = []
    for i in range(n):
        t = (Vector(umriss[(i + 1) % n]) - Vector(umriss[i - 1])).normalized(); k = Vector((t.y, -t.x)); nor.append(k if k.dot(Vector(umriss[i]) - c) > 0 else -k)
    stufen = [(0, tief), (0, 0.05), (-0.25 * rand, 0.012), (-0.5 * rand, 0), (-0.75 * rand, 0.012), (-rand, 0.05), (-rand, boden * 0.75), (-rand * 1.8, boden)]
    bm = bmesh.new(); ringe = [[bm.verts.new((umriss[i][0] + nor[i].x * off, y0 + y, umriss[i][1] + nor[i].y * off)) for i in range(n)] for off, y in stufen]
    for s, (a, b) in enumerate(zip(ringe, ringe[1:])):
        for i in range(n):
            f = bm.faces.new([a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]]); f.material_index = 1 if s >= 5 else 0
    mitte = bm.verts.new((c.x, y0 + boden, c.y))
    for i in range(n):
        f = bm.faces.new([ringe[-1][i], ringe[-1][(i + 1) % n], mitte]); f.material_index = 1
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = objekt(name, me, mw); o.data.materials.append(mi); glatt(o); return o


def oval(cx, cz, a, b, e=2.6, n=40, unruhe=0.0, saat=0.0):
    r = []
    for i in range(n):
        t = 2 * math.pi * i / n; ct, st = math.cos(t), math.sin(t); k = 1 + unruhe * noise.noise(Vector((ct * 1.3 + saat, st * 1.3, saat * 1.7)))
        r.append((cx + a * k * math.copysign(abs(ct) ** (2 / e), ct), cz + b * k * math.copysign(abs(st) ** (2 / e), st)))
    return r
