"""Baut das Chlorophyll-a-Molekül (C55H72MgN4O5) aus der Strukturformel mit RDKit und schreibt chlorophyll.json (Lage in 0,1 nm)."""
from rdkit import Chem
from rdkit.Chem import AllChem, rdMolDescriptors
import numpy as np, json
s=r"CCC1=C(C2=NC1=CC3=C(C4=C([N-]3)C(=C5[C@H]([C@@H](C(=N5)C=C6C(=C(C(=C2)[N-]6)C=C)C)C)CCC(=O)OC/C=C(\C)/CCC[C@H](C)CCC[C@H](C)CCCC(C)C)[C@H](C4=O)C(=O)OC)C)C.[Mg+2]"
print(rdMolDescriptors.CalcMolFormula(Chem.MolFromSmiles(s)))
m=Chem.MolFromSmiles(s.replace(".[Mg+2]","").replace("[N-]","N"))
mh=Chem.AddHs(m)
best=None
for sd in range(1,60):
    if AllChem.EmbedMolecule(mh,randomSeed=sd)!=0: continue
    AllChem.MMFFOptimizeMolecule(mh,maxIters=4000)
    X=mh.GetConformer().GetPositions(); 
    L=np.max(np.linalg.norm(X[:,None]-X[None],axis=2))
    N=[a.GetIdx() for a in mh.GetAtoms() if a.GetSymbol()=="N"]
    c=X[N]-X[N].mean(0); pl=np.linalg.svd(c)[1][2]
    if pl<0.35 and (best is None or L>best[0]): best=(L,X.copy(),N,pl,sd)
L,X,N,pl,sd=best; print("Laenge",L,"plan",pl,"seed",sd,[round(float(np.linalg.norm(X[n]-X[N].mean(0))),2) for n in N])
weg=[b.GetIdx() for n in N for b in mh.GetAtomWithIdx(n).GetNeighbors() if b.GetSymbol()=="H"]
ids=[i for i in range(mh.GetNumAtoms()) if i not in weg]; neu={a:k for k,a in enumerate(ids)}
at=[[mh.GetAtomWithIdx(i).GetSymbol()]+[round(float(v),3) for v in X[i]-X[N].mean(0)] for i in ids]
bo=[[neu[b.GetBeginAtomIdx()],neu[b.GetEndAtomIdx()]] for b in mh.GetBonds() if b.GetBeginAtomIdx() in neu and b.GetEndAtomIdx() in neu]
at.append(["Mg",0,0,0]); bo+=[[len(at)-1,neu[n]] for n in N]
from collections import Counter; print(Counter(a[0] for a in at),len(at))
json.dump({"atome":at,"bindungen":bo},open("chlorophyll.json","w"))
