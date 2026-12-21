"""Nachbearbeitung der Blender-Filme: Bilder auf die dunkle Bühne (#0A0D10) legen, helle Stellen leicht
leuchten lassen, als WebM (VP9) und MP4 (H.264) kodieren, Start- und Endbild als WebP.

    python3 film_post.py BILDER_ORDNER NAME ZIEL_ORDNER [GLUEHEN]
Schreibt ZIEL/NAME.webm, NAME.mp4, NAME-start.webp, NAME-ende.webp.
"""
import glob, os, subprocess, sys, tempfile
from PIL import Image, ImageChops, ImageFilter

quelle, name, ziel = sys.argv[1:4]
glueh = float(sys.argv[4]) if len(sys.argv) > 4 else 0.6
bilder = sorted(glob.glob(os.path.join(quelle, "f*.png")))
assert bilder, "keine Bilder"
tmp = tempfile.mkdtemp()
BUEHNE = (10, 13, 16, 255)
for i, p in enumerate(bilder):
    im = Image.open(p).convert("RGBA")
    bg = Image.new("RGBA", im.size, BUEHNE); bg.alpha_composite(im); rgb = bg.convert("RGB")
    if glueh > 0:
        k = rgb.resize((im.width // 4, im.height // 4), Image.BILINEAR)
        hell = k.point(lambda v: max(0, v - 185) * 3)
        hell = hell.filter(ImageFilter.GaussianBlur(5)).resize(im.size, Image.BILINEAR)
        hell = hell.point(lambda v: int(v * glueh))
        rgb = ImageChops.add(rgb, hell)
    rgb.save(os.path.join(tmp, "b%04d.jpg" % i), quality=94)
    if i == 0:
        rgb.save(os.path.join(ziel, name + "-start.webp"), quality=80, method=6)
    if i == len(bilder) - 1:
        rgb.save(os.path.join(ziel, name + "-ende.webp"), quality=82, method=6)
ein = ["ffmpeg", "-loglevel", "error", "-y", "-framerate", "24", "-i", os.path.join(tmp, "b%04d.jpg")]
subprocess.run(ein + ["-c:v", "libvpx-vp9", "-b:v", "0", "-crf", "40", "-row-mt", "1", "-deadline", "good", "-cpu-used", "2",
                      "-pix_fmt", "yuv420p", "-an", os.path.join(ziel, name + ".webm")], check=True)
subprocess.run(ein + ["-c:v", "libx264", "-crf", "27", "-preset", "slow", "-profile:v", "main", "-pix_fmt", "yuv420p",
                      "-movflags", "+faststart", "-an", os.path.join(ziel, name + ".mp4")], check=True)
for f in glob.glob(os.path.join(tmp, "*")):
    os.remove(f)
os.rmdir(tmp)
for e in ("webm", "mp4"):
    print(name + "." + e, os.path.getsize(os.path.join(ziel, name + "." + e)) // 1024, "KB")
