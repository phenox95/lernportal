#!/usr/bin/env python3
"""Baut die Daten der Seite „Begriffe in Familiensprachen“ (werkzeuge/begriffe-sprachen/).

Eingabe (alles in diesem Ordner):
  begriffe.csv      Themenfeld;Artikel;Deutsch;Erklärung;Wikidata-Nummer
  wikidata.json     Bezeichnungen je Wikidata-Nummer (CC0), Auszug aus huggingface.co/datasets/permutans/wikidata-labels
  korrekturen.txt   je Sprache Deutsch=Wort. Das ersetzt ein falsches oder fehlendes Wort und gilt als „noch nicht geprüft“.
                    Ein leeres Wort entfernt die falsche Bezeichnung.
  geprueft.txt      je Sprache Deutsch=Wort, wenn eine Person mit dieser Sprache das Wort bestätigt hat (Datei ist freiwillig)
Ausgabe: daten/begriffe-sprachen.json (Begriffe und Sprachen) und daten/begriffe-sprachen/<sprache>.json (Wörter).
Status je Wort: 1 = Wikidata, 0 = eigener Vorschlag ohne Beleg, 2 = von einer Person geprüft."""
import json
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HIER))

# Kürzel, deutscher Name, Eigenname, Schrift, Anteil der belegten Wörter wird unten gezählt
SPRACHEN = [
    ("sq", "Albanisch", "Shqip", "lat"), ("ar", "Arabisch", "العربية", "arab"), ("bs", "Bosnisch", "Bosanski", "lat"),
    ("bg", "Bulgarisch", "Български", "kyr"), ("zh", "Chinesisch", "中文", "han"), ("en", "Englisch", "English", "lat"),
    ("fr", "Französisch", "Français", "lat"), ("ka", "Georgisch", "ქართული", "geor"), ("el", "Griechisch", "Ελληνικά", "grie"),
    ("hi", "Hindi", "हिन्दी", "deva"), ("it", "Italienisch", "Italiano", "lat"), ("hr", "Kroatisch", "Hrvatski", "lat"),
    ("ku", "Kurdisch (Kurmandschi)", "Kurmancî", "lat"), ("ps", "Paschto", "پښتو", "arab"),
    ("fa", "Persisch (Farsi, Dari)", "فارسی", "arab"), ("pl", "Polnisch", "Polski", "lat"), ("pt", "Portugiesisch", "Português", "lat"),
    ("ro", "Rumänisch", "Română", "lat"), ("ru", "Russisch", "Русский", "kyr"), ("sr", "Serbisch", "Српски", "kyr"),
    ("so", "Somali", "Soomaali", "lat"), ("es", "Spanisch", "Español", "lat"), ("tr", "Türkisch", "Türkçe", "lat"),
    ("uk", "Ukrainisch", "Українська", "kyr"), ("ur", "Urdu", "اردو", "arab"), ("vi", "Vietnamesisch", "Tiếng Việt", "lat"),
]
SCHRIFT = {"lat": "A-Za-zÀ-ɏḀ-ỿ", "kyr": "Ѐ-ӿ", "arab": "؀-ۿݐ-ݿ", "grie": "Ͱ-Ͽἀ-῿", "deva": "ऀ-ॿ", "geor": "Ⴀ-ჿ", "han": "一-鿿"}
# Eigennamen behalten den großen Anfangsbuchstaben
GROSS = {"Europa", "Europäische Union", "Vereinte Nationen", "Nordpol", "Binnenmarkt"}
GROSS_WORT = re.compile(r"^(Earth|Zemlj|Земљ|Земн|DNA|ADN|DNK|ДНК|DNK|HIV|BIP|IDH)")
LATKYR = [("dž", "џ"), ("lj", "љ"), ("nj", "њ")] + list(zip("abvgdđežzijklmnoprstćufhcčš", "абвгдђежзијклмнопрстћуфхцчш"))


def lies(name):
    with open(os.path.join(HIER, name), encoding="utf-8") as f:
        return f.read()


def liste(name):
    """@sprache-Blöcke mit Deutsch=Wort, getrennt durch ; oder Zeilenende"""
    aus, sprache = {}, None
    if not os.path.exists(os.path.join(HIER, name)):
        return aus
    for zeile in lies(name).splitlines():
        if zeile.startswith("@"):
            sprache = aus.setdefault(zeile[1:].strip(), {})
        elif zeile.strip() and not zeile.startswith("#"):
            for paar in zeile.split(";"):
                if "=" in paar:
                    de, wort = paar.split("=", 1)
                    sprache[de.strip()] = wort.strip()
    return aus


