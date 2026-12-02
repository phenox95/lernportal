#!/usr/bin/env python3
"""Erzeugt die (noch unverschlüsselte) Übersicht aller Stunden für die Lehrkraft-Begleitansicht.

Aufruf:   python3 tools/lehrkraft-uebersicht.py ausgabe.html
Danach:   LP_PASSWORT='…' node tools/lehrkraft-verschluesseln.mjs ausgabe.html lehrkraft/index.html

Die Übersicht listet jede Stunde mit einer Präsentation. Hat die Stunde einen Ordner "lehrkraft/",
ist sie verlinkt, sonst steht sie als "in Arbeit" da. Die unverschlüsselte Datei gehört nicht ins Repository.
"""
import html, re, subprocess, sys, os
from collections import OrderedDict

out = sys.argv[1] if len(sys.argv) > 1 else "uebersicht.html"
root = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip()
os.chdir(root)
dateien = subprocess.check_output(["git", "ls-files"], text=True).split("\n")
stunden = sorted(f[: -len("/praesentation/index.html")] for f in dateien if f.endswith("/praesentation/index.html") and f.startswith(("biologie/", "geografie/")))
hat = {f[: -len("/lehrkraft/index.html")] for f in dateien if f.endswith("/lehrkraft/index.html")}

def titel(d):
    s = open(d + "/praesentation/index.html", encoding="utf-8").read()
    m = re.search(r"<title>(.*?)</title>", s, re.S)
    return html.unescape(m.group(1).strip()) if m else d.split("/")[-1]

gruppen = OrderedDict()
for d in stunden:
    teile = d.split("/")
    fach, klasse, feld = teile[0], teile[1], teile[2]
    gruppen.setdefault((fach, klasse, feld), []).append(d)

def klassenzahl(k): return int(k.split("-")[1])
keys = sorted(gruppen, key=lambda k: (k[0], klassenzahl(k[1]), k[2]))
fertig = sum(1 for d in stunden if d in hat)
teile_html = []
for k in keys:
    items = ""
    for d in gruppen[k]:
        t = html.escape(titel(d))
        if d in hat:
            items += f'<li><a href="../{d}/lehrkraft/">{t}</a></li>'
        else:
            items += f'<li class="aus">{t} <span>in Arbeit</span></li>'
    teile_html.append(f'<section><h2>{k[0].capitalize()} · Klasse {k[1].split("-")[1]} · {html.escape(k[2].replace("-", " ").capitalize())}</h2><ul>{items}</ul></section>')

seite = f"""<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow,noarchive"><title>Lehrkraft</title>
<style>
:root{{--bg:#f6f5f1;--c:#fff;--ink:#1b1b1b;--m:#555;--line:#d6d3ca;--g:#1f6b4a}}
@media(prefers-color-scheme:dark){{:root{{--bg:#16181a;--c:#202325;--ink:#eee;--m:#aaa;--line:#3a3d40;--g:#6fcf9f}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:18px/1.45 system-ui,sans-serif;padding:14px max(16px,env(safe-area-inset-left,0px))}}
main{{max-width:900px;margin:0 auto}}h1{{font-size:26px;margin:6px 0}}h2{{font-size:17px;color:var(--m);margin:0 0 6px;font-weight:600}}p{{color:var(--m)}}
section{{background:var(--c);border:2px solid var(--line);border-radius:14px;padding:12px 14px;margin:12px 0}}ul{{list-style:none;margin:0;padding:0}}
li a{{display:block;padding:12px 4px;color:var(--ink);text-decoration:none;font-weight:600;border-top:1px solid var(--line);min-height:48px}}li:first-child a{{border-top:0}}li a::after{{content:" →";color:var(--g)}}
li.aus{{padding:12px 4px;color:var(--m);border-top:1px solid var(--line)}}li.aus span{{font-size:14px;border:1px solid var(--line);border-radius:8px;padding:1px 6px;margin-left:6px}}
</style></head><body><main><h1>Lehrkraft</h1>
<p>Begleitansichten für den Unterricht (iPad). {fertig} von {len(stunden)} Stunden sind fertig. <a href="../" style="color:var(--g)">Zum Portal</a></p>
{''.join(teile_html)}</main></body></html>"""
open(out, "w", encoding="utf-8").write(seite)
print(out, f"{fertig}/{len(stunden)} Stunden fertig")
