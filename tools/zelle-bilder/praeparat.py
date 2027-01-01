"""Zeichnungen für Zwiebelzellen unter dem Mikroskop: vier Schritte zum Präparat und Schema einer Zwiebelzelle (SVG)"""
import os
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import math,random
Z=REPO+'/biologie/klasse-7/zelle/zwiebelzellen-mikroskopieren/quelle/'
DEF='''<defs><linearGradient id="zg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F4FBFD"/><stop offset=".5" stop-color="#D3E9EF"/><stop offset="1" stop-color="#EAF6F9"/></linearGradient>
<radialGradient id="zw" cx=".38" cy=".3" r=".8"><stop offset="0" stop-color="#fff"/><stop offset=".45" stop-color="#BFE0F2"/><stop offset="1" stop-color="#7FB8D8"/></radialGradient>
<linearGradient id="zm" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7C868B"/><stop offset=".4" stop-color="#E9EEF0"/><stop offset="1" stop-color="#8B969B"/></linearGradient>
<linearGradient id="zb" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8E3B33"/><stop offset=".4" stop-color="#D9776B"/><stop offset="1" stop-color="#9A443B"/></linearGradient>
<linearGradient id="zs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FBF8EE"/><stop offset=".7" stop-color="#E7E3CF"/><stop offset="1" stop-color="#B9628F"/></linearGradient>
<linearGradient id="zh" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F3C9DC"/><stop offset="1" stop-color="#D98BB2"/></linearGradient></defs>'''
def glas(y=238):
    # Objektträger schräg von oben, mit Glaskante
    return f'<path d="M40 {y+14}L118 {y-54}H520L442 {y+14}Z" fill="#000" opacity=".10" transform="translate(6 16)"/><path d="M40 {y}L118 {y-68}H520L442 {y}Z" fill="url(#zg)" stroke="#4E7886" stroke-width="2"/><path d="M40 {y}H442V{y+9}H40Z" fill="#A9CDD7" stroke="#4E7886" stroke-width="2"/><path d="M442 {y}L520 {y-68}V{y-59}L442 {y+9}Z" fill="#8DB9C6" stroke="#4E7886" stroke-width="2"/><path d="M80 {y-8}L142 {y-61}H196L134 {y-8}Z" fill="#fff" opacity=".55"/>'
tropfen='<ellipse cx="292" cy="206" rx="62" ry="17" fill="url(#zw)" stroke="#4F93B8" stroke-width="2"/><ellipse cx="268" cy="199" rx="18" ry="4" fill="#fff" opacity=".9"/>'
def pinzette(x,y,w,l=170):
    return f'<g transform="translate({x} {y}) rotate({w})"><path d="M0 0L-9 -60L-15 -{l}H-6L-3 -60Z" fill="url(#zm)" stroke="#444E52" stroke-width="1.6"/><path d="M1 0L10 -60L16 -{l}H6L4 -60Z" fill="url(#zm)" stroke="#444E52" stroke-width="1.6"/><path d="M-15 -{l}H16V-{l+16}H-15Z" fill="#8B969B" stroke="#444E52" stroke-width="1.6"/></g>'
def haut(x,y,b,t,drehung=0):
    # dünnes Häutchen mit Zellreihen, in Schrägansicht
    z=[]
    for r in range(4):
        for k in range(6):
            u=(k+.5*(r%2))/6;v=r/4
            if u+1/6>1.01:continue
            X=lambda a,c:x+a*b+(1-c)*t*1.05
            Y=lambda c:y-t+c*t
            z.append(f'M{X(u,v):.1f} {Y(v):.1f}L{X(u+1/6,v):.1f} {Y(v):.1f}L{X(u+1/6,v+.25):.1f} {Y(v+.25):.1f}L{X(u,v+.25):.1f} {Y(v+.25):.1f}Z')
    return f'<g transform="rotate({drehung} {x} {y})"><path d="M{x} {y}L{x+t*1.05} {y-t}H{x+b+t*1.05}L{x+b} {y}Z" fill="url(#zh)" opacity=".85" stroke="#A64C7C" stroke-width="2"/><path d="{"".join(z)}" fill="none" stroke="#A64C7C" stroke-width="1.1" opacity=".8"/></g>'
