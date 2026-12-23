"""Baut die Membran-Szene aus echten, vermessenen Strukturen der Protein Data Bank (gemeinfrei, CC0).
    python3 membran-bauen.py PDB_ORDNER ZIEL.npz
PDB_ORDNER enthält 5xnl, 5l8r, 6rqf, 6fkf, 1rcx, 1ag6 als .cif.gz (Bezug: pdbsnapshots.s3.us-west-2.amazonaws.com).
Längen in 0,1 nm. x = quer, y = nach oben (zur Stroma-Seite der obersten Membran), z = in die Tiefe.
"""
import json, math, os, sys
import gemmi, numpy as np
from scipy.spatial import cKDTree
PDB, ZIEL = sys.argv[1:3]; H = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(21)
CHL, CAR, LIP, HAEM = {"CLA", "CHL"}, {"LUT", "XAT", "NEX", "BCR"}, {"LHG", "LMG", "DGD", "SQD", "PGV", "6PL", "LMT", "BNG", "PL9"}, {"HEM", "HEC"}
# Farben (0..1): Grün = Lichtsammler, Blaugrün = Fotosysteme, Ocker = Cytochrom, Ziegel = ATP-Synthase, Graublau = Rubisco
FARBE = dict(lhc=(.62, .74, .46), ps2=(.45, .64, .55), ps2b=(.55, .70, .62), oec=(.66, .73, .69), ps1=(.40, .58, .62), lhc1=(.57, .71, .50), b6f=(.80, .67, .41), atp=(.78, .50, .38), atpb=(.86, .63, .47), ring=(.70, .42, .34), rub=(.60, .66, .74), rubs=(.70, .74, .79), pc=(.42, .52, .72), chl=(.20, .47, .19), car=(.88, .58, .20), haem=(.70, .22, .18), kopf=(.80, .74, .55), fett=(.90, .86, .70))


def lies(c, farbe):
    s = gemmi.read_structure(f"{PDB}/{c}.cif.gz"); X, F, R, K, G = [], [], [], [], []
    for i, ch in enumerate(s[0]):
        for j, r in enumerate(ch):
            if r.name == "HOH": continue
            art = "chl" if r.name in CHL else "car" if r.name in CAR else "haem" if r.name in HAEM else "fett" if r.name in LIP else farbe(ch.name); f0 = np.array(FARBE[art])
            if art == "chl": f0 = (np.array([.32, .53, .16]) if r.name == "CHL" else f0) * (1 + .11 * math.sin(j * 1.7 + i))      # Chlorophyll b etwas gelber als a
            if art not in ("chl", "car", "haem", "fett"): f0 = f0 * (1 + .05 * math.sin(i * 2.4))
            for a in r:
                if a.element.name == "H" or a.altloc not in ("\0", "A"): continue
                e = a.element.name; X.append(a.pos.tolist()); F.append(f0 * {"C": 1.04, "O": .90, "N": .93, "S": 1.1}.get(e, 1.)); R.append({"C": 1.9, "N": 1.75, "O": 1.7, "S": 2.}.get(e, 1.6)); K.append((i, j)); G.append(2 if art in ("chl", "car", "haem") else 1)
    return s[0], np.array(X, "f"), np.clip(np.array(F, "f"), 0, 1), np.array(R, "f"), np.array(K, "i4"), np.array(G, "i1")


def stelle(X, mitte, hoch):                              # dreht so, dass „hoch“ nach +y zeigt
    n = hoch / np.linalg.norm(hoch); a = np.cross(n, [1, 0, 0] if abs(n[0]) < .8 else [0, 0, 1]); a /= np.linalg.norm(a); b = np.cross(a, n); return (X - mitte) @ np.stack([a, n, b]).T
def yaw(w): c, s = math.cos(w), math.sin(w); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]], "f")
def ebene(P): C = P.mean(0); w, v = np.linalg.eigh(np.cov((P - C).T)); return C, v


