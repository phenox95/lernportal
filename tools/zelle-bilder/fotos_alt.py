"""Fotos der älteren Zelle-Stunden zuschneiden: python3 fotos_alt.py <Ordner mit den Originalen> (Dateinamen: Nummer bei Open Images)"""
import sys
import os
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from PIL import Image
import json
Z=REPO+'/biologie/klasse-7/zelle/';D=json.load(open(Z+'quelle/bilder.json'))
def sp(im,n,titel,urh,seite,bearb=None,liz="CC BY 2.0"):
    im.convert('RGB').save(Z+'bilder/%s.webp'%n,quality=84,method=6);d=dict(titel=titel,lizenz=liz,urheber=urh,seite=seite,w=im.width,h=im.height)
    if bearb:d['bearbeitet']=bearb
    D[n]=d
o=lambda k:Image.open(sys.argv[1]+'/'+k+'.jpg').convert('RGB');F='https://www.flickr.com/photos/'
gr=lambda im,b:im.resize((b,round(im.height*b/im.width)),Image.LANCZOS)
sp(o('8ba2e835dce0fb6f').crop((124,60,1024,735)),'haus','Old Brick House, Otford','Lil Shepherd',F+'lilshepherd/5871762135','Ausschnitt')
sp(gr(o('1778ac2d0e233f59').crop((375,20,1015,500)),900),'ziegelwand','Victorian red brick house','Heather',F+'woolgenie/16840775126','Ausschnitt')
sp(gr(o('09936b843d25dfd4').crop((255,190,615,460)),900),'ziegel-nah','Brick wall','allenran 917',F+'allenran917/6787368303','Ausschnitt')
sp(o('13760dd3ff96b328').crop((140,120,1024,768)),'haut','Ladybug on my hand!','davetoaster',F+'dfoster/2044292077','Ausschnitt')
sp(o('a48c7f2d213f1d63').crop((40,60,690,560)),'papier','Crumpled paper','myPhotoshopBrushes',F+'myphotoshopbrushes/3242239958','Ausschnitt')
sp(o('00a0491033b0cb63').crop((180,60,860,600)),'zwiebel','Onion peeled','Richard North',F+'richardnorth/7319117572','Ausschnitt')
sp(o('4e965aac69fd4a98').crop((20,20,1004,1004)),'zwiebeln-rot','Red Onions','Market Manager',F+'37884983@N03/3535982781','Ausschnitt')
sp(o('4635d6f0e249d9a7'),'himalaya','Nepal - Sagamartha Trek - 029 - Namche','McKay Savage',F+'mckaysavage/497600454')
sp(o('Skeletal_striated_muscle'),'muskelgewebe','Skeletal striated muscle','Nephron','https://commons.wikimedia.org/wiki/File:Skeletal_striated_muscle.jpg',liz='CC BY-SA 3.0')
sp(gr(o('Red_White_Blood_cells').crop((0,50,247,297)),520),'blutzelle-rem','Red White Blood cells','NCI Frederick, Electron Microscopy Facility','https://commons.wikimedia.org/wiki/File:Red_White_Blood_cells.jpg','Ausschnitt',liz='Public domain')
I='https://www.inaturalist.org/observations/348187903'
sp(o('spiro30'),'schraubenalge-100','Spirogyra','Luka S. (someplant)',I,liz='CC0');sp(o('spiro'),'schraubenalge-400','Spirogyra','Luka S. (someplant)',I,liz='CC0')
json.dump(D,open(Z+'quelle/bilder.json','w'),ensure_ascii=False,indent=1)
