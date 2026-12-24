"""Landbedeckung von Berlin aus ESA WorldCover 10 m (2021, v200, CC BY 4.0).
Liest nur das Fenster um Berlin aus dem Kachel-GeoTIFF im S3-Speicher und
schreibt ein kleines Raster fuer die Seite.
python3 karte.py ZIEL.json
"""
import sys, json, numpy as np, rasterio
from rasterio.windows import from_bounds

U = ('https://esa-worldcover.s3.amazonaws.com/v200/2021/map/'
     'ESA_WorldCover_10m_2021_v200_N51E012_Map.tif')
# Berlin: etwa 13.09 bis 13.76 Ost, 52.34 bis 52.68 Nord
W, S, E, N = 13.088, 52.338, 13.761, 52.676
ZELLE = 180                                     # Breite des Rasters fuer die Seite

with rasterio.open('/vsicurl/' + U if False else U) as q:
    fen = from_bounds(W, S, E, N, q.transform)
    a = q.read(1, window=fen, out_shape=(ZELLE * 3 // 5, ZELLE), resampling=rasterio.enums.Resampling.mode)
print('Fenster', a.shape, 'Klassen', np.unique(a))
# WorldCover-Klassen -> fuenf Gruppen fuer die Schule
GRUPPE = {10: 1, 20: 1, 30: 2, 40: 2, 50: 3, 60: 4, 70: 4, 80: 5, 90: 1, 95: 1, 100: 2}
# 1 Baeume/Gruen hoch, 2 Gras/Acker, 3 bebaut, 4 offener Boden, 5 Wasser
g = np.vectorize(lambda v: GRUPPE.get(int(v), 2))(a).astype('u1')
teil = {int(k): int((g == k).sum()) for k in np.unique(g)}
print('Anteile', {k: round(v / g.size * 100, 1) for k, v in teil.items()})
json.dump({'b': int(g.shape[1]), 'h': int(g.shape[0]),
           'rand': [W, S, E, N],
           'quelle': 'ESA WorldCover 10 m, 2021, v200 (CC BY 4.0)',
           'd': ''.join(str(int(v)) for v in g.ravel())},
          open(sys.argv[1], 'w'), separators=(',', ':'))
print('gespeichert:', sys.argv[1])
