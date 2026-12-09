"""Move hub hydrogen pipelines to the offshoregrid add-on and cost all of them with the
Kountouris et al. (2024) rule: EHB new-pipe cost x onshore/offshore length of the straight
line between region centres.

Reads the backup copies (so it can be re-run), writes new data files into base/data.
"""
import sys, re, csv, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gmstable import blocks, parse_lines
from geo import split, co

REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
DATA = REPO + "/base/data"
BK = DATA + "/_backup_pre_h2_offshore_20261209"
# Baltic hub pipeline pairs: HYDROGEN_XH2INVCOST.inc of the Balmorel_data branch Balthub_data (sibling repository)
DATA_REPO = os.environ.get('BALMOREL_DATA', os.path.join(REPO, '..', 'Balmorel_data'))
OUT = os.path.join(HERE, 'out')          # staging folder: review, then copy the .inc files to base/data
os.makedirs(OUT, exist_ok=True)

# EHB new-pipeline costs (EUR/MW/km), Kountouris et al. 2024, Suppl. Table 1
EHB = {'2030': (536.17, 902.13), '2035': (399.63, 676.45), '2040': (263.08, 450.77)}
# The EHB reports state no price year. Their unit costs are unchanged since the July 2020 report, so they are read
# as EUR2020 and converted to the model's EUR2012 with EU HICP: 0.944 (2016/2020) / 1.022 (2016/2012, OMONEY.inc).
CUR = 0.924
LOSS_PER_KM = 0.000022           # 0.0022 %/km, Kountouris et al. 2024 Suppl. Method 5
HUBS = set(co.index[co['Type'] == 'hub'])
def is_hub(r): return r in HUBS

# ---------------------------------------------------------------- read inputs
inv_txt = open(BK + '/HYDROGEN_XH2INVCOST.inc').read()
inv_lines = inv_txt.splitlines()
B = list(blocks(inv_txt))
ns = {(a, b): v for (y, a, b), v in parse_lines(B[0][2], True).items() if y == '2016'}
ik = parse_lines(B[1][2], True)
ik_pairs = {(a, b) for (y, a, b) in ik if y in ('2025', '2030', '2035', '2040')}

import subprocess
bh_txt = subprocess.run(['git', '-C', DATA_REPO, 'show', 'origin/Balthub_data:HYDROGEN_XH2INVCOST.inc'],
                        capture_output=True, text=True, check=True).stdout
bh = {}
for s, e, body in blocks(bh_txt):
    d = parse_lines(body, True)
    if any('hub_' in a + b for (y, a, b) in d):
        bh.update({(a, b): v for (y, a, b), v in d.items() if y == '2016'})

old = {}
old.update(ns); old.update(bh)
pairs = {tuple(sorted(k)) for k in old if k[0] != k[1]}
hub_pairs = sorted(p for p in pairs if is_hub(p[0]) or is_hub(p[1]))
# onshore corridors: onshore-onshore pairs of the former 2016 tables (North Sea table of the current file and the
# Baltic matrix of Balthub_data) that Kountouris' year tables lack
on_pairs = sorted({tuple(sorted(k)) for k in old if k[0] != k[1]
                   and not (is_hub(k[0]) or is_hub(k[1]))
                   and k not in ik_pairs and k[::-1] not in ik_pairs})
on_src = {p: ('North Sea table' if (p in ns or p[::-1] in ns) else 'Balthub_data Baltic table') for p in on_pairs}
print('hub pairs', len(hub_pairs), ' onshore corridors missing in IK tables', on_pairs)

# Corridors that replicate pipelines through neighbouring regions are left out (decided Dec 2026): the straight line
# crosses the land of other regions (> 5 km), and the network already links the two ends through regions whose land
# lies within 100 km of the line. Network = Kountouris' pairs plus the corridors that cross no third region.
from geo import crossed, near
import networkx as nx
X = {p: crossed(*p) for p in on_pairs}
G = nx.Graph(); G.add_edges_from({tuple(sorted(k)) for k in ik_pairs}); G.add_edges_from(p for p in on_pairs if not X[p])
dropped = {}
for p in on_pairs:
    if X[p]:
        sub = G.subgraph(set(p) | X[p] | near(*p))
        if p[0] in sub and p[1] in sub and nx.has_path(sub, *p):
            dropped[p] = min(nx.all_shortest_paths(sub, *p))   # deterministic among equally short paths
