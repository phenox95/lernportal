# Nahrungsnetz: Fotos und Rechnung

## Fotos
Alle 16 Fotos kommen von iNaturalist, über `api.inaturalist.org`:
gesucht wurde je Art mit `place_id=7207` (Deutschland), `quality_grade=research`
und freier Lizenz (CC0 oder CC BY). Aus je 6 Vorschlägen wurde eines von Hand
gewählt, quadratisch zugeschnitten und als WebP mit 400 px gespeichert.
Beobachtungsnummer, Urheber und Lizenz stehen in `fotos.json` und in
`assets/garden/LIZENZEN.md`, die Quellenzeile steht auch auf der Seite.
Keine Personen und keine Kennzeichen sind zu sehen.

## Rechnung (werkzeuge/nahrungsnetz/nahrungsnetz.js)
16 Arten, 24 Pfeile. Jede Art startet bei 100.

Damit am Anfang nichts von selbst wächst oder schrumpft, wird der Nahrungsfluss
von unten nach oben verteilt:

1. Pflanzen wachsen logistisch (`r = 2,4`, Grenze `K = 160`). Ihr Zuwachs bei 100
   ist genau das, was die Pflanzenfresser abfressen.
2. Von dem, was ein Tier gewinnt, gehen 60 Prozent (`TEIL`) an seine Fresser.
   Dieser Anteil wird gleichmäßig auf alle Fresser der Art verteilt und daraus
   die Fressrate `AR[Fresser][Beute]` berechnet.
3. Der Rest ist Sterben. Davon hängen 70 Prozent (`D`) von der eigenen Dichte ab
   (Platz, Reviere, Krankheiten). Ohne diesen Teil bricht bei jeder Lücke das
   ganze Netz zusammen, was im Unterricht nichts zeigt.

So ist der Start ein echtes Gleichgewicht, jede Art hat eine positive
Sterberate, und jede Lücke erzeugt eine Kette, die man am Netz ablesen kann.

4. Jede Tierart erneuert ihren Bestand gleich schnell (`UMSATZ = 2` mal im Jahr). Ohne
   diesen Schritt überlebten Tiere weit oben im Netz jahrzehntelang ohne Nahrung: Der
   Marienkäfer stand 30 Jahre ohne Blattläuse noch bei 48 Prozent. Jetzt verschwindet er.

Alle 16 Arten einzeln prüfen: `node tools/nahrungsnetz-modell/pruefen.js`.
Die Zahlen sind keine Vorhersage, sondern zeigen die Richtung.

## Bedienung (25.12.2026)
Beim Entfernen einer Art werden 30 Jahre vorausgerechnet (`vorrechnen`), dann abgespielt oder mit dem Regler angesehen. Die Fläche eines
Kreises zeigt den Bestand. Der genannte Grund (`grund`) vergleicht am Ende, was sich stärker geändert hat: Nahrung oder Feinde,
und nennt davon die wichtigste Art. „Erst vermuten“ fragt drei Arten ab, die sich um mindestens 15 Prozent ändern.
