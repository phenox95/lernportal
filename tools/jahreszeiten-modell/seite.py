"""Schreibt Film, Namen und Aufgaben in filme/jahreszeiten/ und geografie/. Aufruf: python3 seite.py REPO"""
import math,sys,re
import numpy as np,film as f
def lage(t,p): K=f.kamera(t); x,y,_=f.proj(K,p(t,K)); return x/f.W*100,y/f.H*100
erd=lambda t:f.ort(f.jahr(t))
def fest(q,dx=0,dz=0): return lambda t,K:f.ort(q)+K[2]*dx+K[3]*dz
def pol(t,K): return erd(t)+f.AX*f.RE*1.28
def kreis(breite,w):
    b,w=math.radians(breite),math.radians(w); return lambda t,K:erd(t)+f.RE*(math.sin(b)*f.AX+math.cos(b)*(math.cos(w)*f.EX0+math.sin(w)*f.EY0))
strahl=lambda s:(lambda t,K:erd(t)+K[2]*s*f.RE*1.75)
N=[(1,'Sonne',.5,3.4,lambda t,K:np.zeros(3),'unten'),(2,'20. März',.5,1.8,fest(0,1.1,0),'rechts'),
(3,'21. Juni: Sommer im Norden',4.6,6.0,fest(1,0,-1.1),'unten'),
(4,'Erdachse',7.6,12.4,pol,'rechts'),(5,'Polartag',8.4,12.4,kreis(78,-30),'links'),(6,'Berlin: fast 17 Stunden Tag',9.2,12.4,kreis(52.5,-8),'links'),(7,'Sonnenstrahlen',8.0,12.4,strahl(1),'unten'),(8,'Äquator',10,12.4,kreis(0,-40),'unten'),
(9,'23. September',18.2,20.2,fest(2,1.25,0),'rechts'),(10,'21. Dezember: Winter im Norden',22.9,24.2,fest(3,0,-1.1),'unten'),
(4,'Erdachse',25.8,30.6,pol,'rechts'),(11,'Polarnacht',26.4,30.6,kreis(78,25),'rechts'),(6,'Berlin: knapp 8 Stunden Tag',27.2,30.6,kreis(52.5,12),'unten'),(7,'Sonnenstrahlen',26.2,30.6,strahl(-1),'unten'),
(1,'Sonne',36.2,None,lambda t,K:np.zeros(3),'unten'),(2,'20. März',36.2,None,fest(0,1.1,0),'rechts'),(3,'21. Juni',36.2,None,fest(1,0,-1.1),'unten'),(9,'23. September',36.2,None,fest(2,1.25,0),'rechts'),(10,'21. Dezember',36.2,None,fest(3,0,-1.1),'unten')]
def name(z):
    nr,n,a,b,p,s=z; x,y=lage(a+.01,p); bis=f' data-bis="{b}"' if b else ''; bahn=''
    P=[(t,)+lage(t,p) for t in np.linspace(a,b or 38,9)]
    if max(abs(q[1]-x)+abs(q[2]-y) for q in P)>.4: bahn=' data-bahn="'+';'.join('%.2f,%.1f,%.1f'%q for q in P)+'"'
    rand=' data-rand="links"' if x<22 and s!='rechts' else ' data-rand="rechts"' if x>80 and s!='links' else ''
    return f'<span class="bfilm-name" data-von="{a}"{bis} data-seite="{s}"{rand}{bahn} style="left:{x:.1f}%;top:{y:.1f}%" aria-hidden="true"><i></i><b><span class="bfilm-nr">{nr}</span>{n}</b></span>'
