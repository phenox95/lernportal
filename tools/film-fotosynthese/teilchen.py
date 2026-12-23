"""Schneidet die Teilchen aus dem Blender-Bild (gewebe.py, BILD=karte ART=T) und schreibt die Formel darauf. Schreibt teilchen.png und teilchen.json."""
import json
from PIL import Image, ImageDraw, ImageFont
K = 1920 * 62 / 36 / 20; im = Image.open("../le-karte-T/test-000.png").convert("RGBA"); W, H = im.size; d = ImageDraw.Draw(im)
for t, x, z, g, art in json.load(open("../le-karte-T/tx.json")):
    px = int(g * K * (.92 if art == "hell" else .84)); gross, klein = ImageFont.truetype("andika-b.ttf", px), ImageFont.truetype("andika-b.ttf", int(px * .66)); teile = [(c, klein if c == "₂" else gross) for c in t] if "₂" in t else [(t, gross)]; X = W / 2 + x * K; Y = H / 2 - z * K
    X -= sum(f.getlength(c.replace("₂", "2")) for c, f in teile) / 2
    for c, f in teile: c2 = c.replace("₂", "2"); d.text((X, Y + px * (.52 if c == "₂" else .36)), c2, font=f, fill="#FFFFFF" if art == "hell" else "#072311", anchor="ls", stroke_width=0 if art == "hell" else px // 11, stroke_fill="#FFFFFF"); X += f.getlength(c2)
E = Image.open("../le-einzeln/test-000.png").convert("RGBA")                  # einzelne Kugeln für die Umwandlung (gewebe.py mit EINZELN=1)
G = Image.new("RGBA", (W + 520, H)); G.paste(im, (0, 0)); G.paste(E.crop((round(W / 2 - 2 * K) - 150, 0, round(W / 2 - 2 * K) + 150, H)), (W, 0)); G.paste(E.crop((round(W / 2 + K) - 90, 0, round(W / 2 + K) + 90, H)), (W + 320, 0)); G.save("teilchen.png")
json.dump({n: [round(W / 2 + x * K - b), round(W / 2 + x * K + b)] for n, x, b in (("co2", -4, 215), ("h2o", -1.45, 160), ("o2", .85, 175), ("zucker", 3.75, 250))} | {"kugel": [W, W + 300], "rest": [W + 320, W + 500]}, open("teilchen.json", "w"))
