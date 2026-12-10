"""Re-base Balthub hub data on the DEA catalogue (offshore wind DC sheet + Energy Transport v0008).

Usage: python -I compute.py <repo_root> <out_json>
Reads the 2022 hub data from base/data (or the backup copy), writes derived values to JSON.
"""
import csv, json, math, re, sys

ROOT, OUT = sys.argv[1], sys.argv[2]
D = ROOT + '/base/data/_backup_pre_hub_DEA_20261208'   # always derive from the 2022 originals
TO12 = 1 / 1.022    # EUR2016 -> EUR2012: EU HICP 2016/2012, as in OMONEY.inc (the model reads every input as EUR2012)
CUR = 0.9439 * TO12  # EUR2020 -> EUR2012 (0.924): EU HICP 2016/2020 (Theo's factor for the radial data) / 2016/2012.
#                      Theo's radial rows (GDATA_renewable.inc, EUR2016) get the same / 1.022 in that file.

# ---------------- DEA inputs (EUR2020) ----------------
# Offshore wind, data sheet Aug 2026, '21 Far shore Wind DC Fixed' (40 m, 175 km) and AC Fixed (30 m)
DC = {  # project development, turbines, foundation (40 m), array cables
    2030: dict(pd=0.16835206001619485, tur=0.9306086579232158, fnd=0.44807083529636316, arr=0.04208801500404871,
               sub=1.0591350397175638, exp=0.5736981465136805, tot=3.221952754471067),
    2040: dict(pd=0.16385985933636796, tur=0.8081844092939825, fnd=0.38912582669710266, arr=0.04096496483409199,
               sub=0.970048914881507, exp=0.5255930224271297, tot=2.897776997470182),
    2050: dict(pd=0.16158975444542134, tur=0.7514723976741057, fnd=0.36182004332456935, arr=0.040397438611355335,
               sub=0.8908612483605677, exp=0.4774878983405788, tot=2.683628780756598),
}
AC_FND = {2030: 0.4136038479658737, 2040: 0.3591930707973256, 2050: 0.33398773229960255}  # 30 m
AC_TOT = {2030: 2.3931344873524045, 2040: 2.1405660919676865, 2050: 1.9856929919992503}
ONS_TOT = {2030: 1.08 / 0.944, 2040: 1.05 / 0.944, 2050: 1.03 / 0.944}  # only for the consistency table
# Energy Transport v0008 (Feb 2025), Table 7 and Table 5, EUR2020
CONV_OFF = {2030: 0.75, 2040: 0.69, 2050: 0.63}    # DC offshore substation with converter, incl. platform, MEUR/MW
CONV_ON = {2030: 0.32, 2040: 0.29, 2050: 0.27}     # DC onshore substation with converter, MEUR/MW
DC_CABLE = 3.22e-3                                # MEUR/MW/km, DC offshore cable 2030 (1500-2000 MW)
AC_CABLE = {2030: 4.51e-3, 2040: 4.13e-3, 2050: 3.75e-3}  # MEUR/MW/km, AC offshore cable (500 MW)
CONV_LOSS = 0.01                                  # per converter end (DEA Table 1: 1-2 %), low end
CABLE_LOSS_2022 = 0.03 / 1000                     # per km, 2022 rule (kept)

R_TURB = 0.935       # WISDEM: SP340-HH150 / SP316-HH155, turbine only (0.930-0.936)
STEP_KM = 11.7       # Energies 2022: step midpoints 4.8 / 16.5 / 28.2 km
SIXGW_STEP = 0.707   # 2022 ratio of the RG2_6-GW step to the RG2 step (kept)
VINT = {2020: 2030, 2030: 2030, 2040: 2040, 2050: 2050}  # vintage -> DEA year (vintage 2020 = 2030, as radial)

def ann(n, r=0.04):
    return r / (1 - (1 + r) ** -n)

# ---------------- 2022 data ----------------
def gdata_rows(path):
    L = open(path).read().splitlines()
    hdr = next(l for l in L if 'GDINVCOST0' in l and 'GDTYPE' in l)
    cols = {m.group(): m.start() for m in re.finditer(r'\S+', hdr)}
    rows = {}
    for l in L:
        m = re.match(r'(GNR_(?:WT_WIND_OFF_HUB|OFF_HUB)\S*)', l)
        if not m:
            continue
        toks = {t.start(): t.group() for t in re.finditer(r'\S+', l)}
        get = lambda c: toks.get(cols[c])
        rows[m.group(1)] = dict(inv=float(get('GDINVCOST0')), omf=float(get('GDOMFCOST0')),
                                omv=float(get('GDOMVCOST0')), life=float(get('GDLIFETIME')),
                                unit=toks.get(cols['GDUCUNITSIZE']) if 'GDUCUNITSIZE' in cols else None)
    return rows

old = gdata_rows(D + '/OFFSHOREGRID_GDATA.inc')

