# Wind technologies and the DEA technology catalogue

This page matches every wind technology in the Balthub data to the Danish Energy Agency (DEA) technology catalogue and checks how consistent each one is with it. Names follow the [glossary](../GLOSSARY.md) and the [naming doc](offshoregrid-naming.md).

**Reference.** DEA, *Technology Data for Generation of Electricity and District Heating*, data sheet of August 2026. A copy is in the student project folder as `DEA_technology_data_electricity_DH_Aug2026.xlsx`. Financial data are in €2020, and the model runs in €2012. The model's renewables data convert with about 0.944: offshore O&M matches the catalogue at 0.9439 and onshore O&M at 0.9416. All comparisons below therefore use DEA × 0.944.

Theo's February 2026 update (`Balmorel_data` `ae1251e`) may have used an earlier release of the catalogue than this data sheet. That could explain the small investment gaps for radial offshore wind.

## 1. Which Balmorel technology matches which DEA data sheet

| Balmorel technology | Defined in | Allowed through | DEA data sheet | What the cost includes | Last cost update |
|---|---|---|---|---|---|
| `GNR_WT-SP277-HH100_ONS_RG1–3` | `GDATA_renewable.inc` | `INVDATA_renewable.inc` (47 regions) | `20 Onshore turbines` (one generic turbine: 2030 specific power 303 W/m², hub height 100 m) | Turbine, installation, internal grid, neighbour settlements, land | Aug 2025 (`v20250829`) |
| `GNR_WT-SP199-HH100_ONS_RG1–3` | same | same | same sheet; the catalogue has no low-specific-power variant | same, plus a premium for the larger rotor (source not documented) | Aug 2025 |
| `GNR_WT-SP199-HH150_ONS_RG1–3` | same | same | same sheet; the catalogue has no tall-tower variant | same, plus a premium for the larger rotor and taller tower (source not documented) | Aug 2025 |
| `GNR_WT_WIND_ONS_Existing_RG1–3` | same | same | none (existing capacity, O&M only) | O&M only | – |
| `GNR_WT-SP316-HH155_OFF_bottom_fixed_RG1–3` (radial) | same | `INVDATA_renewable.inc` (38 offshore areas) | `21 Offshore Wind AC Fixed` (60 km to shore, 30 m sea depth) | Catalogue total, including the offshore substation and the export cable | Feb 2026 (`ae1251e`) |
| `GNR_WT-SP370-HH155_OFF_bottom_fixed_RG1–3` (radial) | same | same | same sheet; the catalogue has one turbine only | same; about 8.5% cheaper than SP316 (specific-power adjustment, source not documented) | Feb 2026 |
| `GNR_WT_WIND_OFF_Existing_RG1–3` | same | same | none (existing capacity, O&M only) | O&M only | – |
| `GNR_WT_WIND_OFF_HUB_*` (hub-connected wind) | `OFFSHOREGRID_GDATA.inc` | `OFFSHOREGRID_AGKN.inc` (hub areas) | no sheet of its own; closest is `21 Offshore Wind AC Fixed` without the substation and export cable | Turbines and foundation; probably also the cable to the hub, since the cost rises with distance class | Apr 2022 (Juan) |
| `GNR_OFF_HUB_2GW` (hub platform) | `OFFSHOREGRID_GDATA.inc` | `OFFSHOREGRID_AGKN.inc` | the substation part of `21 Offshore Wind AC Fixed` (AC) or of `21 Far shore Wind DC Fixed` (DC) | Platform and electrical equipment (Koivisto et al. 2019b) | 2020 |
| Hub export cable | `XINVCOST_BALTHUB` in `OFFSHOREGRID_XINVCOST.inc` | transmission investment between hub region and onshore region | the export-cable part of the same sheets | Cable per MW for each hub–shore line | 2022 |

**DEA data sheets that nothing in the model uses:**
- `21 Nearshore Wind AC`;
- `21 Offshore Wind AC Floating`;
- `21 Far shore Wind DC Fixed`;
- `21 Far shore Wind DC Floating`.

**Model technologies that exist but are not used:**
- `*-OFF1_WT_WIND_OFF_L-RG*`, the 2021–22 radial technologies in `OFFSHOREGRID_GDATA.inc`;
- the onshore variants `SP277-HH150`, `SP335-HH100` and `SP335-HH150`. The August 2025 update deactivated them (slide 18 of `VRE_update_doc.pptx`), and they no longer appear in `GDATA_renewable.inc`.

