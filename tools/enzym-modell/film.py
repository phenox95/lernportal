"""Film „Wie zerlegt ein Enzym die Staerke?“
Jede Kugel ist ein Atom an der gemessenen Stelle (PDB 3OLD, menschliche Alpha-Amylase
mit Zuckerketten). Die Staerkekette ist aus gemessenen Traubenzucker-Ringen verlaengert.
python3 film.py ORDNER VON BIS SCHRITT [BREITE]
"""
import sys, os, math, numpy as np
sys.path.insert(0, os.environ.get('KUGELN', '/home/user/lp-enzym/tools/film-wald-atom')); import membran as M

hier = os.path.dirname(os.path.abspath(__file__))
T = np.load(os.environ.get('TEILE', hier + '/teile.npz'))
K = 2; FPS = 24; DAUER = 30.; NB = int(DAUER * FPS)
def st(a, b, t): q = min(max((t - a) / (b - a), 0.), 1.); return q * q * (3 - 2 * q)

MITTE = T['mitte']
EIW = T['eiw'] - MITTE; LOSE = T['lose'] - MITTE; ION = T['ion'] - MITTE
KET = T['kette'] - MITTE                      # (14 Ringe, Atome, 3), Platz +2, +1, -1, -2, -3, dann nach aussen
AKT = T['aktiv']
EL = T['eiw_el']; IEL = T['ion_el']; KEL = T['kette_el']

# Das Eiweiss bekommt eine ruhige Farbe, damit die Zuckerkette und das aktive
# Zentrum zu sehen sind. Die Orte der Atome sind gemessen, nur die Farbe ist gewaehlt.
FARBE = {'C': (.60, .64, .58), 'N': (.56, .61, .60), 'O': (.52, .56, .52), 'S': (.66, .64, .44),
         'CA': (.30, .62, .30), 'CL': (.45, .70, .45)}
RAD = {'C': 1.7, 'N': 1.55, 'O': 1.52, 'S': 1.8, 'CA': 1.9, 'CL': 1.9}
ZUCK = np.array((.86, .58, .17), 'f'); ZUCK_O = np.array((.74, .35, .14), 'f'); GELB = np.array((.98, .78, .10), 'f')

F_EIW = np.array([FARBE.get(e, (.5, .5, .5)) for e in EL], 'f')
R_EIW = np.array([RAD.get(e, 1.6) for e in EL], 'f')
F_EIW[AKT] = np.array((.78, .30, .55), 'f')   # aktives Zentrum: eigene Farbe
R_EIW[AKT] = 1.9
F_ION = np.array([FARBE.get(e, (.5, .5, .5)) for e in IEL], 'f'); R_ION = np.array([RAD.get(e, 1.8) for e in IEL], 'f')
F_KET = np.array([[ZUCK_O if e == 'O' else ZUCK for e in r] for r in KEL], 'f')
R_KET = np.array([[1.52 if e == 'O' else 1.7 for e in r] for r in KEL], 'f')

# --- Blick auf die Spalte: Die Richtung, in der ueber dem aktiven Zentrum am meisten
# Platz ist, zeigt zur Kamera. Die Staerkekette liegt dann quer davor und laeuft nach rechts hinaus.
SPALTE = np.array([-.50, -.24, -.83]); SPALTE /= np.linalg.norm(SPALTE)
QUER = KET[6].mean(0) - KET[0].mean(0); QUER = QUER - SPALTE * QUER.dot(SPALTE); QUER /= np.linalg.norm(QUER)
RAHMEN = np.stack([QUER, np.cross(-SPALTE, QUER), -SPALTE])       # Zeilen: rechts, oben, vom Betrachter weg
if np.linalg.det(RAHMEN) < 0: RAHMEN[1] *= -1
def kipp(x, y):
    a, b = math.radians(x), math.radians(y)
    return np.array([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]]) @ np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
