import re,sys,json,os
R='/home/user/lernportal/'; s=open(R+'werkzeuge/monsun/index.html').read()
kopf=s[:s.index('<main')]; fuss=s[s.index('</main>'):]
kopf=re.sub(r'<title>.*?</title>','<title>Das Herz und der Blutkreislauf</title>',kopf); kopf=re.sub(r'(name="description" content=")[^"]*','\\1Schau in ein schlagendes Herz. Verfolge das Blut durch Lunge und Körper und sieh, was sich beim Rennen ändert.',kopf)
def name(von,bis,x,y,t,seite,rand=''): return f'<span class="bfilm-name" data-von="{von:.2f}" data-bis="{bis:.2f}" data-seite="{seite}"{rand} data-bahn="{von:.2f},{x},{y};{bis:.2f},{x},{y}" style="left:{x}%;top:{y}%" aria-hidden="true"><i></i><b>{t}</b></span>'
F=json.load(open('/tmp/herz/namen.json')) if os.path.exists('/tmp/herz/namen.json') else []
namen=''.join(name(*f[:6],' data-rand="links"' if f[2]<34 else '') for f in F)
SPR=[('4.9','aufgeschnitten'),('6.4','Vorhöfe'),('12','Kammern'),('18','Pause'),('22','Weg des Blutes'),('28.6','echtes Tempo')]
P=[('Hohlvene',36.8,19.1),('rechter Vorhof',34.6,42.5),('Segelklappe',39.6,74.4),('rechte Kammer',46.9,82),('Lungenarterie',57.4,16.6),('linker Vorhof',58.2,37.2),('linke Kammer',60.4,60),('Aorta',44.2,29.5),('Herzscheidewand',53.5,78)]
pk=''.join(f'<button type="button" class="au-punkt" style="left:{x}%;top:{y}%" data-n="{n}" aria-label="Nummer {i+1}: Namen zeigen" aria-pressed="false">{i+1}</button>' for i,(n,x,y) in enumerate(P))
B='../../assets/garden/bilder/herz/'
def auf(n,t): return f'    <li><span class="niv" aria-label="Niveau {n} von 3">{"●"*n+"○"*(3-n)}</span>{t}</li>\n'
A=auf(1,'<b>Ordne</b> jeder Nummer im Bild ein Wort zu. Schreib es auf. Tippe dann auf die Nummer und prüfe.<br><b>Wörter:</b> '+', '.join(sorted((p[0] for p in P),key=str.lower)))+auf(1,'<b>Beschreibe</b> mit dem Film, was bei einem Herzschlag nacheinander passiert.')+auf(1,'<b>Begleite</b> eine Blutzelle durch den Kreislauf. <b>Notiere</b> alle 10 Stationen in der richtigen Reihenfolge.')+auf(1,'<b>Miss</b> deinen Puls 30 Sekunden lang in Ruhe und nach 20 Kniebeugen. Nimm die Werte mal 2. <b>Vergleiche</b> sie. Du kannst nicht mitmachen? Dann nutze die Werte im Modell für Ruhe und leichte Anstrengung.')+auf(2,'<b>Vergleiche</b> die linke und die rechte Herzkammer im Bild. <b>Erkläre</b>, warum der Muskel links dicker ist.')+auf(2,'<b>Erkläre</b>, warum die Klappen im Herzen wichtig sind. Nutze den Film.')+auf(2,'<b>Beschreibe</b>, wie sich die Blutmenge in den Muskeln, im Darm und im Gehirn bei Anstrengung ändert. <b>Erkläre</b> die Unterschiede.')+auf(3,'Manche Babys haben ein Loch in der Herzscheidewand. <b>Erkläre</b>, welche Folgen das für den Sauerstoff im Körper haben kann.')+auf(3,'<b>Beurteile</b> die Aussage: „In Arterien fließt immer sauerstoffreiches Blut.“')
balken=''.join(f'<tr><th scope="row">{t}</th><td class="he-zelle"><span class="he-balken" id="he-b-{i}"></span></td><td id="he-{i}"></td></tr>' for i,t in(('gehirn','Gehirn'),('bauch','Leber und Darm'),('nieren','Nieren'),('muskel','Muskeln')))
main=f'''<main id="inhalt" data-werkzeug="herz">
<section class="titel rahmen" aria-labelledby="h-wz">
  <p class="klein neben"><a href="../../biologie/">Biologie</a>, Klasse 7 und 8, Stoffwechsel</p>
  <h1 id="h-wz">Das Herz und der Blutkreislauf</h1>
  <p class="lead">Dein Herz schlägt am Tag etwa 100.000 Mal. Schau hinein und finde heraus, wohin es das Blut drückt.</p>
</section>
<section class="abschnitt rahmen passt passt-modell" aria-labelledby="h-au1">
  <h2 id="h-au1">Ins Herz schauen</h2>
  <p class="mass">Links schlägt ein Herz, erst von außen, dann aufgeschnitten. Rechts siehst du den ganzen Weg des Blutes. <b class="he-rot">Rot</b> heißt: viel Sauerstoff. <b class="he-blau">Blau</b> heißt: wenig Sauerstoff.</p>
  <div class="mb-paar he-paar">
  <div class="mb-links">
    <h3>Ein Herzschlag in Zeitlupe</h3><div class="mb-umschalt" role="group" aria-label="Film oder Bild zeigen" hidden><button type="button" class="knopf" data-zeigt="film" aria-pressed="true">Film</button><button type="button" class="knopf" data-zeigt="bild" aria-pressed="false">Bild mit Nummern</button></div><div data-teil="film"><figure class="bfilm hell" data-start="nein" data-ende="{B}film-ende.webp"><div class="bfilm-bild"><video muted playsinline preload="metadata" controls poster="{B}film-start.webp" width="1440" height="810" aria-label="Ein Herz schlägt, erst von außen, dann aufgeschnitten in Zeitlupe. Zuerst ziehen sich die Vorhöfe zusammen, dann die Kammern. Die Klappen öffnen und schließen sich. Blaue Blutzellen fließen durch die rechte Herzhälfte zur Lunge, rote durch die linke Herzhälfte in die Aorta."><source src="{B}film-herz.mp4" type="video/mp4"></video>{namen}</div><div class="bfilm-steuer" hidden><button class="knopf voll" type="button">Film abspielen</button><label class="regler">Film selbst steuern<span class="bfilm-stand"></span><input type="range" min="0" max="1000" step="1" value="0"></label></div><div class="bfilm-stufen" role="group" aria-label="Zu einer Stelle springen" hidden>{"".join(f'<button type="button" class="knopf" data-sprung="{a}">{b}</button>' for a,b in SPR)}</div></figure></div><div data-teil="bild"><div class="au-bild"><img src="{B}herz-innen.webp" width="1440" height="810" alt="Ein aufgeschnittenes Herz von vorn. Links im Bild liegen rechter Vorhof und rechte Kammer mit blauen Blutzellen, rechts im Bild linker Vorhof und linke Kammer mit roten Blutzellen. Die Wand der linken Kammer ist viel dicker.">{pk}</div>
    <p class="au-geprueft" id="au-geprueft" aria-live="polite"></p><p class="klein">Rechts und links gelten aus der Sicht der Person, der das Herz gehört. Darum ist im Bild alles vertauscht.</p></div>
    <div class="mb-neben he-werte"><table class="eb-werte"><tbody><tr><th scope="row">Herzschläge in 1 Minute</th><td id="he-puls"></td></tr><tr><th scope="row">Blut pro Herzschlag</th><td id="he-schlag"></td></tr><tr><th scope="row">Blut in 1 Minute</th><td id="he-min"></td></tr><tr><th scope="row">1 Runde durch den Körper</th><td id="he-runde"></td></tr></tbody></table>
    <table class="eb-werte he-organe"><caption class="klein">So viel Blut fließt in 1 Minute durch:</caption><tbody>{balken}</tbody></table></div>
  </div>
  <div class="mb-rechts">
    <h3>Ausprobieren: der Weg des Blutes</h3>
    <canvas id="he-bild" class="he-bild" width="760" height="1000" role="img" aria-label="Der Blutkreislauf. Vom Herzen fließt blaues Blut zur Lunge und kommt rot zurück. Dann fließt es zu Gehirn, Leber und Darm, Nieren und Muskeln und kommt blau zum Herzen zurück."></canvas>
    <div class="au-regler"><label for="he-k">Anstrengung: <output id="he-ko"></output></label><input type="range" id="he-k" min="0" max="100" step="1" value="0"></div>
    <p class="he-text" id="he-text" aria-live="polite">Wähle, wie stark sich der Körper anstrengt. Oder begleite eine Blutzelle auf ihrem Weg.</p>
    <p class="he-tun"><button type="button" class="knopf" id="he-weiter">Blutzelle begleiten</button><button type="button" class="knopf" id="he-ende" hidden>Beenden</button></p>
  </div>
  </div>
</section>
<section class="abschnitt rahmen" aria-labelledby="h-au2">
  <h2 id="h-au2">Aufgaben</h2>
  <ol class="au-aufg">
{A}  </ol>
  <details class="au-hilfe"><summary>Wörter und Satzanfänge</summary><p class="mass"><b>Arterie:</b> eine Ader, in der Blut vom Herzen weg fließt.<br><b>Vene:</b> eine Ader, in der Blut zum Herzen hin fließt.<br><b>Haar-ader:</b> eine sehr dünne Ader. Durch ihre Wand gehen Sauerstoff und Kohlenstoffdioxid.<br><b>Kohlen-stoff-di-oxid:</b> ein Gas. Es entsteht in den Zellen, du atmest es aus.</p><p class="mass">Zuerst ziehen sich … zusammen. Dann …<br>Die Klappe schließt sich, damit …<br>Die linke Kammer muss das Blut … Deshalb …<br>Bei Anstrengung brauchen die Muskeln mehr … Deshalb …<br>Das Gehirn bekommt immer …, weil …<br>Die Aussage stimmt nicht ganz, denn in der Lungenarterie …</p></details>
  <p class="klein neben mass"><b>Das ist ein Modell.</b> Form, Kammern, Klappen und Adern des Herzens und alle Organe stammen aus einem genauen 3D-Atlas des Menschen. Die Bewegung, die Farben und die Blutzellen haben wir ergänzt. Die Blutzellen sind viel zu groß gezeichnet, in echt sind es Milliarden. Blut ist auch nicht blau: Mit wenig Sauerstoff ist es dunkelrot. Die durchsichtigen Adern liegen vor dem Herzen. Im Kreislauf fehlen einige Organe, zum Beispiel die Haut. Der Muskel im Bild steht für alle Muskeln.</p>
  <p class="klein neben mass">Die Zahlen sind gerundete Beispiele für gesunde junge Erwachsene. Bei dir können sie anders sein. „1 Runde“ ist ein Mittelwert für 5 Liter Blut. 3D-Vorlagen: Human Reference Atlas, 3D Reference Object Library (HuBMAP), CC BY 4.0, verändert. Blutmengen: OpenStax, Anatomy and Physiology, Kapitel 20.4, CC BY 4.0. Den Puls und das Blut pro Herzschlag haben wir dazu passend gewählt.</p>
</section>
<script src="../../assets/garden/modell.js"></script>
<script src="../../assets/garden/film.js" defer></script>
<script src="herz.js"></script>
'''
open(R+'werkzeuge/herz/index.html','w').write(kopf+main+fuss)