T = {}
def merke(n, X, F, R, K, G):
    tief = cKDTree(X).query_ball_point(X, 6.5, workers=4, return_length=True) > 52; T[n] = dict(X=X.astype("f"), F=F, R=R, K=K, G=G, tief=tief); print(n, len(X), "innen", round(tief.mean(), 2), "y", X[:, 1].min().round(), X[:, 1].max().round(), flush=True)
def zentren(m, namen, atom): return np.array([a.pos.tolist() for ch in m for r in ch if r.name in namen for a in r if a.name == atom])


L2 = set("GNYgny123567RSrs48")
m, X, F, R, K, G = lies("5xnl", lambda c: "lhc" if c in L2 else "oec" if c in "OPQopq" else "ps2" if c in "ABCDabcd" else "ps2b")
C, v = ebene(zentren(m, CHL, "MG")); n = v[:, 0]; h = (X - C) @ n; n = n if h.max() < -h.min() else -n; XP = stelle(X, C, n); merke("ps2", XP, F, R, K, G)      # Lumen-Seite (Sauerstoff-Teil) nach unten
m, X, F, R, K, G = lies("5l8r", lambda c: "lhc1" if c in "1234" else "ps1"); C, v = ebene(zentren(m, CHL, "MG")); n = v[:, 0]; psac = np.array([a.pos.tolist() for ch in m if ch.name == "C" for r in ch for a in r]).mean(0); n = n if (psac - C) @ n > 0 else -n; merke("ps1", stelle(X, C, n), F, R, K, G)
m, X, F, R, K, G = lies("6rqf", lambda c: "b6f"); ket = [np.array([r["CA"][0].pos.tolist() for r in m[c].get_polymer()]) for c in ("I", "A")]; q = min(map(len, ket)); a, b = ket[0][:q], ket[1][:q]; U, _, Vt = np.linalg.svd((a - a.mean(0)).T @ (b - b.mean(0))); M = Vt.T @ np.diag([1, 1, np.sign(np.linalg.det(Vt.T @ U.T))]) @ U.T
w, ev = np.linalg.eig(M); n = np.real(ev[:, np.argmin(abs(w - 1))]); hb = np.array([a.pos.tolist() for ch in m for r in ch if r.name == "HEM" for a in r if a.name == "FE"]); C = hb.mean(0); h = (X - C) @ n; n = n if h.max() < -h.min() else -n; merke("b6f", stelle(X, C, n), F, R, K, G)
m, X, F, R, K, G = lies("6fkf", lambda c: "ring" if c in "STNOPQRMGHLKJI" else "atp" if c in "ACE" else "atpb" if c in "BDF" else "b6f"); ringe = np.array([np.mean([a.pos.tolist() for r in ch for a in r], 0) for ch in m if ch.name in "STNOPQRMGHLKJI"]); kopf = np.mean([a.pos.tolist() for ch in m if ch.name in "ABCDEF" for r in ch for a in r], 0); merke("atp", stelle(X, ringe.mean(0), kopf - ringe.mean(0)), F, R, K, G)
m, X, F, R, K, G = lies("1rcx", lambda c: "rub" if c in "LBEHKORV" else "rubs"); merke("rub", X - X.mean(0), F, R, K, G)
m, X, F, R, K, G = lies("1ag6", lambda c: "pc"); merke("pc", X - X.mean(0), F, R, K, G)

# ---- Held: ein vollständiges Chlorophyll a in einem Lichtsammler, dessen Ring sich zum Betrachter drehen lässt
m = gemmi.read_structure(f"{PDB}/5xnl.cif.gz")[0]; P = T["ps2"]; best = None
for i, ch in enumerate(m):
    if ch.name not in L2: continue
    for j, r in enumerate(ch):
        if r.name != "CLA" or len(r) != 65: continue
        k = np.flatnonzero((P["K"] == (i, j)).all(1)); na = [a.name for a in r]; q = P["X"][k]; N = q[[na.index(x) for x in ("NA", "NB", "NC", "ND")]]; nn = np.cross(N[0] - N[2], N[1] - N[3]); nn /= np.linalg.norm(nn); schw = q[na.index("C20")] - q[na.index("MG")]; flach = abs(schw @ nn) / np.linalg.norm(schw)
        rand = np.hypot(*q.mean(0)[[0, 2]]); wert = abs(nn[1]) * 3 + flach * 1.2 - np.linalg.norm(schw) / 30 - rand / 400
        if best is None or wert < best[0]: best = (wert, i, j, k, nn, na, ch.name, np.linalg.norm(schw))
