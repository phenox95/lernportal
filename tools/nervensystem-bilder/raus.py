"""Zuschneiden und als webp in den Bilderordner der Reihe schreiben"""
from PIL import Image
import os
Z=os.path.dirname(os.path.abspath(__file__))+'/../../biologie/klasse-9/nervensystem/bilder/'
L=lambda i: Image.open(f'roh/{i}.jpg').convert('RGB')
def s(im,n,q=84,**k): im.save(Z+n+'.webp',quality=q,method=6,**k); print(n,im.size)
s(Image.open('elfmeter.png').crop((30,24,1024,583)),'elfmeter',86)
s(Image.open('elfmeter.png').crop((300,196,860,636)).resize((1120,880),Image.LANCZOS),'elfmeter-nah',80)
s(Image.open('fang-hand.png'),'fang-hand',84); s(Image.open('fang-lineal.png'),'fang-lineal',86); s(Image.open('fang-daumen.png'),'fang-daumen',88)
s(Image.open('dose.png').crop((0,0,640,600)),'dose',84); s(Image.open('klasse.png'),'klasse',80)
s(L('00688065e9534392').crop((60,40,1024,700)),'herd',84)
s(L('22deedaf203d1221').crop((0,190,1024,768)),'domino',84)
s(L('0252e1bb567f3687').crop((0,40,1024,640)),'kamera',84)
s(L('aa058343886ada8d'),'auge-foto',84); s(L('2bc2fcf0db9a2b05').crop((0,0,909,768)),'iris',84)
s(Image.open('e1.png').convert('L'),'synapse-em',78); s(Image.open('e4.png').convert('L'),'nervenfasern-em',78)
