"""Build the review deck for the DEA re-basing of the Balthub hub data (python-pptx, native tables and charts)."""
import csv, json, math, sys
from pptx import Presentation
from pptx.chart.data import CategoryChartData, XyChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt, Emu

ROOT, DER, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
d = json.load(open(DER))
P = d['params']; CUR = P['CUR']

NAVY = RGBColor(0x0F, 0x2C, 0x3F); TEAL = RGBColor(0x1B, 0x7A, 0x8C); AMBER = RGBColor(0xD9, 0x8A, 0x1E)
GREY = RGBColor(0x9A, 0xA5, 0xAE); INK = RGBColor(0x1E, 0x2A, 0x32); MUTED = RGBColor(0x5C, 0x6B, 0x75)
CARD = RGBColor(0xEE, 0xF3, 0xF5); WHITE = RGBColor(0xFF, 0xFF, 0xFF); LINE = RGBColor(0xD5, 0xDD, 0xE2)
HEAD, BODY = 'Cambria', 'Calibri'

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]
W = 13.333

def tb(slide, x, y, w, h, paras, size=15, color=INK, font=BODY, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, name=None):
    s = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name: s.name = name
    tf = s.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.05); tf.margin_top = tf.margin_bottom = Inches(0.03)
    if isinstance(paras, str): paras = [paras]
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = align
        runs = p if isinstance(p, list) else [(p, {})] if isinstance(p, str) else [p]
        for r in runs:
            text, o = (r, {}) if isinstance(r, str) else r
            run = para.add_run(); run.text = text
            f = run.font; f.name = o.get('font', font); f.size = Pt(o.get('size', size)); f.bold = o.get('bold', bold)
            f.italic = o.get('italic', False); f.color.rgb = o.get('color', color)
        para.space_after = Pt(o.get('after', 6) if runs else 6)
    return s

def bullets(slide, x, y, w, h, items, size=15, color=INK):
    s = tb(slide, x, y, w, h, [''], size=size, color=color)
    tf = s.text_frame
    for i, it in enumerate(items):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        runs = it if isinstance(it, list) else [(it, {})]
        for r in runs:
            text, o = (r, {}) if isinstance(r, str) else r
            run = para.add_run(); run.text = text
            run.font.name = BODY; run.font.size = Pt(size); run.font.bold = o.get('bold', False); run.font.color.rgb = o.get('color', color)
        pPr = para._p.get_or_add_pPr()
        pPr.set('marL', str(Inches(0.25))); pPr.set('indent', str(-Inches(0.2)))
        from pptx.oxml.ns import qn
        bu = pPr.makeelement(qn('a:buChar'), {'char': '•'}); pPr.append(bu)
        para.space_after = Pt(8)
    return s

def title(slide, text, sub=None):
    tb(slide, 0.6, 0.35, W - 1.2, 0.8, text, size=30, color=NAVY, font=HEAD, bold=True, name='Title')
    if sub: tb(slide, 0.6, 1.08, W - 1.2, 0.45, sub, size=15, color=MUTED, name='Subtitle')

def footer(slide, n):
    tb(slide, 0.6, 7.05, 9, 0.3, 'Balthub hub data · DEA re-basing · review draft 9 Dec 2026', size=10, color=MUTED)
    tb(slide, W - 1.6, 7.05, 1.0, 0.3, str(n), size=10, color=MUTED, align=PP_ALIGN.RIGHT)

def card(slide, x, y, w, h, fill=CARD):
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    s.adjustments[0] = 0.06; s.fill.solid(); s.fill.fore_color.rgb = fill; s.line.fill.background(); s.shadow.inherit = False
    return s

def table(slide, x, y, w, rows, colw=None, size=13, rowh=0.36, header_fill=NAVY, bold_rows=(), hl_cols=()):
    nr, nc = len(rows), len(rows[0])
    gs = slide.shapes.add_table(nr, nc, Inches(x), Inches(y), Inches(w), Inches(rowh * nr))
    t = gs.table
    tblPr = t._tbl.tblPr; tblPr.set('bandRow', '0'); tblPr.set('firstRow', '1')
    if colw:
        for i, cw in enumerate(colw): t.columns[i].width = Inches(cw)
    for r in range(nr):
        t.rows[r].height = Inches(rowh)
        for c in range(nc):
            cell = t.cell(r, c); v = rows[r][c]
            cell.margin_left = cell.margin_right = Inches(0.08); cell.margin_top = cell.margin_bottom = Inches(0.03)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid(); cell.fill.fore_color.rgb = header_fill if r == 0 else (CARD if r % 2 == 0 else WHITE)
            tf = cell.text_frame; tf.word_wrap = True; p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if c == 0 or isinstance(v, str) and not _num(v) else PP_ALIGN.RIGHT
            run = p.add_run(); run.text = str(v)
            f = run.font; f.name = BODY; f.size = Pt(size)
            f.bold = r == 0 or r in bold_rows
            f.color.rgb = WHITE if r == 0 else (AMBER if c in hl_cols else INK)
    return gs

