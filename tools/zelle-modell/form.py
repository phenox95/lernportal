"""Gemeinsame Geometrie der Tier- und Pflanzenzelle (Einheit: 10 Mikrometer). Blender-Bild und Mikroskop-Schnitt rechnen beide damit."""
import numpy as np
SCHNITTE = [-2., -.78, -.50, -.22, .06, .34, .62]          # Lage der Schnittebene (y), erster Wert: Zelle ganz
def wellen(u, s, st): return 1 + st * (np.sin(u[..., 0] * 3.1 + s) * np.sin(u[..., 2] * 2.7 + s * 2) + .6 * np.sin(u[..., 1] * 4.3 + u[..., 0] * 2 + s * 3) + .35 * np.sin(u[..., 2] * 7 + u[..., 0] * 5 + s))
class Zelle:
    def __init__(z, art):
        z.art = art; r = np.random.default_rng(12 if art == "pflanze" else 5)
        if art == "pflanze":
            z.h = np.array([1.75, 1.0, 1.08]); z.e = 7.; z.s = 1.3; z.st = .012; z.kern = (np.array([-1.25, .03, .40]), np.array([.34, .33, .33])); z.vak = (np.array([.36, .06, -.04]), np.array([1.10, .74, .78]), 4.)
        else:
            z.h = np.array([1.42, 1.0, 1.10]); z.e = 2.3; z.s = 4.1; z.st = .035; z.kern = (np.array([.12, .02, .06]), np.array([.47, .45, .44])); z.vak = None
        z.chl, z.mit = [], []; n = [("chl", 70 if art == "pflanze" else 0), ("mit", 40 if art == "pflanze" else 90)]
        for name, zahl in n:
            L = getattr(z, name); v = 0; gr = np.array([.20, .20, .10]) if name == "chl" else np.array([.155, .062, .062])
            while len(L) < zahl and v < 60000:
                v += 1; p = r.uniform(-1, 1, 3) * z.h; rad = gr.max() * (1.0 if name == "chl" else .85)
                if z.innen(p, .10) > -rad * (.55 if name == "chl" else .9) / z.h.min(): continue
                if z.vak is not None and z.vakuole(p) < rad * (.66 if name == "chl" else .8): continue
                if np.linalg.norm((p - z.kern[0]) / (z.kern[1] + rad)) < 1: continue
                if any(np.linalg.norm(p - q[0]) < (rad + q[1].max()) * (.92 if name == "chl" else 1.0) for q in z.chl + z.mit): continue
                # Chloroplasten liegen flach an der Wand
                if name == "chl": a = np.abs(p / z.h); k = int(np.argmax(a)); ax = np.zeros(3); ax[k] = np.sign(p[k]); ax = ax + r.normal(0, .16, 3)
                else: ax = r.normal(size=3)
                ax /= np.linalg.norm(ax); L.append((p, gr * r.uniform(.86, 1.12), ax, r.uniform(0, 6.28)))
        z.koerner = r.uniform(-1, 1, (1500, 3)) * z.h
    def innen(z, p, d=0.):                                 # < 0 innerhalb der Zelle, d: so weit nach innen versetzt
        p = np.asarray(p, float); h = z.h - d; u = p / np.maximum(np.linalg.norm(p, axis=-1, keepdims=True), 1e-9); return (np.sum(np.abs(p / h) ** z.e, -1)) ** (1 / z.e) / wellen(u, z.s, z.st) - 1
    def rand(z, u, d=0.):                                  # Punkt der Hülle in Richtung u
        h = z.h - d; q = np.sum(np.abs(u / h) ** z.e, -1) ** (-1 / z.e); return u * (q * wellen(u, z.s, z.st))[..., None]
    def vakuole(z, p): c, h, e = z.vak; q = (np.asarray(p, float) - c); u = q / np.maximum(np.linalg.norm(q, axis=-1, keepdims=True), 1e-9); return ((np.sum(np.abs(q / h) ** e, -1)) ** (1 / e) / wellen(u, 2.2, .03) - 1) * h.min()
    def vakrand(z, u): c, h, e = z.vak; return c + u * (np.sum(np.abs(u / h) ** e, -1) ** (-1 / e) * wellen(u, 2.2, .03))[..., None]
def drehung(ax, w):
    ax = np.asarray(ax, float); a = np.cross(ax, [.3, .5, .81]); a /= np.linalg.norm(a); b = np.cross(ax, a); c, s = np.cos(w), np.sin(w); return np.array([a * c + b * s, -a * s + b * c, ax])      # Zeilen: lokale Achsen, z = ax