# radial reference rows (O&M copied exactly, same catalogue and conversion): GDATA_renewable.inc values (EUR2016) / 1.022
RADIAL_OM = {v: (f * TO12, o * TO12) for v, (f, o) in {
    2020: (47.080979, 4.708098), 2030: (32.093638, 3.256560), 2040: (28.317916, 2.822352),
    2050: (26.430055, 2.624126)}.items()}

# ---------------- hub-connected wind ----------------
def hub_wind(rg, sd, v):
    y = VINT[v]; d = DC[y]
    depth = {'SD-20M': 20, 'SD-30M': 30}[sd]
    dfnd = d['fnd'] - AC_FND[y]                      # foundation per 10 m (DEA, 30 m -> 40 m)
    fnd = d['fnd'] - dfnd * (40 - depth) / 10
    step = STEP_KM * AC_CABLE[y]
    nsteps = {'RG1': 0, 'RG2': 1, 'RG2_6-GW': SIXGW_STEP, 'RG3': 2}[rg]
    inv20 = d['pd'] + R_TURB * d['tur'] + fnd + d['arr'] + nsteps * step
    return dict(inv=inv20 * CUR, side_dea=(d['pd'] + d['tur'] + d['fnd'] + d['arr']) * CUR,
                turb_adj=(R_TURB - 1) * d['tur'] * CUR, depth_adj=(fnd - d['fnd']) * CUR,
                step=nsteps * step * CUR, dfnd10=dfnd * CUR, omf=RADIAL_OM[v][0], omv=RADIAL_OM[v][1], life=30)

new = {}
for name in old:
    m = re.match(r'GNR_WT_WIND_OFF_HUB_(RG1|RG2_6-GW|RG2|RG3)_(SD-\d0M)_Y-(\d{4})', name)
    if m:
        new[name] = hub_wind(m.group(1), m.group(2), int(m.group(3)))
    m = re.match(r'GNR_OFF_HUB_2GW_Y-(\d{4})', name)
    if m:
        y = VINT[int(m.group(1))]
        new[name] = dict(inv=CONV_OFF[y] * CUR, omf=0, omv=0, life=30)

# ---------------- transmission ----------------
def read_xloss(path):
    xl = {}
    for l in open(path):
        m = re.match(r"XLOSS\('([^']+)','([^']+)'\)=([0-9.eE-]+);", l.strip())
        if m:
            xl[(m.group(1), m.group(2))] = float(m.group(3))
    return xl

def read_xinv(path):
    L = open(path).read().splitlines()
    xm = {}
    for l in L:
        m = re.match(r"XINVCOST\('2030','([^']+)','([^']+)'\)=([0-9.eE]+);", l.strip())
        if m:
            xm[(m.group(1), m.group(2))] = float(m.group(3))
    i = next(k for k, l in enumerate(L) if l.startswith('TABLE  XINVCOST_BALTHUB'))
    cols = {m.start(): m.group() for m in re.finditer(r'\S+', L[i + 1])}
    xb = {}
    for l in L[i + 2:]:
        if l.startswith(';'):
            break
        m = re.match(r'\s*(\d{4})\s*\.\s*(\S+)', l)
        for t in re.finditer(r'\S+', l[m.end():]):
            xb[(m.group(2), cols[m.end() + t.start()])] = float(t.group())
    return xm, xb

xl = read_xloss(D + '/OFFSHOREGRID_XLOSS.inc')
xm, xb = read_xinv(D + '/OFFSHOREGRID_XINVCOST.inc')
is_hub = lambda r: '_hub_' in r or '_Hub_' in r

lines = []
for src, tab in (('BALTHUB', xb), ('NorthSea', xm)):
    for (a, b), v in tab.items():
        if not (is_hub(a) or is_hub(b)):
            continue
        lo = xl.get((a, b), xl.get((b, a)))
        km = lo / CABLE_LOSS_2022
        hubshore = is_hub(a) != is_hub(b)
        new2030 = (CONV_ON[2030] * hubshore + DC_CABLE * km) * CUR * 1e6   # EUR2012/MW
        lines.append(dict(src=src, a=a, b=b, km=km, kind='hub-shore' if hubshore else 'hub-hub',
                          old=v, new=new2030, loss_old=lo, loss_new=lo + CONV_LOSS * hubshore))

# all hub-shore loss pairs (also those without a cost entry), for XLOSS
loss_new = {}
for (a, b), lo in xl.items():
    if is_hub(a) != is_hub(b):
        loss_new[(a, b)] = lo + CONV_LOSS

def yearf(y):  # DEA: flat to 2030, linear to the pre-uplift level (1/1.2) in 2050
    return 1 - (1 - 1 / 1.2) * min(max(y - 2030, 0), 20) / 20

# ---------------- reference route check (DEA DC sheet configuration) ----------------
ref = {}
for y in (2030, 2040, 2050):
    d = DC[y]
    built = d['pd'] + d['tur'] + d['fnd'] + d['arr'] + CONV_OFF[y] + CONV_ON[y] + DC_CABLE * yearf(y) * 175
    ref[y] = dict(built=built * CUR, dea=d['tot'] * CUR)

