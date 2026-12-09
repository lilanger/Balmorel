# Wind technologies and the DEA technology catalogue

This page matches every wind technology in the Balthub data to the Danish Energy Agency (DEA) technology catalogue and checks how consistent each one is with it. Names follow the [glossary](../GLOSSARY.md) and the [naming doc](offshoregrid-naming.md).

**Reference.** DEA, *Technology Data for Generation of Electricity and District Heating*, data sheet of August 2026. A copy is in the student project folder as `DEA_technology_data_electricity_DH_Aug2026.xlsx`. Financial data are in €2020, and the model runs in €2012. The model's renewables data convert with about 0.944: offshore O&M matches the catalogue at 0.9439 and onshore O&M at 0.9416. All comparisons below therefore use DEA × 0.944.

Theo's February 2026 update (`Balmorel_data` `ae1251e`) may have used an earlier release of the catalogue than this data sheet. That could explain the small investment gaps for radial offshore wind.

## 1. Which Balmorel technology matches which DEA data sheet

| Balmorel technology | Defined in | Allowed through | DEA data sheet | What the cost includes | Last cost update |
|---|---|---|---|---|---|
| `GNR_WT-SP277-HH100_ONS_RG1–3` | `GDATA_renewable.inc` | `INVDATA_renewable.inc` (47 regions) | `20 Onshore turbines` (one generic turbine: 2030 specific power 303 W/m², hub height 100 m) | Turbine, installation, internal grid, neighbour settlements, land | Aug 2025 (`v20250829`) |
| `GNR_WT-SP199-HH100_ONS_RG1–3` | same | same | same sheet; the catalogue has no low-specific-power variant | same, plus a premium for the larger rotor (Swisher et al. 2022, see section 6) | Aug 2025 |
| `GNR_WT-SP199-HH150_ONS_RG1–3` | same | same | same sheet; the catalogue has no tall-tower variant | same, plus a premium for the larger rotor and taller tower (Swisher et al. 2022, see section 6) | Aug 2025 |
| `GNR_WT_WIND_ONS_Existing_RG1–3` | same | same | none (existing capacity, O&M only) | O&M only | – |
| `GNR_WT-SP316-HH155_OFF_bottom_fixed_RG1–3` (radial) | same | `INVDATA_renewable.inc` (38 offshore areas) | `21 Offshore Wind AC Fixed` (60 km to shore, 30 m sea depth) | Catalogue total, including the offshore substation and the export cable | Feb 2026 (`ae1251e`) |
| `GNR_WT-SP370-HH155_OFF_bottom_fixed_RG1–3` (radial) | same | same | same sheet; the catalogue has one turbine only | same; 8.5% cheaper than SP316 (factor 0.915; source not documented, matches the onshore Swisher scaling; see section 6) | Feb 2026 |
| `GNR_WT_WIND_OFF_Existing_RG1–3` | same | same | none (existing capacity, O&M only) | O&M only | – |
| `GNR_WT_WIND_OFF_HUB_*` (hub-connected wind) | `OFFSHOREGRID_GDATA.inc` | `OFFSHOREGRID_AGKN.inc` (hub areas) | no sheet of its own; to be re-based on `21 Far shore Wind DC Fixed` without the substation and export cable (see [todo.md](todo.md)); compared below with both sheets | Turbines and foundation; probably also the cable to the hub, since the cost rises with distance class | Apr 2022 (Juan) |
| `GNR_OFF_HUB_2GW` (hub platform) | `OFFSHOREGRID_GDATA.inc` | `OFFSHOREGRID_AGKN.inc` | the substation part of `21 Offshore Wind AC Fixed` (AC) or of `21 Far shore Wind DC Fixed` (DC) | Platform and electrical equipment (Koivisto et al. 2019b) | 2020 |
| Hub export cable | `XINVCOST_BALTHUB` in `OFFSHOREGRID_XINVCOST.inc` | transmission investment between hub region and onshore region | the export-cable part of the same sheets | Cable per MW for each hub–shore line | 2022 |

**DEA data sheets that nothing in the model uses:**
- `21 Nearshore Wind AC`;
- `21 Offshore Wind AC Floating`;
- `21 Far shore Wind DC Fixed` (the planned basis for the hub route);
- `21 Far shore Wind DC Floating`.

**Model technologies that exist but are not used:**
- `*-OFF1_WT_WIND_OFF_L-RG*`, the 2021–22 radial technologies in `OFFSHOREGRID_GDATA.inc`;
- the onshore variants `SP277-HH150`, `SP335-HH100` and `SP335-HH150`. The August 2025 update deactivated them (slide 18 of `VRE_update_doc.pptx`), and they no longer appear in `GDATA_renewable.inc`.

### The two DEA offshore reference wind farms

