"""Ton zum Film „Fotosynthese“, vollständig berechnet (keine fremden Aufnahmen). Zeiten = Bilder / 24 wie im Schnitt.
    python3 fotosynthese-ton.py AUSGABE.wav
"""
import sys, wave
import numpy as np

R = 44100; DAUER = 394 / 24; N = int(R * DAUER); rng = np.random.default_rng(5)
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


# 1 Blatt: leiser Wind, dann Eintauchen
n = int(3.4 * R); w = rausch(n, 180, 900) * (0.6 + 0.4 * np.sin(np.linspace(0, 7, n))); w *= np.minimum(1, np.arange(n) / R / 0.8) * np.clip((n - np.arange(n)) / R / 0.8, 0, 1)
setze(w, 0, 0.09); setze(zug(1.7, 0.78, 200, 2200), 1.55, 0.26)
# 2 im Blatt: tiefer Grund, Kohlenstoffdioxid klickt trocken, Wasser tropft
n = int(6.6 * R); t = np.arange(n) / R; g = (np.sin(2 * np.pi * 55 * t) + 0.5 * np.sin(2 * np.pi * 82.6 * t)) * np.minimum(1, t / 1.2) * np.clip((6.6 - t) / 1.4, 0, 1)
setze(g, 2.6, 0.05)
for i in range(6):
    setze(ton(330 + 22 * (i % 3), 0.2, 0.030, (1, .5, .3)), (62 + 8 + i * 5 + 16) / 24, 0.09, 0.1)
    setze(ton(720 + 90 * ((i * 2) % 5), 0.35, 0.07, (1, .15), 0.35), (62 + 14 + i * 5 + 10) / 24, 0.10, -0.4)
setze(zug(1.6, 0.78, 150, 1500), 6.2, 0.20)
setze(zug(1.2, 0.35, 300, 1400), 7.5, 0.07, -0.5)
# 3 Stille bis zum Licht (Bild 248), dann Schlag und heller Klang
L = 248 / 24
n = int(2.6 * R); t = np.arange(n) / R
setze(np.sin(2 * np.pi * (48 * t + 26 * (1 - np.exp(-t * 14)) / 14)) * huelle(n, 0.004, 0.42), L, 0.50)
setze(rausch(int(0.5 * R), 1500, 7000) * huelle(int(0.5 * R), 0.003, 0.09), L, 0.13)
n = int(6.0 * R); t = np.arange(n) / R; ak = np.zeros(n)
for k, f in enumerate((220, 277.2, 329.6, 440, 659.3)):
    ak += np.sin(2 * np.pi * f * t + k) * (0.75 + 0.25 * np.sin(2 * np.pi * (0.23 + 0.07 * k) * t + k)) / (1 + 0.5 * k)
setze(ak * np.minimum(1, t / 0.25) * np.exp(-t / 2.6) * np.clip((6.0 - t) / 1.2, 0, 1), L, 0.075)
setze(zug(1.35, 0.7, 250, 2600), L + 0.3, 0.17, -0.3)
for i in range(6):
    setze(ton((523.3, 587.3, 659.3, 784.0, 880.0, 1046.5)[i], 0.5, 0.09, (1, .2), 0.5), (300 + 3 * i) / 24, 0.11, 0.15 + 0.1 * (i % 3))
setze(zug(0.95, 0.9, 120, 900), 311 / 24 - 0.75, 0.13, 0.1)
setze(ton(110, 1.6, 0.5, (1, .5, .25, .1)), 311 / 24, 0.13, 0.1)
n = int(1.4 * R); t = np.arange(n) / R
setze(np.sin(2 * np.pi * (62 * t + 40 * (1 - np.exp(-t * 20)) / 20)) * huelle(n, 0.003, 0.22), 346 / 24, 0.42, 0.3)
setze(ton(440, 1.6, 0.45, (1, .3, .1)), 346 / 24, 0.06, 0.3)
# etwas Raum, Grenze, Ausblenden
for d, a in ((0.031, .22), (0.047, .18), (0.071, .14), (0.113, .09)):
    k = int(d * R); aus[k:] += aus[:-k][:, ::-1] * a
aus = np.tanh(aus * 1.5); aus *= 0.72 / np.abs(aus).max()
aus[-int(.6 * R):] *= np.linspace(1, 0, int(.6 * R))[:, None]
with wave.open(sys.argv[1], "wb") as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(R); f.writeframes((aus * 32767).astype("<i2").tobytes())
