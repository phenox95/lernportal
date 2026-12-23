"""Wind und Regen über Südasien als Mittel der Jahre 1990 bis 2019 (ERA5, Copernicus) auf das Raster der Karte bringen.
Aufruf: python3 wetter.py ZIEL.js   (24 Halbmonate; Regen in mm je Tag, Wind in m/s in 10 m Höhe)"""
import os, sys, json, base64, urllib.request, numpy as np
from concurrent.futures import ThreadPoolExecutor
from numcodecs import Blosc
from scipy.ndimage import map_coordinates, gaussian_filter
R = "https://storage.googleapis.com/weatherbench2/datasets/era5-hourly-climatology/"
FEIN, GROB = R + "1990-2019_6h_1440x721.zarr/", R + "1990-2019_6h_240x121_equiangular_with_poles_conservative.zarr/"
def hol(u, form):
    for n in range(5):
        try: return np.frombuffer(Blosc().decode(urllib.request.urlopen(u, timeout=60).read()), "<f4").reshape(form)
        except Exception as e:
            if n == 4: raise
B, H = 1600, 1665; F = B / 3700                                  # Karte: 1 Einheit = 2,3125 km, Mitte 80 Grad Ost, 20 Grad Nord
from hoehe import von
def grad(x, y): return von(x / F - 1950, 1900 - y / F, 80., 20.)    # Kartenpunkt -> Länge, Breite
def netz(n, m): return np.meshgrid((np.arange(n) + .5) * B / n, (np.arange(m) + .5) * H / m)
halb = lambda tag: min(23, int((tag + .5) / 366 * 24))
def regen():                                                     # jeder zweite Dreitagesblock, 24-Stunden-Summe um 18 Uhr UTC
    bl = list(range(0, 122, 2)); lo, la = grad(*netz(100, 104)); S = np.zeros((24, 104, 100)); N = np.zeros(24)
    def eins(b):
        a = hol(FEIN + f"total_precipitation_24hr/1.{b}.0.0", (3, 3, 721, 1440))[0]
        return b, [map_coordinates(a[i], [(90 - la) * 4, lo * 4], order=1) * 1000 for i in range(3)]
    with ThreadPoolExecutor(6) as p:
        for b, f in p.map(eins, bl):
            for i in range(3): h = halb(b * 3 + i); S[h] += f[i]; N[h] += 1
    print("Tage je Halbmonat", N); return S / N[:, None, None]
def wind(name):
    bl = range(13); lo, la = grad(*netz(25, 26)); S = np.zeros((24, 26, 25)); N = np.zeros(24)
    with ThreadPoolExecutor(6) as p: T = list(p.map(lambda b: hol(GROB + f"{name}/0.{b}.0.0", (4, 30, 240, 121)).mean(0), bl))
    T = np.concatenate(T)[:366]
    for t in range(366): S[halb(t)] += map_coordinates(T[t], [lo / 1.5, (la + 90) / 1.5], order=1); N[halb(t)] += 1
    return S / N[:, None, None]
if __name__ == "__main__":
    if not os.path.exists("wetter.npz"): np.savez("wetter.npz", r=regen(), u=wind("10m_u_component_of_wind"), v=wind("10m_v_component_of_wind"))
    r, u, v = (np.load("wetter.npz")[k] for k in "ruv")
    b64 = lambda a: base64.b64encode(np.clip(np.round(a), 0, 255).astype("u1").tobytes()).decode()
    d = dict(rb=100, rh=104, wb=25, wh=26, r=b64(np.round(np.sqrt(r / 60) * 64) * 4 - (r > 59) * 4), u=b64(u * 8 + 128), v=b64(v * 8 + 128))
    open(sys.argv[1], "w").write("/* ERA5 (Hersbach u. a. 2020), WeatherBench 2, Mittel 1990 bis 2019, 24 Halbmonate. Erzeugt mit tools/monsun-modell/wetter.py. Enthält veränderte Informationen des Copernicus Climate Change Service. */\nvar MONSUN_WETTER=" + json.dumps(d, separators=(",", ":")) + ";\n")
    print("Regen max", r.max(), "Wind max", np.hypot(u, v).max())
