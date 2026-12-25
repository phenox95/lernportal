"""Film „Wie entsteht eine Eizelle?“ (Meiose).
Vier Chromosomenpaare, muetterlich rot, vaeterlich blau. Verdopplung, Paarung,
Crossing-over, zwei Teilungen, vier verschiedene Zellen.
Gezeichnet mit dem Kugel-Zeichner aus tools/film-wald-atom/membran.py.
python3 film.py ORDNER VON BIS SCHRITT [BREITE]
"""
import sys, os, math, numpy as np
sys.path.insert(0, os.environ.get('KUGELN', '/home/user/lp-erbe/tools/film-wald-atom')); import membran as M

K = 2; FPS = 24; DAUER = 30.; NB = int(DAUER * FPS)
def st(a, b, t): q = min(max((t - a) / (b - a), 0.), 1.); return q * q * (3 - 2 * q)
MUT = np.array((.80, .25, .20), 'f')      # von der Mutter
VAT = np.array((.20, .36, .70), 'f')      # vom Vater
HAUT = np.array((.72, .74, .68), 'f')
rg = np.random.default_rng(11)

# vier Paare, Laengen nach den echten Chromosomen 1, 7, 13 und 20 (massstaeblich verkleinert)
LAENGE = np.array([248956422, 159345973, 114364328, 64444167], 'f8')
LN = 54 * (LAENGE / LAENGE.max()) ** .65 + 16        # Bildlaenge
MITTE = np.array([.50, .39, .17, .43])               # Lage der Einschnuerung, als Anteil der Laenge
# Crossing-over: jedes Paar tauscht mindestens ein Stueck, Stelle als Anteil der Laenge
CROSS = {0: .72, 1: .62, 2: .50, 3: .60}

def rohr(a, b, dick):
    """Kugeln entlang einer Strecke"""
    a = np.asarray(a, 'f8'); b = np.asarray(b, 'f8'); L = np.linalg.norm(b - a)
    n = max(2, int(L / (dick * .40)))
    return a + (b - a) * np.linspace(0, 1, n)[:, None]

def huelle(ad, mitten, r, nr=70000):
    """Zellhaut: der Umriss mehrerer Kreise zusammen. Beim Teilen ruecken die Kreise
    auseinander, die Zelle schnuert sich ein und wird zu zweien."""
    w = np.linspace(0, 2 * math.pi, 900, endpoint=False)
    for i, (x, y) in enumerate(mitten):
        P = np.stack([x + r * np.cos(w), y + r * np.sin(w)], 1); gut = np.ones(len(P), bool)
        for j, (u, v) in enumerate(mitten):
            if j != i and math.hypot(u - x, v - y) > 1e-3: gut &= np.hypot(P[:, 0] - u, P[:, 1] - v) >= r - .01
        P = P[gut]
        if len(P): ad(np.concatenate([P, np.zeros((len(P), 1))], 1).astype('f'), HAUT, 2.6, nr + i)
        if i == 0 and len(mitten) == 2 and math.hypot(mitten[1][0] - x, mitten[1][1] - y) < 1e-3: break

# --- Zeitplan
T_VER = (3.4, 6.4)        # Verdopplung: aus einem Chromatid werden zwei
T_PAAR = (7.4, 10.2)      # Paarung in der Mitte
T_CROSS = (10.8, 13.0)    # Crossing-over
T_T1 = (15.0, 19.0)       # erste Teilung: die Paare werden getrennt
T_T2 = (21.2, 25.0)       # zweite Teilung: die Chromatiden werden getrennt
SEITE = [1, -1, -1, 1]    # Zufall: wohin das muetterliche Chromosom geht
START = [(-150., 96.), (120., 78.), (-88., -96.), (128., -84.)]   # Lage im ruhenden Kern

def chromatid(x, y, laenge, mitte, dick, auf):
    """Ein Chromatid liegt waagerecht, die Einschnuerung sitzt bei 'mitte'. Dort haengen
    die beiden Chromatiden zusammen, zu den Enden hin gehen sie um 'auf' auseinander."""
    links = -laenge * mitte; rechts = laenge * (1 - mitte)
    X = rohr([links, 0, 0], [rechts, 0, 0], dick)
    lage = (X[:, 0] - links) / (rechts - links)                # 0 links, 1 rechts
    fern = np.abs(X[:, 0]) / max(-links, rechts)
    X[:, 1] += auf * (.38 + .62 * np.minimum(1, fern * 1.5) ** 1.2)
    R = dick * .5 * (.66 + .34 * np.minimum(1, np.abs(X[:, 0]) / 7.))
    return X + np.array([x, y, 0.]), lage, R