_, i, j, HK, nn, na, chn, sl = best; print("Held: Kette", chn, "Rest", j, "Normale", nn.round(2), "Schwanz", round(float(sl), 1)); W0 = math.atan2(nn[0], nn[2])
dreh0 = yaw(-W0); XH = P["X"] @ dreh0.T; hz = XH[HK][na.index("MG")]
if (XH[:, 2] < hz[2]).mean() > .5: dreh0 = yaw(math.pi - W0); XH = P["X"] @ dreh0.T; hz = XH[HK][na.index("MG")]      # lieber viel Eiweiß hinter dem Helden als davor
print("Normale nach Drehung", (dreh0 @ nn).round(2), "Mg", hz.round(1))

# ---- Szene: Stapel aus 4 Thylakoiden, vorn glatt aufgeschnitten bei z = 0
SX, SZ, RA = 1150, 420, 10; MEMB = []
for k in range(4): MEMB += [(-228. * k, 1), (-228. * k - 156, -1)]
teile = []                                               # (Name, Drehmatrix, Ort, Held?)
def spiegel(s): return np.diag([1., s, s]).astype("f")   # zweite Membran: um die x-Achse gekippt
frei = [np.ones((2 * SX // RA, (SZ + 200) // RA), bool) for _ in MEMB]
def fuss(n, D, x, z, rand=0):
    q = T[n]["X"]; q = q[abs(q[:, 1]) < 24][::5] @ D.T; a = np.unique(np.stack([(q[:, 0] + x + SX) // RA, (q[:, 2] + z + 200) // RA], 1).astype(int), axis=0); return a
def setze(mi, n, w, x, z, held=0):
    y, s = MEMB[mi]; D = spiegel(s) @ yaw(w); a = fuss(n, D, x, z); g = frei[mi]; ok = (a[:, 0] >= 0) & (a[:, 0] < g.shape[0]) & (a[:, 1] >= 0) & (a[:, 1] < g.shape[1])
    if not held and (ok.mean() < .55 or (~g[a[ok, 0], a[ok, 1]]).mean() > .015): return False
    g[a[ok, 0], a[ok, 1]] = False; teile.append((n, D, np.array([x, y, z], "f"), held)); return True
HM = 2; wH = -W0 if np.allclose(dreh0, yaw(-W0)) else math.pi - W0; TIEFE = 9.                       # Held liegt 0,9 nm hinter der Schnittfläche
setze(HM, "ps2", wH, -hz[0], TIEFE - hz[2], 1)
for x, w in ((-230, .6), (420, 2.1)): setze(0, "atp", w, x, 95)
for x, w in ((60, .3), (-620, 1.9), (760, 4.)): setze(0, "ps1", w, x, 100)
for mi in range(len(MEMB)):
    for n, z in ((("ps1", 500), ("atp", 260), ("b6f", 260), ("lhcfrei", 0)) if mi == 0 else (("ps2", 900), ("b6f", 500))):
        if n == "lhcfrei": continue
        for _ in range(z): setze(mi, n, rng.uniform(0, 6.28), rng.uniform(-SX, SX), rng.uniform(-60, SZ))
print("Teile", len(teile), {n: sum(t[0] == n for t in teile) for n in T})
AX, AF, AR, AG, AN, AU = [], [], [], [], [], []; nr = 1; HELD = None; koerper = [0]      # AU: Nummer des frei schwimmenden Körpers, 0 = fest in der Membran
def dazu(X, F, R, G, nrn):
    AX.append(X.astype("f")); AF.append((F * 255).astype("u1")); AR.append(R.astype("f")); AG.append(G.astype("i1")); AN.append(nrn.astype("i4")); AU.append(np.full(len(X), koerper[0], "i2"))
for n, D, o, held in teile:
    t = T[n]; X = t["X"] @ D.T + o; schnitt = X[:, 2].min() < 12; k = (X[:, 2] > -7) & ((~t["tief"]) | ((X[:, 2] < 14) & schnitt) | bool(held)); 
    if held:
        HELD = X[HK]; k[HK] = False
    dazu(X[k], t["F"][k], t["R"][k], t["G"][k], nr + t["K"][k, 0] + np.where(t["G"][k] == 2, 100 * (1 + t["K"][k, 1]), 0)); nr += 100000
# Rubisco im Stroma, Plastocyanin im Innenraum
orte = []
for _ in range(4000):
    p = np.array([rng.uniform(-SX, SX), rng.uniform(85, 640), rng.uniform(40, SZ)])
    if any(np.linalg.norm(p - q) < 122 for q in orte) or any(n == "atp" and np.hypot(p[0] - o[0], p[2] - o[2]) < 125 and p[1] < 240 for n, D, o, h in teile): continue
    orte.append(p); koerper[0] += 1; Q = np.linalg.qr(rng.normal(size=(3, 3)))[0]; Q *= np.sign(np.linalg.det(Q)); t = T["rub"]; k = ~t["tief"]; dazu(t["X"][k] @ Q.T + p, t["F"][k], t["R"][k], t["G"][k], nr + t["K"][k, 0]); nr += 50
for i in range(260):
    koerper[0] += 1; k0 = rng.integers(0, 4); p = np.array([rng.uniform(-SX, SX), -228. * k0 - 78 + rng.uniform(-14, 14), rng.uniform(14, SZ)]); Q = np.linalg.qr(rng.normal(size=(3, 3)))[0]; Q *= np.sign(np.linalg.det(Q)); t = T["pc"]; dazu(t["X"] @ Q.T + p, t["F"], t["R"], t["G"], np.full(len(t["X"]), nr)); nr += 1
koerper[0] = 0
# Fette der Membran: echte Form eines LMG-Moleküls, Köpfe nach außen
LM = [r for ch in m for r in ch if r.name == "LMG"]; r = max(LM, key=len); q = np.array([a.pos.tolist() for a in r]); nm = [a.name for a in r]; kopfi = np.array([a.element.name == "O" or a.name in ("C1", "C2", "C3", "C4", "C5", "C6") for a in r]); q = stelle(q, q[kopfi].mean(0), q[kopfi].mean(0) - q[~kopfi].mean(0)); FL = np.where(kopfi[:, None], FARBE["kopf"], FARBE["fett"]) * np.array([.92 if a.element.name == "O" else 1. for a in r])[:, None]; RL = np.full(len(q), 1.95); q[:, [0, 2]] *= .82; print("Fett", len(q), "Atome, Länge", np.ptp(q[:, 1]).round(1))
for mi, (y, s) in enumerate(MEMB):
    g = frei[mi]
    for blatt in (1, -1):
        for z in np.arange(3, SZ, 7.6):
            grob = z > 70
            for x in np.arange(-SX, SX, 7.6):
                u, w = x + rng.uniform(-2, 2), z + rng.uniform(-2, 2); a, b = int((u + SX) // RA), int((w + 200) // RA)
                if not (0 <= a < g.shape[0] and 0 <= b < g.shape[1]) or not g[a, b]: continue
                wk = rng.uniform(0, 6.28); X = q @ yaw(wk).T; kn = rng.normal(0, .13, 2); X = X + np.outer(X[:, 1], [kn[0], 0, kn[1]]); X[:, 1] *= blatt; X = X + [u, y + blatt * (19.5 + rng.normal(0, 1.1)), w]; e = slice(None, None, 4) if grob else slice(None)
                dazu(X[e], FL[e] * rng.uniform(.94, 1.03), RL[e] * (1.75 if grob else 1), np.zeros(len(X[e])), np.full(len(X[e]), nr)); nr += 1
# ---- Held mit Wasserstoff: Bindungen aus der Strukturformel, Lage der übrigen Atome gemessen
from rdkit import Chem
from rdkit.Chem import AllChem
i, j = best[1:3]; el = [a.element.name.capitalize() for a in m[i][j]]
form = json.load(open(os.path.join(H, "chlorophyll.json"))); FE = [a[0] for a in form["atome"]]; vor = Chem.RWMol()
hs = {}
for a in FE: vor.AddAtom(Chem.Atom(a))
for a, b in [(x[0], x[1]) for x in form["bindungen"]]: vor.AddBond(a, b, Chem.BondType.SINGLE)
sch = [k for k, e in enumerate(FE) if e != "H"]; nH = {k: 0 for k in sch}
for x in form["bindungen"]:
    a, b = x[0], x[1]
    if FE[a] == "H": nH[b] += 1
    if FE[b] == "H": nH[a] += 1
muster = Chem.RWMol(); idx = {k: muster.AddAtom(Chem.Atom(FE[k])) for k in sch}
for x in form["bindungen"]:
    if FE[x[0]] != "H" and FE[x[1]] != "H": muster.AddBond(idx[x[0]], idx[x[1]], Chem.BondType.SINGLE)
ziel = Chem.RWMol()
for e in el: ziel.AddAtom(Chem.Atom(e))
for a in range(65):
    for b in range(a):
        if np.linalg.norm(HELD[a] - HELD[b]) < (2.45 if "Mg" in (el[a], el[b]) else 1.85): ziel.AddBond(a, b, Chem.BondType.SINGLE)
for q_ in (muster, ziel):
    for a in q_.GetAtoms(): a.SetNoImplicit(True)
    q_.UpdatePropertyCache(strict=False)
tr = ziel.GetSubstructMatch(muster); print("Bindungen gemessen", ziel.GetNumBonds(), "Formel", muster.GetNumBonds(), "zugeordnet", len(tr)); HX, HE = [HELD[k] for k in range(65)], list(el)
for a, k in enumerate(sch):                              # Wasserstoff rechnerisch ergänzt (in der Messung nicht sichtbar)
    z = tr[a]; nb = [b.GetOtherAtomIdx(z) for b in ziel.GetAtomWithIdx(z).GetBonds()]; o = HELD[z]; ri = [(HELD[b] - o) / np.linalg.norm(HELD[b] - o) for b in nb]; c = nH[k]
    if not c: continue
    s = -np.sum(ri, 0); s = s / (np.linalg.norm(s) + 1e-6)
    if c == 1: neu = [s]
    elif c == 2 and len(ri) == 2: u = np.cross(ri[0], ri[1]); u /= np.linalg.norm(u); neu = [s * .58 + u * .815, s * .58 - u * .815]
    elif c == 2: u = np.cross(ri[0], [0, 1, .3]); u = np.cross(ri[0], u) if False else u / np.linalg.norm(u); w = np.cross(ri[0], u); neu = [-ri[0] * .5 + w * .866, -ri[0] * .5 - w * .866]
    else: u = np.cross(ri[0], [.3, 1, .2]); u /= np.linalg.norm(u); w = np.cross(ri[0], u); neu = [-ri[0] * .333 + .943 * (math.cos(t) * u + math.sin(t) * w) for t in (.4, 2.494, 4.589)]
    for d in neu: HX.append(o + 1.09 * d); HE.append("H")
print("Held mit H:", len(HX), {e: HE.count(e) for e in set(HE)}); mgi = HE.index("Mg")
AN = [np.unique(np.concatenate(AN), return_inverse=True)[1].astype("i4") + 1]
np.savez(ZIEL, X=np.concatenate(AX), F=np.concatenate(AF), R=np.concatenate(AR), G=np.concatenate(AG), N=np.concatenate(AN), U=np.concatenate(AU), HX=np.array(HX, "f"), HE=np.array(HE), mg=mgi); print("Atome", sum(map(len, AX)))