def _num(s):
    try:
        float(str(s).replace('−', '-').replace('+', '').replace('%', '').replace(',', '').replace('×', '')); return True
    except ValueError:
        return False

def style_chart(ch, size=12):
    ch.font.size = Pt(size); ch.font.name = BODY; ch.font.color.rgb = INK

f3 = lambda v: f'{v:.2f}'
new, old = d['new'], d['old']
def hw(rg, sd, v): return f'GNR_WT_WIND_OFF_HUB_{rg}_{sd}_Y-{v}'
VS = (2030, 2040, 2050)
cons = {int(k): v for k, v in d['cons'].items()}
dk = d['dk_line']
yearf = lambda y: 1 - (1 - 1 / 1.2) * min(max(y - 2030, 0), 20) / 20
plat_new = {v: new[f'GNR_OFF_HUB_2GW_Y-{v}']['inv'] for v in (2020, 2030, 2040, 2050)}
plat_old = {v: old[f'GNR_OFF_HUB_2GW_Y-{v}']['inv'] for v in (2020, 2030, 2040, 2050)}
conv_on = {v: P['CONV_ON'][str(v)] * CUR for v in VS}

# ---------------- 1 title ----------------
s = prs.slides.add_slide(BLANK)
s.background.fill.solid(); s.background.fill.fore_color.rgb = NAVY
tb(s, 0.8, 2.0, 11.5, 1.2, 'Hub data re-based on the DEA catalogue', size=44, color=WHITE, font=HEAD, bold=True)
tb(s, 0.8, 3.2, 11.5, 0.6, 'Hub-connected wind, hub platform, hub lines and their losses in Balmorel Balthub', size=20, color=RGBColor(0xCF, 0xE3, 0xE8))
tb(s, 0.8, 4.4, 11.5, 1.2, ['Method, derived values and consistency check, for review by Matti',
                            '9 December 2026 · model: lilanger/Balmorel balthub2 · data: lilanger/Balmorel_data Balthub2'],
   size=15, color=RGBColor(0xCF, 0xE3, 0xE8))

# ---------------- 2 summary ----------------
s = prs.slides.add_slide(BLANK)
title(s, 'Hub costs now follow the same DEA catalogue as radial',
      'Vintage 2030, M€2012 per MW. The hub route becomes more expensive mainly through the DC converters')
stats = [('Hub platform', f'{plat_old[2030]:.2f} → {plat_new[2030]:.2f}', 'DC offshore converter incl. platform'),
         ('Hub line DK_hub_1–DK2', f"{dk['old']/1e6:.2f} → {dk['new']/1e6:.2f}", '72 km DC cable + onshore converter'),
         ('Hub-connected wind', f"{old[hw('RG1','SD-20M',2030)]['inv']:.2f} → {new[hw('RG1','SD-20M',2030)]['inv']:.2f}", 'RG1, 20 m sea depth'),
         ('Whole hub route, DK_hub_1', f"{cons[2030]['hub_route_old']:.2f} → {cons[2030]['hub_route_new']:.2f}", f"radial SP316 for comparison: {cons[2030]['inv_radial']:.2f}")]
for i, (lab, val, note) in enumerate(stats):
    x = 0.6 + i * 3.08
    card(s, x, 1.85, 2.85, 2.6)
    tb(s, x + 0.2, 2.0, 2.5, 0.5, lab, size=15, color=MUTED, bold=True)
    tb(s, x + 0.2, 2.55, 2.55, 0.7, val, size=28, color=NAVY, font=HEAD, bold=True)
    tb(s, x + 0.2, 3.4, 2.5, 0.9, note, size=13, color=MUTED)
bullets(s, 0.6, 4.8, 12.1, 2.1, [
    [('Same source, same rules as radial: ', {'bold': True}), ('DEA offshore wind DC sheet (Aug 2026) and DEA Energy Transport v0008, €2020 × 0.924 = €2012 (EU HICP 2016/2020 ÷ 2016/2012, as the radial data), vintage 2020 = 2030, lifetime 30 years.', {})],
    [('Check passed: ', {'bold': True}), ('rebuilding the DEA DC reference wind farm from our model parts gives the DEA total within 0.1% (slide 9).', {})],
    [('For you to check: ', {'bold': True}), ('six assumptions, mostly on losses and the distance and depth steps (slide 12).', {})]], size=15)