R0 = (kipp(0, 0) @ RAHMEN).astype('f4')
EIW = (EIW @ R0.T).astype('f4'); LOSE = (LOSE @ R0.T)[:, [1, 0, 2]].astype('f4') * np.array([1., -1., 1.], 'f4'); ION = (ION @ R0.T).astype('f4')
KET = (KET @ R0.T).astype('f4')
ZENTRUM = EIW[AKT].mean(0)
rg = np.random.default_rng(5)
NR_ = KET.shape[0]                                  # 14 Ringe

# --- Zeitplan: ankommen, dreimal schneiden, erhitzen, abprallen
T_AN = (3.6, 7.4)
SCHNITT = [9.4, 13.6, 17.0]                         # Schnitt zwischen Platz +1 und -1: je 2 Ringe werden frei, das ist Malzzucker
T_HITZE = (20.0, 24.0)
T_AB = (24.8, 28.4)
LOS = np.array([62., 26., -40.], 'f4')            # von rechts vorn

def hitze(t): return st(T_HITZE[0], T_HITZE[1], t)

def lage(t):
    """Fuer jeden Ring: Ort und ob er schon frei ist"""
    frei = sum(1 for s in SCHNITT if t > s)          # Zahl der Schnitte bis jetzt
    X = np.empty_like(KET); los = np.zeros(NR_, bool)
    for i in range(NR_):
        k = min(i // 2, frei)                         # so oft ist dieser Ring weitergerutscht
        if i // 2 < frei:                             # abgeschnitten
            ts = SCHNITT[i // 2]; d = t - ts
            slot = i - 2 * (i // 2)
            ab = np.array([-.75, -.30, -.60]); ab /= np.linalg.norm(ab)   # nach vorn aus der Spalte, dann nach links
            X[i] = KET[slot] + ab * (2.4 * d + .5 * d * d) + rg.normal(0, .25, 3)
            los[i] = True
        else:
            slot = i - 2 * frei
            if frei and t < SCHNITT[frei - 1] + 1.3:  # weiterrutschen
                e = st(SCHNITT[frei - 1] + .25, SCHNITT[frei - 1] + 1.3, t)
                X[i] = KET[slot + 2] * (1 - e) + KET[slot] * e
            else: X[i] = KET[slot]
    e = st(T_AN[0], T_AN[1], t)
    if e < 1: X = X + LOS * (1 - e)
    return X, los

def abprall(t):
    """Nach dem Erhitzen: die Kette kommt, findet keine Spalte und treibt vorbei"""
    e = st(T_AB[0], T_AB[0] + 2.2, t); z = st(T_AB[0] + 1.8, T_AB[1], t)
    return KET + LOS * (1 - e) + np.array([34., -26., -40.]) * e + np.array([-10., -70., -10.]) * z

HELL = np.array((.97, .80, .34), 'f')      # abgeschnittene Stuecke werden heller
def kette(ad, t):
    if t < T_AN[0] - .3: return
    if t > 19.4 and t < T_AB[0] - .3: return
    if t > T_AB[0] - .3: X, frei = abprall(t), np.zeros(NR_, bool)
    else: X, frei = lage(t)
    F = F_KET.copy()
    if frei.any(): F[frei] = F_KET[frei] * .25 + HELL * .75
    ad(X.reshape(-1, 3).astype('f'), F.reshape(-1, 3), R_KET.reshape(-1),
       np.repeat(np.arange(NR_, dtype='i4'), KET.shape[1]) + 20000)

def eiweiss(ad, t):
    h = hitze(t)
    X = EIW * (1 - h) + LOSE * h
    if t > T_HITZE[0] - 1.6:
        z = min(1., max(0., (t - (T_HITZE[0] - 1.6)) / 2.0)) * (1 + 2 * h)
        X = X + rg.normal(0, .45 * z, X.shape).astype('f4')
    f = F_EIW.copy()
    gl = max([st(s - .9, s - .1, t) - st(s + .5, s + 1.3, t) for s in SCHNITT])
    if gl > 0: f[AKT] = F_EIW[AKT] * (1 - gl) + GELB * gl
    ad(X.astype('f'), f, R_EIW, np.arange(len(X), dtype='i4'))
    ad(ION.astype('f'), F_ION, R_ION, np.arange(len(ION), dtype='i4') + 90000)

KAM = [(0, (152, -.25, 0)), (3.4, (148, -.05, .4)), (6.2, (152, .06, 1.3)), (9.0, (140, .10, 1.4)),
       (11.4, (142, .14, 1.4)), (13.2, (146, .12, 1.3)), (16.4, (142, .08, 1.3)),
       (19.4, (168, .02, .3)), (22.5, (285, -.06, 0)), (26.2, (300, -.12, -.6)), (30, (300, -.18, -.6))]
def kamera(t):
    ts = [k[0] for k in KAM]; i = max(0, min(len(KAM) - 2, int(np.searchsorted(ts, t, 'right')) - 1))
    a, b = KAM[i], KAM[i + 1]; e = st(a[0], b[0], t)
    br = math.exp(math.log(a[1][0]) + (math.log(b[1][0]) - math.log(a[1][0])) * e)
    dr = a[1][1] + (b[1][1] - a[1][1]) * e
    z = a[1][2] + (b[1][2] - a[1][2]) * e
    p = ((ZENTRUM * z) @ dreh(dr)) @ NM
    return float(p[0]), float(p[1]), br, dr

def dreh(w):
    c, s = math.cos(w), math.sin(w)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]], 'f')