## 2. Vintage and catalogue year

Vintages 2030, 2040 and 2050 use the catalogue years 2030, 2040 and 2050. Vintage 2020 differs by technology:

| Technology | Vintage 2020 investment | Vintage 2020 O&M |
|---|---|---|
| Onshore | DEA 2020 (equal for all three turbine types) | DEA 2030 value |
| Radial offshore | same as vintage 2030 (the catalogue has no 2020; DEA 2025 would be 11–19% higher) | Older catalogue: 47.1 k€/MW/yr, 13% above DEA 2025 |
| Hub-connected wind | 2022 data | 2022 data |

The valid scenario `only2035_45_myopic_8x24` invests in vintages 2030 (simulation year 2035) and 2040 (simulation year 2045). Vintage 2020 does not affect it.

## 3. Consistency check

All values are model vs DEA × 0.944, in €2012. Within each technology, every resource grade (radial and onshore) or distance class (hub-connected) has the same O&M. Hub-connected wind is shown for distance class RG1.

### Investment, M€2012/MW

"Turbine side" means DEA project development + turbines + foundation + array cables. It excludes the offshore substation and the export cable.

| Model technology | DEA part | 2030 | 2040 | 2050 |
|---|---|---|---|---|
| Radial SP316 | AC Fixed, total | 2.33 vs 2.26 (+3%) | 2.06 vs 2.02 (+2%) | 1.89 vs 1.88 (+1%) |
| Radial SP370 | AC Fixed, total | 2.13 vs 2.26 (−6%) | 1.89 vs 2.02 (−7%) | 1.73 vs 1.88 (−8%) |
| Hub-connected wind, SD-30M | AC Fixed, turbine side | 1.69 vs 1.47 (+15%) | 1.57 vs 1.30 (+21%) | 1.52 vs 1.22 (+25%) |
| Hub-connected wind, SD-20M | AC Fixed, turbine side | 1.58 vs 1.47 (+8%) | 1.46 vs 1.30 (+12%) | 1.42 vs 1.22 (+17%) |
| Hub platform | AC Fixed, substation | 0.18 vs 0.54 (−66%) | 0.16 vs 0.50 (−67%) | 0.16 vs 0.45 (−63%) |
| Hub platform | DC Fixed, substation | 0.18 vs 1.00 (−82%) | 0.16 vs 0.92 (−82%) | 0.16 vs 0.84 (−80%) |
| Onshore SP277-HH100 | Onshore, total | 1.12 vs 1.08 (+3%) | 1.02 vs 1.05 (−3%) | 0.95 vs 1.03 (−8%) |
| Onshore SP199-HH100 | Onshore, total | 1.36 vs 1.08 (+26%) | 1.25 vs 1.05 (+19%) | 1.16 vs 1.03 (+13%) |
| Onshore SP199-HH150 | Onshore, total | 1.71 vs 1.08 (+58%) | 1.56 vs 1.05 (+49%) | 1.45 vs 1.03 (+41%) |

The DEA export cable (AC, 60 km) is 0.25 M€2012/MW for 2030, about 4.2 k€2012/MW per km. The hub export cables in `XINVCOST_BALTHUB` are given per line (for example DK_hub_1–DK2 0.16 M€2012/MW in 2030). Comparing the two needs the line lengths.

### O&M

| Model technology | Fixed O&M, k€2012/MW/yr (2030 / 2040 / 2050) | Variable O&M, €2012/MWh (2030 / 2040 / 2050) |
|---|---|---|
| Radial SP316 and SP370 | 32.09 / 28.32 / 26.43 vs 32.10 / 28.32 / 26.43 (exact) | 3.26 / 2.82 / 2.62 vs 3.25 / 2.83 / 2.63 (exact) |
| Hub-connected wind | 37.46 / 32.65 / 31.69 vs the same DEA values (+15 to +20%) | 3.74 / 3.29 / 3.12 (+15 to +19%) |
| Hub platform | 0 | 0 |
| Onshore, all types | 15.69 / 15.03 / 14.69 vs 15.73 / 15.07 / 14.73 (−0.3%) | 1.86 / 1.78 / 1.74 vs 1.86 / 1.79 / 1.75 (−0.3%) |
| Onshore existing | 23.62, against 15.48 for new turbines in DEA 2020 (+53%) | 2.58 |
| Offshore existing | 47.59, against 41.54 for new turbines in DEA 2025 (+15%) | 3.60 |