def klein(wort, de, sprache):
    if de in GROSS or GROSS_WORT.match(wort) or not wort[1:2].islower():
        return wort
    if sprache == "tr":
        return {"I": "ı", "İ": "i"}.get(wort[0], wort[0].lower()) + wort[1:]
    return wort[0].lower() + wort[1:]


def kyrillisch(wort):
    klein_, aus = wort.lower(), wort.lower()
    for a, b in LATKYR:
        aus = aus.replace(a, b)
    return aus[:1].upper() + aus[1:] if wort[:1] != klein_[:1] else aus


def saeubern(wort, de, sprache, schrift, chinesisch):
    wort = re.sub(r"\s*[(（][^)）]*[)）]\s*", " ", wort).strip(" .،")
    if sprache == "sr" and not re.search("[Ѐ-ӿ]", wort):
        wort = kyrillisch(wort)
    if sprache == "zh":
        wort = chinesisch(wort)
    erlaubt = SCHRIFT[schrift]
    if de != "DNA" and (not re.search("[%s]" % erlaubt, wort) or (schrift != "lat" and re.search("[A-Za-z]{3}", wort)) or (schrift == "lat" and re.search("[Ѐ-ӿ؀-ۿ]", wort))):
        return ""
    return klein(wort, de, sprache)


def main():
    try:
        from opencc import OpenCC
        chinesisch = OpenCC("t2s").convert
    except ImportError:
        sys.exit("Bitte zuerst: pip install opencc-python-reimplemented (vereinheitlicht die chinesischen Schriftzeichen)")
    zeilen = [z.split(";") for z in lies("begriffe.csv").splitlines() if z and not z.startswith("#")]
    wiki, korrektur, geprueft = json.loads(lies("wikidata.json")), liste("korrekturen.txt"), liste("geprueft.txt")
    namen = {z[2] for z in zeilen}
    for quelle in (korrektur, geprueft):
        for s, w in quelle.items():
            fremd = sorted(set(w) - namen)
            if fremd or s not in {x[0] for x in SPRACHEN}:
                sys.exit("Unbekannt in %s: %s" % (s, ", ".join(fremd)))
    ordner = os.path.join(REPO, "daten", "begriffe-sprachen")
    os.makedirs(ordner, exist_ok=True)
    sprachen = []
    for code, deutsch, eigen, schrift in SPRACHEN:
        worte, belegt = {}, 0
        for _, _, de, _, nummer in zeilen:
            da = wiki.get(nummer, {})
            reihenfolge = {"ku": ("ku-latn", "ku"), "zh": ("zh-hans", "zh"), "sr": ("sr-ec", "sr")}.get(code, (code,))
            wort = next((w for w in (saeubern(da[k], de, code, schrift, chinesisch) for k in reihenfolge if k in da) if w), "")
            status = 1
            if de in korrektur.get(code, {}):
                neu = korrektur[code][de]
                if neu.lower() != wort.lower():
                    status = 0
                wort = neu
            if de in geprueft.get(code, {}):
                wort, status = geprueft[code][de], 2
            if wort:
                worte[de] = [wort, status]
                belegt += status > 0
        with open(os.path.join(ordner, code + ".json"), "w", encoding="utf-8") as f:
            json.dump(worte, f, ensure_ascii=False, separators=(",", ":"))
        eintrag = {"code": code, "de": deutsch, "eigen": eigen, "belegt": belegt, "offen": len(worte) - belegt}
        if schrift == "arab":
            eintrag["rtl"] = True
        sprachen.append(eintrag)
        print("%-24s belegt %3d, eigener Vorschlag %3d, Lücke %3d" % (deutsch, belegt, len(worte) - belegt, len(zeilen) - len(worte)))
    begriffe = [{"tf": tf, "art": art, "de": de, "erkl": erkl[0].upper() + erkl[1:].rstrip("."), "q": q} for tf, art, de, erkl, q in zeilen]
    with open(os.path.join(REPO, "daten", "begriffe-sprachen.json"), "w", encoding="utf-8") as f:
        json.dump({"quelle": "Wikidata (CC0), Auszug permutans/wikidata-labels, Dezember 2026. Eigene Vorschläge sind einzeln markiert.", "sprachen": sprachen, "begriffe": begriffe}, f, ensure_ascii=False, separators=(",", ":"))


if __name__ == "__main__":
    main()
