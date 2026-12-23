"""Setzt Namen (lage.json aus film.py lage), Bildunterschrift und Begriffe in die Filmseite ein."""
import json,re
import os
p=os.path.dirname(os.path.abspath(__file__))+'/../../filme/fotosynthese/index.html';s=open(p).read()
z=lambda v:('%.2f'%v).rstrip('0').rstrip('.')
N=''
for n in json.load(open('lage.json')):
    b=n['bahn']
    if len({tuple(x[1:]) for x in b})==1:b=b[:1]
    N+='<span class="bfilm-name" data-von="%s"%s data-seite="%s"%s style="left:%s%%;top:%s%%" aria-hidden="true"><i></i><b><span class="bfilm-nr">%d</span>%s</b></span>'%(z(n['von']),' data-bis="%s"'%z(n['bis']) if n['bis'] else '',n['seite'],' data-bahn="%s"'%';'.join('%s,%s,%s'%(z(a),x,y) for a,x,y in b) if len(b)>1 else '',b[0][1],b[0][2],n['nr'],n['name'])
def r(a,b,re_=True):
    global s
    s,k=re.subn(a,lambda m:b,s,flags=re.S);assert k==1,(k,a[:50])
r(r'(?<=</video>)(<span class="bfilm-name".*?</b></span>)+(?=</div><div class="bfilm-steuer")',N)
r(r'width="\d+" height="\d+" aria-label="Film:[^"]*"','width="1280" height="720" aria-label="Film: Ein Laubblatt von oben. Eine Linie zeigt, wo es durchgeschnitten wird. Man sieht das Blatt von innen wie unter dem Mikroskop. Kohlenstoffdioxid kommt durch die Spaltöffnung, Wasser aus dem Leitbündel. Beide gelangen in eine Zelle zu einem Chloroplasten. Dort warten 6 Wasser und 6 Kohlenstoffdioxid im Dunkeln. Dann kommt Licht. Teile im Chloroplasten werden grün gezeigt. Wasser und Kohlenstoffdioxid gehen hinein. Die Kamera fährt nah heran. An den grünen Stapeln wird Wasser zerlegt, dabei entsteht Sauerstoff. Der Rest vom Wasser wandert zum Kohlenstoffdioxid. Daraus entsteht Traubenzucker. 6 Sauerstoff und 1 Traubenzucker kommen heraus. Am Ende stehen neue Stoffe bereit."')
r(r'<figcaption class="bildzeile">.*?</figcaption>','<figcaption class="bildzeile">Eigener Film, am Computer gezeichnet, keine echten Mikroskop-Fotos. Ton am Computer berechnet. Stark vereinfacht: Die Teilchen sind in Wirklichkeit viel kleiner und haben keine Farbe. Traubenzucker besteht aus mehr als 6 Kugeln. Er entsteht in vielen kleinen Schritten. Die Anzahl der Teilchen stimmt: Aus 6 Kohlenstoffdioxid und 6 Wasser entstehen 1 Traubenzucker und 6 Sauerstoff. Ein Elektronenmikroskop zeigt nur Grau. Das Grün ist hier ergänzt.</figcaption>')
L=[('Laubblatt','Hier stellt die Pflanze Traubenzucker her. Die weiße Linie zeigt den Schnitt durch das Blatt.'),('Spaltöffnung','Kleine Öffnung unten im Blatt. Hier kommt Kohlenstoffdioxid hinein.'),('Leitbündel','Röhren im Blatt. Sie bringen Wasser in das Blatt.'),('Kohlenstoffdioxid','Gas aus der Luft. Kurz: CO<sub>2</sub>. Im Film: dunkle Kugel mit 2 grauen Kugeln.'),('Wasser','Kommt aus dem Boden über Wurzel und Stängel. Kurz: H<sub>2</sub>O. Im Film: türkise Kugel mit 2 kleinen hellen Kugeln.'),('Chloroplast','Teil der Pflanzenzelle. Hier läuft die Fotosynthese ab. Er enthält den grünen Farbstoff.'),('Licht','Liefert die Energie. Ohne Licht läuft keine Fotosynthese ab.'),('Sauerstoff','Gas. Es entsteht bei der Fotosynthese. Kurz: O<sub>2</sub>. Im Film: 2 blaue Kugeln.'),('Traubenzucker','Energiereicher Stoff. Die Pflanze nutzt ihn zum Leben und Wachsen. Im Film: Ring aus orangen Kugeln mit dem Wort „Zucker“.')]
r(r'(?<=<ol class="f-fragen bfilm-liste">).*?(?=</ol>)',''.join('<li><span class="f-nr">%d</span><div><h3>%s</h3><p>%s</p></div></li>'%(i+1,a,b) for i,(a,b) in enumerate(L)))
open(p,'w').write(s)
