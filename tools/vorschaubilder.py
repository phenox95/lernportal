#!/usr/bin/env python3
"""Prüft die Vorschaubilder der Meldungen (nachrichten.json) und ergänzt fehlende.

Hintergrund: Das Feld "bild" ist eine https-Adresse auf dem Server der Quelle. Der Browser lädt das Bild
direkt von dort (siehe datenschutz/). Fehlt "bild", zeigt die Liste nur das Kürzel der Quelle.
Ein Bild fällt aus, wenn die Quelle es löscht oder umbenennt, wenn sie kein Bild mehr liefert
oder wenn sie das Einbinden auf fremden Seiten sperrt (Cross-Origin-Resource-Policy same-origin/same-site).

Aufruf (aus dem Hauptordner):
  python3 tools/vorschaubilder.py            nur prüfen und berichten
  python3 tools/vorschaubilder.py --schreiben  fehlende oder kaputte Bilder durch das og:image der Artikelseite ersetzen
  python3 tools/vorschaubilder.py --github     zusätzlich Hinweise für GitHub Actions ausgeben (Workflow vorschaubilder.yml)

Es wird nichts heruntergeladen und im Portal abgelegt. Vorschläge vor dem Eintragen ansehen:
kein Bild mit erkennbaren Personen (dann bleibt das Kürzel der Quelle).
"""
import html, json, pathlib, re, sys, urllib.request

DATEI = pathlib.Path(__file__).resolve().parent.parent / "nachrichten.json"
KOPF = {"User-Agent": "Mozilla/5.0 (lernportal-vorschaubilder)", "Accept": "text/html,image/avif,image/webp,image/*,*/*"}


def anfrage(url, methode="GET"):
    req = urllib.request.Request(url, headers=KOPF, method=methode)
    return urllib.request.urlopen(req, timeout=30)


def og_bild(link):
    """og:image (sonst twitter:image) aus dem Quelltext der Artikelseite."""
    with anfrage(link) as r:
        quelltext = r.read(600_000).decode("utf-8", "replace")
    for name in ("og:image", "og:image:url", "twitter:image"):
        for tag in re.findall(r"<meta\b[^>]*>", quelltext, re.I):
            if re.search(r'(?:property|name)\s*=\s*["\']' + re.escape(name) + r'["\']', tag, re.I):
                m = re.search(r'content\s*=\s*["\']([^"\']+)["\']', tag, re.I)
                if m:
                    url = html.unescape(m.group(1)).strip()
                    if url.startswith("//"):
                        url = "https:" + url
                    if url.startswith("https://"):
                        return url
    return None


def bild_pruefen(url):
    """None, wenn das Bild auf fremden Seiten lädt, sonst der Grund."""
    try:
        with anfrage(url) as r:
            typ = r.headers.get("Content-Type", "")
            corp = (r.headers.get("Cross-Origin-Resource-Policy") or "").lower()
            if not typ.startswith("image/"):
                return f"kein Bild ({typ or 'ohne Typ'})"
            if corp in ("same-origin", "same-site"):
                return f"Quelle sperrt Einbinden (Cross-Origin-Resource-Policy: {corp})"
            return None
    except Exception as e:  # noqa: BLE001 – jeder Fehler heißt: Bild lädt nicht
        return f"lädt nicht ({e})"


def main():
    schreiben = "--schreiben" in sys.argv
    daten = json.loads(DATEI.read_text(encoding="utf-8"))
    geaendert = kaputt = 0
    for n in daten["eintraege"]:
        if n.get("sichtbar") is False:
            continue
        name = f'{n.get("datum")} {n.get("quelle")}: {n.get("titel", "")[:50]}'
        grund = bild_pruefen(n["bild"]) if n.get("bild") else "kein Bild eingetragen"
        if grund is None:
            print("ok     ", name)
            continue
        print("FEHLT  ", name, "–", grund)
        if "--github" in sys.argv:
            print(f"::warning title=Vorschaubild fehlt::{name} – {grund}")
        kaputt += 1
        try:
            neu = og_bild(n["link"])
        except Exception as e:  # noqa: BLE001
            print("        Artikelseite nicht lesbar:", e)
            continue
        if not neu:
            print("        kein og:image auf der Artikelseite")
            continue
        if neu == n.get("bild"):
            print("        og:image ist dieselbe Adresse, bleibt kaputt")
            continue
        grund_neu = bild_pruefen(neu)
        if grund_neu:
            print("        og:image ungeeignet:", grund_neu, neu)
            continue
        print("        Ersatz:", neu)
        if "--github" in sys.argv:
            print(f"::notice title=Vorschaubild {n.get('datum')} {n.get('quelle')}::{neu}")
        if schreiben:
            n["bild"] = neu
            geaendert += 1
    if schreiben and geaendert:
        DATEI.write_text(json.dumps(daten, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"\n{geaendert} Bilder in nachrichten.json eingetragen.")
    print(f"\n{kaputt} Meldungen ohne funktionierendes Vorschaubild, {geaendert} ersetzt.")


if __name__ == "__main__":
    main()