def aufgabe(niv,titel,text,loes): return f'<div class="aufgabe"><p><b>Aufgabe</b> <span class="niveau" title="Niveau: {titel}">{niv}</span></p><p>{text}</p><details class="loesung"><summary>Lösung zeigen</summary><p>{loes}</p></details></div>'
def punkt(nr,n,t): return f'<li><span class="f-nr">{nr}</span><div><h3>{n}</h3><p>{t}</p></div></li>'
def bau(p):
    b=p+'assets/garden/bilder/filme/jahreszeiten'
    s=f'<figure class="bfilm" id="film-jahreszeiten" data-ende="{b}-ende.webp"><div class="bfilm-bild"><video muted playsinline preload="metadata" controls poster="{b}-start.webp" width="1440" height="810" aria-label="Film ohne Ton: Die Erde läuft in einem Jahr einmal um die Sonne und dreht sich dabei. Die Erdachse ist schräg und zeigt immer in dieselbe Richtung. Am 21. Juni ist der Nordpol zur Sonne geneigt. Berlin liegt bei jeder Drehung lange im Licht, am Nordpol wird es nicht dunkel. Am 21. Dezember ist der Nordpol von der Sonne weg geneigt. Berlin liegt nur kurz im Licht, am Nordpol wird es nicht hell. Im Norden liegt viel Schnee."><source src="{b}.mp4" type="video/mp4"></video>'
    s+=''.join(map(name,N))+'</div><div class="bfilm-steuer" hidden><button type="button" class="knopf voll">Abspielen</button><div class="regler"><label for="film-jahreszeiten-zeit"><b>Selbst steuern</b> <span class="bfilm-stand klein neben"></span></label><input type="range" id="film-jahreszeiten-zeit" min="0" max="1000" step="1" value="0"></div></div><div class="bfilm-stufen" role="group" aria-label="Zu einer Stelle springen" hidden><button type="button" class="knopf" data-sprung="9.6">Juni</button><button type="button" class="knopf" data-sprung="19">September</button><button type="button" class="knopf" data-sprung="29.4">Dezember</button><button type="button" class="knopf" data-sprung="37.5">Das ganze Jahr</button></div>'
    s+='<figcaption class="bildzeile">Eigener Film, selbst berechnet, ohne Ton. Erdoberfläche: Satellitenbilder für jeden Monat, NASA Blue Marble Next Generation (gemeinfrei). Größen und Abstände stimmen nicht: Die Sonne ist 109-mal so groß wie die Erde und 150 Millionen km entfernt. Im Film dreht sich die Erde viel seltener als 365-mal.</figcaption></figure><div class="erd-raster"><div>'
    s+=aufgabe('●○○','Mindest','<b>Beschreibe</b>, wohin die Erdachse während des ganzen Jahres zeigt.','Die Erdachse ist schräg. Sie zeigt immer in dieselbe Richtung, egal wo die Erde auf ihrer Bahn ist.')
    s+=aufgabe('●●○','Regel','<b>Vergleiche</b> die Linie von Berlin im Juni und im Dezember. Gelb heißt Tag, blau heißt Nacht.','Im Juni ist der größte Teil der Linie gelb. Der Tag in Berlin dauert fast 17 Stunden. Im Dezember ist der größte Teil blau. Der Tag dauert knapp 8 Stunden.')
    s+=aufgabe('●●○','Regel','<b>Erkläre</b> mit dem Film, warum auf der Nordhalbkugel im Juni Sommer ist.','Im Juni ist die Nordhalbkugel zur Sonne geneigt. Die Sonnenstrahlen treffen steiler auf. Die Tage sind länger als die Nächte. Darum wird es wärmer.')
    s+=aufgabe('●●●','Erweiterung','<b>Beurteile</b> die Aussage: „Im Sommer ist es warm, weil die Erde dann näher an der Sonne ist.“','Die Aussage stimmt nicht. Die Erdbahn ist fast ein Kreis. Im Juli ist die Erde sogar etwas weiter von der Sonne weg als im Januar. Wenn bei uns Sommer ist, ist auf der Südhalbkugel Winter. Entscheidend ist die schräge Erdachse: Sie bestimmt, wie steil die Sonnenstrahlen auftreffen und wie lang die Tage sind.')
    s+=f'<p class="klein neben bfilm-weiter">Weiter: <a href="{p}werkzeuge/schatten/">Wie lang ist dein Schatten?</a> · <a href="{p}werkzeuge/weltzeit/">Wie spät ist es in Tokio?</a></p></div><ol class="f-fragen bfilm-liste">'
    for z in ((1,'Sonne','Sie gibt Licht und Wärme.'),(2,'20. März','Tag und Nacht sind überall fast gleich lang. Im Norden beginnt der Frühling.'),(3,'21. Juni','Der Norden ist zur Sonne geneigt. Dort beginnt der Sommer.'),(4,'Erdachse','Gedachte Linie durch Nordpol und Südpol. Um sie dreht sich die Erde einmal am Tag. Sie ist um 23,4° schräg.'),(5,'Polartag','Die Sonne geht den ganzen Tag nicht unter.'),(6,'Berlin','Berlin dreht sich mit der Erde. Gelbe Linie: Hier ist Tag. Blaue Linie: Hier ist Nacht.'),(7,'Sonnenstrahlen','Steile Strahlen wärmen den Boden stärker als flache.'),(8,'Äquator','Teilt die Erde in Nordhalbkugel und Südhalbkugel.'),(9,'23. September','Tag und Nacht sind wieder fast gleich lang. Im Norden beginnt der Herbst.'),(10,'21. Dezember','Der Norden ist von der Sonne weg geneigt. Dort beginnt der Winter.'),(11,'Polarnacht','Die Sonne geht den ganzen Tag nicht auf.')): s+=punkt(*z)
    return s+'</ol></div></section>'
R=sys.argv[1]
for d,p in (('filme/jahreszeiten/index.html','../../'),('geografie/index.html','../')):
    s=open(f'{R}/{d}').read(); a=s.index('<figure class="bfilm" id="film-jahreszeiten"'); b=s.index('</ol></div></section>',a)+len('</ol></div></section>'); open(f'{R}/{d}','w').write(s[:a]+bau(p)+s[b:])
