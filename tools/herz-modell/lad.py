import trimesh,numpy as np
def lade():
    D={}
    for f in('Heart','Blood_Vasculature_Heart'):
        s=trimesh.load(f'/tmp/herz/roh/VH_M_{f}.glb',process=False)
        for n in s.graph.nodes_geometry:
            T,g=s.graph[n]; m=s.geometry[g].copy(); m.apply_transform(T); v=m.vertices*1000; m=trimesh.Trimesh(np.c_[v[:,0],-v[:,2],v[:,1]],m.faces,process=False); m.merge_vertices(merge_tex=True,merge_norm=True); D[n.replace('VH_M_','')]=m   # mm, x links der Person, y nach hinten, z oben
    return D
if __name__=='__main__':
    D=lade()
    for n,m in D.items(): print(n,len(m.faces),'zu' if m.is_watertight else 'offen','Teile',m.body_count,m.bounds.round(0).tolist(),round(m.volume/1000,1))
