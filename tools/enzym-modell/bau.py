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

# --- Zuckerkette: laengste gemessene Kette heraussuchen und verlaengern
ketten = {}
for i, (k, n) in enumerate(zuck_nr): ketten.setdefault(k, []).append(i)
best = max(ketten.values(), key=len)
ring = {}
for i in best: ring.setdefault(zuck_nr[i][1], []).append(i)
nummern = sorted(ring)
print('laengste Zuckerkette:', zuck_nr[best[0]][0], nummern)

def passe(A, B):
    """Drehung und Verschiebung, die A auf B legt (Kabsch)"""
    a = A - A.mean(0); b = B - B.mean(0)
    U, s, Vt = np.linalg.svd(a.T @ b)
    d = np.sign(np.linalg.det(Vt.T @ U.T)); D = np.diag([1, 1, d])
    R = Vt.T @ D @ U.T
    return R, B.mean(0) - R @ A.mean(0)

def ringatome(n):
    d = {zuck_na[i]: zuck[i] for i in ring[n]}
    return d
d0, d1 = ringatome(nummern[0]), ringatome(nummern[1])
gem = [k for k in d0 if k in d1]                # gleiche Atome in beiden Ringen
print('gleiche Atome je Ring:', len(gem), sorted(gem))
R, v = passe(np.array([d0[k] for k in gem], 'f8'), np.array([d1[k] for k in gem], 'f8'))
print('Abstand der Ringmitten:', round(float(np.linalg.norm(
    np.array(list(d1.values())).mean(0) - np.array(list(d0.values())).mean(0))), 2), 'Angstrom')

kette, kette_el = [], []
na0 = [zuck_na[i] for i in ring[nummern[0]]]
EIN = np.array([zuck[i] for i in ring[nummern[0]]], 'f8')
EL = [zuck_el[i] for i in ring[nummern[0]]]
X = EIN.copy()
for g in range(12):                             # 12 Ringe: die Staerke liegt als Schraube vor der Spalte
    kette.append(X.copy()); kette_el.append(list(EL))
    X = (R @ X.T).T + v
kette = np.array(kette, 'f4')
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