footer(s, 2)

# ---------------- 3 method map ----------------
s = prs.slides.add_slide(BLANK)
title(s, 'Each hub route part maps to one DEA value and parameter',
      'DEA €2020 × 0.924 = €2012 (EU HICP), as the radial data: reproduces its O&M exactly')
rows = [['Route part', 'DEA source', 'Balmorel parameter', 'Rule'],
        ['Turbines, foundation, array cables, development', 'Offshore wind DC sheet', 'Hub-connected wind GDINVCOST0', 'turbine × 0.935, foundation to 20/30 m, + distance step'],
        ['O&M of the whole wind farm', 'DC sheet (identical to AC)', 'Hub-connected wind GDOMFCOST0, GDOMVCOST0', 'copied from radial'],
        ['Offshore converter and platform', 'Energy Transport, Table 7', 'Hub platform GDINVCOST0', '0.75 M€2020/MW in 2030'],
        ['Onshore converter', 'Energy Transport, Table 7', 'XINVCOST, hub–shore lines', '0.32 M€2020/MW in 2030'],
        ['DC export and hub–hub cable', 'Energy Transport, Table 5', 'XINVCOST, all hub lines', '3.22 k€2020/MW/km × length'],
        ['Converter loss', 'Energy Transport, Table 1', 'XLOSS, hub–shore lines', '+1% for the onshore converter']]
table(s, 0.6, 1.75, 12.1, rows, colw=[3.3, 2.6, 3.0, 3.2], size=14, rowh=0.62)
tb(s, 0.6, 6.25, 12.1, 0.6, 'Shore-to-shore lines, hub-to-hub losses, hub profiles, potentials and unit sizes are not changed.', size=14, color=MUTED)
footer(s, 3)

# ---------------- 4 hub-connected wind ----------------
s = prs.slides.add_slide(BLANK)
title(s, 'Hub wind: the DEA turbine side, adjusted to our hubs',
      'RG1 at 20 m sea depth, M€2012 per MW')
n1 = {v: new[hw('RG1', 'SD-20M', v)] for v in VS}
rows = [['Step', '2030', '2040', '2050'],
        ['DEA DC turbine side (40 m)'] + [f3(n1[v]['side_dea']) for v in VS],
        ['Our turbine SP340-HH150: turbines × 0.935'] + [f"−{-n1[v]['turb_adj']:.2f}" for v in VS],
        ['Foundation 40 m → 20 m'] + [f"−{-n1[v]['depth_adj']:.2f}" for v in VS],
        ['New: RG1, SD-20M'] + [f3(n1[v]['inv']) for v in VS],
        ['2022 value'] + [f3(old[hw('RG1', 'SD-20M', v)]['inv']) for v in VS]]
table(s, 0.6, 1.75, 7.2, rows, colw=[4.2, 1.0, 1.0, 1.0], size=14, rowh=0.5, bold_rows=(4,))
step = {v: new[hw('RG2', 'SD-20M', v)]['inv'] - new[hw('RG1', 'SD-20M', v)]['inv'] for v in VS}
ostep = {v: old[hw('RG2', 'SD-20M', v)]['inv'] - old[hw('RG1', 'SD-20M', v)]['inv'] for v in VS}
depth = {v: new[hw('RG1', 'SD-30M', v)]['inv'] - new[hw('RG1', 'SD-20M', v)]['inv'] for v in VS}
odepth = {v: old[hw('RG1', 'SD-30M', v)]['inv'] - old[hw('RG1', 'SD-20M', v)]['inv'] for v in VS}
rows = [['Premium', '2030', '2040', '2050'],
        ['SD-30M over SD-20M, new'] + [f'+{depth[v]:.3f}' for v in VS],
        ['SD-30M over SD-20M, 2022'] + [f'+{odepth[v]:.3f}' for v in VS],
        ['Distance step RG1 → RG2, new'] + [f'+{step[v]:.3f}' for v in VS],
        ['Distance step RG1 → RG2, 2022'] + [f'+{ostep[v]:.3f}' for v in VS]]
