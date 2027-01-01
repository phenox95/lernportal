import numpy as np, block as b
P=[('Mittelozeanischer Rücken',.8,(b.XR,2.0,-.2),'oben'),('Magma',1.6,(2.36,0,-1.12),'unten'),('ozeanische Platte',2.6,(5.2,0,-.75),'unten'),('Erdmantel',3.8,(6.2,0,-2.6),'mitte'),('Tiefseerinne',5.0,(7.45,3.3,-.3),'oben'),('kontinentale Platte',6.2,(9.45,0,.0),'oben'),('Erdbebenherd',7.5,(9.35,0,b.PKZ),'rechts'),('Vulkan',12.2,(b.XV,b.YV,.93),'rechts')]
for i,(n,t,p,s) in enumerate(P):
    x,y=b.bildort(p); x,y=x/14.4,y/8.1; print(f'<span class="bfilm-name" data-von="{t}" data-seite="{s}" style="left:{x:.1f}%;top:{y:.1f}%" aria-hidden="true"><i></i><b><span class="bfilm-nr">{i+1}</span>{n}</b></span>',end='')
