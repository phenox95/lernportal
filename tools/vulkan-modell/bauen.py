"""Bilder für „Vulkan bauen“: fertiger Schnitt durch beide Vulkane, Untergrund, Magma und Aschewolken. Die Seite deckt den Schnitt Ausbruch für Ausbruch auf.
Die Form muss zu hoehe() in werkzeuge/vulkan/vulkan.js passen. Aufruf: python3 bauen.py ZIELORDNER"""
import sys; from gestein import *
Z = sys.argv[1]; F = 2; W, H = 1600 * F, 900 * F; MX, BO, MAXN = 800, 560, 10; fotos = holen(); rng = np.random.default_rng(11)
def zufall(n): x = np.sin(n * 127.1 + 311.7) * 43758.5453; return x - np.floor(x)
def rau1(x, s): i = np.floor(x); f = x - i; f = f * f * (3 - 2 * f); return (zufall(i + s * 57) * (1 - f) + zufall(i + 1 + s * 57) * f) * 2 - 1
def hoehe(a, n, x):
    z = a == "zaeh"; m = (345 * (n / MAXN) ** .72, 150 + 330 * (n / MAXN) ** .62) if z else (118 * (n / MAXN) ** .8, 250 + 500 * (n / MAXN) ** .55)
    r = np.minimum(np.abs(x - MX) / m[1], 1); h = m[0] * ((1 - r) ** 1.45 * .9 + (1 - r) * .1) if z else m[0] * (1 - r * r) ** 1.15
    h = h + (rau1(x / 46, 3) * (7 if z else 3) * min(1, n) + rau1(x / 15, 5) * (2.2 if z else 1)) * np.minimum(1, (1 - r) * 5)
    d = np.abs(x - MX) / (30 if z else 46); h = h - np.where(d < 1, (26 if z else 15) * (1 - d * d) * min(1, n / 1.5), 0); return np.where(r < 1, np.maximum(h, 0), 0)
def sichern(c, name, q=84):
    a = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)); a = a.resize((a.width * 1800 // W, a.height * 1800 // W), Image.LANCZOS); a.save(f"{Z}/{name}.webp", quality=q, method=6); print(name, a.size)
X, Y = np.meshgrid((np.arange(W) + .5) / F, (np.arange(H) + .5) / F); U = X * F
# Untergrund
o = BO * F; t = (Y - BO)[o:].astype(np.float32) * F; Xu = U[o:].astype(np.float32); h, w = t.shape
c = sediment(rng, Xu, t, Xu, W / 2.0); kt = 250 + 22 * np.sin(Xu / 420) + 6 * rau(rng, h, w, 30); kr = t > kt; c = np.where(kr[..., None], kalk(rng, Xu, np.maximum(t - kt, 0), Xu), c)
c *= (1 - .55 * np.clip(1.8 - np.abs(t - kt) / 1.6, 0, 1))[..., None] * (1 - .35 * kluefte(rng, h, w, 120, 130))[..., None]
sichern(c, "grund")
# Vulkane
n = np.linspace(0, MAXN, 501); x1 = X[0]
for a in ("zaeh", "duenn"):
    T = np.maximum.accumulate(np.stack([hoehe(a, k, x1) for k in n]), 0) + np.arange(501)[:, None] * 1e-6; oben = int(T.max()) + 12; y0 = (BO - oben) * F; z = np.maximum(0, BO - Y[y0:BO * F]); A = np.empty_like(z, np.float32)
    for j in range(W): A[:, j] = np.interp(z[:, j], T[:, j], n)
    tief = np.broadcast_to((T[-1] * F).astype(np.float32), A.shape); g = rau(rng, *A.shape, 26)
    f, _ = lagen(rng, A / MAXN, tief, 20 if a == "zaeh" else 34, U[y0:BO * F], .46 if a == "zaeh" else -.05, 0., .8, g, .75)
    nah = np.clip(1 - np.abs(X[y0:BO * F] - MX) / 60, 0, 1); f *= (1 - .15 * nah)[..., None]; sichern(f, a); print(a, "oben bei y =", BO - oben)
# Magma
h, w = 190 * F, 560 * F; Xm, Ym = np.meshgrid(np.arange(w), np.arange(h)); q = np.sqrt(((Xm - w / 2) / (w * .46)) ** 2 + ((Ym - h / 2) / (h * .40)) ** 2); ti = np.clip(1 - q, 0, 1) + (.04 * rau(rng, h, w, 9) + .06 * rau(rng, h, w, 26))
m = np.stack([np.interp(ti, [0, .08, .3, .7, 1], k) for k in ((104, 176, 222, 240, 250), (28, 52, 92, 136, 164), (20, 20, 26, 44, 64))], -1) * (1 + (1 - np.clip(ti, 0, 1))[..., None] * .10 * nimm("fels", Xm.astype(np.float32), Ym.astype(np.float32), 1.3)[..., None]); sichern(m, "magma")
# Aschewolken: Ballen aus Rauschen, von links oben beleuchtet
S = 320; yy, xx = np.mgrid[:S, :S] / S * 2 - 1; ob = Image.new("RGBA", (S * 4, S))
for k in range(4):
    r = np.hypot(xx, yy); ho = np.sqrt(np.clip(1 - r * r * 1.25, 0, 1)) * 60
    for s, st in ((34, 26), (17, 13), (8, 4.5)): ho = ho + np.abs(rau(rng, S, S, s)) * st * np.clip(1.15 - r, 0, 1)
    gy, gx = np.gradient(gaussian_filter(ho, 1.2)); nn = 1 / np.sqrt(1 + gx * gx * .5 + gy * gy * .5); li = np.clip((-gx * -.42 * -1 - gy * .55 * -1 * -1) * .7 * nn + .62 * nn, 0, 1.2); hohl = np.clip((ho - gaussian_filter(ho, 9)) / 22 + .55, 0, 1)
    v = 92 + 120 * li * (.5 + .5 * hohl) + 34 * hohl; al = np.clip((ho - 22 + 7 * rau(rng, S, S, 10)) / 20, 0, 1) * np.clip((1 - r) * 6, 0, 1)
    b = np.stack([v * 1.02, v * .99, v * .95, al * 255], -1); ob.paste(Image.fromarray(np.clip(b, 0, 255).astype(np.uint8)), (k * S, 0))
ob = ob.resize((S * 2, S // 2), Image.LANCZOS)
for k in range(4): ob.crop((k * S // 2, 0, (k + 1) * S // 2, S // 2)).save(f"{Z}/asche-{k}.webp", quality=82, method=6)