table(s, 0.6, 5.0, 7.2, rows, colw=[4.2, 1.0, 1.0, 1.0], size=13, rowh=0.36)
card(s, 8.2, 1.75, 4.5, 5.05)
bullets(s, 8.35, 1.9, 4.25, 4.9, [
    [('Turbine: ', {'bold': True}), ('the hub profiles use 18 MW, 340 W/m², 150 m hub height (Energy 2026 paper). WISDEM puts it at 0.935 of the DEA-like SP316-HH155 turbine.', {})],
    [('Depth: ', {'bold': True}), (f"DEA foundation, AC sheet (30 m) vs DC sheet (40 m), gives {d['new']['GNR_WT_WIND_OFF_HUB_RG1_SD-20M_Y-2030']['dfnd10']:.3f} per 10 m in 2030; extrapolated to 20 m.", {})],
    [('Distance: ', {'bold': True}), ('11.7 km per step (Energies 2022) × DEA AC offshore cable. RG2_6-GW keeps its 2022 share (0.707 of a step). RG3 = 2 steps.', {})],
    [('O&M ', {'bold': True}), (f"{d['old']['GNR_WT_WIND_OFF_HUB_RG1_SD-20M_Y-2030']['omf']:.1f} → {d['new']['GNR_WT_WIND_OFF_HUB_RG1_SD-20M_Y-2030']['omf']:.1f} k€/MW/yr; ", {}), ('lifetime ', {'bold': True}), ('of vintage 2020 27 → 30 years.', {})]], size=13)
footer(s, 4)

# ---------------- 5 platform and converters ----------------
s = prs.slides.add_slide(BLANK)
title(s, 'Platform and onshore converter split the DEA substation',
      'M€2012 per MW. Together they equal the DC sheet’s substation (1.07 vs 1.06 M€2020/MW in 2030)')
rows = [['Vintage', '2020', '2030', '2040', '2050'],
        ['Hub platform, 2022'] + [f3(plat_old[v]) for v in (2020, 2030, 2040, 2050)],
        ['Hub platform, new (offshore converter + platform)'] + [f3(plat_new[v]) for v in (2020, 2030, 2040, 2050)],
        ['Onshore converter, new (in each hub–shore line)'] + [f3(conv_on[2030])] + [f3(conv_on[v]) for v in VS]]
table(s, 0.6, 1.8, 12.1, rows, colw=[5.3, 1.7, 1.7, 1.7, 1.7], size=15, rowh=0.55, hl_cols=())
cats = ['Hub platform 2022', 'Hub platform new', 'Onshore converter new']
cd = CategoryChartData(); cd.categories = cats; cd.add_series('2030', (plat_old[2030], plat_new[2030], conv_on[2030]))
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.6), Inches(4.1), Inches(6.6), Inches(2.8), cd); ch = gf.chart
style_chart(ch); ch.has_legend = False
pl = ch.plots[0]; pl.has_data_labels = True; pl.data_labels.number_format = '0.00'; pl.data_labels.number_format_is_linked = False
pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END; pl.gap_width = 60
ser = pl.series[0]
for i, col in enumerate((GREY, AMBER, TEAL)):
    pt = ser.points[i]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = col
ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False; ch.category_axis.reverse_order = True
ch.has_title = True; ch.chart_title.text_frame.text = 'Vintage 2030, M€2012/MW'
ch.chart_title.text_frame.paragraphs[0].runs[0].font.size = Pt(13)
bullets(s, 7.6, 4.2, 5.1, 2.7, [
    [('Lifetime 40 → 30 years ', {'bold': True}), ('for the platform, as the substation in the DEA wind sheet and in radial (annuity 0.0505 → 0.0578).', {})],
    [('Economies-of-scale steps ', {'bold': True}), ('scaled by the same factor, shape kept. They are off in the current scenario.', {})],
    [('Why 4× the 2022 value: ', {'bold': True}), ('the 2022 value (Koivisto et al. 2019) covers “platform and equipment”; whether it included DC converters is not documented.', {})]], size=14)
footer(s, 5)

# ---------------- 6 line lengths ----------------
s = prs.slides.add_slide(BLANK)
title(s, 'Line lengths come back exactly from the 2022 losses',
      'The 2022 data set every hub line loss to 3% per 1000 km of straight-line distance')
co = {r['RRR']: (float(r['Lat']), float(r['Lon'])) for r in csv.DictReader(open(ROOT + '/base/auxils/plotting_tool/input/geo_files/coordinates_RRR.csv'))}
def gc(a, b):
    (la1, lo1), (la2, lo2) = co[a], co[b]; p = math.radians
    h = math.sin(p(la2 - la1) / 2) ** 2 + math.cos(p(la1)) * math.cos(p(la2)) * math.sin(p(lo2 - lo1) / 2) ** 2
    return 2 * 6371 * math.asin(math.sqrt(h))
xy = XyChartData(); sr = xy.add_series('Hub-to-hub lines')
seen = set()
for l in d['lines']:
    if l['kind'] == 'hub-hub' and l['a'] < l['b'] and l['a'] in co and l['b'] in co and (l['a'], l['b']) not in seen:
        seen.add((l['a'], l['b'])); sr.add_data_point(round(gc(l['a'], l['b'])), round(l['loss_old'] * 100, 3))
gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER, Inches(0.6), Inches(1.7), Inches(6.6), Inches(5.1), xy); ch = gf.chart
style_chart(ch); ch.has_legend = False
ser = ch.plots[0].series[0]; ser.marker.size = 6; ser.marker.format.fill.solid(); ser.marker.format.fill.fore_color.rgb = TEAL
ser.marker.format.line.fill.background(); ser.format.line.fill.background()
ch.value_axis.has_major_gridlines = True; ch.value_axis.major_gridlines.format.line.color.rgb = LINE
ch.value_axis.has_title = True; ch.value_axis.axis_title.text_frame.text = '2022 loss, %'
ch.category_axis.has_title = True; ch.category_axis.axis_title.text_frame.text = 'Straight-line distance between hub coordinates, km'
for ax in (ch.value_axis, ch.category_axis):
    ax.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(12); ax.tick_labels.font.size = Pt(11)
ch.has_title = True; ch.chart_title.text_frame.text = f'{len(seen)} hub-to-hub lines: 3.0% loss per 1000 km'
ch.chart_title.text_frame.paragraphs[0].runs[0].font.size = Pt(13)
card(s, 7.6, 1.7, 5.1, 5.1)
bullets(s, 7.75, 1.85, 4.85, 4.9, [
    [('2022 rule: ', {'bold': True}), ('loss = 0.00003 × km; Baltic cost = 78,437 + 1,077 €2012/MW per km. No distance table is stored, but loss and cost both follow the length.', {})],
    [('Length: ', {'bold': True}), ('km = 2022 loss ÷ 0.00003, for all 820 hub line entries. For hub–shore lines this keeps the 2022 shore point.', {})],
    [('Baltic hub–shore lines: ', {'bold': True}), ('71 to 1,276 km, median 467 km.', {})],
    [('Coordinates: ', {'bold': True}), ('base/auxils/plotting_tool/input/geo_files/coordinates_RRR.csv.', {})]], size=14)
footer(s, 6)

# ---------------- 7 line costs ----------------
s = prs.slides.add_slide(BLANK)
title(s, 'New hub line costs are about three times the 2022 values',
      'Cost = (onshore converter, hub–shore only + 3.22 k€2020/MW/km × length) × 0.924. Vintage 2030, M€2012 per MW')
L = {(l['a'], l['b']): l for l in d['lines']}
ex = [('DK_hub_1', 'DK2'), ('LV_hub_2', 'LV'), ('DE_hub_1', 'DK2'), ('EE_hub_1', 'EE'), ('SE_hub_3', 'SE4'), ('PL_hub_1', 'PL'),
      ('DK_w_OFF_2_Hub_DK_hub', 'DK1'), ('DE_hub_1', 'DK_hub_2'), ('FI_hub_1', 'SE_hub_2')]
rows = [['Line', 'Type', 'km', 'Cost 2022', 'Cost new', 'Loss 2022', 'Loss new']]
for a, b in ex:
    l = L.get((a, b)) or L.get((b, a))
    nm = f"{a.replace('DK_w_OFF_2_Hub_DK_hub', 'North Sea DK hub')}–{b}"
    rows.append([nm, l['kind'], f"{l['km']:.0f}", f"{l['old']/1e6:.2f}", f"{l['new']/1e6:.2f}", f"{l['loss_old']*100:.2f}%", f"{l['loss_new']*100:.2f}%"])
table(s, 0.6, 1.75, 8.3, rows, colw=[2.6, 1.15, 0.75, 0.95, 0.95, 0.95, 0.95], size=13, rowh=0.44, hl_cols=(4, 6))
card(s, 9.25, 1.75, 3.45, 4.4)
bullets(s, 9.4, 1.9, 3.2, 4.2, [
    [('Median new ÷ 2022: ', {'bold': True}), ('2.9 for hub–shore, 2.7 for hub–hub lines.', {})],
    [('Short hub–hub lines ', {'bold': True}), ('get slightly cheaper: the 2022 fixed part (78 k€/MW) is dropped, no converter is needed.', {})],
    [('Years: ', {'bold': True}), ('flat to 2030, then linear to 1/1.2 in 2050, as DEA (2022: 1.05 / 0.95 / 0.90).', {})]], size=14)
tb(s, 0.6, 6.25, 12.1, 0.6, 'All lines: hub_lines.csv. Lines switched off in the data stay off. Shore-to-shore lines are not changed.', size=13, color=MUTED)
footer(s, 7)

# ---------------- 8 losses ----------------
s = prs.slides.add_slide(BLANK)
title(s, 'Losses: one converter per hub–shore line',
      'XLOSS is a fixed share of every MWh that enters the line')
