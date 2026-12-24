"""Holt die Höhendaten (Terrain Tiles, AWS Open Data) nach ./t. Vorher: mkdir t; Landflächen als land.json von Natural Earth (ne_10m_land.geojson)."""
import math,sys,concurrent.futures as cf,urllib.request,os
Z=8
def xy(lon,lat): n=2**Z; return (lon+180)/360*n,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n
x0,y0=xy(132.5,42.5); x1,y1=xy(147.5,31.5); J=[(x,y) for x in range(int(x0),int(x1)+1) for y in range(int(y0),int(y1)+1)]
def h(a):
    f=f't/{a[0]}_{a[1]}.png'
    if not os.path.exists(f): d=urllib.request.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{a[0]}/{a[1]}.png',timeout=30).read(); open(f,'wb').write(d)
with cf.ThreadPoolExecutor(8) as e: list(e.map(h,J))
print(len(J),J[0],J[-1])
