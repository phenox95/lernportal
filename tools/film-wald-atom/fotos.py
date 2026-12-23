"""Szenen Wald, Baum, Blatt: echte Fotos als Kamerafahrt mit Tiefe (Tiefe geschätzt mit Depth Anything V2 small, Apache 2.0).
    python3 fotos.py FOTO_ORDNER MODELL.onnx ORDNER VON BIS [SCHRITT] [BREITE]      216 Bilder
FOTO_ORDNER: wald.jpg, baum.jpg, blatt.jpg (Quellen in assets/garden/LIZENZEN.md)"""
import math, os, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy.ndimage import gaussian_filter, map_coordinates, maximum_filter, zoom
FO, MO, ORT, VON, BIS = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]); SCHRITT = int(sys.argv[6]) if len(sys.argv) > 6 else 1; W = int(sys.argv[7]) if len(sys.argv) > 7 else 1280; H = W * 9 // 16; os.makedirs(ORT, exist_ok=True)
weich = lambda t: (lambda q: q * q * (3 - 2 * q))(min(1., max(0., t)))


def tiefe(name, im):
    z = f"{FO}/{name}-tiefe.npy"
    if not os.path.exists(z):
        import onnxruntime as ort
        s = ort.InferenceSession(MO, providers=["CPUExecutionProvider"]); w = 14 * round(700 / 14); h = 14 * round(700 * im.height / im.width / 14); a = (np.asarray(im.resize((w, h), 3)).astype("f") / 255 - [.485, .456, .406]) / [.229, .224, .225]
        d = s.run(None, {s.get_inputs()[0].name: a.transpose(2, 0, 1)[None].astype("f")})[0][0]; np.save(z, (d - d.min()) / (d.max() - d.min()))
    d = np.load(z); d = gaussian_filter(maximum_filter(d, 7), 3.); return 1 / (.12 + .88 * d)      # Entfernung: 1 = ganz vorn


class Foto:
    def __init__(s, name):
        s.im = Image.open(f"{FO}/{name}.jpg").convert("RGB"); s.d = tiefe(name, s.im); s.stufen = [np.asarray(s.im)]
        while s.stufen[-1].shape[1] > 700: q = Image.fromarray(s.stufen[-1]); s.stufen.append(np.asarray(q.resize((q.width // 2, q.height // 2), Image.BOX)))
    def bild(s, cx, cy, b, dz=0., seit=0.):                       # Ausschnitt: Mitte und Breite (0..1), dz = Weg der Kamera nach vorn, seit = zur Seite
        yy, xx = np.mgrid[0:H, 0:W].astype("f"); hb = b * 9 / 16 * s.im.width / s.im.height; u, v = cx + (xx / W - .5) * b, cy + (yy / H - .5) * hb; su, sv = u, v; h, w = s.d.shape
        for _ in range(7 if dz or seit else 0):
            t = map_coordinates(s.d, [sv * (h - 1), su * (w - 1)], order=1, mode="nearest"); k = 1 - dz / t; su, sv = cx + (u - cx) * k + seit * (1 / t - .15), cy + (v - cy) * k
        st = 0
        while st + 1 < len(s.stufen) and s.stufen[st + 1].shape[1] * b >= W * .8: st += 1
        q = s.stufen[st]; c = [sv * q.shape[0] - .5, su * q.shape[1] - .5]; return np.stack([map_coordinates(q[..., i], c, order=1, mode="nearest", output="f") for i in range(3)], -1)


FOTOS = {}
def foto(n):
    if n not in FOTOS: FOTOS[n] = Foto(n)
    return FOTOS[n]
def fahre(a, b, p): q = a[2] * (b[2] / a[2]) ** p; w = (q - b[2]) / (a[2] - b[2]); return b[0] + (a[0] - b[0]) * w, b[1] + (a[1] - b[1]) * w, q      # Zoom auf einen festen Punkt
def wald(f): x, y, b = fahre((.39, .515, .765), (.462, .70, .20), .07 * f / 84 + .93 * weich((f - 40) / 52.) ** 1.2); return foto("wald").bild(x, y, b, .02 + .06 * f / 84, .010 * (f / 84. - .5))
def baum(f):
    f -= 74; h = weich((f - 12) / 46.); x, y, b = fahre((.50, .60 - .19 * h, .97), (.36, .52, .16), .06 * f / 76 + .94 * weich((f - 42) / 44.) ** 1.3); return foto("baum").bild(x, y, b, .02 + .10 * f / 76, .016 * (f / 76. - .5))
def blatt(f): f -= 140; x, y, b = fahre((.575, .60, .72), (.555, .715, .034), .05 * f / 76 + .95 * weich((f - 32) / 46.) ** 1.3); return foto("blatt").bild(x, y, b)
def bild(f):
    a = wald(f) if f < 84 else baum(f) if f < 150 else blatt(f)
    if 74 <= f < 84: t = weich((f - 73) / 11.); a = a * (1 - t) + baum(f) * t
    if 140 <= f < 150: t = weich((f - 139) / 11.); a = a * (1 - t) + blatt(f) * t
    r = np.random.default_rng(f // 2); a = a + gaussian_filter(r.normal(size=(H, W)).astype("f"), .6)[..., None] * 3
    return Image.fromarray(np.clip(a, 0, 255).astype("u1"))


for f in range(VON, BIS + 1, SCHRITT):
    z = f"{ORT}/f{f:03d}.png"
    if not os.path.exists(z): bild(f).save(z)
