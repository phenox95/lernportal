"""Lädt eine echte Nervenzelle aus menschlicher Hirnrinde (H01, Harvard und Google, CC BY 4.0) und speichert die Umgebung des Zellkörpers.
Aufruf: python3 menschenzelle.py ZIEL.npz   (braucht cloud-volume, scipy, scikit-image). Maße in Mikrometer, Mittelpunkt des Zellkörpers = 0."""
import sys, numpy as np, cloudvolume
from scipy import ndimage as nd
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
ZELLE = 1304599410
v = cloudvolume.CloudVolume('https://storage.googleapis.com/h01-release/data/20210601/proofread_104', use_https=True, progress=False)
m = v.mesh.get(ZELLE, lod=1); m = m[ZELLE] if isinstance(m, dict) else m
V = np.asarray(m.vertices, float) / 1000; F = np.asarray(m.faces).reshape(-1, 3)
MITTE = np.array([2573.4, 634.0, 48.4])                        # grob, aus einem Übersichtsbild; genauer: größte Kugel, die in den Zellkörper passt
W = V[np.linalg.norm(V - MITTE, axis=1) < 60]; k = cKDTree(W); g = np.stack(np.meshgrid(np.arange(-9, 9.1, 1.5), np.arange(-9, 9.1, 1.5), np.arange(-21, 21.1, 1.5)), -1).reshape(-1, 3) + MITTE; a = k.query(g, workers=-1)[0]
ri = np.array([(x, y, z) for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (-1, 0, 1) if x or y or z], float); ri /= np.linalg.norm(ri, axis=1)[:, None]; r, c = 0, None
for q, m_ in sorted(zip(a, map(tuple, g)), reverse=True):      # erste Kugel, die ringsum von Zellhaut umgeben ist
    if q > 15: continue
    d = W[k.query_ball_point(m_, 27)] - m_
    if len(d) and (((d / np.linalg.norm(d, axis=1)[:, None]) @ ri.T) > .8).any(0).all(): r, c = q, np.array(m_); break
V = V - c
# Das Netz hat Nähte. Dichter Körper: Oberfläche in Voxel von 0,15 Mikrometer, außen fluten, der Rest ist innen
VX, UM = .15, np.array([46, 58, 44.]); F = F[(np.abs(V) < UM)[F].all((1, 2))]; T = V[F]
lo = -UM - 1; n = np.ceil(2 * (UM + 1) / VX).astype(int); g = np.zeros(n, bool); teile = np.ceil(np.linalg.norm(T - np.roll(T, 1, 1), axis=2).max(1) / (VX * .7)).astype(int).clip(1, 39)
for k in np.unique(teile):
    i, j = np.meshgrid(range(k + 1), range(k + 1)); m = i + j <= k; a, b, t = (i[m] / k)[:, None], (j[m] / k)[:, None], T[teile == k]
    P = ((t[:, None, 0] * (1 - a - b) + t[:, None, 1] * a + t[:, None, 2] * b).reshape(-1, 3) - lo) / VX; g[tuple(P.astype(int).T)] = True
l, _ = nd.label(~nd.binary_dilation(g, iterations=6)); voll = nd.binary_erosion(l != l[0, 0, 0], iterations=6) | g
voll[:int((-24 - lo[0]) / VX)] = False                          # auf der Seite des Axons endet die Zelle hier
a, b, d = [int((w - q) / VX) for w, q in ((-13, lo[0]), (-10, lo[1]), (1, lo[1]))]; voll[:a, b:d] = False      # Platz für das nachgebaute Axon
l, _ = nd.label(nd.binary_dilation(voll, iterations=2), np.ones((3, 3, 3))); s = np.bincount(l.ravel()); s[0] = 0; voll &= l == s.argmax()
v, f, _, _ = marching_cubes(nd.gaussian_filter(voll.astype('f4'), 1), .38); np.savez_compressed(sys.argv[1], V=(v * VX + lo + VX / 2).astype('f4'), F=f[:, ::-1].astype('i4'), r=r); print(c, len(v), 'Punkte, Radius', r)