Radial offshore wind uses `21 Offshore Wind AC Fixed`. Hub-connected wind is to be re-based on `21 Far shore Wind DC Fixed` (see [todo.md](todo.md)). Both sheets describe the same wind farm of 70 turbines, with the same turbine, outage and lifetime assumptions. Only the site and the grid connection differ.

| Assumption | AC Fixed (radial) | DC Fixed (hubs) | Model today |
|---|---|---|---|
| **Sea depth** | 30 m | 40 m | Hub-connected wind: `SD-20M` or `SD-30M` (Baltic hubs `SD-20M` only). Radial: not specified |
| **Distance to shore** | 60 km | 175 km | Hub-connected wind: per hub–shore line in `XINVCOST_BALTHUB` and `XLOSS` (lengths not stored). Radial: not specified; the areas lie inside onshore regions |
| **Grid connection type** | AC | DC | Hubs: not specified (the losses grow with distance only, with no converter loss). Radial: AC, through the catalogue cost |
| **Offshore substation** | yes | yes | Radial: in `GDINVCOST0`. Hubs: hub platform `GNR_OFF_HUB_2GW` |
| **Specific power**, 2025 / 2030 / 2035 / 2040 / 2050 | 343 / 320 / 310 / 310 / 310 W/m² | same | Radial: `SP316` or `SP370`, all vintages. Hubs: 340 W/m² (`SP340-HH150`, in the profiles; see below) |
| **Hub height** | 150 / 170 / 190 / 210 / 220 m | same | Radial: 155 m (`HH155`), all vintages. Hubs: 150 m (in the profiles) |
| **Rotor diameter** | 236 / 280 / 320 / 350 / 380 m | same | follows from specific power and rating; not stored |
| **Turbine rating** | 15 / 20 / 25 / 30 / 35 MW | same | `GDUCUNITSIZE` (radial `RG1` 15 MW; `RG2–3` and hubs 20 / 25 / 30 MW for vintages 2030 / 2040 / 2050). Hub profiles: 18 MW |
| **Wind farm size** | 70 turbines: 1.05 / 1.4 / 1.75 / 2.1 / 2.45 GW | same | Hub platform 2 GW; Baltic hub sizes 2 / 4 / 6 GW |
| **Specific area coverage** | 5 / 6 / 7 / 8 / 10 MW/km² | same | Potentials (`SUBTECHGROUPKPOT`, `OFFSHOREGRID_SUBTECHGROUPKPOT`) are in MW; no area density stored. Hub profiles and wake losses: 7 MW/km² |
| **Average full-load hours** | 4400 / 4550 / 4600 / 4650 / 4650 h | 4500 / 4650 / 4700 / 4750 / 4750 h | From weather data per area, constant over vintages (see section 3) |
| **Forced outage** | 2% | same | `GDFOR` empty; in the profiles |
| **Planned outage** | 0.5 weeks per year | same | `GDPLANMAINT` empty |
| **Technical lifetime** | 30 years | same | 30 years (hub-connected wind vintage 2020: 27) |
| **Construction time** | 3.5 years | same | not modelled |
| **Grid losses** (note B) | about 2% of the 5% total loss | same | Radial: none (inside the onshore region). Hubs: `XLOSS`, e.g. DK_hub_1–DK2 0.2% |

There are no 2020 values. The catalogue's new version starts in 2025.

**What this means for the hubs:**
- The DC sheet's wind farm sits deeper (40 m) and farther out (175 km) than the Baltic hubs' sea depth class (`SD-20M`). The foundation and export cable parts therefore need adjusting to the hubs' own depth and line lengths, not just copying.
- The catalogue's wind farm grows from 1.05 to 2.45 GW. That is the same order as one 2 GW hub platform, so the cost per MW of the platform fits without scaling up to 4–6 GW. Larger hubs then rely on the economies-of-scale tables.

### Where the radial offshore turbines and time series come from

The `SP…-HH…` names follow the technology classes DTU computed for ENTSO-E's Pan-European Climate Database (PECD, 2021 update). The Balmorel time series for radial offshore wind are published as a DTU dataset: Nayak, Koivisto, Kanellas, *Time series of hourly resolution Offshore Wind generation for European Scale Energy system studies*, DTU Data, posted 20 Oct 2025, [doi:10.11583/DTU.29617955](https://doi.org/10.11583/DTU.29617955), CC BY 4.0. It is part of the collection [doi:10.11583/DTU.c.7964141](https://doi.org/10.11583/DTU.c.7964141).