for p, path in sorted(dropped.items()):
    print('dropped', '-'.join(p), ' replicates', '-'.join(path))
with open(OUT + '/h2_corridors_dropped.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['a', 'b', 'source', 'crosses_land_of', 'replicates_path'])
    for p, path in sorted(dropped.items()):
        w.writerow([p[0], p[1], on_src[p], ' '.join(sorted(X[p])), '-'.join(path)])
for p in on_pairs:
    if X[p] and p not in dropped:
        print('kept although crossing', sorted(X[p]), ':', '-'.join(p))

# ---------------------------------------------------------------- geometry
rows = []
for a, b in hub_pairs + on_pairs:
    km, sh = split(a, b)
    on = round(km * sh, 1); off = round(km - on, 1)
    c = {y: CUR * (on * EHB[y][0] + off * EHB[y][1]) for y in EHB}
    if (a, b) in dropped:
        continue
    rows.append(dict(a=a, b=b, kind='hub' if (is_hub(a) or is_hub(b)) else 'onshore corridor',
                     source=('North Sea table' if ((a, b) in ns or (b, a) in ns) else 'Balthub_data Baltic table'),
                     km=round(km, 1), on_km=on, off_km=off,
                     cost2030=round(c['2030']), cost2035=round(c['2035']), cost2040=round(c['2040']),
                     old2016=round(old.get((a, b), old.get((b, a), 0))),
                     loss=round(LOSS_PER_KM * (on + off), 6)))
with open(OUT + '/h2_pipelines.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def km_list(name, rs):
    L = [f"PARAMETER {name}(IRRRE,IRRRI,*) 'Pipeline length onshore (ON) and offshore (OFF) along the straight line between region centres (km)'", '/']
    for r in rs:
        for x, y in ((r['a'], r['b']), (r['b'], r['a'])):
            L.append(f"'{x}'.'{y}'.ON  {r['on_km']}")
            L.append(f"'{x}'.'{y}'.OFF {r['off_km']}")
    L.append('/;')
    return L

RULE_NOTE = [
    "* Pipeline cost rule after Kountouris et al. (2024), Nat Commun 15:5517, Suppl. Method 5 and Suppl. Table 1:",
    "*   cost (EUR/MW) = onshore km x EHB onshore-new cost + offshore km x EHB offshore-new cost (EUR/MW/km);",
    "*   loss = 0.0022 %/km x total km. EHB costs are read as EUR2020 and converted to EUR2012 (HYDROGEN_EHBCUR).",
    "*   Length = great-circle distance between region centres (base/auxils/plotting_tool/input/geo_files/coordinates_RRR.csv),",
    "*   split onshore/offshore with the onshore region polygons (geo_files/geojson_files). Generated by",
    "*   docs/h2-pipelines/scripts/build.py; values per pair in docs/h2-pipelines/h2_pipelines.csv.",
]

# ---------------------------------------------------------------- HYDROGEN_XH2INVCOST.inc
def find(lines, pat, start=0):
    for i in range(start, len(lines)):
        if re.search(pat, lines[i]): return i
    raise ValueError(pat)
i_rec = find(inv_lines, r'^\*IK recall offshoregrid')
i_lab = find(inv_lines, r'^\$LABEL NO_OFFSHOREGRID\s*$')
i_map = find(inv_lines, r"^XH2INVCOST\(YYY,IRE,IRI\)\$\(YYY.VAL LE 2050")
i_z0 = find(inv_lines, r'^\$ifi not %OFFSHOREGRID%==yes \$goto NO_OFFSHOREGRID2')
i_z1 = find(inv_lines, r'^\$LABEL NO_OFFSHOREGRID2')
zeroing = [l.rstrip() for l in inv_lines[i_z0 + 1:i_z1]]

new = inv_lines[:i_rec]
new += ["* Pipelines to and between offshore hubs are defined in OFFSHOREGRID_XH2INVCOST.inc (offshoregrid add-on, via the hook",
        "* base/addons/_hooks/xh2additions.inc). Until Dec 2026 they sat here in a 2016-only table that no longer reached the model years."]
new += inv_lines[i_lab + 1:i_map + 1]
new += ["",
        "* Dec 2026: the year tables above are EHB costs (Kountouris et al. 2024). The EHB reports state no price year; their",
        "* unit costs are unchanged since the July 2020 report, so they are read as EUR2020 and converted to the model's EUR2012",
        "* with EU HICP: 0.944 (2016/2020) / 1.022 (2016/2012, as in OMONEY.inc). Applies to the year tables and HYDROGEN_EHBCOST.",
        f"SCALAR HYDROGEN_EHBCUR 'EUR2020 to EUR2012' /{CUR}/;",
        "XH2INVCOST(YYY,IRRRE,IRRRI) = HYDROGEN_EHBCUR*XH2INVCOST(YYY,IRRRE,IRRRI);",
        "*----------------------------------------------------------------------------------------------",
        "* Dec 2026: onshore corridors that were only in the former 2016 offshoregrid tables (North Sea: this file; Baltic:",
        "* Balmorel_data branch Balthub_data) and are missing in the year tables above. All counted as new pipe.",
        *RULE_NOTE,
        "PARAMETER HYDROGEN_EHBCOST(YYY,*) 'EHB new-pipeline cost (EUR2012/MW/km) for onshore (ON) and offshore (OFF) length';",
        "HYDROGEN_EHBCOST(YYY,'ON') $(YYY.VAL GT 2016 AND YYY.VAL LE 2034)=HYDROGEN_EHBCUR*536.17;",
        "HYDROGEN_EHBCOST(YYY,'OFF')$(YYY.VAL GT 2016 AND YYY.VAL LE 2034)=HYDROGEN_EHBCUR*902.13;",
        "HYDROGEN_EHBCOST(YYY,'ON') $(YYY.VAL GE 2035 AND YYY.VAL LE 2039)=HYDROGEN_EHBCUR*399.63;",
        "HYDROGEN_EHBCOST(YYY,'OFF')$(YYY.VAL GE 2035 AND YYY.VAL LE 2039)=HYDROGEN_EHBCUR*676.45;",
        "HYDROGEN_EHBCOST(YYY,'ON') $(YYY.VAL GE 2040 AND YYY.VAL LE 2050)=HYDROGEN_EHBCUR*263.08;",
        "HYDROGEN_EHBCOST(YYY,'OFF')$(YYY.VAL GE 2040 AND YYY.VAL LE 2050)=HYDROGEN_EHBCUR*450.77;",
        *km_list('HYDROGEN_XH2KM', [r for r in rows if r['kind'] != 'hub']),
        "XH2INVCOST(YYY,IRRRE,IRRRI)$(HYDROGEN_XH2KM(IRRRE,IRRRI,'ON')+HYDROGEN_XH2KM(IRRRE,IRRRI,'OFF'))",
        "   = HYDROGEN_XH2KM(IRRRE,IRRRI,'ON')*HYDROGEN_EHBCOST(YYY,'ON') + HYDROGEN_XH2KM(IRRRE,IRRRI,'OFF')*HYDROGEN_EHBCOST(YYY,'OFF');",
        ""]
new += inv_lines[i_map + 1:i_z0]
new += ["* The reduced set of North Sea hub options moved to OFFSHOREGRID_XH2INVCOST.inc"]
new += inv_lines[i_z1 + 1:]
# The old unit note describes the former DEA-based 2016 data (400 EUR2015/MW/km), not Kountouris' EHB-based year tables
OLD_UNIT = '*EUR2015 per km per MW 400 Source DEA'
assert sum(l.strip() == OLD_UNIT for l in new) == 2
new = [("*EUR/MW: length x EHB cost per MW and km (Kountouris et al. 2024); EUR2020, converted to EUR2012 below (HYDROGEN_EHBCUR)"
        if l.strip() == OLD_UNIT else l) for l in new]
open(OUT + '/HYDROGEN_XH2INVCOST.inc', 'w', newline='\n').write('\n'.join(l.rstrip() for l in new) + '\n')

# ---------------------------------------------------------------- HYDROGEN_XH2LOSS.inc
loss_lines = open(BK + '/HYDROGEN_XH2LOSS.inc').read().splitlines()
j0 = find(loss_lines, r'^\$ifi not %OFFSHOREGRID%==yes \$goto NO_OFFSHOREGRID')
j1 = find(loss_lines, r'^\$LABEL NO_OFFSHOREGRID')
LB = list(blocks('\n'.join(loss_lines)))
lossA = parse_lines(LB[0][2], False)
lossB = {}
for s, e, body in LB[1:]:
    lossB.update(parse_lines(body, False))
# onshore-onshore losses that only existed in the removed offshore section
orphan = {k: v for k, v in lossB.items() if not (is_hub(k[0]) or is_hub(k[1])) and k not in lossA}
corr = {(r['a'], r['b']) for r in rows if r['kind'] != 'hub'} | {(r['b'], r['a']) for r in rows if r['kind'] != 'hub'}
orphan_keep = {k: v for k, v in orphan.items() if k not in corr and k[0] != k[1] and k in ik_pairs}
print('onshore losses only in the offshore section:', len(orphan), ' kept explicitly:', sorted(orphan_keep))
newL = loss_lines[:j0]
newL += ["* Losses of pipelines to and between offshore hubs are defined in OFFSHOREGRID_XH2LOSS.inc (offshoregrid add-on)."]
newL += loss_lines[j1 + 1:]
newL += ["",
         "* Dec 2026: losses of the corridors added in HYDROGEN_XH2INVCOST.inc (same length data, 0.0022 %/km)",
         "XH2LOSS(IRRRE,IRRRI)$(HYDROGEN_XH2KM(IRRRE,IRRRI,'ON')+HYDROGEN_XH2KM(IRRRE,IRRRI,'OFF'))",
         "   = 0.000022*(HYDROGEN_XH2KM(IRRRE,IRRRI,'ON')+HYDROGEN_XH2KM(IRRRE,IRRRI,'OFF'));"]
if orphan_keep:
    newL += ["* Onshore losses that were only given in the former offshoregrid section"]
    newL += [f"XH2LOSS('{a}','{b}')={v};" for (a, b), v in sorted(orphan_keep.items())]
open(OUT + '/HYDROGEN_XH2LOSS.inc', 'w', newline='\n').write('\n'.join(l.rstrip() for l in newL) + '\n')

# ---------------------------------------------------------------- economies-of-scale files: move hub lines
hubpat = re.compile('|'.join(re.escape(h) for h in sorted(HUBS, key=len, reverse=True)))
for src, dst, what in (('HYDROGEN_XH2INVCOST_ES.inc', 'OFFSHOREGRID_XH2INVCOST_ES.inc', 'XH2INVCOST_ES'),
                       ('HYDROGEN_XH2KN_ES.inc', 'OFFSHOREGRID_XH2KN_ES.inc', 'XH2KN_ES')):
    L = open(BK + '/' + src).read().splitlines()
    keep = [l.rstrip() for l in L if not hubpat.search(l)]
    moved = [l.rstrip() for l in L if hubpat.search(l)]
    keep.insert(1, f"* {what} entries of pipelines to and between offshore hubs are in {dst} (offshoregrid add-on).")
    keep.insert(2, "* !!! NOT UPDATED: 2022 values (DEA 400 EUR2015/MW/km basis, Gea-Bermudez et al. 2023 Table 2); they do not follow")
    keep.insert(3, "* the EHB year tables of HYDROGEN_XH2INVCOST.inc. Re-base before switching on ES_H2TRANS. !!!")
    open(OUT + '/' + src, 'w', newline='\n').write('\n'.join(keep) + '\n')
    hdr = [f"* {what} for hydrogen pipelines to and between offshore hubs (offshoregrid add-on).",
           f"* Moved unchanged from {src} in Dec 2026. Only used with ES_H2TRANS=yes (off by default).",
           "* !!! NOT UPDATED: these are the 2022 values (Gea-Bermudez et al. 2023, Energy Policy 174:113382, Table 2). !!!",
           "*   XH2KN_ES: size steps 0 (EPS), 250, 500, 1000, 6000, 50000 MW.",
           "*   XH2INVCOST_ES: total cost (EUR) of a pipe of that size = old 2016 cost (DEA 400 EUR2015/MW/km x length)",
           "*   x size x scale factor 4.0 / 1.75 / 1.0 / 0.5 / 0.5; the same in every year.",
           "*   They do NOT follow the EHB cost rule of OFFSHOREGRID_XH2INVCOST.inc (about 2.1x higher in 2030, similar",
           "*   from 2040), nor the new lengths. Re-base before switching on ES_H2TRANS. The onshore entries in",
           "*   HYDROGEN_XH2INVCOST_ES.inc have the same 2022 basis (not updated by Kountouris et al. 2024 either).",
           "$onmulti"]
    open(OUT + '/' + dst, 'w', newline='\n').write('\n'.join(hdr + moved + ['$offmulti']) + '\n')
    print(src, 'kept', len(keep), 'moved', len(moved))

# ---------------------------------------------------------------- OFFSHOREGRID_XH2INVCOST.inc / _XH2LOSS.inc
hub_rows = [r for r in rows if r['kind'] == 'hub']
O = ["* Investment cost of hydrogen pipelines to and between offshore hubs (offshoregrid add-on, EUR/MW).",
     "* Included through base/addons/_hooks/xh2additions.inc after the hydrogen add-on's own pipeline data.",
     "* Pairs: North Sea hubs from the former 2016 table in HYDROGEN_XH2INVCOST.inc, Baltic hubs from Balmorel_data branch",
     "* Balthub_data (data of Bramstoft et al. 2026). All pipe length counted as new pipe; HYDROGEN_EHBCOST is set in",
     "* HYDROGEN_XH2INVCOST.inc.",
     *RULE_NOTE,
     "$if not declared HYDROGEN_EHBCOST $abort 'OFFSHOREGRID_XH2INVCOST.inc needs HYDROGEN_EHBCOST, set in HYDROGEN_XH2INVCOST.inc'",
     *km_list('OFFSHOREGRID_XH2KM', hub_rows),
     "XH2INVCOST(YYY,IRRRE,IRRRI)$(OFFSHOREGRID_XH2KM(IRRRE,IRRRI,'ON')+OFFSHOREGRID_XH2KM(IRRRE,IRRRI,'OFF'))",
     "   = OFFSHOREGRID_XH2KM(IRRRE,IRRRI,'ON')*HYDROGEN_EHBCOST(YYY,'ON') + OFFSHOREGRID_XH2KM(IRRRE,IRRRI,'OFF')*HYDROGEN_EHBCOST(YYY,'OFF');",
     "",
     "* Reducing number of options to a few (moved from HYDROGEN_XH2INVCOST.inc)",
     *[l for l in zeroing if l.strip() and not l.lstrip().startswith('*')]]
open(OUT + '/OFFSHOREGRID_XH2INVCOST.inc', 'w', newline='\n').write('\n'.join(O) + '\n')
open(OUT + '/OFFSHOREGRID_XH2LOSS.inc', 'w', newline='\n').write('\n'.join([
    "* Loss of hydrogen pipelines to and between offshore hubs (offshoregrid add-on), 0.0022 %/km x length,",
    "* Kountouris et al. (2024) Suppl. Method 5. Lengths in OFFSHOREGRID_XH2KM (OFFSHOREGRID_XH2INVCOST.inc).",
    "XH2LOSS(IRRRE,IRRRI)$(OFFSHOREGRID_XH2KM(IRRRE,IRRRI,'ON')+OFFSHOREGRID_XH2KM(IRRRE,IRRRI,'OFF'))",
    "   = 0.000022*(OFFSHOREGRID_XH2KM(IRRRE,IRRRI,'ON')+OFFSHOREGRID_XH2KM(IRRRE,IRRRI,'OFF'));"]) + '\n')
print('written to', OUT)