### Technical data

| | Model | DEA |
|---|---|---|
| Lifetime, radial offshore | 30 | 30 |
| Lifetime, hub-connected wind | 27 (vintage 2020), then 30 | 30 |
| Lifetime, onshore | 30 | 27 (2020–2025), then 30 |
| Unit size, radial offshore, 2030 / 2040 / 2050 | 15 / 15 / 15 MW (RG1); 20 / 25 / 30 MW (RG2–3) | 20 / 30 / 35 MW |
| Unit size, hub-connected wind | 20 / 25 / 30 MW | 20 / 30 / 35 MW |
| Unit size, onshore | 3.15 MW (SP199) and 3.45 MW (SP277), all vintages | 5 / 5.5 / 6 MW |
| Turbine, radial offshore | specific power 316 or 370 W/m², hub height 155 m, all vintages | 2030: 320 W/m², 170 m; 2040: 310 W/m², 210 m |
| Turbine, hub-connected wind | not specified | as above |
| Full-load hours, offshore | radial: DK1 SP316 RG1–RG3 5103 to 4401 h; DK2 4393 to 4338 h. Hub-connected wind: DK_hub_1 RG1 4390 h, RG2 3502 h (with 6 GW wake losses). Constant over vintages | 4550 (2030) rising to 4650 h (2050) |
| Full-load hours, onshore | DK1 RG1: SP277-HH100 3902 h, SP199-HH150 5003 h | 3600 h (2030) |

## 4. Findings

1. **Radial offshore O&M follows the catalogue exactly. Investment follows it on average.** SP316 is 1–3% above the catalogue total and SP370 is 6–8% below. The rule that splits the two turbine types is not documented. The earlier statement "within 1–3%" holds for SP316 only.
2. **Hub-connected wind does not follow the catalogue anywhere.**
   - Its turbine side costs 8–25% more than the catalogue's, and its learning curve is flatter.
   - Its O&M is 15–20% higher.
   - Its platform costs 63–67% less than the catalogue's AC substation, or 80–82% less than the DC one.

   The two gaps partly offset each other. The platform gap is the larger, so the hub advantage in results comes mainly from the platform cost (see [ADR 0002](adr/0002-radial-and-hub-connected-costs-from-different-datasets.md)).
3. **The hub data and the catalogue split their costs differently.** The catalogue prices only array cables, at 0.04 M€2020/MW. Hub-connected wind probably includes the cable from the wind farm to the hub, which grows with distance class by about 0.04 M€2012/MW per class. Confirming this needs the source workbook `Data.xlsm`.
4. **Onshore costs are not taken from the current data sheet.**
   - Only `SP277-HH100` is close to the catalogue's generic turbine (within ±3% for vintages 2030–2040, −8% for 2050).
   - The two `SP199` turbines carry premiums of 13–58% for the larger rotor and taller tower. The catalogue cannot support these premiums.
   - Onshore O&M matches the catalogue to 0.3%.
   - Theo's February 2026 update did not change onshore costs.
5. **In vintage 2020 all onshore types cost the same, but from 2030 they differ by up to 53%.** So in simulation years 2020–2029, `SP199-HH150` (highest full-load hours) costs as much as the standard turbine. This does not affect the 2035/2045 scenario.
6. **Existing turbines have higher O&M than new ones:** onshore +53% and offshore +15% against the catalogue. This may be intended because the fleet is older, but no source is given.
7. **Unit sizes lag the catalogue.** Radial `RG1` is stuck at 15 MW, while `RG2–3` and hub-connected wind grow to 30 MW against the catalogue's 35 MW. This matters only where unit size enters the model, such as unit commitment.
8. **Full-load hours come from different sources for the two routes.**
   - Radial profiles come from the weather-year module for named turbines (SP316 or SP370, hub height 155 m).
   - Hub profiles come from the 2022 CorRES data, with an unnamed turbine and wake losses that depend on hub size.
   - Neither route's full-load hours change by vintage, while the catalogue expects a 6% rise from 2025 to 2050.

## 5. Follow-ups

See [todo.md](todo.md).
