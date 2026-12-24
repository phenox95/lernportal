"""Zwei Ausschnitte aus H01 (menschliche Hirnrinde, Harvard und Google, CC BY 4.0): e1.png Synapse, e4.png Nervenfasern. Braucht cloud-volume."""
import cloudvolume, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter


def bild(name, mip, x, y, z, w, h, glatt, zoom):
    v = cloudvolume.CloudVolume("https://storage.googleapis.com/h01-release/data/20210601/4nm_raw", mip=mip, use_https=True, progress=False, fill_missing=True, bounded=False)
    a = np.asarray(v[x - w // 2:x - w // 2 + w, y - h // 2:y - h // 2 + h, z:z + 1])[..., 0, 0].T
    a = gaussian_filter(a.astype(float), glatt); lo, hi = np.percentile(a, [.5, 99.5])
    Image.fromarray((np.clip((a - lo) / (hi - lo), 0, 1) * 255).astype("uint8")).resize((int(w * zoom), int(h * zoom)), 3).save(name)


bild("e1.png", 0, 442964, 347970, 2886, 560, 420, 1.3, 1.7)
bild("e4.png", 1, 105560, 278640, 1300, 1000, 700, 1.1, .95)
