"""Drehbilder zu einem Blatt je Figur zusammensetzen (WebP mit durchsichtigem Grund).   python3 blatt.py EINZELBILDER ZIEL"""
import sys, glob, math
from PIL import Image, ImageFilter
Q, Z = sys.argv[1:3]
for n, s, q, w in (("passt", 6, 74, 0), ("ged", 6, 74, 0), ("fremd", 6, 70, 0), ("teilung", 6, 72, 0), ("fress", 8, 74, 0), ("rot", 6, 60, 3.2), ("virus", 6, 78, 0), ("anti", 6, 80, 0)):
    f = sorted(glob.glob(f"{Q}/{n}-*.png"))
    if not f: continue
    a = Image.open(f[0]); b = Image.new("RGBA", (a.width * s, a.height * math.ceil(len(f) / s)))
    for i, p in enumerate(f):
        c = Image.open(p).convert("RGBA")
        if w: c = c.convert("RGBa").filter(ImageFilter.GaussianBlur(w)).convert("RGBA")
        b.paste(c, (i % s * a.width, i // s * a.height))
    b.save(f"{Z}/dreh-{n}.webp", quality=q, method=6, alpha_quality=80); print(n, len(f), b.size)
try: a = Image.open(f"{Q}/grund-00.png").convert("RGB").filter(ImageFilter.GaussianBlur(3.5)); a = Image.blend(a, Image.new("RGB", a.size, (250, 238, 222)), .34); a.resize((1120, 700), 1).crop((0, 0, 1120, 700)).save(f"{Z}/grund.webp", quality=72, method=6)
except FileNotFoundError: pass