R0, R1, R2 = 258., 200., 146.          # Groesse: Zelle, zwei Zellen, vier Zellen
D1, D2 = 206., 156.                     # Abstand der Mitten nach der ersten und zweiten Teilung

def male(ad, t):
    ver = st(T_VER[0], T_VER[1], t)
    paar = st(T_PAAR[0], T_PAAR[1], t)
    cro = st(T_CROSS[0], T_CROSS[1], t)
    e1 = st(T_T1[0], T_T1[1], t); e2 = st(T_T2[0], T_T2[1], t)
    dick = 12.
    for i in range(4):
        xs, ys = START[i]
        xe = (i - 1.5) * (108. - 22. * e1)                     # Platz in der Mitte
        x = xs + (xe - xs) * paar
        for j, grund in ((0, MUT), (1, VAT)):                  # 0 Mutter, 1 Vater
            ym = ys * (1 - paar) + (15. if j == 0 else -15.) * paar
            if j == 1 and paar < 1: ym = ym + (1 - paar) * (-34 if i % 2 else 30)
            xj = x + (1 - paar) * (22 if j else -22)
            s = SEITE[i] * (1 if j == 0 else -1)
            if e1 > 0: ym = ym + (s * D1 - ym) * e1
            if e2 > 0: ym = ym + (i - 1.5) * 42. * e2          # im Kern untereinander legen
            for c in (0, 1):
                if c and ver < .02: continue
                xc = xj + ((c * 2 - 1) * D2 + (i - 1.5) * 26. - xj) * e2
                X, lage, R = chromatid(xc, ym, LN[i], MITTE[i], dick, (c * 2 - 1) * 7.6 * ver * (1 - e2))
                F = np.tile(grund, (len(X), 1))
                if i in CROSS and cro > 0 and c == j:           # je ein Chromatid tauscht das Stueck
                    teil = lage > CROSS[i]
                    F[teil] = (VAT if j == 0 else MUT) * cro + grund * (1 - cro)
                ad(X.astype('f'), F, R.astype('f'), 1000 * i + 10 * j + c)
    if e2 > 0:
        for sy in (-1, 1): huelle(ad, [(-D2 * e2, sy * D1), (D2 * e2, sy * D1)], R1 + (R2 - R1) * e2, 70000 + 100 * (sy + 1))
    else: huelle(ad, [(0, -D1 * e1), (0, D1 * e1)], R0 + (R1 - R0) * e1)

KAM = [(0, 1000), (6.0, 980), (12.0, 880), (14.6, 980), (18.6, 1530), (21.4, 1530), (25.0, 1340), (30, 1340)]
def kamera(t):
    ts = [k[0] for k in KAM]; i = max(0, min(len(KAM) - 2, int(np.searchsorted(ts, t, 'right')) - 1))
    a, b = KAM[i], KAM[i + 1]; e = st(a[0], b[0], t)
    return math.exp(math.log(a[1]) + (math.log(b[1]) - math.log(a[1])) * e)

def ort(p, t, W=1440, H=810):
    br = kamera(t); q = np.asarray(p, 'f'); D = br * 1.7
    s = W / br * D / (D + q[2]); return W / 2 + q[0] * s, H / 2 - q[1] * s

def bild(f, W=1440):
    t = f / FPS; H = W * 9 // 16; xs, fs, rs, ns = [], [], [], []
    def ad(p, c, r_, n):
        xs.append(np.ascontiguousarray(p, 'f')); fs.append(np.broadcast_to(c, (len(p), 3)).astype('f'))
        rs.append(np.full(len(p), r_, 'f') if np.isscalar(r_) else np.asarray(r_, 'f'))
        ns.append(np.full(len(p), n, 'i4') if np.isscalar(n) else np.asarray(n, 'i4'))
    male(ad, t)
    X, F, R, N = [np.ascontiguousarray(np.concatenate(a)) for a in (xs, fs, rs, ns)]
    br = kamera(t); m = np.zeros(3, 'f'); w, h = W * K, H * K
    b = np.tile(M.PAPIER, (h, w, 1)).astype('f'); ti = np.full((h, w), 1e4, 'f'); tn = np.zeros((h, w), 'i4')
    M.kugeln(X, F, R, N, m, br * 1.7, w / br, b, ti, tn, 200., 900., M.PAPIER, np.ones(len(X), bool))
    b = M.tusche(b, ti, tn, br, 2, .95)
    return M.koernung(b.reshape(H, K, W, K, 3).mean((1, 3)), 1, .006)

if __name__ == '__main__':
    A, V, B, S = sys.argv[1], *map(int, sys.argv[2:5]); os.makedirs(A, exist_ok=True)
    for f in range(V, B, S): bild(f, int(sys.argv[5]) if len(sys.argv) > 5 else 1440).save('%s/%04d.png' % (A, f), compress_level=1)