NEIG = math.radians(10); NM = np.array([[1, 0, 0], [0, math.cos(NEIG), -math.sin(NEIG)], [0, math.sin(NEIG), math.cos(NEIG)]], 'f')

def ort(p, t, W=1440, H=810):
    x, y, br, dr = kamera(t); q = (np.asarray(p, 'f') @ dreh(dr)) @ NM; D = br * 1.7
    s = W / br * D / (D + q[2]); return W / 2 + (q[0] - x) * s, H / 2 - (q[1] - y) * s

def bild(f, W=1440):
    t = f / FPS; H = W * 9 // 16; xs, fs, rs, ns = [], [], [], []
    def ad(p, c, r_, n):
        xs.append(np.ascontiguousarray(p, 'f')); fs.append(np.broadcast_to(c, (len(p), 3)).astype('f'))
        rs.append(np.full(len(p), r_, 'f') if np.isscalar(r_) else np.asarray(r_, 'f'))
        ns.append(np.full(len(p), n, 'i4') if np.isscalar(n) else np.asarray(n, 'i4'))
    eiweiss(ad, t)
    kette(ad, t)
    X, F, R, N = [np.ascontiguousarray(np.concatenate(a)) for a in (xs, fs, rs, ns)]
    x, y, br, dr = kamera(t)
    X = np.ascontiguousarray(((X @ dreh(dr)) @ NM).astype('f'))
    m = np.array([x, y, 0.], 'f'); w, h = W * K, H * K
    b = np.tile(M.PAPIER, (h, w, 1)).astype('f'); ti = np.full((h, w), 1e4, 'f'); tn = np.zeros((h, w), 'i4')
    M.kugeln(X, F, R, N, m, br * 1.7, w / br, b, ti, tn, 70., 260., M.PAPIER, np.ones(len(X), bool))
    b = M.tusche(b, ti, tn, br, 2, .95)
    return M.koernung(b.reshape(H, K, W, K, 3).mean((1, 3)), 1, .006)

if __name__ == '__main__':
    A, V, B, S = sys.argv[1], *map(int, sys.argv[2:5]); os.makedirs(A, exist_ok=True)
    for f in range(V, B, S): bild(f, int(sys.argv[5]) if len(sys.argv) > 5 else 1440).save('%s/%04d.png' % (A, f), compress_level=1)
