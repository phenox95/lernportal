"""Teile fuer den Enzym-Film aus gemessenen Strukturen.

Quelle: PDB 3OLD (menschliche Alpha-Amylase der Bauchspeicheldruese mit
Zuckerketten in der Spalte, PDBe, frei nutzbar). Daraus:
  - alle Atome des Eiweisses (Kette A) mit Element
  - Kalzium und Chlorid, die das Enzym zusammenhalten
  - die gemessenen Traubenzucker-Ringe in der Spalte
  - die drei Atome des aktiven Zentrums (Asp197, Glu233, Asp300)
  - eine laengere Staerkekette: der gemessene Abstand und Winkel zwischen zwei
    Ringen wird wiederholt, die Ringe selbst bleiben gemessen
  - eine entfaltete Fassung des Eiweisses fuer das Erhitzen

python3 bau.py [CIF] [ZIEL]
"""
import sys, os, numpy as np

CIF = sys.argv[1] if len(sys.argv) > 1 else '/home/user/pdb-enzym/3old.cif'
ZIEL = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(__file__)) + '/teile.npz'
AA = set('ALA ARG ASN ASP CYS GLN GLU GLY HIS ILE LEU LYS MET PHE PRO SER THR TRP TYR VAL PCA'.split())

def lies(p):
    """atom_site-Zeilen lesen: Element, Name, Rest, Kette, Nummer, Ort"""
    sp = {}; kopf = []; raus = []
    for z in open(p):
        if z.startswith('_atom_site.'): kopf.append(z.strip().split('.')[1])
        elif z.startswith(('ATOM', 'HETATM')):
            t = z.split()
            if not sp: sp = {k: i for i, k in enumerate(kopf)}
            raus.append(t)
    return sp, raus

sp, Z = lies(CIF)
def f(t, k): return t[sp[k]]
def ort(t): return [float(f(t, 'Cartn_x')), float(f(t, 'Cartn_y')), float(f(t, 'Cartn_z'))]

eiw, eiw_el, eiw_res, ion, ion_el, zuck, zuck_el, zuck_nr, zuck_na, aktiv = [], [], [], [], [], [], [], [], [], []
ca_spur = {}
for t in Z:
    res = f(t, 'label_comp_id'); el = f(t, 'type_symbol'); ket = f(t, 'auth_asym_id')
    if res == 'HOH': continue
    nr = f(t, 'auth_seq_id')
    if res in AA and ket == 'A':
        eiw.append(ort(t)); eiw_el.append(el); eiw_res.append(int(nr))
        if f(t, 'label_atom_id') == 'CA': ca_spur[int(nr)] = ort(t)
        if (int(nr), res) in ((197, 'ASP'), (233, 'GLU'), (300, 'ASP')): aktiv.append(len(eiw) - 1)
    elif res in ('CA', 'CL'):
        ion.append(ort(t)); ion_el.append(res)
    elif res in ('GLC', 'BGC', 'G6D', 'ACI') and el != 'H':
        zuck.append(ort(t)); zuck_el.append(el); zuck_nr.append((ket, int(nr))); zuck_na.append(f(t, 'label_atom_id'))

eiw = np.array(eiw, 'f4'); ion = np.array(ion, 'f4'); zuck = np.array(zuck, 'f4')
mitte = eiw.mean(0)
print('Eiweiss', eiw.shape, 'Ionen', ion.shape, 'Zucker', zuck.shape, 'aktives Zentrum', len(aktiv))

# --- Zuckerkette: die sechs Ringe, die wirklich im aktiven Zentrum liegen.
# 3OLD enthaelt den Hemmstoff Acarviostatin. Er liegt wie eine Staerkekette in der
# Spalte: Kette B (Ringe 2, 1), dann ACI 503 und G6D (Kette C, Ring 3), dann Kette C
# (Ringe 2, 1). Geschnitten wird zwischen ACI und G6D. Die Zuckerketten D und E kleben
# aussen am Enzym, ueber 20 Angstrom weit weg, und werden hier NICHT benutzt.
teile = {}
for t in Z:
    if f(t, 'type_symbol') == 'H': continue
    s = (f(t, 'auth_asym_id'), int(f(t, 'auth_seq_id')), f(t, 'label_comp_id'))
    if s[2] in ('GLC', 'G6D', 'ACI'): teile.setdefault(s, {})[f(t, 'label_atom_id')] = ort(t)
PLATZ = [('C', 2, 'GLC'), ('C', 3, 'G6D'), ('A', 503, 'ACI'), ('B', 1, 'GLC'), ('B', 2, 'GLC')]
#         Platz +2         +1                -1 (hier Schnitt)  -2              -3

def passe(A, B):
    """Drehung und Verschiebung, die A auf B legt (Kabsch)"""
    a = A - A.mean(0); b = B - B.mean(0)
    U, s, Vt = np.linalg.svd(a.T @ b)
    d = np.sign(np.linalg.det(Vt.T @ U.T)); D = np.diag([1, 1, d])
    R = Vt.T @ D @ U.T
    return R, B.mean(0) - R @ A.mean(0)

