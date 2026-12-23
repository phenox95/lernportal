"""Macht aus den Platten von zelle-platten.py eine Fahrt in einen Chloroplasten (132 Bilder).
    python3 zelle-fahrt.py PLATTEN ORDNER [BREITE] [BILD ...]"""
import json, math, os, sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
PL, ORT = sys.argv[1:3]; W = int(sys.argv[3]) if len(sys.argv) > 3 else 1280; H = W * 9 // 16; os.makedirs(ORT, exist_ok=True)
zx, zy = json.load(open(PL + "/ziel.json"))["ziel"]; Z = sorted(float(n[1:-4]) for n in os.listdir(PL) if n.startswith("z") and n.endswith(".png")); BILD = {z: Image.open(f"{PL}/z{z:g}.png").convert("RGB") for z in Z}
weich = lambda t: (lambda q: q * q * (3 - 2 * q))(min(1., max(0., t))); MAX = 21.


def aus(z0, z):                                                  # Ausschnitt der Platte z0 für Vergrößerung z
    im = BILD[z0]; b = im.width * z0 / z; m0, m = 1 - 1 / z0, 1 - 1 / z; cx = im.width / 2 + zx * (m - m0) * z0 * im.width; cy = im.height / 2 - zy * (m - m0) * z0 * im.width; h = b * 9 / 16
    return im.resize((W, H), Image.BICUBIC if b < W else Image.LANCZOS, box=(max(0, cx - b / 2), max(0, cy - h / 2), min(im.width, cx + b / 2), min(im.height, cy + h / 2)))


def zoom(f): return math.exp(.10 * weich(f / 60.) + (math.log(MAX) - .10) * weich((f - 44) / 88.))
if __name__ == "__main__":
    yy, xx = np.mgrid[0:H, 0:W]; vig = 1 - .13 * (((xx - W / 2) / W * 2) ** 2 + ((yy - H / 2) / H * 2) ** 2)
    for f in ([int(x) for x in sys.argv[4:]] or range(132)):
        z = zoom(f); i = max(k for k, q in enumerate(Z) if q <= z); a = aus(Z[i], z)
        if i > 0 and z < Z[i] * 1.18: a = Image.blend(aus(Z[i - 1], z), a, weich((z / Z[i] - 1) / .18))
        r = np.random.default_rng(f // 2); k = gaussian_filter(r.normal(size=(H, W)).astype("f"), .7)[..., None] * 6
        Image.fromarray(np.clip((np.asarray(a).astype("f") + k) * vig[..., None], 0, 255).astype("u1")).save(f"{ORT}/f{f:03d}.png")