rows = [['DEA Energy Transport, Table 1', 'Value', 'Used'],
        ['HVDC cable, at rated power', '1% per 100 km', 'no: kept 0.3% per 100 km'],
        ['HVDC converter, per end', '1–2%', 'yes: 1%, onshore end'],
        ['DC interconnector in Denmark, in total', '2–3%', 'check: 72–250 km line ≈ 1.2–1.7%']]
table(s, 0.6, 1.75, 7.0, rows, colw=[3.2, 1.6, 2.2], size=14, rowh=0.55)
bullets(s, 0.6, 4.2, 7.0, 2.7, [
    [('Cable: ', {'bold': True}), ('the DEA value holds at full load. Average losses are lower, and DEA’s own 2–3% for a whole DC link fits 0.3% per 100 km plus converters.', {})],
    [('One converter, not two: ', {'bold': True}), ('flows from one country to another through a hub would otherwise pay the offshore converter twice. The offshore converter loss for wind is in the hub profiles (5% electrical and other losses).', {})]], size=14)
card(s, 8.0, 1.75, 4.7, 5.05)
tb(s, 8.2, 1.9, 4.3, 0.5, 'Energy reaching shore', size=16, color=NAVY, bold=True)
bullets(s, 8.2, 2.45, 4.35, 4.3, [
    [('Radial: ', {'bold': True}), ('5% in the profile, which includes about 2% grid losses.', {})],
    [('Hub, DK_hub_1–DK2: ', {'bold': True}), ('5% in the profile + 1.2% on the line = about 6.2%.', {})],
    [('So hubs lose about 1 percentage point more ', {'bold': True}), ('than radial before any trade. Review point: lower the hub profile losses, or accept.', {})]], size=14)
footer(s, 8)

# ---------------- 9 check DEA rebuild ----------------
s = prs.slides.add_slide(BLANK)
title(s, 'Check: our parts rebuild the DEA reference route exactly',
      'DEA DC reference wind farm: 40 m sea depth, 175 km to shore, DEA turbine (factor 1). M€2012 per MW')
DC = {2030: (0.16835206001619485, 0.9306086579232158, 0.44807083529636316, 0.04208801500404871),
      2040: (0.16385985933636796, 0.8081844092939825, 0.38912582669710266, 0.04096496483409199),
      2050: (0.16158975444542134, 0.7514723976741057, 0.36182004332456935, 0.040397438611355335)}
parts = {v: (sum(DC[v]) * CUR, P['CONV_OFF'][str(v)] * CUR, P['CONV_ON'][str(v)] * CUR, P['DC_CABLE'] * yearf(v) * 175 * CUR) for v in VS}
cd = CategoryChartData(); cd.categories = [str(v) for v in VS]
for i, nm in enumerate(['Wind farm (hub-connected wind)', 'Offshore converter + platform', 'Onshore converter', 'DC cable, 175 km']):
    cd.add_series(nm, [parts[v][i] for v in VS])
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_STACKED, Inches(0.6), Inches(1.7), Inches(7.0), Inches(5.1), cd); ch = gf.chart
style_chart(ch); ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(12)
pl = ch.plots[0]; pl.gap_width = 70; pl.has_data_labels = True; pl.data_labels.number_format = '0.00'; pl.data_labels.number_format_is_linked = False
pl.data_labels.position = XL_LABEL_POSITION.CENTER; pl.data_labels.font.size = Pt(12); pl.data_labels.font.color.rgb = WHITE
for ser, col in zip(pl.series, (TEAL, NAVY, AMBER, GREY)):
    ser.format.fill.solid(); ser.format.fill.fore_color.rgb = col
ch.value_axis.has_major_gridlines = True; ch.value_axis.major_gridlines.format.line.color.rgb = LINE; ch.value_axis.tick_labels.font.size = Pt(11)
rows = [['', '2030', '2040', '2050'],
        ['Sum of our parts'] + [f"{d['ref'][str(v)]['built']:.3f}" for v in VS],
        ['DEA DC sheet total'] + [f"{d['ref'][str(v)]['dea']:.3f}" for v in VS],
        ['Difference'] + [f"{(d['ref'][str(v)]['built']/d['ref'][str(v)]['dea']-1)*100:+.2f}%" for v in VS]]
table(s, 8.0, 1.8, 4.7, rows, colw=[2.0, 0.9, 0.9, 0.9], size=14, rowh=0.5)
bullets(s, 8.0, 4.0, 4.7, 2.8, [
    'The DC sheet’s substation equals the Energy Transport offshore + onshore converter (1.06 vs 1.07).',
    'Its export cable equals the DC cable rate × 175 km (0.574 vs 0.564).',
    'So nothing is counted twice or left out.'], size=14)
