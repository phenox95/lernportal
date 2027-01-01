"""Namen und Bildpunkte fuer den Meiose-Film: PYTHONPATH=. python3 namen.py > namen.html"""
import numpy as np, film as f
def o(p, t): x, y = f.ort(p, t); return x / 14.40, y / 8.10
def chrom(i, j, t):
    """Mitte des Chromosoms i (j=0 Mutter, 1 Vater)"""
    xs, ys = f.START[i]; paar = f.st(f.T_PAAR[0], f.T_PAAR[1], t)
    e1 = f.st(f.T_T1[0], f.T_T1[1], t); xe = (i - 1.5) * (108. - 22. * e1); x = xs + (xe - xs) * paar
    ym = ys * (1 - paar) + (15. if j == 0 else -15.) * paar
    if j == 1 and paar < 1: ym = ym + (1 - paar) * (-34 if i % 2 else 30)
    xj = x + (1 - paar) * (22 if j else -22)
    e2 = f.st(f.T_T2[0], f.T_T2[1], t)
    if e1 > 0:
        s = f.SEITE[i] * (1 if j == 0 else -1); ym = ym + (s * f.D1 - ym) * e1
    if e2 > 0: ym = ym + (i - 1.5) * 42. * e2
    return np.array([xj, ym, 0.])
N = [(1, 'eine Zelle mit 4 Paaren', 0.6, 2.2, lambda t: np.array([0., 150., 0.]), 'oben'),
     (2, 'von der Mutter', 2.4, 3.9, lambda t: chrom(0, 0, t) - np.array([32, 0, 0]), 'links'),
     (3, 'vom Vater', 2.4, 3.9, lambda t: chrom(0, 1, t), 'oben'),
     (4, 'jedes Chromosom verdoppelt sich', 4.2, 6.6, lambda t: chrom(1, 0, t), 'oben'),
     (5, 'gleiche Chromosomen legen sich zusammen', 8.4, 10.6, lambda t: chrom(2, 0, t) + np.array([0, 26, 0]), 'oben'),
     (6, 'Stücke werden getauscht', 11.2, 13.8, lambda t: chrom(1, 0, t), 'oben'),
     (7, 'erste Teilung: die Paare werden getrennt', 15.6, 18.6, lambda t: np.array([-150., 0., 0.]), 'rechts'),
     (8, 'Zufall: mal das eine, mal das andere', 18.8, 21.2, lambda t: chrom(1, 1, t) + np.array([0, 14, 0]), 'oben'),
     (9, 'zweite Teilung', 21.6, 23.6, lambda t: np.array([0., 0., 0.]), 'oben'),
     (10, 'vier Zellen, jede anders', 25.6, 29.4, lambda t: np.array([0., 0., 0.]), 'oben')]
out = []
for nr, name, a, b, p, s in N:
    T = np.linspace(a, b, 10)
    B = [(t, min(94., max(6., u)), min(92., max(7., v))) for t, u, v in ((t,) + o(p(t), t) for t in T)]
    x, y = B[0][1], B[0][2]
    bahn = ' data-bahn="' + ';'.join('%.2f,%.1f,%.1f' % q for q in B) + '"' if max(abs(q[1] - x) + abs(q[2] - y) for q in B) > .4 else ''
    rand = ' data-rand="links"' if x < 20 and s != 'rechts' else ' data-rand="rechts"' if x > 80 and s != 'links' else ''
    out.append(f'<span class="bfilm-name" data-von="{a}" data-bis="{b}" data-seite="{s}"{rand}{bahn} style="left:{x:.1f}%;top:{y:.1f}%" aria-hidden="true"><i></i><b><span class="bfilm-nr">{nr}</span>{name}</b></span>')
print(''.join(out))