nr=lambda n:f'<circle cx="34" cy="34" r="22" fill="#072311"/><text x="34" y="43" font-family="Andika,sans-serif" font-size="27" font-weight="700" fill="#fff" text-anchor="middle">{n}</text>'
b1=glas()+tropfen+'<path d="M286 12C268 14 268 44 278 58H306C316 44 316 14 298 12Z" fill="url(#zb)" stroke="#5B211B" stroke-width="2"/><path d="M280 58H304V118L296 146V160H288V146L280 118Z" fill="#E8F4F8" fill-opacity=".85" stroke="#4E7886" stroke-width="2"/><path d="M282 92H302V117L295 144V159H289V144L282 117Z" fill="#8FC4DF"/><path d="M285 62V112" stroke="#fff" stroke-width="3"/><path d="M292 166C287 175 286 179 292 183C298 179 297 175 292 166Z" fill="#7FB8D8" stroke="#4F93B8" stroke-width="1.5"/>'
# Zwiebelschuppe: dicke gebogene Schale mit Schnittfläche, innen das Häutchen
b2='<ellipse cx="280" cy="252" rx="210" ry="14" fill="#000" opacity=".10"/><path d="M84 236C84 130 178 84 280 84C382 84 476 130 476 236C476 250 452 252 444 240C426 176 352 138 280 138C208 138 134 176 116 240C108 252 84 250 84 236Z" fill="url(#zs)" stroke="#7C6B4A" stroke-width="2.4" transform="matrix(1 0 0 -1 0 330)"/>'
b2+=''.join(f'<path d="M{100+i*7} {92+i*1}C{104+i*7} {188-i*5} {190+i*3} {236-i*9} 280 {236-i*9}C{370-i*3} {236-i*9} {456-i*7} {188-i*5} {460-i*7} {92+i*1}" fill="none" stroke="#C9BE9C" stroke-width="1.6"/>' for i in range(1,5))
b2+='<path d="M212 184C236 191 262 193 292 192C318 178 330 150 366 128C352 116 330 118 312 134C288 156 262 176 212 184Z" fill="url(#zh)" opacity=".9" stroke="#A64C7C" stroke-width="2"/><path d="M240 184L262 190M262 174L292 190M290 156L314 172M312 136L336 150" stroke="#A64C7C" stroke-width="1.2" fill="none"/>'+pinzette(360,126,38,140)
b2+='<text x="280" y="306" font-family="Andika,sans-serif" font-size="22" text-anchor="middle" fill="#1b241d">Zwiebelschuppe, Innenseite oben</text>'
b3=glas()+tropfen.replace('rx="62" ry="17"','rx="92" ry="24"')+haut(232,216,92,24)+pinzette(330,196,34,150)
deck='<path d="M218 224L262 186H396L352 224Z" fill="#fff" opacity=".001"/>'
b4=glas()+tropfen.replace('rx="62" ry="17"','rx="92" ry="24"')+haut(232,216,92,24)+'<path d="M196 226L254 172L392 116L334 170Z" fill="#D9EEF5" fill-opacity=".62" stroke="#3F6F80" stroke-width="2.4"/><path d="M196 226L334 170V175L196 231Z" fill="#8DB9C6" stroke="#3F6F80" stroke-width="1.4"/><path d="M226 210L262 178L300 163L264 195Z" fill="#fff" opacity=".6"/>'+pinzette(366,142,42,120)+'<path d="M420 128C436 152 432 178 410 196" fill="none" stroke="#1b241d" stroke-width="4.5"/><path d="M404 184L406 204L424 196Z" fill="#1b241d"/>'
tafeln=''
for i,b in enumerate((b1,b2,b3,b4)):
    tafeln+=f'<svg x="{(i%2)*580}" y="{(i//2)*340}" width="560" height="320" viewBox="0 0 560 320"><rect x="1.5" y="1.5" width="557" height="317" fill="#fff" stroke="#1b241d" stroke-width="3"/>{b}{nr(i+1)}</svg>'
