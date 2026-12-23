"""Ton zum Film „Fotosynthese“, vollständig berechnet (keine fremden Aufnahmen). Zeiten in Sekunden wie in film.py.
    python3 ton.py AUSGABE.wav
"""
import sys, wave
import numpy as np

R = 44100; DAUER = 23.4; N = int(R * DAUER); rng = np.random.default_rng(5)
aus = np.zeros((N, 2))


def rausch(n, tief, hoch):
    """Rauschen zwischen zwei Frequenzen (Hz)."""
    f = np.fft.rfft(rng.standard_normal(n)); q = np.fft.rfftfreq(n, 1 / R)
    f *= np.exp(-(np.log((q + 1) / np.sqrt(tief * hoch)) / np.log(hoch / tief) * 1.6) ** 2)
    x = np.fft.irfft(f, n); return x / (np.abs(x).max() + 1e-9)


def setze(x, t, laut, seite=0.0):
    i = int(t * R); x = x[: max(0, N - i)]
    aus[i:i + len(x), 0] += x * laut * np.sqrt((1 - seite) / 2) * 1.4; aus[i:i + len(x), 1] += x * laut * np.sqrt((1 + seite) / 2) * 1.4


def huelle(n, an, ab):
    t = np.arange(n) / R; return np.minimum(1, t / an) * np.exp(-np.maximum(0, t - an) / ab)


def ton(f, dauer, ab, ober=(1, .3, .12), gleiten=0.0):
    n = int(dauer * R); t = np.arange(n) / R; ph = 2 * np.pi * f * (t + gleiten * (1 - np.exp(-t * 25)) / 25)
    return sum(a * np.sin(ph * (k + 1)) for k, a in enumerate(ober)) * huelle(n, 0.006, ab)


def zug(dauer, gipfel, tief, hoch):
    """Rauschen, das anschwillt und schnell abfällt."""
    n = int(dauer * R); t = np.arange(n) / n; g = gipfel
    return rausch(n, tief, hoch) * np.where(t < g, (t / g) ** 2.5, np.clip((1 - t) / (1 - g), 0, 1) ** 1.6)


# 1 Laubblatt: leiser Wind, ein Schnitt, dann hinein
n = int(3.4 * R); w = rausch(n, 180, 900) * (0.6 + 0.4 * np.sin(np.linspace(0, 7, n))); w *= np.minimum(1, np.arange(n) / R / 0.8) * np.clip((n - np.arange(n)) / R / 0.8, 0, 1)
setze(w, 0, 0.09); setze(zug(.7, .75, 1800, 7000), .55, .05); setze(zug(1.5, 0.80, 200, 2200), 1.25, 0.24)
# 2 im Blatt: tiefer Grund, Kohlenstoffdioxid klickt trocken, Wasser tropft, zweites Eintauchen
n = int(8.2 * R); t = np.arange(n) / R; g = (np.sin(2 * np.pi * 55 * t) + 0.5 * np.sin(2 * np.pi * 82.6 * t)) * np.minimum(1, t / 1.2) * np.clip((8.2 - t) / 1.8, 0, 1)
setze(g, 2.4, 0.05)
for i in range(6):
    setze(ton(330 + 22 * (i % 3), 0.2, 0.030, (1, .5, .3)), 3.3 + .40 * i, 0.09, 0.2)
    setze(ton(720 + 90 * ((i * 2) % 5), 0.35, 0.07, (1, .15), 0.35), 3.1 + .40 * i, 0.10, -0.4)
setze(zug(2.7, 0.80, 150, 1500), 5.9, 0.20)
# 3 Stille bis zum Licht, dann Schlag und heller Klang
L = 11.0
n = int(2.6 * R); t = np.arange(n) / R
setze(np.sin(2 * np.pi * (48 * t + 26 * (1 - np.exp(-t * 14)) / 14)) * huelle(n, 0.004, 0.42), L, 0.46)
setze(rausch(int(0.5 * R), 1500, 7000) * huelle(int(0.5 * R), 0.003, 0.09), L, 0.10)
n = int(12.2 * R); t = np.arange(n) / R; ak = np.zeros(n)
for k, f in enumerate((220, 277.2, 329.6, 440, 659.3)):
    ak += np.sin(2 * np.pi * f * t + k) * (0.75 + 0.25 * np.sin(2 * np.pi * (0.23 + 0.07 * k) * t + k)) / (1 + 0.5 * k)
setze(ak * np.minimum(1, t / 0.25) * (.35 + .65 * np.exp(-t / 3.2)) * np.clip((12.2 - t) / 1.8, 0, 1), L, 0.07)
setze(zug(2.4, 0.65, 250, 2600), 12.0, 0.14, -0.3)
for i in range(6):                                       # Wasser wird zu Sauerstoff: Tropfen, dann heller Ton
    setze(ton(720 + 60 * i, 0.3, 0.06, (1, .15), 0.35), 14.65 + .22 * i, 0.07, -.4 + .15 * i)
    setze(ton((523.3, 587.3, 659.3, 784.0, 880.0, 1046.5)[i], 0.6, 0.11, (1, .2), 0.5), 14.8 + .22 * i, 0.10, -.4 + .15 * i)
    setze(ton((196, 220, 246.9, 261.6, 293.7, 329.6)[i], 0.8, 0.16, (1, .5, .2)), 17.55 + .16 * i, 0.09, 0)      # Kugel für Kugel entsteht Zucker
setze(zug(1.6, 0.4, 500, 3500), 16.7, 0.08, 0.4)
for k, f in enumerate((196, 246.9, 293.7)): setze(ton(f, 1.8, 0.6, (1, .5, .2)), 19.35, 0.07, 0)
setze(zug(1.05, 0.9, 120, 900), 19.85, 0.12, 0.2)
n = int(1.4 * R); t = np.arange(n) / R
setze(np.sin(2 * np.pi * (62 * t + 40 * (1 - np.exp(-t * 20)) / 20)) * huelle(n, 0.003, 0.22), 20.9, 0.40, 0.3)
setze(ton(440, 1.6, 0.45, (1, .3, .1)), 20.9, 0.06, 0.3)
setze(zug(1.2, 0.35, 300, 1400), 21.2, 0.06, -0.5)
# etwas Raum, Grenze, Ausblenden
for d, a in ((0.031, .22), (0.047, .18), (0.071, .14), (0.113, .09)):
    k = int(d * R); aus[k:] += aus[:-k][:, ::-1] * a
aus = np.tanh(aus * 1.5); aus *= 0.72 / np.abs(aus).max()
aus[-int(.6 * R):] *= np.linspace(1, 0, int(.6 * R))[:, None]
with wave.open(sys.argv[1], "wb") as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(R); f.writeframes((aus * 32767).astype("<i2").tobytes())
