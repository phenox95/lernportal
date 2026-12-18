"""Vorlese-Audio vorab erzeugen (Hörprobe, Entwurf 5 Garden).

Erzeugt für einen Text je Stimme eine MP3-Datei und eine Zeitliste je Wort,
damit die Seite beim Abspielen das gesprochene Wort markieren kann.
Es wird nichts an einen Dienst gesendet: Piper läuft auf dem Rechner, der die Dateien baut.

Zeitmarken: Piper liefert die Dauer je Satz. Innerhalb eines Satzes wird die Zeit
nach der Zahl der Laute (Phoneme) jedes Wortes verteilt. Das ist eine Schätzung,
reicht aber zum Mitlesen.

Aufruf: python3 vorlesen_audio.py <stimmen-ordner> <ziel-ordner>
Stimmen (Piper, Lizenz CC0): de-thorsten-low, de-kerstin-low (github.com/rhasspy/piper, Release v0.0.2).
"""
import json
import os
import re
import subprocess
import sys
import wave

from piper import PiperVoice, SynthesisConfig

TEXTE = {
    "probe": "Forschende haben ein dünnes Stück Gehirn mit einem Farbstoff gefärbt. "
             "Nur wenige Nervenzellen nehmen die Farbe an. Sie werden schwarz. "
             "So sieht man eine einzelne Nervenzelle mit ihren Fortsätzen. "
             "Beschreibe den Bau der Nervenzelle. Tippe dazu in M1 alle Teile an.",
}
STIMMEN = sys.argv[3].split(",") if len(sys.argv) > 3 else ["de-thorsten-low", "de-kerstin-low"]
PAUSE = 0.35  # Sekunden Stille zwischen Sätzen


def saetze(text):
    return [s for s in re.split(r"(?<=[.!?:])\s+", text.strip()) if s]


def laute(stimme, wort):
    w = re.sub(r"[^\wäöüÄÖÜß]", "", wort) or wort
    try:
        ph = stimme.phonemize(w)
        n = sum(len([p for p in satz if p not in "ˈˌ "]) for satz in ph)
    except Exception:
        n = len(w)
    return max(1, n)


def bauen(ordner, ziel):
    os.makedirs(ziel, exist_ok=True)
    for name in STIMMEN:
        pfad = os.path.join(ordner, "voice-" + name, name + ".onnx")
        stimme = PiperVoice.load(pfad)
        cfg = SynthesisConfig(length_scale=1.12)
        for tid, text in TEXTE.items():
            daten, zeiten, t = bytearray(), [], 0.0
            rate = None
            for satz in saetze(text):
                stueck = b"".join(c.audio_int16_bytes for c in stimme.synthesize(satz, cfg))
                rate = rate or stimme.config.sample_rate
                dauer = len(stueck) / 2 / rate
                woerter = satz.split()
                gewicht = [laute(stimme, w) for w in woerter]
                summe = float(sum(gewicht))
                a = t + 0.06
                for w, g in zip(woerter, gewicht):
                    zeiten.append(round(a, 2))
                    a += (dauer - 0.12) * g / summe
                daten += stueck
                stille = int(PAUSE * rate) * 2
                daten += b"\x00" * stille
                t += dauer + PAUSE
            wav = os.path.join(ziel, "%s-%s.wav" % (tid, name))
            with wave.open(wav, "wb") as f:
                f.setnchannels(1); f.setsampwidth(2); f.setframerate(rate); f.writeframes(bytes(daten))
            mp3 = wav[:-4] + ".mp3"
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", wav, "-ac", "1", "-c:a", "libmp3lame", "-b:a", "48k", mp3], check=True)
            os.remove(wav)
            with open(mp3[:-4] + ".json", "w") as f:
                json.dump({"text": text, "zeiten": zeiten, "dauer": round(t, 2)}, f, ensure_ascii=False)
            print(name, tid, "%.1f s" % t, os.path.getsize(mp3), "Bytes")


if __name__ == "__main__":
    bauen(sys.argv[1], sys.argv[2])