open(Z+'schritte.svg','w').write(f'<svg viewBox="0 0 1140 660" width="1140" height="660" role="img" aria-label="Vier Zeichnungen: 1 Wassertropfen auf den Objektträger geben, 2 Häutchen von der Zwiebelschuppe abziehen, 3 Häutchen in den Tropfen legen, 4 Deckglas schräg aufsetzen">{DEF}{tafeln}</svg>\n')
# Schema einer Zwiebelzelle zwischen Nachbarzellen, Form wie im Mikroskopfoto
R=random.Random(3)
E=[(250,150),(860,120),(1010,300),(900,480),(300,510),(140,330)]
def rund(p,r):
    n=len(p);d=''
    for i in range(n):
        a,b,c=p[i-1],p[i],p[(i+1)%n]
        def hin(q):
            l=math.dist(b,q);return b[0]+(q[0]-b[0])*r/l,b[1]+(q[1]-b[1])*r/l
        u,v=hin(a),hin(c);d+=('L' if i else 'M')+'%.0f %.0f'%u+'Q%.0f %.0f %.0f %.0f'%(b+v)
    return d+'Z'
def innen(p,k):
    mx=sum(q[0] for q in p)/len(p);my=sum(q[1] for q in p)/len(p)
    out=[]
    for x,y in p:
        l=math.dist((x,y),(mx,my));out.append((x-(x-mx)*k*1.25/l*1.0,y-(y-my)*k*1.6/l*(1 if abs(y-my)>60 else 0)))
    return out
s='<rect width="1150" height="630" fill="#FFF8DC"/>'
nach=[[(250,150),(860,120),(930,-60),(180,-60)],[(860,120),(1010,300),(1240,280),(1240,-60),(930,-60)],[(1010,300),(900,480),(960,700),(1240,700),(1240,280)],[(900,480),(300,510),(250,700),(960,700)],[(300,510),(140,330),(-100,350),(-100,700),(250,700)],[(140,330),(250,150),(180,-60),(-100,-60),(-100,350)]]
for p in nach: s+=f'<path d="{rund(innen(p,6),26)}" fill="#F7D3E0" stroke="#E4B7C8" stroke-width="3"/>'
s+=f'<path d="{rund(E,30)}" fill="#FDF3C9" stroke="#C99A1E" stroke-width="16"/>'
z=innen(E,16);s+=f'<path d="{rund(z,28)}" fill="#F3EBCF" stroke="#8A6A12" stroke-width="2.5"/>'
s+=''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{R.choice((2,2.6,3.2))}" fill="#B59E62"/>' for x,y in [(R.uniform(255,850),R.uniform(166,178)-(0.02*0)) for _ in range(44)]+[(R.uniform(320,880),R.uniform(462,476)) for _ in range(44)])
v=[(300,196),(840,172),(955,300),(868,440),(340,462),(300,420),(330,360),(300,300),(210,320)]
v=[(420,186),(838,168),(955,300),(872,444),(330,466),(200,336),(330,330),(400,280)]
s+=f'<path d="{rund(v,30)}" fill="#EE86A6" stroke="#B0476E" stroke-width="3"/><path d="M470 214L800 196" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".35"/>'
s+='<ellipse cx="300" cy="246" rx="58" ry="46" fill="#9A7BC0" stroke="#4B2F6E" stroke-width="4"/><circle cx="314" cy="238" r="13" fill="#4B2F6E"/>'
def name(t,x,y,px,py,yy):
    return f'<path d="M{x} {yy}L{px} {py}" stroke="#fff" stroke-width="9"/><path d="M{x} {yy}L{px} {py}" stroke="#1b241d" stroke-width="4"/><circle cx="{px}" cy="{py}" r="7" fill="#1b241d" stroke="#fff" stroke-width="2.5"/><text x="{x}" y="{y}" font-family="Andika,sans-serif" font-size="44" font-weight="700" text-anchor="middle" fill="#1b241d" stroke="#fff" stroke-width="9" paint-order="stroke">{t}</text>'
s+=name('Zellkern',300,-34,290,232,-22)+name('Vakuole',640,-34,640,300,-22)+name('Zellplasma',470,700,520,472,660)+name('Zellwand',860,700,790,486,660)
open(Z+'zelle.svg','w').write(f'<svg viewBox="0 -84 1150 804" width="1150" height="804" role="img" aria-label="Schema einer Zwiebelzelle mit Zellkern, Vakuole, Zellwand und Zellplasma"><rect y="-84" width="1150" height="804" fill="#fff"/><svg y="0" width="1150" height="630" viewBox="0 0 1150 630">{s.split("<path d=" + chr(34) + "M300 -22")[0]}</svg>{"<path d=" + chr(34) + "M300 -22" + s.split("<path d=" + chr(34) + "M300 -22",1)[1]}</svg>\n')
