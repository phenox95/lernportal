#!/usr/bin/env python3
"""Baut die Weltkarte Laktoseintoleranz (Stunde 7) als SVG und setzt sie in die Präsentation ein.
Klassen und Farben nach dem Schulbuch, S. 139, Material A (schematisch). Umrisse: daten/laender.json (Natural Earth, gemeinfrei).
Aufruf im Repo-Stamm: python3 biologie/klasse-10/genetik/hundezuchtverein/quelle/karte-laktose.py"""
import json, math
d=json.load(open("daten/laender.json"))
C1={'Norway','Sweden','Finland','Denmark','Iceland','United Kingdom','Ireland'}
C2={'Canada','United States of America','France','Germany','Netherlands','Belgium','Luxembourg','Switzerland','Austria','Czech Republic','Slovakia','Poland','Hungary','Slovenia','Croatia','Bosnia and Herzegovina','Serbia','Montenegro','Kosovo','Albania','North Macedonia','Bulgaria','Romania','Moldova','Ukraine','Belarus','Lithuania','Latvia','Estonia','Russia','Kazakhstan','Mongolia','Georgia','Armenia','Azerbaijan','Australia','New Zealand'}
C3={'Spain','Portugal','Italy','Greece','Cyprus','Turkish Republic of Northern Cyprus'}
C4={'Morocco','Western Sahara','Algeria','Tunisia','Libya','Egypt','Mauritania','Mali','Niger','Chad','Sudan','Turkey','Syria','Lebanon','Israel','Palestine','Jordan','Iraq','Iran','Saudi Arabia','Kuwait','Qatar','United Arab Emirates','Oman','Yemen','Turkmenistan','Uzbekistan','Kyrgyzstan','Tajikistan','Afghanistan','Pakistan','India','Nepal','Bhutan','Bangladesh','Sri Lanka','Ethiopia','Eritrea','Djibouti','Somalia','Somaliland','Mexico','South Africa','Lesotho','Eswatini','Namibia','Botswana'}
SKIP={'Antarctica','French Southern and Antarctic Lands'}
W=1000; X0=-170; X1=190  # lon range shown
def px(lon,lat):
    x=(lon-X0)/(X1-X0)*W
    lat=max(min(lat,83.5),-57)
    y=1.25*math.log(math.tan(math.pi/4+0.4*math.radians(lat)))
    ytop=1.25*math.log(math.tan(math.pi/4+0.4*math.radians(83.5)))
    return x,(ytop-y)/(X1-X0)*W*180/math.pi*1.0
groups={1:[],2:[],3:[],4:[],5:[]}
maxy=0
for l in d['laender']:
    n=l['n']['en']
    if n in SKIP: continue
    c=1 if n in C1 else 2 if n in C2 else 3 if n in C3 else 4 if n in C4 else 5
    for ring in l['r']:
        quer=any(lo<-150 for lo,la in ring) and any(lo>150 for lo,la in ring)
        mlon=sum(lo for lo,la in ring)/len(ring)
        pts=[px((lo+360 if ((quer and lo<0) or mlon<X0) else lo),la) for lo,la in ring]
        cc=c
        if n=='France' and min(lo for lo,la in ring)<-30: cc=5
        # area filter
        a=abs(sum(pts[i][0]*pts[i-1][1]-pts[i-1][0]*pts[i][1] for i in range(len(pts))))/2
        if a<4: continue
        s='M'+' '.join('%.1f,%.1f'%p for p in pts)+'Z'
        maxy=max(maxy,max(p[1] for p in pts))
        groups[cc].append(s)
P={str(k):" ".join(v) for k,v in groups.items()}

p=P
F={'1':'#7cc0b0','2':'#2f8b7e','3':'#3a6a99','4':'#434d8e','5':'#2f2460'}
L=[('1','0–15 %'),('2','15–30 %'),('3','30–60 %'),('4','60–80 %'),('5','80–100 %')]
out=['<svg viewBox="0 -8 1000 500" role="img" aria-labelledby="kt kd" style="display:block;width:100%;height:auto;font-family:Andika,Verdana,sans-serif">',
'<title id="kt">Weltweite Verteilung der Laktoseintoleranz (schematisch)</title>',
'<desc id="kd">Selten (0 bis 15 Prozent) in Skandinavien, Großbritannien und Irland. 15 bis 30 Prozent im übrigen Europa, in Russland, Nordamerika und Australien. 30 bis 60 Prozent in Spanien, Portugal, Italien und Griechenland. 60 bis 80 Prozent in Nordafrika, Arabien, Westasien, Südasien, Mexiko und im südlichen Afrika. 80 bis 100 Prozent in Ost- und Südostasien, im übrigen Afrika, in Mittel- und Südamerika und in Grönland.</desc>']
for k in '12345':
    out.append(f'<path d="{p[k]}" fill="{F[k]}" stroke="{F[k]}" stroke-width=".8" stroke-linejoin="round"/>')
y=262
out.append('<g font-size="25" fill="#222">')
for k,t in L:
    out.append(f'<rect x="8" y="{y}" width="56" height="34" rx="3" fill="{F[k]}"/><text x="74" y="{y+26}">{t}</text>')
    y+=44
out.append('</g></svg>')
svg="\n".join(out)
Z="biologie/klasse-10/genetik/hundezuchtverein/laktose/praesentation/index.html"
h=open(Z,encoding="utf-8").read()
a=h.index("<!-- karte:start -->")+len("<!-- karte:start -->"); b=h.index("<!-- karte:end -->")
open(Z,"w",encoding="utf-8").write(h[:a]+"\n"+svg+"\n"+h[b:])
print("Karte eingesetzt")
