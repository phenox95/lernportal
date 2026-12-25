#!/usr/bin/env python3
"""Erzeugt die (noch unverschlüsselte) Übersicht aller Stunden für die Lehrkraft-Begleitansicht.

Aufruf:   python3 tools/lehrkraft-uebersicht.py ausgabe.html
Danach:   LP_PASSWORT='…' node tools/lehrkraft-verschluesseln.mjs ausgabe.html lehrkraft/index.html

Die Übersicht listet jede Stunde mit einer Präsentation oder mit Lehrkraft-Ansicht. Hat die Stunde einen Ordner "lehrkraft/",
ist sie verlinkt, sonst steht sie als "in Arbeit" da. Die unverschlüsselte Datei gehört nicht ins Repository.
"""
import html, re, subprocess, sys, os
from collections import OrderedDict

out = sys.argv[1] if len(sys.argv) > 1 else "uebersicht.html"
root = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
os.chdir(root)
dateien = subprocess.check_output(["git", "ls-files"], text=True).split("\n")
hat = {f[: -len("/lehrkraft/index.html")] for f in dateien if f.endswith("/lehrkraft/index.html") and f.startswith(("biologie/", "geografie/"))}
mitpraes = {f[: -len("/praesentation/index.html")] for f in dateien if f.endswith("/praesentation/index.html") and f.startswith(("biologie/", "geografie/"))}

def titel(d):
    for pfad in (d + "/praesentation/index.html", d + "/index.html"):
        if os.path.exists(pfad):
            m = re.search(r"<title>(.*?)</title>", open(pfad, encoding="utf-8").read(), re.S)
            if m:
                return html.unescape(m.group(1).strip())
    return d.split("/")[-1]

def kurz(t):
    """Trennt Reihe, Stundennummer und Kurztitel: 'Die Zelle – Stunde 17: Titel' -> ('Die Zelle', 17, 'Titel')."""
    t = re.sub(r"\s*[|·]\s*Lernportal.*$", "", t)
    m = re.match(r"^(.*?)\s+[–-]\s+Stunde\s+(\d+)\s*:\s*(.*)$", t)
    if m:
        return m.group(1), int(m.group(2)), m.group(3)
    m = re.match(r"^(.*?)\s+[–-]\s+(.*)$", t)
    if m:
        return m.group(1), None, m.group(2)
    return "", None, t

stunden = []
for d in sorted(mitpraes | hat):
    t = titel(d)
    if t.strip().lower() == "weiterleitung":
        continue
    teile = d.split("/")
    reihe, nr, kt = kurz(t)
    stunden.append(dict(d=d, fach=teile[0], klasse=int(teile[1].split("-")[1]), feld=teile[2], reihe=reihe, nr=nr, titel=kt, voll=t, fertig=d in hat))

# Titel, Nummer und Teile aus projects.json übernehmen, damit die Übersicht der Reihenfolge im Portal folgt
import json
proj = {}
try:
    for pr in json.load(open("projects.json", encoding="utf-8")):
        teil_n = 0
        for f in pr.get("dateien", []):
            if f.get("art") != "Präsentation":
                continue
            pf = f["pfad"].rstrip("/")
            dd = pf[: -len("/praesentation")] if pf.endswith("/praesentation") else pf
            m = re.search(r"Teil\s+(\d+)", f.get("titel", ""))
            proj.setdefault(dd, (pr["path"], pr["title"], pr.get("folge"), m.group(1) if m else None))
except Exception:
    proj = {}
zeilen = OrderedDict()
for s_ in stunden:
    s_["teile"] = [(None, s_["d"], s_["fertig"])]
    if s_["d"] in proj:
        pp, pt, pn, tn = proj[s_["d"]]
        s_["titel"], s_["nr"], s_["reihe"] = pt, pn, ""
        s_["teile"] = [(tn, s_["d"], s_["fertig"])]
        if pp in zeilen:
            zeilen[pp]["teile"] += s_["teile"]
            zeilen[pp]["teile"].sort(key=lambda x: x[0] or "")
            zeilen[pp]["fertig"] = zeilen[pp]["fertig"] or s_["fertig"]
            zeilen[pp]["voll"] += " " + s_["voll"]
            continue
        zeilen[pp] = s_
stunden = [z for z in stunden if z["d"] not in proj or zeilen.get(proj[z["d"]][0]) is z]
gruppen = OrderedDict()
for s_ in sorted(stunden, key=lambda x: (x["fach"], x["klasse"], x["feld"], x["nr"] if x["nr"] is not None else 999, x["voll"])):
    gruppen.setdefault((s_["fach"], s_["klasse"], s_["feld"]), []).append(s_)
