"""Fotos aufbereiten: Elfmeter (Köpfe unkenntlich), Dose (Aufschrift weg), Klassenraum (unscharf, Tafeltext, Buch vorn scharf).
Vorher laden.py. Danach raus.py"""
import os, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
REPO=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../')
def L(i): return Image.open(f'roh/{i}.jpg').convert('RGB')
# Elfmeter
def weg(im,p,r):
    k=im.filter(ImageFilter.GaussianBlur(5)); m=Image.new('L',im.size,0); d=ImageDraw.Draw(m)
    for x,y in p: d.ellipse([x-r,y-r,x+r,y+r],fill=255)
    return Image.composite(k,im,m.filter(ImageFilter.GaussianBlur(2)))
# Dose
im=L('06ec7c0ae457b4f4').crop((0,92,640,700)); a=np.asarray(im).astype(np.float32).copy()
im=weg(L('29c74a4c7bc7b60e'),[(164,205),(443,116),(607,153),(697,137),(805,113),(853,150)],15); im.save('elfmeter.png')
A=a.astype(np.uint8); gr=cv2.cvtColor(A,cv2.COLOR_RGB2GRAY); bh=cv2.morphologyEx(gr,cv2.MORPH_BLACKHAT,np.ones((27,27),np.uint8))
yy,xx=np.mgrid[0:608,0:640]; rand=585-(yy-100)*.108
zone=(xx>135)&(xx<rand-3)&(yy>338-(xx-150)*.26)&(yy<456-(xx-165)*.147)
m=(zone&(bh>14)).astype(np.uint8); m=cv2.dilate(m,np.ones((7,7),np.uint8))*zone.astype(np.uint8); m[325:430,76:132]=1
A=cv2.inpaint(A,m,5,cv2.INPAINT_TELEA); g=cv2.GaussianBlur(A,(0,0),5).astype(np.float32); g+=cv2.GaussianBlur(np.random.default_rng(1).normal(0,7,m.shape),(0,0),.9)[...,None]
w=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),1.5)[...,None]
Image.fromarray((A*(1-w)+g*w).clip(0,255).astype(np.uint8)).save('dose.png')
# Klassenraum
k=np.asarray(L('005cc1a30d8029f9')).astype(np.float32)/255
lin=k**2.2; wand=lin[200:235,60:300].reshape(-1,3).mean(0); g=(wand.mean()/wand); lin*=(g*.85+.15)*1.75
lin=lin/(1+lin*.35); k=(lin.clip(0,1)**(1/2.2)*255).astype(np.uint8)

S=4; raum=Image.fromarray(k)
t=Image.new('RGBA',(356*S,163*S),(0,0,0,0)); d=ImageDraw.Draw(t); F=lambda g:ImageFont.truetype('andika.ttf',g*S)
for y,z,g in ((14,'Klassenarbeit am Freitag',22),(52,'1. Das Auge',19),(80,'2. Die Nervenzelle',19),(108,'3. Die Synapse',19)): d.text((18*S,y*S),z,font=F(g),fill=(240,242,235,235))
d.line([(18*S,46*S),(262*S,46*S)],fill=(240,242,235,220),width=3*S)
d.ellipse([255*S,70*S,325*S,140*S],outline=(240,242,235,220),width=3*S); d.ellipse([258*S,90*S,275*S,120*S],outline=(240,220,120,230),width=3*S)
t=t.resize((356,163),Image.LANCZOS); raum=raum.convert('RGBA'); raum.alpha_composite(t,(342,184)); raum=raum.convert('RGB')
u=raum.resize((1536,1152),Image.LANCZOS); u=u.filter(ImageFilter.GaussianBlur(15))
# Heft/Buch: Doppelseite zeichnen, wölben, kippen
BW,BH=1800,1150; s=Image.new('RGB',(BW,BH),(250,248,241)); d=ImageDraw.Draw(s); f=lambda g:ImageFont.truetype('andika.ttf',g)
d.text((90,70),'Das Auge',font=f(74),fill=(30,60,52))
for i,z in enumerate(('Licht fällt durch die Pupille','in das Auge. Die Linse bündelt','das Licht. Auf der Netzhaut','entsteht ein Bild. Das Bild ist','klein und steht auf dem Kopf.','','Die Netzhaut hat viele Zellen,','die Licht aufnehmen. Der','Sehnerv leitet ihre Signale','zum Gehirn.')): d.text((90,200+i*82),z,font=f(50),fill=(35,35,35))
au=Image.open(REPO+'assets/garden/bilder/auge/schnitt.webp').convert('RGBA'); au=au.resize((760,655),Image.LANCZOS); s.paste(au,(965,90),au)
for i,z in enumerate(('Schnitt durch das Auge.','Das Licht kommt von links.')): d.text((985,790+i*62),z,font=f(44),fill=(60,60,60))
d.text((90,1060),'46',font=f(38),fill=(90,90,90)); d.text((1660,1060),'47',font=f(38),fill=(90,90,90))
b=np.asarray(s).astype(np.float32); x=np.linspace(-1,1,BW); sch=1-.38*np.exp(-np.abs(x)/.045)-.10*np.exp(-np.abs(x)/.2); sch*=np.where(x<0,1,.985); b*=sch[None,:,None]
al=np.full((BH,BW),255,np.float32); b=np.dstack([b,al])
hub=lambda x: 46*(1-np.exp(-np.abs(x)/.10))*(1-.35*np.abs(x))   # Wölbung zum Falz
Z=np.zeros((1152,1536,4),np.float32)
Hm=cv2.getPerspectiveTransform(np.float32([[0,0],[BW,0],[BW,BH],[0,BH]]),np.float32([[395,655],[1255,655],[1415,1190],[235,1190]])); Hi=np.linalg.inv(Hm)
yy,xx=np.mgrid[0:1152,0:1536].astype(np.float32); 
def rueck(y2):
    q=Hi[0,0]*xx+Hi[0,1]*y2+Hi[0,2],Hi[1,0]*xx+Hi[1,1]*y2+Hi[1,2],Hi[2,0]*xx+Hi[2,1]*y2+Hi[2,2]; return q[0]/q[2],q[1]/q[2]
sx,sy=rueck(yy); h=hub((sx/BW*2-1).clip(-1,1)); sx,sy=rueck(yy+h*.55-14)
Z=cv2.remap(b,sx.astype(np.float32),sy.astype(np.float32),cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
al=Z[...,3:]/255; ub=np.asarray(u).astype(np.float32)
sm=cv2.GaussianBlur(np.roll(al[...,0],14,0),(0,0),26)[...,None]; ub*=1-.55*sm
# Papierstapel als schmaler Rand unter den Seiten
o=ub*(1-al)+Z[...,:3]*np.array([1,.995,.97])*.97
Image.fromarray(o.clip(0,255).astype(np.uint8)).crop((0,60,1536,1012)).save('klasse.png')
