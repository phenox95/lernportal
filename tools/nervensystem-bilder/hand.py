"""Linealfangen: Foto einer wartenden Hand (roh/7fc0230d52501fb8.jpg), dazu ein Lineal im gleichen Maßstab und der Daumen als eigene Ebene,
damit das Lineal zwischen Daumen und Fingern liegt. Schreibt fang-hand.png, fang-lineal.png, fang-daumen.png und die Probe fang-probe.png.
Holz: holz.jpg = ash_veneer von Poly Haven (CC0). Schrift: andika.ttf."""
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

CM, S, BR, X = 52, 3, 128, 398  # Bildpunkte je cm (der Daumen ist 100 Punkte dick, etwa 1,9 cm), Überabtastung, Breite und linker Rand des Lineals
FANG, OBEN = 18, 360            # gefangen bei 18 cm, Marke knapp über dem Daumen
foto = Image.open("roh/7fc0230d52501fb8.jpg").convert("RGB")
W, H = foto.size

# ---- Lineal, 0 unten
L = 30 * CM + 20
w, h = BR * S, L * S
t = np.asarray(Image.open("holz.jpg").convert("RGB").rotate(90).crop((300, 0, 300 + 2048 * BR // L * 2, 2048)).resize((w, h), Image.LANCZOS), np.float32)
g = t.mean(2, keepdims=True)
x = np.arange(w) / S
licht = 1.05 - .10 * x / BR + .10 * np.exp(-((x - 30) / 4) ** 2) - .25 * np.exp(-(x / 1.6) ** 2) - .35 * np.exp(-((BR - x) / 2) ** 2)
licht[x < 30] *= 1.05  # abgeschrägte Messkante
t = np.array([228, 190, 128]) * (g / g.mean()) ** .55 * licht[None, :, None]
lin = Image.fromarray(np.clip(t, 0, 255).astype(np.uint8))
d, f = ImageDraw.Draw(lin), ImageFont.truetype("andika.ttf", 34 * S)
for mm in range(301):
    y = (L - 10 - mm * CM / 10) * S
    l = 34 if mm % 10 == 0 else 25 if mm % 5 == 0 else 16
    d.line([(0, y), (l * S, y)], fill=(44, 30, 18), width=round(2 * S if mm % 5 == 0 else 1.2 * S))
    if mm % 10 == 0 and 0 < mm < 300:
        d.text((80 * S, y), str(mm // 10), font=f, fill=(44, 30, 18), anchor="mm")
a = Image.new("L", (w, h))
ImageDraw.Draw(a).rounded_rectangle([0, 0, w - 1, h - 1], 5 * S, fill=255)
lin.putalpha(a)
lin = lin.resize((BR, L), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.45))
lin.save("fang-lineal.png")

# ---- Daumen: Umriss von Hand, nur der Teil vor dem Lineal wird gebraucht
um = [(560, 409), (536, 401), (512, 393), (488, 385), (466, 378), (446, 374), (428, 373), (412, 375), (399, 381), (389, 391), (384, 404), (382, 420), (383, 436), (388, 449), (397, 460), (410, 469), (428, 476), (446, 484), (466, 494), (488, 504), (512, 512), (536, 519), (560, 525)]
m = Image.new("L", (W * 4, H * 4))
ImageDraw.Draw(m).polygon([(p * 4, q * 4) for p, q in um], fill=255)
m = m.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.8))
daumen = foto.copy()
daumen.putalpha(m)
# Schatten des Daumens auf dem Lineal (die Sonne steht rechts oben), nur im Bereich des Lineals
sch = ImageChops.offset(m, -7, 9).filter(ImageFilter.GaussianBlur(5)).point(lambda v: v * .55)
nur = Image.new("L", (W, H))
ImageDraw.Draw(nur).rectangle([X + 1, 0, X + BR - 2, H], fill=255)
ebene = Image.new("RGBA", (W, H), (40, 20, 10, 0))
ebene.putalpha(ImageChops.multiply(sch, nur))
ebene.alpha_composite(daumen)
ebene.crop((X - 28, 340, X + BR + 32, 560)).save("fang-daumen.png")
foto.save("fang-hand.png")

# ---- Probe: gefangen
p = foto.convert("RGBA")
p.alpha_composite(lin, (X, 0), (0, round(L - 10 - FANG * CM - OBEN)))
p.alpha_composite(ebene)
p.save("fang-probe.png")
print("Lineal oben bei y =", OBEN - (L - 10 - FANG * CM), "Größe", lin.size, "Daumen bei", (X - 28, 340))
