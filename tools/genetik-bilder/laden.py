"""Lädt die Fotos der Präsentationen Genetik (Bio 10) in den aktuellen Ordner (roh/). Danach fotos.py.
Quellen: Open Images (Flickr, CC BY 2.0) und iNaturalist (CC BY 4.0, CC0). Freie Fotos finden: tools/nervensystem-bilder/README.md"""
import os
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

FLICKR = {"labradore": "008fe0364b4273c5", "welpe-schwarz": "010c94fc3baef214", "welpe-weiss": "a71021cbcb420dc2", "hund-saeugt": "a9b28d0ce32e4a66", "daumen": "3f11e70c9c6ae4e5",
          "obst": "01629ab4e5f0d759", "milch": "098d6c98f6627791", "kuh": "0126cf8dfbabcbaf", "kamele": "0125a5b30cdc3926", "strand": "004c447076fedf3b", "babyfuss": "1013195166fe1cbd", "kopierer": "2d88b60408799911"}
INAT = {"erbse-violett": "185505643", "erbse-weiss": "117652687", "reis": "739358739", "muecke": "183557395"}


def hole(name, adressen):
    for a in adressen:
        try:
            open("roh/%s.jpg" % name, "wb").write(urllib.request.urlopen(a, timeout=40).read())
            return name
        except urllib.error.HTTPError:
            continue
    raise SystemExit("nicht gefunden: " + name)


os.makedirs("roh", exist_ok=True)
aufgaben = [(n, ["https://open-images-dataset.s3.amazonaws.com/%s/%s.jpg" % (t, i) for t in ("train", "validation", "test")]) for n, i in FLICKR.items()]
aufgaben += [(n, ["https://inaturalist-open-data.s3.amazonaws.com/photos/%s/large.%s" % (i, x) for x in ("jpg", "jpeg")]) for n, i in INAT.items()]
with ThreadPoolExecutor(8) as p:
    print(list(p.map(lambda a: hole(*a), aufgaben)))