footer(s, 9)

# ---------------- 10 consistency: investment ----------------
s = prs.slides.add_slide(BLANK)
title(s, 'Investment now follows the catalogue for all wind types',
      'M€2012/MW of wind, incl. grid connection. Hub route: DK_hub_1 RG1, 20 m, platform, 72 km line')
km = dk['km']
hub_dea = {v: (sum(DC[v]) + P['CONV_OFF'][str(v)] + P['CONV_ON'][str(v)] + P['DC_CABLE'] * yearf(v) * km) * CUR for v in VS}
rows = [['Technology', 'DEA reference', 'Model 2030', 'DEA 2030', 'Diff.', 'Model 2050', 'DEA 2050', 'Diff.']]
def rw(nm, ref, m, dea):
    return [nm, ref] + sum([[f3(m[v]), f3(dea[v]), f'{(m[v]/dea[v]-1)*100:+.0f}%'.replace('-', '−')] for v in (2030, 2050)], [])
rows.append(rw('Onshore SP277-HH100', 'Onshore turbines', {v: cons[v]['inv_onshore'] for v in VS}, {v: cons[v]['inv_onshore_dea'] for v in VS}))
rows.append(rw('Radial SP316-HH155', 'AC Fixed, total', {v: cons[v]['inv_radial'] for v in VS}, {v: cons[v]['inv_radial_dea'] for v in VS}))
rows.append(rw('Radial SP370-HH155', 'AC Fixed, total', {v: cons[v]['inv_radial370'] for v in VS}, {v: cons[v]['inv_radial_dea'] for v in VS}))
rows.append(rw('Hub route, 2022 data', 'DC parts, 72 km', {v: cons[v]['hub_route_old'] for v in VS}, hub_dea))
rows.append(rw('Hub route, new', 'DC parts, 72 km', {v: cons[v]['hub_route_new'] for v in VS}, hub_dea))
table(s, 0.6, 1.75, 12.1, rows, colw=[2.7, 2.0, 1.25, 1.25, 0.95, 1.25, 1.25, 0.95], size=14, rowh=0.5, bold_rows=(5,))
bullets(s, 0.6, 5.0, 12.1, 1.9, [
    [('Hub route −4% against DEA: ', {'bold': True}), ('our smaller turbine (× 0.935) and the 20 m foundation. Before, it was 30% below.', {})],
    [('Radial SP370 −6 to −8%: ', {'bold': True}), ('Theo’s fixed factor 0.915, unchanged (see the WISDEM check in the wind documentation).', {})],
    [('Onshore −8% in 2050: ', {'bold': True}), ('the reference turbine follows a flatter cost path than DEA; not part of this update.', {})]], size=14)
footer(s, 10)

# ---------------- 11 consistency: cost per MWh ----------------
s = prs.slides.add_slide(BLANK)
title(s, 'Per MWh at the same site, hubs are now 8–10% above radial',
      'Annualised investment (4%, 30 years; lines 40 years) + O&M, per MWh delivered to shore. €2012 per MWh')
cd = CategoryChartData(); cd.categories = [str(v) for v in VS]
for nm, key in (('Onshore SP277, DK1 RG1 (3,902 h)', 'onshore'), ('Radial SP316, DK2 RG1 (4,393 h)', 'radial316_dk2'),
                ('Hub 2022 data, DK_hub_1 RG1 (4,390 h)', 'hub_old'), ('Hub new, DK_hub_1 RG1 (4,390 h)', 'hub_new')):
    cd.add_series(nm, [cons[v][key] for v in VS])
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.6), Inches(1.7), Inches(8.0), Inches(5.1), cd); ch = gf.chart
style_chart(ch); ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(12)
pl = ch.plots[0]; pl.gap_width = 60; pl.overlap = -5; pl.has_data_labels = True; pl.data_labels.number_format = '0'
pl.data_labels.number_format_is_linked = False; pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END; pl.data_labels.font.size = Pt(11)
for ser, col in zip(pl.series, (GREY, TEAL, RGBColor(0xC9, 0xB8, 0x9A), AMBER)):
    ser.format.fill.solid(); ser.format.fill.fore_color.rgb = col
