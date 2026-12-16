#!/usr/bin/env python3
"""Setzt Kopf und Fuß aus kopf-vorlage.html / fuss-vorlage.html in die Seiten ein.
Platzhalter in der Seite: <!--KOPF:Dateiname--> und <!--FUSS-->. Nur beim Bauen des
Entwurfs nötig; die Seiten selbst bleiben reines HTML ohne Build."""
import os, re, sys
d = os.path.dirname(os.path.abspath(__file__)); o = os.path.dirname(d)
kopf = open(os.path.join(d, "kopf-vorlage.html"), encoding="utf-8").read()
fuss = open(os.path.join(d, "fuss-vorlage.html"), encoding="utf-8").read()
for name in sys.argv[1:]:
    p = os.path.join(o, name); t = open(p, encoding="utf-8").read()
    def k(m):
        ziel = m.group(1)
        return kopf.replace('<a href="%s">' % ziel, '<a href="%s" aria-current="page">' % ziel, 1)
    t = re.sub(r"<!--KOPF:([\w.\-]+)-->", k, t).replace("<!--FUSS-->", fuss)
    open(p, "w", encoding="utf-8").write(t); print("ok", name)