# An jeden Platz kommt ein gemessener Traubenzucker-Ring (Kette B, Ring 1),
# deckungsgleich auf den dort gemessenen Ring gelegt.
vor = teile[('B', 1, 'GLC')]; na = list(vor); EIN = np.array([vor[n] for n in na], 'f8')
EL = [n[0] for n in na]; RI = ['C1', 'C2', 'C3', 'C4', 'C5', 'O5']
kette = []
for s in PLATZ:
    d = teile[s]; ziel = [d[n if n in d else 'C7'] for n in RI]        # ACI hat C7 statt O5
    R, v = passe(np.array([vor[n] for n in RI], 'f8'), np.array(ziel, 'f8'))
    X = (R @ EIN.T).T + v
    print(s, 'Abweichung %.2f A' % np.sqrt(((np.array([X[na.index(n)] for n in RI]) - ziel) ** 2).sum(1).mean()))
    kette.append(X)
# Ab hier nach aussen verlaengern. Jeder Schritt von Ring zu Ring ist ein gemessener
# (alle benachbarten Traubenzucker-Paare in 3OLD), leicht verdreht. Gesucht wird der Weg,
# der dem Eiweiss und sich selbst nicht zu nahe kommt und aus der Spalte herausfuehrt.
from scipy.spatial import cKDTree
baum = cKDTree(eiw); RN = [na.index(n) for n in RI]
def auf(d):
    R, v = passe(np.array([vor[n] for n in RI], 'f8'), np.array([d[n] for n in RI], 'f8')); return (R @ EIN.T).T + v
paare = [(('B', 1), ('B', 2)), (('C', 2), ('C', 1)), (('D', 1), ('D', 2)), (('D', 2), ('D', 3)), (('E', 2), ('E', 3))]
schritte = []
for p, q in paare:
    A, B = auf(teile[p + ('GLC',)]), auf(teile[q + ('GLC',)])
    if np.linalg.norm(A[na.index('O4')] - B[na.index('C1')]) > np.linalg.norm(A[na.index('C1')] - B[na.index('O4')]): A, B = B, A
    # jetzt haengt B mit C1 an O4 von A: Richtung vom Schnitt weg
    schritte.append(passe(A, B)[0:2] + (A, B))
def weiter(X, A, B, w):
    """Ring B so an X haengen wie an A, dazu eine Drehung w um das Sauerstoff-Atom O4"""
    R, v = passe(A, X); Y = (R @ B.T).T + v; o = X[na.index('O4')]
    c = np.linalg.norm(w)
    if c > 1e-6:
        k = w / c; Kx = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
        Y = (np.eye(3) + math.sin(c) * Kx + (1 - math.cos(c)) * Kx @ Kx) @ (Y - o).T; Y = Y.T + o
    return Y
import math
rg0 = np.random.default_rng(3); strahl = [(0., kette)]; ab0 = mitte.astype('f8')
for g in range(9):
    kand = []
    for wert, K0 in strahl:
        for _, _, A, B in schritte:
            for _w in range(24):
                Y = weiter(K0[-1], A, B, rg0.normal(0, .22, 3)); d = baum.query(Y)[0].min()
                if d < 3.0: continue
                alt = np.concatenate(K0[:-1])
                if np.linalg.norm(alt[:, None] - Y[None], axis=2).min() < 3.3: continue
                weg0 = np.linalg.norm(Y.mean(0) - ab0)
                kand.append((wert + min(d, 6) * .3 + (weg0 * .12 if g < 5 else 0), K0 + [Y]))
    kand.sort(key=lambda q: -q[0]); strahl = kand[:40]
    print('Ring', len(strahl[0][1]), 'naechstes Eiweissatom %.1f A' % baum.query(strahl[0][1][-1])[0].min())
kette = strahl[0][1]
kette = np.array(kette, 'f4'); kette_el = [EL] * len(kette)
print('Abstaende der Ringmitten', np.linalg.norm(np.diff(kette.mean(1), axis=0), axis=1).round(1))
print('Staerkekette', kette.shape)

# --- entfaltetes Eiweiss: Kette als Zufallsweg, Seitenketten bleiben am Rueckgrat
nrs = sorted(ca_spur)
rg = np.random.default_rng(7)
weg = [np.zeros(3)]
ri = np.array([1., 0., 0.])
for i in range(1, len(nrs)):
    ri = ri + rg.normal(0, 1.05, 3); ri /= np.linalg.norm(ri)
    weg.append(weg[-1] + ri * 3.8)
weg = np.array(weg) 
weg -= weg.mean(0); weg += mitte
pos = {n: weg[i] for i, n in enumerate(nrs)}
lose = np.zeros_like(eiw)
for i in range(len(eiw)):
    n = eiw_res[i]
    if n in pos: lose[i] = pos[n] + (eiw[i] - np.array(ca_spur.get(n, eiw[i])))
    else: lose[i] = eiw[i]

np.savez_compressed(ZIEL, eiw=eiw, eiw_el=np.array(eiw_el), eiw_res=np.array(eiw_res, 'i4'),
                    lose=lose.astype('f4'), aktiv=np.array(aktiv, 'i4'),
                    ion=ion, ion_el=np.array(ion_el), zuck=zuck, zuck_el=np.array(zuck_el),
                    kette=kette, kette_el=np.array(kette_el), mitte=mitte.astype('f4'))
print('gespeichert:', ZIEL)
