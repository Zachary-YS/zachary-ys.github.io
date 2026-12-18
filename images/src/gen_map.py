"""Dot-matrix world map (equirectangular, lat 84..-58) from Natural Earth 110m land.
usage: python3 -I gen_map.py land.geojson out.svg"""
import json, math, sys

src, out = sys.argv[1], sys.argv[2]
LAT_TOP, LAT_BOT = 84.0, -58.0
S = 2.0                      # viewBox units per degree
W, H = 360 * S, (LAT_TOP - LAT_BOT) * S
STEP = 2.25                  # degrees between dots

polys = []
for f in json.load(open(src))['features']:
    g = f['geometry']
    for p in ([g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']):
        rings = [[(float(x), float(y)) for x, y in r] for r in p]
        xs = [x for r in rings for x, _ in r]; ys = [y for r in rings for _, y in r]
        polys.append((rings, (min(xs), min(ys), max(xs), max(ys))))

def inside(lon, lat, rings):
    c = False
    for r in rings:
        n = len(r)
        for i in range(n):
            x1, y1 = r[i]; x2, y2 = r[(i + 1) % n]
            if (y1 > lat) != (y2 > lat) and lon < (x2 - x1) * (lat - y1) / (y2 - y1) + x1:
                c = not c
    return c

dots, hit = set(), [0] * len(polys)
row = 0
lat = LAT_TOP - STEP / 2
while lat > LAT_BOT:
    off = (STEP / 2) if row % 2 else 0.0
    lon = -180 + STEP / 2 + off
    while lon < 180:
        for k, (rings, (a, b, c, d)) in enumerate(polys):
            if a <= lon <= c and b <= lat <= d and inside(lon, lat, rings):
                dots.add((round(lon, 3), round(lat, 3))); hit[k] += 1
                break
        lon += STEP
    lat -= STEP; row += 1

# small islands that fell between grid points (Taiwan, Sri Lanka, Hawaii, ...): one dot at their centre
for k, (rings, (a, b, c, d)) in enumerate(polys):
    if hit[k] == 0 and d <= LAT_TOP and b >= LAT_BOT and (c - a) * (d - b) > 0.6:
        dots.add((round((a + c) / 2, 3), round((b + d) / 2, 3)))

def xy(lon, lat):
    return (lon + 180) * S, (LAT_TOP - lat) * S

path = ''.join('M%.1f %.1fh0' % xy(lon, lat) for lon, lat in sorted(dots, key=lambda p: (-p[1], p[0])))
svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d">'
       '<path d="%s" fill="none" stroke="#1E4663" stroke-width="2.3" stroke-linecap="round"/></svg>\n') % (W, H, path)
open(out, 'w').write(svg)
print(len(dots), 'dots', len(svg), 'bytes', 'viewBox', W, H)