ch.value_axis.has_major_gridlines = True; ch.value_axis.major_gridlines.format.line.color.rgb = LINE; ch.value_axis.tick_labels.font.size = Pt(11)
card(s, 9.0, 1.7, 3.7, 5.1)
bullets(s, 9.15, 1.85, 3.45, 4.9, [
    [('Like for like: ', {'bold': True}), ('DK_hub_1 (4,390 h) against radial in DK2 (4,393 h), both in the Baltic.', {})],
    [('The gap is the DC grid: ', {'bold': True}), ('offshore converter, platform and a 72 km line with onshore converter cost more than the AC connection in the radial cost.', {})],
    [('Before, hubs were up to 8% cheaper ', {'bold': True}), ('than radial at the same site: the 2022 platform (0.18 M€/MW) was far below a DC converter platform.', {})],
    [('Resource, not route: ', {'bold': True}), ('the best radial site in DK1 (North Sea, 5,103 h) is about 13% cheaper per MWh than DK2.', {})],
    [('Losses included: ', {'bold': True}), ('hub 1.2% on the line (2022: 0.2%).', {})]], size=14)
footer(s, 11)

# ---------------- 12 review points ----------------
s = prs.slides.add_slide(BLANK)
title(s, 'Six points to check before we run the scenario', 'Our proposal in brackets')
pts = [('', 'Hub losses', 'Profiles have 5% losses and the lines now add the onshore converter. Lower the hub profile losses by about 1 point? (accept for now)'),
       ('', 'Turbine factor', 'SP340-HH150 = 0.935 × SP316-HH155 for the turbine alone, from WISDEM. Plausible? (keep)'),
       ('', 'DC for near-shore hubs', 'DK_hub_1 (72 km) and LV_hub_2 (71 km) would be AC in practice and cheaper. Allow an AC option for short lines? (later)'),
       ('', 'Depth and distance steps', 'Depth from DEA 30 m vs 40 m, extrapolated to 20 m; steps of 11.7 km × DEA AC cable; 6-GW share kept. OK? (keep)'),
       ('', 'Line lifetime', 'Hub lines keep the model-wide 40 years; platform now 30. Radial grid parts are on 30 years, about 14% cheaper per year for hubs. (keep 40)'),
       ('', 'Files', 'Line economies-of-scale table (XINVCOST_ES_BALTHUB) not updated; it is off in the scenario. Update now? (later)')]
for i, (who, head, txt) in enumerate(pts):
    col, row = i % 2, i // 2
    x = 0.6 + col * 6.15; y = 1.65 + row * 1.75
    card(s, x, y, 5.95, 1.6)
    circ = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + 0.2), Inches(y + 0.25), Inches(0.5), Inches(0.5))
    circ.fill.solid(); circ.fill.fore_color.rgb = TEAL; circ.line.fill.background()
    tb(s, x + 0.2, y + 0.33, 0.5, 0.35, str(i + 1), size=16, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    tb(s, x + 0.85, y + 0.15, 4.95, 0.4, [[(head, {'bold': True, 'size': 16, 'color': NAVY})]])
    tb(s, x + 0.85, y + 0.55, 4.95, 1.0, txt, size=13, color=INK)
footer(s, 12)

# ---------------- 13 files ----------------
s = prs.slides.add_slide(BLANK)
title(s, 'What changed in base/data, and how to undo it',
      'base/data = Balmorel_data branch Balthub2, commit 08111f6. 2022 files also in base/data/_backup_pre_hub_DEA_20261208')
rows = [['File', 'Change'],
        ['OFFSHOREGRID_GDATA.inc', '32 rows: hub-connected wind and hub platform cost, O&M and lifetime'],
        ['OFFSHOREGRID_ANNUITYCG.inc', 'Annuity of the same 32 technologies: 30 years (0.0578)'],
        ['OFFSHOREGRID_GINVCOST_ES.inc', 'Platform economies-of-scale steps scaled to the new cost'],
        ['OFFSHOREGRID_XINVCOST.inc', 'Block at the end: 820 hub line costs with the DEA year rule'],
        ['OFFSHOREGRID_XLOSS.inc', 'Block at the end: 816 hub–shore losses (+1% onshore converter)']]
table(s, 0.6, 1.75, 12.1, rows, colw=[3.6, 8.5], size=14, rowh=0.52)
bullets(s, 0.6, 5.1, 12.1, 1.8, [
    [('Reproduce: ', {'bold': True}), ('docs/hub-dea-update/scripts: compute.py (derives every value from the backup and DEA), apply.py (writes base/data), build_deck.py (this deck).', {})],
    [('Values: ', {'bold': True}), ('docs/hub-dea-update/hub_wind.csv, hub_lines.csv. The model compiles with the new data (GAMS 53).', {})],
    [('Undo: ', {'bold': True}), ('revert data commit 08111f6, or copy the five files back from the backup folder.', {})]], size=14)
footer(s, 13)

prs.save(OUT)
print('saved', OUT, len(prs.slides), 'slides')