| Item | DTU dataset | Compared with |
|---|---|---|
| Folders | `Existing` (the 2020 fleet), `Future_bottom_fixed`, `Future_floating` | Balmorel uses existing and bottom-fixed only; it has no floating technology |
| Turbines | Specific power 316 and 370 W/m². Hub height: the text says 150 m, the names say `HH155` | DEA AC Fixed: 320 W/m² and 170 m for 2030 |
| Resource grades | `RGA` = best 10% of locations by mean wind speed within each region; `RGB` = 10–50%; `RGC` = remaining 50%. In Balmorel these are presumably `RG1` / `RG2` / `RG3` (full-load hours fall in that order) | The 2026 paper describes 10% / 30% / 60%, citing an earlier method |
| Bottom-fixed sites | Sea depth up to 50 m, up to 100 km from shore, protected areas (IUCN Ia–VI) excluded; bathymetry from the Global Wind Atlas. Existing wind farms in the region are not considered | DEA AC Fixed: 30 m, 60 km. DEA DC Fixed (175 km) lies beyond this range |
| Floating sites | Sea depth up to 500 m, up to 300 km from shore | not used |
| Losses | Wake losses included, with the smoothest storm-shutdown technology. In addition, 5% other losses and unavailability for future technologies, and 10% for existing ones | DEA: about 5% in total, of which 2% grid losses. Balmorel's `GDFOR` is empty, so availability is in the profiles |
| Weather | ERA5 combined with the Global Wind Atlas, 1980–2021, hourly, timestamps in GMT; columns are Balmorel regions | – |
| Costs | none | The cost factors in section 6 do not come from this dataset |

Related papers named on the dataset page: *Validation of European-scale simulated wind speed and wind generation time series* (method) and *Power fluctuations in high-installation-density offshore wind fleets* (wake losses and storm shutdown).

Hub-connected wind does not use this dataset. Its profiles come from the 2022 CorRES data with hub-size-dependent wake losses (see section 4).

### The hub turbine

The hub turbine type is stated in the Energy 2026 paper (Bramstoft et al., Energy 348 (2026) 140554, section 2.3):

> "Installation density of 7 MW/km² is assumed for each hub, with 18 MW turbines of 340 W/m² specific power at a hub height of 150 m. The turbine type and hub height align approximately to the 2030 offshore wind technology assumptions in [44]."

