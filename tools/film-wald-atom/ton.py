"""Ton zum Film „Vom Wald bis zum Atom“, vollständig berechnet (keine fremden Aufnahmen). Zeiten = Bilder / 24 wie im Schnitt.
    python3 ton.py AUSGABE.wav
"""
import sys, wave
import numpy as np

R = 44100; DAUER = 944 / 24; N = int(R * DAUER); rng = np.random.default_rng(7)
aus = np.zeros((N, 2)); S = (0, 206, 328, 440, 734)      # erstes Bild jeder Szene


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


def bett(von, bis, f, laut, an=1.0, ab=1.0):
    """Ruhiger Grundton zwischen zwei Zeitpunkten."""
    n = int((bis - von) * R); t = np.arange(n) / R; x = np.sin(2 * np.pi * f * t) + .45 * np.sin(2 * np.pi * f * 1.5 * t + 1) + .25 * np.sin(2 * np.pi * f * 2.003 * t)
    setze(x * np.minimum(1, t / an) * np.clip((bis - von - t) / ab, 0, 1), von, laut)


def b(s, f): return (S[s - 1] + f) / 24


# 1 Wald: Wind mit Böen und ein paar Vogelrufe, dann Flug zum Baum und zum Blatt
n = int(8.6 * R); t = np.arange(n) / R; w = rausch(n, 160, 1100) * (.65 + .35 * np.sin(1.1 * t + .5)) * np.minimum(1, t / .8) * np.clip((8.6 - t) / 2.5, 0, 1) ** 1.3
setze(w, 0, .15)
for t0, f0, seite in ((.55, 3100, -.6), (.78, 3500, -.6), (.98, 3200, -.6), (1.75, 2500, .5), (1.95, 2700, .5), (4.55, 3300, .6), (4.75, 3700, .6), (4.92, 3400, .6)):
    n = int(.15 * R); u = np.arange(n) / R; setze(np.sin(2 * np.pi * (f0 * u + 260 * np.sin(2 * np.pi * 9 * u) / 55)) * np.sin(np.pi * u / .15) ** 2, t0, .022, seite)
setze(zug(2.3, .55, 170, 1800), b(1, 46), .24); setze(zug(2.1, .55, 260, 3200), b(1, 124), .24)
n = int(1.6 * R); u = np.arange(n) / R; setze(rausch(n, 2500, 7000) * (.5 + .5 * np.sin(2 * np.pi * 7 * u) ** 2) * np.sin(np.pi * u / 1.6) ** 1.5, b(1, 138), .05, .2)      # Laub raschelt
setze(ton(523.3, 1.8, .55, (1, .25, .1)), b(1, 166), .055)
setze(zug(1.35, .80, 180, 2400), b(1, 188), .26)
# 2 bis 4: Jede Stufe klingt tiefer und leiser. Zu jeder Ankunft ein heller Ton, eine Leiter nach oben
bett(b(2, -4), b(3, 6), 73.4, .085); setze(zug(2.0, .45, 140, 1000), b(2, 14), .09); setze(ton(587.3, 1.8, .55, (1, .25, .1)), b(2, 58), .055); setze(zug(1.7, .85, 150, 1700), b(2, 92), .20)
bett(b(3, -4), b(4, 6), 65.4, .080); setze(ton(659.3, 1.8, .55, (1, .25, .1)), b(3, 12), .055); setze(ton(220, 1.2, .35, (1, .4, .2)), b(3, 30), .06, .2); setze(zug(3.2, .72, 130, 1300), b(3, 44), .16)
bett(b(4, -4), b(4, 300), 55.0, .075, 1.0, 1.6); setze(ton(698.5, 1.8, .55, (1, .25, .1)), b(4, 60), .055); setze(ton(784.0, 1.8, .55, (1, .25, .1)), b(4, 212), .055)
for t0, laut in ((30, .020), (128, .026)):               # viele kleine Teile: leises Klimpern
    for i in range(14): setze(ton((784, 880, 1046.5, 1174.7, 1318.5)[(i * 3) % 5], .35, .07, (1, .15)), b(4, t0 + i * 2.8), laut * (1 - i / 22), .7 * np.sin(i * 1.9))
setze(zug(3.0, .60, 120, 1100), b(4, 68), .13); setze(zug(2.2, .60, 110, 800), b(4, 160), .10); setze(zug(2.2, .60, 100, 700), b(4, 248), .10)
# 5 Atom: heller Ton, dann der lange Flug ins Leere, zuletzt der Atomkern: tiefer Schlag und ein Klang, der stehen bleibt
bett(b(5, -10), b(5, 104), 49.0, .06, 1.0, 2.0); setze(ton(880.0, 1.8, .55, (1, .25, .1)), b(5, 40), .055); setze(zug(3.6, .82, 90, 1500), b(5, 66), .17)
L = b(5, 146)
n = int(2.6 * R); t = np.arange(n) / R; setze(np.sin(2 * np.pi * (46 * t + 24 * (1 - np.exp(-t * 14)) / 14)) * huelle(n, .004, .50), L, .48)
n = int(3.35 * R); t = np.arange(n) / R; ak = np.zeros(n)
for k, f in enumerate((261.6, 392.0, 523.3, 784.0, 1046.5)): ak += np.sin(2 * np.pi * f * t + k) * (.8 + .2 * np.sin(2 * np.pi * (.3 + .08 * k) * t + k)) / (1 + .45 * k)
setze(ak * np.minimum(1, t / .05) * np.exp(-t / 1.5), L, .080)
for d, a in ((.031, .22), (.047, .18), (.071, .15), (.113, .11), (.171, .08)):
    k = int(d * R); aus[k:] += aus[:-k][:, ::-1] * a
aus = np.tanh(aus * 1.5); aus *= .72 / np.abs(aus).max(); aus[-int(.7 * R):] *= np.linspace(1, 0, int(.7 * R))[:, None]
with wave.open(sys.argv[1], "wb") as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(R); f.writeframes((aus * 32767).astype("<i2").tobytes())