# ---------------- consistency: annualised cost per MWh ----------------
A30, A40 = ann(30), ann(40)
def route(v, wind_inv, omf, omv, flh, plat_inv=0.0, plat_life=30, line=0.0, loss=0.0):
    yr = (wind_inv * A30 + plat_inv * ann(plat_life) + line / 1e6 * A40) * 1e6 + omf * 1e3
    mwh = flh * (1 - loss)
    return yr / mwh + omv

dk_line = next(l for l in lines if (l['a'], l['b']) in (('DK_hub_1', 'DK2'), ('DK2', 'DK_hub_1')))
cons = {}
for v in (2030, 2040, 2050):
    y = VINT[v]
    on = {2030: (1.115929, 15.689895, 1.859872), 2040: (1.017751, 15.033300, 1.782040), 2050: (0.950532, 14.691214, 1.741489)}[v]
    on = tuple(x * TO12 for x in on)                        # GDATA_renewable.inc, EUR2016 -> EUR2012
    rad = {2030: 2.331508, 2040: 2.057768, 2050: 1.887861}[v] * TO12
    rad370 = rad * 0.915
    o = old[f'GNR_WT_WIND_OFF_HUB_RG1_SD-20M_Y-{v}']; n = new[f'GNR_WT_WIND_OFF_HUB_RG1_SD-20M_Y-{v}']
    po = old[f'GNR_OFF_HUB_2GW_Y-{v}']['inv']; pn = new[f'GNR_OFF_HUB_2GW_Y-{v}']['inv']
    lo_old = dk_line['old'] * {2030: 1.0, 2040: 0.95, 2050: 0.9}[v]
    lo_new = dk_line['new'] * yearf(v)
    cons[v] = dict(
        onshore=route(v, on[0], on[1], on[2], 3902),
        radial316=route(v, rad, *RADIAL_OM[v], 5103),          # DK1 RG1, best radial site (North Sea)
        radial316_dk2=route(v, rad, *RADIAL_OM[v], 4393),      # DK2 RG1, Baltic: same resource as DK_hub_1 (4,390 h)
        hub_old=route(v, o['inv'], o['omf'], o['omv'], 4390, po, 40, lo_old, dk_line['loss_old']),
        hub_new=route(v, n['inv'], n['omf'], n['omv'], 4390, pn, 30, lo_new, dk_line['loss_new']),
        inv_onshore=on[0], inv_onshore_dea=ONS_TOT[y] * CUR, inv_radial=rad, inv_radial_dea=AC_TOT[y] * CUR,
        inv_radial370=rad370,
        hub_route_old=o['inv'] + po + lo_old / 1e6, hub_route_new=n['inv'] + pn + lo_new / 1e6,
    )

json.dump(dict(old=old, new=new, lines=lines, loss_new=[[a, b, v] for (a, b), v in loss_new.items()],
               ref=ref, cons=cons, dk_line=dk_line,
               params=dict(CUR=CUR, R_TURB=R_TURB, STEP_KM=STEP_KM, SIXGW_STEP=SIXGW_STEP, CONV_OFF=CONV_OFF,
                           CONV_ON=CONV_ON, DC_CABLE=DC_CABLE, AC_CABLE=AC_CABLE, CONV_LOSS=CONV_LOSS,
                           CABLE_LOSS_2022=CABLE_LOSS_2022, A30=A30, A40=A40)),
          open(OUT, 'w'), indent=1)

# ---------------- console summary ----------------
print('hub-connected wind, M EUR/MW (old 2022 -> new, EUR2012)')
for k in sorted(new):
    if 'WT_WIND' in k:
        print(f"  {k[20:]:28s} {old[k]['inv']:.3f} -> {new[k]['inv']:.3f}   O&M {old[k]['omf']:.2f}->{new[k]['omf']:.2f}  life {old[k]['life']:.0f}->30")
for k in sorted(new):
    if 'OFF_HUB_2GW' in k:
        print(f"  {k:28s} {old[k]['inv']:.3f} -> {new[k]['inv']:.3f}  life {old[k]['life']:.0f}->30")
print('reference DC route check (built vs DEA total, M EUR2012/MW):', {y: (round(r['built'], 3), round(r['dea'], 3)) for y, r in ref.items()})
hs = [l for l in lines if l['kind'] == 'hub-shore']; hh = [l for l in lines if l['kind'] == 'hub-hub']
print(f"lines: {len(lines)} ({len(hs)} hub-shore, {len(hh)} hub-hub); new/old median hub-shore {sorted(l['new']/l['old'] for l in hs)[len(hs)//2]:.2f}, hub-hub {sorted(l['new']/l['old'] for l in hh)[len(hh)//2]:.2f}")
print('DK_hub_1-DK2:', {k: (round(v, 4) if isinstance(v, float) else v) for k, v in dk_line.items()})
print('cost per MWh (EUR2012):', {v: {k: round(x, 1) for k, x in c.items() if not k.startswith('inv') and not k.startswith('hub_route')} for v, c in cons.items()})
print('route per MW of wind:', {v: (round(c['hub_route_old'], 3), round(c['hub_route_new'], 3)) for v, c in cons.items()})
