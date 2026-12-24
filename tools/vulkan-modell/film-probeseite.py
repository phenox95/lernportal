import numpy as np,math
from scipy.interpolate import PchipInterpolator as I
kz=np.load('/tmp/w/vf/k_kam.npz'); PM=kz['P']; BAHN=eval([l for l in open('/tmp/w/vf/film.py') if l.startswith('BAHN')][0][5:]); a=np.array(BAHN,float)
def et(q,f):
    cx,cy,cw=[float(I(a[:,0],a[:,i])(f)) for i in(1,2,3)]; h=PM@np.append(q,1.); u,v=(h[0]/h[3]+1)/2,(1-h[1]/h[3])/2; return ((u-cx)/cw+.5)*100,((v-cy)*.75/cw/.625+.5)*100
def w_(a,b,t): t=min(max((t-a)/(b-a),0),1); return t*t*(3-2*t)
def vp(f):
    x=-2150+800*w_(0,70,f)+w_(118,196,f)*540; return np.array([x+470*w_(196,296,f)+560*w_(288,352,f),(1-w_(110,190,f))*(60*math.sin(f/34.)+40),0.])
def im(o,f):
    v=vp(f); q=v+np.array(o[1]) if o[0]=='v' else np.array(o[1],float); z=w_(20,175,f); br=2250*(1-z)+4000*z-350*w_(300,355,f); mx=v[0]*(1-z)+(-330+v[0]*.45)*z if f<196 else -330+v[0]*.45; D=br*1.9; s=D/(D+q[2]+60)/br; return (.5+(q[0]-mx)*s)*100,(.5-q[1]*s*1.6)*100
def name(fn,o,f0,f1,seite,t,nr):
    b=[(f,)+fn(o,f) for f in list(range(f0,f1,8))+[f1]]; d=';'.join('%.2f,%.1f,%.1f'%(f/24,x,y) for f,x,y in b); return f'<span class="bfilm-name" data-von="{f0/24:.2f}" data-bis="{f1/24:.2f}" data-seite="{seite}" data-bahn="{d}" style="left:{b[0][1]:.1f}%;top:{b[0][2]:.1f}%" aria-hidden="true"><i></i><b><span class="bfilm-nr">{nr}</span>{t}</b></span>'
A=''.join([name(et,(.1,0,-1.72),46,70,'rechts','Magmakammer',1),name(et,(.02,0,-.3),74,96,'links','Schlot',2),name(et,(0,.02,1.9),150,205,'links','Asche und Gas',3),name(et,(.95,.17,.98),190,246,'rechts','Lava',4),name(et,(.02,0,.6),318,383,'links','Schlot',2),name(et,(.1,0,-1.72),318,383,'rechts','Magmakammer',1),name(et,(1.52,0,.63),318,383,'rechts','Nebenkrater',5)])
B=''.join([name(im,('v',(-250,520,0)),12,60,'links','Virus',1),name(im,('v',(520,-450,-100)),128,176,'unten','Antikörper',2),name(im,('f',(700,700,0)),168,240,'rechts','Fresszelle',3),name(im,('f',(1250,-700,0)),316,360,'unten','Fresszelle',3),name(im,('v',(0,-60,-560)),316,360,'unten','Virus',1)])
def fig(i,nam,alt,stufen,dauer,breite=1440):
    st=''.join(f'<button class="knopf" type="button" data-sprung="{s}">{t}</button>' for s,t in stufen)
    return f'<figure class="bfilm hell" id="{i}" data-ende="film/{i}-ende.webp"><div class="bfilm-stufen" hidden role="group" aria-label="Zu einer Stelle springen">{st}</div><div class="bfilm-bild"><video muted playsinline preload="auto" controls poster="film/{i}-start.webp" width="1440" height="900" aria-label="{alt}"><source src="film/{i}.mp4" type="video/mp4"></video>{nam}</div><div class="bfilm-steuer" hidden><button class="knopf voll" type="button">Abspielen</button><label class="regler">Selbst steuern<span class="bfilm-stand"></span><input type="range" min="0" max="1000" step="1" value="0"></label></div></figure>'
h=f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Probe: Modelle, die sich bewegen</title><meta name="robots" content="noindex">
<link rel="stylesheet" href="assets/garden/garden.css"><script src="assets/garden/garden.js"></script><link rel="stylesheet" href="assets/garden/modell.css">
<style>.bfilm{{max-width:min(100%,80rem);max-width:80rem;margin-bottom:var(--space-lg)}}.bfilm.hell .bfilm-bild,.bfilm.hell video{{background:#d9dad2}}.quelle{{font-size:var(--text-sm);max-width:60rem}}</style></head>
<body><main id="inhalt">
<section class="titel rahmen"><p class="klein neben">Probe, nicht im Lernportal</p><h1>Das Modell bewegt sich selbst</h1><p class="lead">Beide Filme sind in der Qualität der festen Bilder berechnet. Spiele sie ab oder ziehe am Regler.</p></section>
<section class="abschnitt rahmen" aria-labelledby="h1"><h2 id="h1">Geografie: Der Ätna bricht aus</h2>
{fig('aetna',A,'Der Ätna als aufgeschnittener Block. Magma steigt aus der Kammer durch den Schlot. Am Gipfel steigen Asche und Gas auf, glühende Brocken fliegen. Lava fließt den Hang hinunter und kühlt ab.',[(0,'Ruhe'),(3,'Magma steigt'),(6.6,'Ausbruch'),(9.8,'Lava fließt'),(15.5,'Abkühlen')],15.96)}
<p class="quelle">1 Magmakammer, 2 Schlot, 3 Asche und Gas, 4 Lava, 5 Nebenkrater</p><p class="quelle neben">Gelände aus echten Höhendaten, 1,75-fach überhöht. Die Asche ist als Strömung berechnet. Zeit und Ablauf sind stark gerafft, die Wege der Lava sind nachgebaut.</p></section>
<section class="abschnitt rahmen" aria-labelledby="h2"><h2 id="h2">Biologie: Die Fresszelle nimmt ein Virus auf</h2>
{fig('fresszelle',B,'Ein Masernvirus schwebt im Blut. Blaue Antikörper haften sich an seine roten Stacheln. Eine Fresszelle umschließt das Virus und nimmt es auf.',[(0.6,'Virus'),(5.8,'Antikörper haften'),(9.6,'Fresszelle greift zu'),(14.9,'Aufgenommen')],15.0)}
<p class="quelle">1 Virus, 2 Antikörper, 3 Fresszelle</p><p class="quelle neben">Virus-Stacheln und Antikörper haben die gemessene Form, jede kleine Kugel ist ein Atom (Protein Data Bank: 1IGT, 2RKC, 5YXW). Zellhaut, Fühler und Zellsaft sind nachgebaut. Die Fresszelle ist aufgeschnitten.</p></section>
</main><script src="assets/garden/film.js" defer></script></body></html>'''
import os,re
if not os.path.exists('/home/user/probe/film/aetna.mp4'): h=re.sub(r'<section class="abschnitt rahmen" aria-labelledby="h1">.*?</section>\n','',h,flags=re.S).replace('Beide Filme sind in der Qualität der festen Bilder berechnet. Spiele sie ab','Der Film ist in der Qualität der festen Bilder berechnet. Spiele ihn ab')
open('/home/user/probe/index.html','w').write(h)
