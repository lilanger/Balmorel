"""Map of the Danish offshore hubs with full-load hours (RG1, RG2), as SVG. Pure stdlib.

Usage: python -I make_map.py <repo>/base/auxils/plotting_tool/input/geo_files <out.svg>
The PNG in docs/hub-dea-update was rendered from the SVG with headless Edge (--screenshot, window 1000x835).
Full-load hours are typed in from OFFSHOREGRID_WNDFLH.inc and WNDFLH.inc."""
import json, math, sys, csv, os

GEO = sys.argv[1]          # base/auxils/plotting_tool/input/geo_files
OUT = sys.argv[2]          # output .svg

LON0, LON1, LAT0, LAT1 = 6.6, 16.4, 53.75, 58.0
W = 1000
KX = math.cos(math.radians(56.0))
SCALE = W / ((LON1 - LON0) * KX)
H = int((LAT1 - LAT0) * SCALE)

def xy(lon, lat):
    return ((lon - LON0) * KX * SCALE, (LAT1 - lat) * SCALE)

def rings(geom):
    if geom['type'] == 'Polygon':
        yield from geom['coordinates']
    elif geom['type'] == 'MultiPolygon':
        for poly in geom['coordinates']:
            yield from poly

def path(fname):
    with open(os.path.join(GEO, 'geojson_files', fname), encoding='utf-8') as f:
        gj = json.load(f)
    feats = gj['features'] if gj.get('type') == 'FeatureCollection' else [gj]
    d = []
    for ft in feats:
        g = ft.get('geometry', ft)
        for r in rings(g):
            pts = [xy(*p[:2]) for p in r]
            d.append('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + ' Z')
    return ' '.join(d)

coords = {}
with open(os.path.join(GEO, 'coordinates_RRR.csv'), encoding='utf-8') as f:
    for row in csv.reader(f):
        try:
            coords[row[2]] = (float(row[1]), float(row[0]))
        except (ValueError, IndexError):
            pass

SURF, LAND, LAND_DK, EDGE = '#ffffff', '#efefef', '#dcdcdc', '#b5b5b5'
TXT, TXT2, HUB, OTHER = '#191919', '#666666', '#257de0', '#9c9c9c'

out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H + 60}" '
       f'viewBox="0 0 {W} {H + 60}" font-family="Arial, Helvetica, sans-serif">',
       f'<rect width="100%" height="100%" fill="{SURF}"/>',
       f'<g transform="translate(0,48)">',
       f'<rect width="{W}" height="{H}" fill="#f7fafd"/>']

for reg in ['NO2', 'SE3', 'SE4', 'DE4-N', 'DE4-E', 'DE4-W', 'PL', 'NL']:
    out.append(f'<path d="{path(reg + ".geojson")}" fill="{LAND}" stroke="{EDGE}" stroke-width="0.8"/>')
for reg in ['DK1', 'DK2']:
    out.append(f'<path d="{path(reg + ".geojson")}" fill="{LAND_DK}" stroke="#8c8c8c" stroke-width="1"/>')

# region labels
for reg, (lon, lat) in {'DK1': (9.2, 56.2), 'DK2': (11.75, 55.45), 'SE4': (13.9, 56.1),
                        'DE4-N': (9.6, 54.3), 'DE4-E': (12.9, 54.05)}.items():
    x, y = xy(lon, lat)
    out.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="15" font-weight="bold" fill="{TXT2}" text-anchor="middle">{reg}</text>')

# other hubs (grey, small, no FLH)
for name in ['DE_hub_1', '31_DE_OFF_2_Hub_SylWin', '31_DE_OFF_2_Hub_HelWin']:
    if name in coords:
        x, y = xy(*coords[name])
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{OTHER}" stroke="{SURF}" stroke-width="2"/>')
        short = name.replace('31_DE_OFF_2_Hub_', 'DE North Sea ')
        anc, ddx = ('end', -9) if name == 'DE_hub_1' else ('start', 9)
        out.append(f'<text x="{x + ddx:.0f}" y="{y + 5:.0f}" font-size="13" fill="{TXT2}" text-anchor="{anc}">{short}</text>')

# Danish hubs, with RG1 / RG2 full-load hours (OFFSHOREGRID_WNDFLH.inc)
hubs = {
    'DK_hub_1': ('DK_hub_1', '4,390 h RG1 · 3,502 h RG2', 'start', 12, -22),
    'DK_hub_2': ('DK_hub_2 (Bornholm)', '4,527 h RG1 · 3,679 h RG2', 'start', 10, 24),
    'DK_hub_3': ('DK_hub_3 (Kattegat)', '4,480 h RG1 · 3,616 h RG2', 'start', 12, -4),
    'DK_w_OFF_2_Hub_DK_hub': ('DK North Sea hub', '4,830 h RG1 · 4,674 h RG2', 'start', 12, -4),
}
for name, (label, flh, anchor, dx, dy) in hubs.items():
    x, y = xy(*coords[name])
    out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="{HUB}" stroke="{SURF}" stroke-width="2"/>')
    out.append(f'<text x="{x + dx:.0f}" y="{y + dy:.0f}" font-size="15" font-weight="bold" fill="{TXT}" text-anchor="{anchor}">{label}</text>')
    out.append(f'<text x="{x + dx:.0f}" y="{y + dy + 18:.0f}" font-size="13" fill="{TXT}" text-anchor="{anchor}">{flh}</text>')

# radial: no location in the model, shown in a note box
bx, by = W - 330, H - 92
out.append(f'<rect x="{bx}" y="{by}" width="316" height="78" fill="{SURF}" stroke="{EDGE}" rx="4"/>')
for i, t in enumerate(['Radial offshore SP316 (no site in the model,', 'areas inside the onshore regions)',
                       'DK1: 5,103 h RG1 · 4,652 h RG2', 'DK2: 4,393 h RG1 · 4,432 h RG2']):
    out.append(f'<text x="{bx + 12}" y="{by + 20 + i * 17}" font-size="13" fill="{TXT if i > 1 else TXT2}">{t}</text>')
out.append('</g>')
out.append(f'<text x="16" y="24" font-size="18" font-weight="bold" fill="{TXT}">Danish offshore hubs in Balmorel Balthub, full-load hours</text>')
out.append(f'<text x="16" y="42" font-size="13" fill="{TXT2}">Hub positions: coordinates_RRR.csv. Hours: OFFSHOREGRID_WNDFLH.inc (hubs) and WNDFLH.inc (radial SP316). Grey: other hubs, for orientation.</text>')
out.append('</svg>')

with open(OUT, 'w', encoding='utf-8') as f:
    f.write('\n'.join(out))
print(OUT, W, H + 60)
