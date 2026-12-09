"""Apply the DEA re-basing of the hub data (derived.json) to base/data. Originals are in the backup folder."""
import json, re, sys

ROOT, DER = sys.argv[1], sys.argv[2]
D = ROOT + '/base/data'
B = D + '/_backup_pre_hub_DEA_20261208'
d = json.load(open(DER))
new = d['new']
TAG = '* DEA re-basing of hub data, 2026-12-08 (see docs/hub-dea-update)'

# ---- 1. GDATA: replace fields in place, keeping column positions ----
L = open(B + '/OFFSHOREGRID_GDATA.inc').read().split('\n')
hdr = next(l for l in L if 'GDINVCOST0' in l and 'GDTYPE' in l)
pos = {m.group(): m.start() for m in re.finditer(r'\S+', hdr)}
def put(line, col, val):
    s = pos[col]
    m = re.compile(r'\S+').match(line, s)
    assert m, (col, line[:60])
    end = m.end()
    nxt = re.compile(r'\S').search(line, end)
    room = (nxt.start() - 1 if nxt else len(line) + 40) - s
    txt = repr(float(val)) if not float(val).is_integer() else str(int(val))
    txt = txt[:room]
    return line[:s] + txt.ljust(end - s) + line[max(end, s + len(txt)):]
n = 0
for i, l in enumerate(L):
    m = re.match(r'(GNR_(?:WT_WIND_OFF_HUB|OFF_HUB)\S*)', l)
    if m and m.group(1) in new:
        v = new[m.group(1)]
        for col, key in (('GDINVCOST0', 'inv'), ('GDOMFCOST0', 'omf'), ('GDOMVCOST0', 'omv'), ('GDLIFETIME', 'life')):
            l = put(l, col, v[key])
        L[i] = l; n += 1
L.insert(1, TAG + ': hub-connected wind and hub platform rows re-based on DEA (offshore wind DC sheet Aug 2026, Energy Transport v0008), EUR2012 (EUR2020 x 0.924 = 0.944 EU HICP 2016/2020 / 1.022 EU HICP 2016/2012; the radial rows get the same / 1.022 in GDATA_renewable.inc).')
open(D + '/OFFSHOREGRID_GDATA.inc', 'w', newline='').write('\n'.join(L))
print('GDATA rows changed:', n)

# ---- 2. ANNUITYCG: 30 years for every changed technology ----
A30 = d['params']['A30']
txt = open(B + '/OFFSHOREGRID_ANNUITYCG.inc').read()
cnt = 0
def rep(m):
    global cnt
    if m.group(1) in new:
        cnt += 1
        return f"ANNUITYCG(CCC,'{m.group(1)}')={A30:.12f};"
    return m.group(0)
txt = re.sub(r"ANNUITYCG\(CCC,'([^']+)'\)=([0-9.]+);", rep, txt)
open(D + '/OFFSHOREGRID_ANNUITYCG.inc', 'w', newline='').write(TAG + ': lifetime 30 years for hub wind and hub platform.\n' + txt)
print('ANNUITYCG entries set:', cnt)

# ---- 3. GINVCOST_ES: scale the hub platform steps by new/old cost ----
txt = open(B + '/OFFSHOREGRID_GINVCOST_ES.inc').read()
old = d['old']
def rep2(m):
    g, x, v = m.group(1), m.group(3), float(m.group(4))
    f = new[g]['inv'] / old[g]['inv']
    return f"{m.group(1)}{m.group(2)}{x} {v * f!r}"
txt, k = re.subn(r'(GNR_OFF_HUB_2GW_Y-\d{4})(\s+\.\s+)(XES\d)\s+([0-9.]+)', rep2, txt)
open(D + '/OFFSHOREGRID_GINVCOST_ES.inc', 'w', newline='').write(TAG + ': platform steps scaled by new/old base cost (shape kept).\n' + txt)
print('GINVCOST_ES entries scaled:', k)

# ---- 4. XINVCOST: override block for all hub lines ----
yf = "(1 - (1 - 1/1.2)*min(max(Y.VAL - 2030, 0), 20)/20)"
out = ['', TAG,
       '* Hub lines (Baltic and North Sea): cost = (DC onshore converter, hub-shore only + DC offshore cable x length) x 0.924,',
       '* DEA Energy Transport v0008 Tables 5 and 7 (2030: 0.32 MEUR/MW, 3.22 kEUR/MW/km, EUR2020); x 0.924 gives EUR2012 (EU HICP 0.944 / 1.022), as the radial rows.',
       '* Length = 2022 loss / 0.00003 per km (the 2022 rule: 3 % per 1000 km). Year rule as DEA: flat to 2030, then linear to 1/1.2 in 2050.',
       '* Lines switched off above stay off ($ condition). Shore-to-shore lines are not changed.']
seen = set()
for l in d['lines']:
    k = (l['a'], l['b'])
    if k in seen:
        continue
    seen.add(k)
    out.append(f"XINVCOST(Y,'{l['a']}','{l['b']}')$XINVCOST(Y,'{l['a']}','{l['b']}')={l['new']:.1f}*{yf};")
txt = open(B + '/OFFSHOREGRID_XINVCOST.inc').read().rstrip('\n')
open(D + '/OFFSHOREGRID_XINVCOST.inc', 'w', newline='').write(txt + '\n' + '\n'.join(out) + '\n')
print('XINVCOST overrides:', len(seen))

# ---- 5. XLOSS: hub-shore lines + one converter (1 %) ----
out = ['', TAG,
       '* Hub-to-shore lines: 2022 cable loss (3 % per 1000 km) + 1 % for the onshore DC converter (DEA Energy Transport v0008, Table 1: 1-2 % per end).',
       '* The offshore converter loss for wind is in the hub profiles (5 % electrical and other losses). Hub-to-hub lines are not changed.']
for a, b, v in d['loss_new']:
    out.append(f"XLOSS('{a}','{b}')={v!r};")
txt = open(B + '/OFFSHOREGRID_XLOSS.inc').read().rstrip('\n')
open(D + '/OFFSHOREGRID_XLOSS.inc', 'w', newline='').write(txt + '\n' + '\n'.join(out) + '\n')
print('XLOSS overrides:', len(d['loss_new']))
