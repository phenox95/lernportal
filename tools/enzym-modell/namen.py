"""Namen und Bildpunkte fuer den Enzym-Film: python3 namen.py > namen.html"""
import numpy as np, film as f
def o(p, t): x, y = f.ort(p, t); return x / 14.40, y / 8.10
def ring(i, t):
    X = f.abprall(t) if t > f.T_AB[0] - .3 else f.lage(t)[0]
    return X[i].mean(0)
def enzym(t): return f.EIW.mean(0) * (1 - f.hitze(t)) + f.LOSE.mean(0) * f.hitze(t)
N = [(1, 'Enzym: Amylase', 0.8, 2.6, lambda t: enzym(t) + np.array([-6, 24, 0]), 'oben'),
     (2, 'Stärke', 5.0, 7.0, lambda t: ring(6, t), 'rechts'),
     (3, 'aktives Zentrum', 2.6, 4.6, lambda t: f.ZENTRUM, 'unten'),
     (4, 'Stärke passt in die Spalte', 7.6, 9.2, lambda t: ring(3, t), 'oben'),
     (5, 'Enzym schneidet', 9.4, 11.2, lambda t: (ring(1, t) if t < 9.4 else f.KET[1:3].mean((0, 1))), 'oben'),
     (6, 'Malzzucker wird frei', 10.4, 12.8, lambda t: ring(0, t), 'links'),
     (7, 'Das Enzym bleibt gleich', 13.0, 15.0, lambda t: enzym(t) + np.array([-10, 10, 0]), 'oben'),
     (8, 'und schneidet weiter', 14.6, 18.6, lambda t: ring(7, t), 'rechts'),
     (9, 'Hitze: das Enzym zittert', 19.6, 21.4, lambda t: enzym(t) + np.array([0, 30, 0]), 'oben'),
     (10, 'Die Form geht verloren', 22.2, 24.4, lambda t: enzym(t) + np.array([0, 40, 0]), 'oben'),
     (11, 'Stärke passt nicht mehr', 25.4, 27.6, lambda t: ring(6, t), 'rechts')]
out = []
for nr, name, a, b, p, s in N:
    T = np.linspace(a, b, 10)
    B = [(t, min(95., max(5., u)), min(92., max(6., v))) for t, u, v in ((t,) + o(p(t), t) for t in T)]
    x, y = B[0][1], B[0][2]
    bahn = ' data-bahn="' + ';'.join('%.2f,%.1f,%.1f' % q for q in B) + '"' if max(abs(q[1] - x) + abs(q[2] - y) for q in B) > .4 else ''
    rand = ' data-rand="links"' if x < 20 and s != 'rechts' else ' data-rand="rechts"' if x > 80 and s != 'links' else ''
    out.append(f'<span class="bfilm-name" data-von="{a}" data-bis="{b}" data-seite="{s}"{rand}{bahn} style="left:{x:.1f}%;top:{y:.1f}%" aria-hidden="true"><i></i><b><span class="bfilm-nr">{nr}</span>{name}</b></span>')
print(''.join(out))