fertig = sum(1 for s_ in stunden if s_["fertig"])
E = html.escape
FELD = {"lebensraeume": "Lebensräume", "risikoraeume": "Risikoräume"}
fachname = {"biologie": "Biologie", "geografie": "Geografie"}
teile_html = []
for (fach, klasse, feld), items in gruppen.items():
    li = ""
    for s_ in items:
        badge = f'<span class="nr">{s_["nr"]}</span>' if s_["nr"] is not None else '<span class="nr leer">·</span>'
        reihe = f'<span class="reihe">{E(s_["reihe"])}</span>' if s_["reihe"] and s_["nr"] is None else ""
        suche = E((s_["voll"] + " " + feld).lower())
        if len(s_["teile"]) > 1:
            links = "".join(
                f'<a href="../{dd}/lehrkraft/" data-id="{E(dd)}" data-t="{E(s_["titel"])} · Teil {E(tn or str(i + 1))}"><span class="t">Teil {E(tn or str(i + 1))}</span></a>' if ok else
                f'<span class="aus2">Teil {E(tn or str(i + 1))} <em>in Arbeit</em></span>'
                for i, (tn, dd, ok) in enumerate(s_["teile"]))
            li += f'<li class="mehr" data-q="{suche}"><div class="zeile-mehr">{badge}<span class="t2">{E(s_["titel"])}</span><span class="teile">{links}</span></div></li>'
        elif s_["fertig"]:
            li += f'<li data-q="{suche}"><a href="../{s_["d"]}/lehrkraft/" data-id="{E(s_["d"])}">{badge}<span class="t">{reihe}{E(s_["titel"])}</span></a></li>'
        else:
            li += f'<li class="aus" data-q="{suche}">{badge}<span class="t">{E(s_["titel"])} <em>in Arbeit</em></span></li>'
    teile_html.append(
        f'<details class="lb-gruppe" data-fach="{fach}" data-klasse="{klasse}"><summary><span class="gt">{fachname[fach]} · Klasse {klasse} · {E(FELD.get(feld, feld.replace("-", " ").capitalize()))}</span><span class="z">{len(items)}</span></summary><ul>{li}</ul></details>')
klassen = sorted({s_["klasse"] for s_ in stunden})
offen = len(stunden) - fertig
status = f"{len(stunden)} Stunden" + (f", {offen} in Arbeit" if offen else "")

seite = f"""<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow,noarchive"><title>Lehrkraft</title>
<link rel="icon" href="../assets/favicon/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="../assets/garden/garden.css"><link rel="stylesheet" href="../assets/garden/begleit.css"><script src="../assets/garden/begleit.js"></script></head><body class="lb"><main class="lb-ue"><div class="rahmen"><h1>Lehrkraft</h1>
<p class="sub">Begleitansichten für den Unterricht. {E(status)}.</p><p class="lb-links"><a href="../">Zum Portal</a><a href="../fuer-lehrkraefte/">Werkzeuge für Lehrkräfte</a><button type="button" data-darstellung>Dunkle Darstellung</button></p>
<div class="lb-suche"><input id="q" type="search" placeholder="Stunde suchen (Titel oder Thema)" autocomplete="off" aria-label="Stunde suchen">
<div class="lb-filter" id="filter"><button type="button" data-fach="alle" aria-pressed="true">Alle</button><button type="button" data-fach="biologie" aria-pressed="false">Biologie</button><button type="button" data-fach="geografie" aria-pressed="false">Geografie</button><span class="trenn"></span><button type="button" data-klasse="alle" aria-pressed="true">Alle Klassen</button>{''.join(f'<button type="button" data-klasse="{k}" aria-pressed="false">Klasse {k}</button>' for k in klassen)}</div></div>
<div class="lb-zuletzt" id="zuletzt" hidden><h2>Zuletzt geöffnet</h2><ul id="zl"></ul></div>
<div id="liste">{''.join(teile_html)}</div><p class="lb-leer" id="leer">Keine Stunde gefunden.</p>
<script>
(function(){{var fach="alle",klasse="alle",q="",gs=[].slice.call(document.querySelectorAll("details.lb-gruppe"));
function norm(t){{return t.toLowerCase()}}
function an(){{var n=0;gs.forEach(function(g){{var ok=(fach=="alle"||g.dataset.fach==fach)&&(klasse=="alle"||g.dataset.klasse==klasse),sicht=0;
[].forEach.call(g.querySelectorAll("li"),function(li){{var s=ok&&(!q||li.dataset.q.indexOf(q)>=0);li.hidden=!s;if(s)sicht++}});
g.hidden=!sicht;if(sicht){{n++;g.open=!!(q||fach!="alle"||klasse!="alle")}}g.querySelector(".z").textContent=sicht}});document.getElementById("leer").style.display=n?"none":"block"}}
document.getElementById("filter").addEventListener("click",function(e){{var b=e.target.closest("button");if(!b)return;
var key=b.dataset.fach?"fach":"klasse";[].forEach.call(document.querySelectorAll("#filter button["+(key=="fach"?"data-fach":"data-klasse")+"]"),function(x){{x.setAttribute("aria-pressed",x===b)}});
if(key=="fach")fach=b.dataset.fach;else klasse=b.dataset.klasse;an()}});
document.getElementById("q").addEventListener("input",function(e){{q=norm(e.target.value.trim());an()}});
var K="lp-lehrkraft-zuletzt";function lies(){{try{{return JSON.parse(localStorage.getItem(K)||"[]")}}catch(e){{return[]}}}}
function zeige(){{var l=lies(),box=document.getElementById("zuletzt"),ul=document.getElementById("zl");ul.innerHTML="";
l.slice(0,3).forEach(function(x){{var li=document.createElement("li"),a=document.createElement("a");a.href=x.h;var t=document.createElement("span");t.className="t";t.textContent=x.t;a.appendChild(t);li.appendChild(a);ul.appendChild(li)}});box.hidden=!l.length}}
document.getElementById("liste").addEventListener("click",function(e){{var a=e.target.closest("a[data-id]");if(!a)return;
var t=a.dataset.t||a.querySelector(".t").textContent,l=lies().filter(function(x){{return x.h!==a.getAttribute("href")}});l.unshift({{h:a.getAttribute("href"),t:t}});
try{{localStorage.setItem(K,JSON.stringify(l.slice(0,5)))}}catch(er){{}}}});
zeige();an()}})();
</script></div></main></body></html>"""
open(out, "w", encoding="utf-8").write(seite)
print(out, f"{fertig}/{len(stunden)} Stunden fertig")