[44] is the DEA catalogue, 2021 edition. The wake modelling (PyWake microscale wakes plus an empirical mesoscale correction, storm shutdown as in Murcia Leon et al. 2021, 5% other losses) follows Koivisto et al. 2022 (IET Wind Integration Workshop, [doi:10.1049/icp.2022.2732](https://doi.org/10.1049/icp.2022.2732)). In our naming this is `SP340-HH150`: between the two radial types, and close to the current catalogue's 2025 turbine (SP343, 150 m, 15 MW). The profiles keep this turbine for all vintages. The hub technology names do not carry it.

Decision: hub-connected wind keeps `SP340-HH150` and its profiles. When its costs are re-based on the DC sheet, the turbine side is scaled by 0.96 (section 6; [todo.md](todo.md)).

**The earlier PECD 2021 data (2022).** Before the 2025 Balmorel datasets, DTU (Koivisto, Murcia Leon) published the series made for ENTSO-E's PECD 2021 update in the collection [doi:10.11583/DTU.c.5939581](https://doi.org/10.11583/DTU.c.5939581). It includes existing offshore wind ([doi:10.11583/DTU.19691002](https://doi.org/10.11583/DTU.19691002), posted 3 May 2022) and future technologies such as [SP316-HH155](https://data.dtu.dk/articles/dataset/Offshore_wind_generation_time_series_for_technology_SP316_HH155_PECD_2021_update_/19690606). ENTSO-E chose the future technologies together with DTU, and used the data in ERAA 2021, Winter Outlook 2021–22 and TYNDP 2022. Differences from the 2025 Balmorel datasets:

- The columns are PECD regions with country aggregates (e.g. `UK00_OFF`), not Balmorel regions.
- The weather years are 1982–2019, not 1980–2021.
- Existing offshore wind has 5% other losses and unavailability, against 10% in the 2025 dataset.
- The method papers are [Applied Energy 2021, 117794](https://doi.org/10.1016/j.apenergy.2021.117794) and, for wake losses and storm shutdown, [Wind Energy Science 6, 461 (2021)](https://doi.org/10.5194/wes-6-461-2021).

This is the same team and the same period as Juan's 2022 hub data. Whether the 2022 hub series (`OFFSHOREGRID_WND_VAR_T`) were produced with the same PECD 2021 tools has not been checked.

### Where the onshore turbines and time series come from

Same authors, same date and same collection: *Time series of hourly resolution Onshore Wind generation for European Scale Energy system studies*, DTU Data, posted 20 Oct 2025, [doi:10.11583/DTU.29618153](https://doi.org/10.11583/DTU.29618153), CC BY 4.0.

| Item | DTU dataset | Balmorel |
|---|---|---|
| Folders | `Existing` (the 2020 fleet) and `Future` | `ONS_Existing` and the investment technologies |
| Turbines | Specific power 199, 277 and 335 W/m²; hub height 100, 150 and 200 m (9 combinations) | Only `SP199-HH100`, `SP199-HH150` and `SP277-HH100`. The August 2025 update deactivated `SP277-HH150`, `SP335-HH100` and `SP335-HH150`; no `HH200` was ever used |
| Resource grades | `RGA` best 10%, `RGB` 10–50%, `RGC` remaining 50%, by mean wind speed within each region | `RG1` / `RG2` / `RG3` (presumed mapping, as offshore) |
| Sites | All onshore land, excluding lakes and rivers, urban areas, military areas, land above 1500 m, and protected areas (IUCN Ia–VI). Existing wind farms are not considered | – |
| Losses | Wake losses modelled, plus 5% other losses and unavailability | `GDFOR` empty; in the profiles |
| Weather | ERA5 combined with the Global Wind Atlas, 1980–2021, hourly, GMT; columns are Balmorel regions | – |
| Costs | none | – |

Related papers named on the dataset page: *Validation of European-scale simulated wind speed and wind generation time series* (method) and *Competitiveness of a low specific power, low cut-out wind speed wind turbine in North and Central Europe towards 2050* (resource grades). The second paper (Swisher et al. 2022) is the source of the onshore turbine-type costs; see section 6.

## 2. Vintage and catalogue year

Vintages 2030, 2040 and 2050 use the catalogue years 2030, 2040 and 2050. Vintage 2020 differs by technology:

| Technology | Vintage 2020 investment | Vintage 2020 O&M |
|---|---|---|
| Onshore | DEA 2020 (equal for all three turbine types) | DEA 2030 value |
| Radial offshore | same as vintage 2030 (the catalogue has no 2020; DEA 2025 would be 11–19% higher) | Older catalogue: 47.1 k€/MW/yr, 13% above DEA 2025 |
| Hub-connected wind | 2022 data | 2022 data |

The valid scenario `only2035_45_myopic_8x24` invests in vintages 2030 (simulation year 2035) and 2040 (simulation year 2045). Vintage 2020 does not affect it.

## 3. Consistency check

All values are model vs DEA × 0.944, in the units of `GDATA_renewable.inc`. Note (Dec 2026): 0.944 is EU HICP 2016/2020, so these values are €2016. The model now divides them by 1.022 to €2012 (block after the table in `GDATA_renewable.inc`), and DEA is converted with 0.924. The ratios below are unchanged. Within each technology, every resource grade (radial and onshore) or distance class (hub-connected) has the same O&M. Hub-connected wind is shown for distance class RG1.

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
| Turbine, hub-connected wind | `SP340-HH150`, 18 MW, 7 MW/km², all vintages (in the profiles; Energy 2026 paper, section 2.3) | as above |
| Full-load hours, offshore | radial: DK1 SP316 RG1–RG3 5103 to 4401 h; DK2 4393 to 4338 h. Hub-connected wind: DK_hub_1 RG1 4390 h, RG2 3502 h (with 6 GW wake losses). Constant over vintages | 4550 (2030) rising to 4650 h (2050) |
| Full-load hours, onshore | DK1 RG1: SP277-HH100 3902 h, SP199-HH150 5003 h | 3600 h (2030) |

## 4. Findings

1. **Radial offshore O&M follows the catalogue exactly. Investment follows it on average.** SP316 is 1–3% above the catalogue total and SP370 is 6–8% below. The factor between the two turbine types (0.915) is not documented; it matches the onshore Swisher scaling, while WISDEM gives 0.87–0.89 for the turbine alone (section 6). The earlier statement "within 1–3%" holds for SP316 only.
2. **Hub-connected wind does not follow the catalogue anywhere.**
   - Its turbine side costs 8–25% more than the catalogue's, and its learning curve is flatter.
   - Its O&M is 15–20% higher.
   - Its platform costs 63–67% less than the catalogue's AC substation, or 80–82% less than the DC one.

   The two gaps partly offset each other. The platform gap is the larger, so the hub advantage in results comes mainly from the platform cost (see [ADR 0002](adr/0002-radial-and-hub-connected-costs-from-different-datasets.md)).
3. **The hub data and the catalogue split their costs differently.** The catalogue prices only array cables, at 0.04 M€2020/MW. Hub-connected wind probably includes the cable from the wind farm to the hub, which grows with distance class by about 0.04 M€2012/MW per class. Confirming this needs the source workbook `Data.xlsm`.
4. **Onshore costs are not taken from the current data sheet.**
   - Only `SP277-HH100` is close to the catalogue's generic turbine (within ±3% for vintages 2030–2040, −8% for 2050).
   - The two `SP199` turbines carry premiums of 13–58% for the larger rotor and taller tower. The catalogue, with one generic turbine, cannot support these premiums; they come from WISDEM via Swisher et al. 2022 (section 6).
   - Onshore O&M matches the catalogue to 0.3%.
   - Theo's February 2026 update did not change onshore costs.
5. **In vintage 2020 all onshore types cost the same, but from 2030 they differ by up to 53%.** So in simulation years 2020–2029, `SP199-HH150` (highest full-load hours) costs as much as the standard turbine. This does not affect the 2035/2045 scenario.
6. **Existing turbines have higher O&M than new ones:** onshore +53% and offshore +15% against the catalogue. This may be intended because the fleet is older, but no source is given.
7. **Unit sizes lag the catalogue.** Radial `RG1` is stuck at 15 MW, while `RG2–3` and hub-connected wind grow to 30 MW against the catalogue's 35 MW. This matters only where unit size enters the model, such as unit commitment.
8. **Full-load hours come from different sources for the two routes.**
   - Radial profiles come from the 2025 DTU dataset for named turbines (SP316 or SP370, hub height 155 m), the same turbine in every vintage. The DEA turbine whose cost the model uses grows to a 210–220 m hub from 2040, so cost and yield describe different turbines (section 6).
   - Hub profiles come from the 2022 CorRES data, for an 18 MW `SP340-HH150` turbine at 7 MW/km², with wake losses that depend on hub size.
   - Neither route's full-load hours change by vintage, while the catalogue expects a 6% rise from 2025 to 2050.

## 5. DEA cost types → Balmorel parameters

### General fields

| DEA field | DEA unit | Balmorel parameter | Balmorel unit | Conversion | How the model uses it |
|---|---|---|---|---|---|
| Nominal investment (*total) | M€2020/MW | `GDATA(G,'GDINVCOST0')` | M€2012/MW | × 0.944 | × annuity `ANNUITYCG` per year, for new capacity only |
| Technical lifetime | years | `GDLIFETIME` → `ANNUITYCG` | years | – | 4% discount rate: 30 years gives 0.0578, 27 years 0.0612, 40 years 0.0505 |
| Fixed O&M (*total) | €2020/MW/yr | `GDOMFCOST0` | k€2012/MW/yr | × 0.944 / 1000 | Applies to all capacity, existing and new |
| Variable O&M (*total) | €2020/MWh | `GDOMVCOST0` | €2012/MWh | × 0.944 | Per MWh generated |
| Generating capacity for one unit | MW | `GDUCUNITSIZE` | MW | – | Only with unit commitment |
| Average annual full-load hours | h | not taken from DEA: `WNDFLH` per area, with the hourly profile in `WND_VAR_T` / `OFFSHOREGRID_WND_VAR_T` | h | – | Weather-year module (radial, onshore) or CorRES 2022 (hubs) |
| Forced and planned outage | % | `GDFOR`, `GDPLANMAINT` | – | – | Empty for all wind technologies; availability is in the profiles |
| Hub height, rotor diameter, specific power | m, W/m² | Only in the technology name (`SP…-HH…`) | – | – | Choose the profile, not the cost |

### Offshore investment parts, by route

The model has no fixed O&M for transmission or for the hub platform (`GDOMFCOST0` = 0). The catalogue's fixed O&M covers the whole wind farm, including the substation and the export cable, so it belongs entirely in the wind technology's `GDOMFCOST0` on both routes.

| DEA investment part | Radial offshore wind (`21 Offshore Wind AC Fixed`) | Hub route today (2022 data) | Hub route after re-basing (`21 Far shore Wind DC Fixed`, see [todo.md](todo.md)) |
|---|---|---|---|
| Project development | radial `GDINVCOST0` | hub-connected wind `GDINVCOST0` | hub-connected wind `GDINVCOST0` |
| Turbines | radial `GDINVCOST0` | same | same |
| Foundation | radial `GDINVCOST0` | same; sea depth class `SD-20M` / `SD-30M` adds ≈ 0.11 | same; derive the sea depth classes from the catalogue |
| Array cables | radial `GDINVCOST0` | same; distance class adds ≈ 0.04 per step (probably the cable to the hub) | same; decide the distance-class step |
| Offshore substation | radial `GDINVCOST0` | hub platform `GNR_OFF_HUB_2GW` `GDINVCOST0`, per MW of platform capacity, annuity over 40 years | same parameter, DC substation cost |
| Export cables | radial `GDINVCOST0` | `XINVCOST_BALTHUB`, in **€2012/MW** (not M€) per hub–shore line, annuity `ANNUITYCX` over 40 years | same parameter, DC cost per km × line length |
| Fixed O&M (total) | radial `GDOMFCOST0` | hub-connected wind `GDOMFCOST0` | hub-connected wind `GDOMFCOST0` |
| Variable O&M (total) | radial `GDOMVCOST0` | hub-connected wind `GDOMVCOST0`; `XCOST` (0.0001 €/MWh) is only a tie-breaker | same |

**Annuities differ between the routes.** The radial route annualises its substation and export cable with the wind farm's 30-year annuity (0.0578). The hub route annualises its platform and export cables over 40 years (0.0505). The same grid investment therefore costs the radial route about 14% more per year. Keep this in mind when re-basing, or give both routes the same lifetime for grid parts.

### Onshore investment parts

All six catalogue parts go into `GDINVCOST0` together: equipment, installation and development, decommissioning of existing turbines, grid connection (internal grid only), neighbour settlements, and land.

## 6. Turbine-type premiums against the catalogue

The catalogue has one onshore turbine and one turbine per offshore data sheet. The model has several turbine types per route. It prices each type as a **fixed factor on a reference type**, and that factor is the same in every vintage. The reference type then deviates from the catalogue by vintage.

### Factor on the reference type (investment only; O&M is the same for all types)

| Turbine type | Factor on reference | Origin |
|---|---|---|
| Onshore `SP277-HH100` | 1.000 (reference) | Swisher et al. 2022, Table 5; in Balmorel since Juan's Nov 2020 data (`20d0b65`), kept by Theo in Aug 2025 (`6c0ddf0`) |
| Onshore `SP199-HH100` | 1.22 (2030–2050) | Swisher et al. 2022, `SP198-HH100` (1.52 / 1.25 = 1.216); added in Aug 2025 |
| Onshore `SP199-HH150` | 1.53 (2030–2050) | Swisher et al. 2022, `SP198-HH150` (1.91 / 1.25 = 1.528); in Balmorel since Nov 2020 |
| All onshore types, vintage 2020 | 1.000 | set to DEA 2020 for all types in Aug 2025 |
| Offshore radial `SP316-HH155` | 1.000 (reference) | Theo, Aug 2025; costs raised in Feb 2026 (`ae1251e`) |
| Offshore radial `SP370-HH155` | 0.915 (all vintages) | Theo, Aug 2025; the factor was kept in Feb 2026 |
| Hub-connected wind, distance class `RG2_6-GW` | ≈ 1.02 against `RG1` | Juan, Mar 2022 (`6651489`) |
| Hub-connected wind, sea depth class `SD-30M` | + ≈ 0.11 M€2012/MW against `SD-20M` (an addition, not a factor) | Juan, Mar 2022 |

The old Juan-era data had one more type, `LWST100` (low-wind turbine, factor 1.99 on `SP277-HH100`). It was removed in Aug 2025.

### Where the onshore premiums come from: Swisher et al. 2022

The onshore turbine-type costs come from P. Swisher, J. P. Murcia Leon, J. Gea-Bermúdez, M. Koivisto, H. A. Madsen, M. Münster, *Competitiveness of a low specific power, low cut-out wind speed wind turbine in North and Central Europe towards 2050*, Applied Energy 306 (2022) 118043, [doi:10.1016/j.apenergy.2021.118043](https://doi.org/10.1016/j.apenergy.2021.118043), section 3.1 and Table 5. Juan's November 2020 data match Table 5 to three decimals:

| Turbine (Swisher, Table 4) | Rating, rotor, specific power, hub height | Table 5 CapEx, M€2012/MW (2025 / 2035 / 2045) | Juan's Nov 2020 GDATA (vintages 2020 / 2030 / 2040) |
|---|---|---|---|
| `SP335-HH100` | 3.60 MW, 117 m, 335 W/m², 100 m | 1.14 / 1.03 / 0.95 | – |
| `SP335-HH150` | 3.60 MW, 117 m, 335 W/m², 150 m | 1.49 / 1.34 / 1.23 | – |
| `SP277-HH100` | 3.45 MW, 126 m, 277 W/m², 100 m | 1.25 / 1.12 / 1.03 | 1.247 / 1.123 / 1.033 |
| `SP277-HH150` | 3.45 MW, 126 m, 277 W/m², 150 m | 1.60 / 1.44 / 1.33 | – |
| `SP198-HH100` | 3.15 MW, 142 m, 198 W/m², 100 m | 1.52 / 1.37 / 1.26 | – (Theo's `SP199-HH100` uses its factor) |
| `SP198-HH150` | 3.15 MW, 142 m, 198 W/m², 150 m | 1.91 / 1.72 / 1.58 | 1.907 / 1.716 / 1.579 |
| `LW-13` (low wind, 100 W/m², cut-out 13 m/s) | 3.4 MW, 208 m, 100 W/m², 127.5 m | 2.19–2.57 (sensitivity); 2.48 at +45% | `LWST100`: 2.479 / 2.231 / 2.052 (the +45% price point) |

**Method (section 3.1):**
- **Turbine cost:** NREL's WISDEM model (module `Turbine_CostsSE`) estimates each turbine's cost from hub height, rotor diameter and rating.
- **Wind farm cost:** turbine CapEx ÷ 0.688, because turbines make up 68.8% of an onshore wind farm's CapEx (Stehly and Beiter, *2018 Cost of Wind Energy Review*).
- **Scaling to DEA:** all values × 1.296, so that the turbine type closest to the DEA catalogue (2020 edition) matches it. WISDEM's default is the US market.
- **Learning:** −10% from 2025 to 2035 and −8% from 2035 to 2045. Juan's vintage 2050 adds a further −6%.
- **O&M:** the same for all types, from DEA. The fixed O&M of 13.72 / 12.35 / 11.36 k€/MW/yr is Juan's `GDOMFCOST0`.
- **Unit size:** the turbine ratings 3.15 MW (SP198) and 3.45 MW (SP277) are the `GDUCUNITSIZE` values still in the model.
- **Simulation years and vintages:** the paper's simulation years 2025 / 2035 / 2045 correspond to vintages 2020 / 2030 / 2040, as for the hub data.

The "0.58 rule" found earlier (cost ∝ (hub height ÷ specific power)^0.58) is therefore not a rule anyone set. It is how WISDEM's component cost model behaves over this range of turbines, after the fixed 0.688 and 1.296 factors. Swisher's other turbines fit it within about 5%:

| Ratio | Swisher | Rule |
|---|---|---|
| `SP335-HH100` ÷ `SP277-HH100` | 0.91 | 0.90 |
| `SP277-HH150` ÷ `SP277-HH100` | 1.28 | 1.27 |
| `SP335-HH150` ÷ `SP277-HH100` | 1.19 | 1.13 |

So the rule is an approximation. For new turbine types, WISDEM itself, as the paper used it, is the better source.

**Other details from the paper and its appendix:**
- **Time series:** CorRES with WRF-downscaled ERA-Interim, 2009–2019, at 18,776 locations. These are older than the 2025 DTU datasets (ERA5 with the Global Wind Atlas, 1980–2021).
- **Wake losses:** plant power curves from CFD wake modelling, with all plants at the same power density of 5.6 MW/km².
- **Resource grades:** A = top 10% of locations by mean wind speed, B = 10–50%, C = bottom 50%. This is the same split as the 2025 datasets. The Energy 2026 paper's "10% / 30% / 60%" does not match either.

**Offshore:** the paper covers onshore only. Where the radial offshore factor `SP370` / `SP316` = 0.915 comes from is still open. It matches the onshore rule exactly ((316 / 370)^0.58 = 0.912). This suggests the onshore scaling was applied to the whole offshore investment, but this has not been confirmed.

### WISDEM check of the radial offshore factor

The cost model used by Swisher et al., NREL CSM 2015 in WISDEM (`wisdem.nrelcsm.nrel_csm_2015`), was run for the radial turbine types. Each type keeps its specific power and hub height of 155 m and takes the DEA turbine rating of each year. The rotor diameter follows from rating and specific power. Results are for turbine cost only, with steel blades and an 80 m/s tip speed / carbon blades and 90 m/s.

**Onshore check first.** With default settings, the model reproduces Swisher's Table 5 ratios against `SP277-HH100` within about 5%:

| Turbine | WISDEM | Swisher, Table 5 |
|---|---|---|
| `SP335-HH100` | 0.878 | 0.912 |
| `SP277-HH150` | 1.261 | 1.28 |
| `SP198-HH100` | 1.280 | 1.216 |
| `SP198-HH150` | 1.566 | 1.528 |

**Offshore, against the DEA turbine of each year:**

| DEA year | DEA turbine | `SP316-HH155` ÷ DEA turbine | `SP370-HH155` ÷ DEA turbine | `SP370` ÷ `SP316` |
|---|---|---|---|---|
| 2025 | 15 MW, SP343, HH150 | 1.08 / 1.07 | 0.95 / 0.95 | 0.878 / 0.887 |
| 2030 | 20 MW, SP320, HH170 | 1.00 / 0.99 | 0.87 / 0.87 | 0.871 / 0.880 |
| 2035 | 25 MW, SP310, HH190 | 0.96 / 0.95 | 0.83 / 0.83 | 0.867 / 0.876 |
| 2040 | 30 MW, SP310, HH210 | 0.95 / 0.94 | 0.82 / 0.82 | 0.865 / 0.873 |
| 2050 | 35 MW, SP310, HH220 | 0.95 / 0.94 | 0.82 / 0.82 | 0.862 / 0.870 |

A tower 15 m shorter (transition piece to hub instead of sea level to hub) changes the ratios by less than 0.005.

**What the check shows:**
- **The factor depends on the turbine, but only a little.** For the turbine alone, `SP370` ÷ `SP316` falls from about 0.88 to 0.87 as turbines grow, because the rotor's share of turbine cost rises (35–44%). A fixed factor is a fair simplification; its size is the bigger question.
- **The model's 0.915 is a weaker discount than WISDEM's turbine-only 0.87–0.89.** On the whole investment, the ratio should sit even closer to 1, because foundations, installation and array cables scale with MW, not with rotor size: total ratio = 1 − s × (1 − turbine ratio), where s is the turbine's share of total investment. To give 0.915, s would have to be about 0.65–0.75. With s around 0.5 the ratio would be about 0.94.
- **Matching `SP316-HH155` to the DEA total cost hides a turbine mismatch.** In 2025 the DEA turbine has a smaller rotor (SP343), so `SP316` should cost about 7% more for the turbine. From 2035 on, the DEA turbine has a 190–220 m tower, so `SP316-HH155` should cost about 5–6% less. With s ≈ 0.5, that is about +4% in 2025 and −3% from 2035 on the total. This is the same order as the 1–3% gap between `SP316` and the catalogue (section 3).
- **The yield side matters more than the cost side.** DEA's full-load hours (4400 rising to 4650 h) belong to the growing turbine with a hub of up to 220 m. The model takes its yield from the DTU profiles at hub height 155 m for every vintage. From 2035 on, the model therefore pays about the DEA price for a taller turbine but gets the yield of a 155 m hub. Radial offshore is slightly pessimistic in later vintages, partly offset by the lower tower cost.

**Hub-connected wind.** The hub turbine type is `SP340-HH150` (see below). At equal rating, WISDEM puts it at 0.93 × `SP316-HH155` for the turbine alone (0.930–0.936 for 2030–2050, steel or carbon blades). On the DC sheet's turbine side, where the turbine is 57–59%, that is a factor of **0.96** on the DEA turbine side, since the DEA 2030 turbine is close to `SP316-HH155` (0.99). The onshore 0.58 rule gives about 0.95 on the whole turbine, so the two agree roughly.

**Limits:** NREL CSM 2015 was fitted to onshore turbines of about 1.5–5 MW. At 15–35 MW its ratios show direction and rough size. Its absolute costs are not usable: the cost per kW wrongly rises with rating.

**Options if the factors should follow the catalogue (see [todo.md](todo.md)):**
1. A factor for `SP370` by vintage: about 0.88 / 0.87 / 0.87 / 0.87 for 2030 / 2035 / 2040 / 2050 if applied to the turbine alone (s = 1), or about 0.93–0.94 on the total with s ≈ 0.5.
2. Better: take the DEA turbine of each vintage as the reference and price both `SP316` and `SP370` from it with WISDEM, as Swisher et al. did onshore.

Both should wait for Theo's answer on where the 0.915 comes from.

### Factor against the catalogue (model ÷ DEA × 0.944)

| Turbine type | DEA reference | 2020 | 2030 | 2040 | 2050 |
|---|---|---|---|---|---|
| Onshore `SP277-HH100` | `20 Onshore turbines`, total | 1.002 | 1.031 | 0.972 | 0.924 |
| Onshore `SP199-HH100` | same | 1.002 | 1.258 | 1.189 | 1.127 |
| Onshore `SP199-HH150` | same | 1.002 | 1.580 | 1.493 | 1.412 |
| Radial `SP316-HH155` | `21 Offshore Wind AC Fixed`, total (2020: DEA 2025) | 0.888 | 1.032 | 1.018 | 1.007 |
| Radial `SP370-HH155` | same | 0.813 | 0.944 | 0.934 | 0.921 |
| Hub-connected wind `RG1 SD-30M` | AC Fixed, turbine side | 1.102 | 1.150 | 1.208 | 1.253 |
| Hub-connected wind `RG1 SD-20M` | AC Fixed, turbine side | 1.032 | 1.076 | 1.125 | 1.172 |
| Hub-connected wind `RG1 SD-30M` | DC Fixed, turbine side | – | 1.125 | 1.182 | 1.226 |
| Hub-connected wind `RG1 SD-20M` | DC Fixed, turbine side | – | 1.053 | 1.101 | 1.147 |
| Hub-connected wind `RG2_6-GW SD-20M` | DC Fixed, turbine side | – | 1.073 | 1.123 | 1.169 |

DC Fixed turbine side: 1.50 / 1.32 / 1.24 M€2012/MW for 2030 / 2040 / 2050. It is higher than AC Fixed because the foundation is for 40 m instead of 30 m. The DC sheet has no 2025 or 2020 value for comparison here.

**What the factors show:**
- **Onshore:** the reference turbine follows the catalogue within −8% to +3%. The two `SP199` premiums come on top. They have no basis in the DEA catalogue, but they do have one in WISDEM via Swisher et al. 2022. Theo carried that paper's factors forward (1.53 since 2020, 1.22 added in 2025).
- **Radial offshore:** `SP316` follows the catalogue within 0.7–3%. `SP370` keeps Theo's factor of 0.915 from August 2025 (WISDEM gives 0.87–0.89 for the turbine alone; see above).
- **Hub-connected wind:** above the catalogue's turbine side, and increasingly so in later vintages (1.05–1.25). This is because the 2022 learning curve is flatter than the catalogue's. It is not a turbine-type premium.

## 7. Follow-ups

See [todo.md](todo.md).
