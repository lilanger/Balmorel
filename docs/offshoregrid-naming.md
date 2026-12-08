# Offshore wind and hub naming in Balthub

How offshore wind, hub technologies and hub regions are named in the Balthub data, and how those names map to the cost tables in the published papers. Terms in **bold** are defined in [GLOSSARY.md](../GLOSSARY.md). The cost-basis decisions are in [ADR 0001](adr/0001-offshore-wind-costs-from-balthub-data-2022.md) and [ADR 0002](adr/0002-radial-and-hub-connected-costs-from-different-datasets.md).

Data source: `balmorelcommunity/Balmorel_data`, branch `Balthub_data`. The offshore grid files (`base/data/OFFSHOREGRID_*.inc`) match that branch's `GDATA.inc`. `base/data` is gitignored in this repo, so its history lives only in `Balmorel_data`.

## 1. Technology names

### Hub-connected wind

`GNR_WT_WIND_OFF_HUB_RG2_6-GW_SD-20M_Y-2020`

| Part | Meaning |
|---|---|
| `GNR_` | Generic candidate technology: one definition, allowed in many areas through `AGKN` |
| `WT_WIND_OFF` | Offshore wind turbine (type `GWND`, fuel `WIND`) |
| `HUB` | **Hub-connected wind**: connects to a hub, not to shore |
| `RG1` / `RG2` / `RG3` | **Distance class**: distance band from turbines to the hub. Cost rises with the class |
| `6-GW` | Variant of `RG2` used by every Baltic hub region (see section 2). About 0.014 M€2016/MW below plain `RG2`. Meaning not documented anywhere; asked of the data author |
| `SD-20M` / `SD-30M` | **Sea depth class**: 20 m or 30 m, which sets the foundation cost |
| `Y-2020` | **Vintage**: can be invested in from 2020 to 2029 (`GDFROMYEAR` 2020, `GDLASTYEAR` 2029) |

### Hub platform

`GNR_OFF_HUB_2GW_Y-2020`: the **hub platform** with its electrical equipment, 2 GW, type `HUB_OFF`, fuel `DUMMY`. Its cost per MW falls with size through economies of scale in `OFFSHOREGRID_GINVCOST_ES.inc` / `OFFSHOREGRID_GKN_ES.inc`.

### Radial offshore wind (used in the model)

`GNR_WT-SP316-HH155_OFF_bottom_fixed_RG1_Y-2020`, defined in `GDATA_renewable.inc`. Introduced by the renewables update of August 2025 (`Balmorel_data` `6c0ddf0`, release `v20250829` with `VRE_update_doc.zip`). Its offshore investment costs were raised by ×1.30 for vintages 2030–2050 in February 2026 (`ae1251e`), and vintage 2020 was set equal to vintage 2030. That commit updated the costs to the Danish Energy Agency technology catalogue (data sheet `21 Offshore Wind AC Fixed`, financial data in €2020: AC with offshore substation, 60 km to shore, 30 m sea depth). The catalogue's total investment includes the offshore substation (0.574 M€2020/MW in 2025–2030) and the export cable (0.265). The model's values are the catalogue totals converted to €2012: fixed and variable O&M are exactly 0.944 × the catalogue's. Investment is 1–3% above the catalogue for SP316 and 6–8% below it for SP370. SP370 is a fixed factor of 0.915 on SP316, not documented; it matches the onshore Swisher et al. 2022 scaling (see [wind-technologies-dea-catalogue.md](wind-technologies-dea-catalogue.md), section 6). So the radial cost includes grid connection, about 0.79 M€2012/MW for vintage 2030. Our local file matches `ae1251e`. The `Balthub_data` head (`db4af3a`) no longer contains this file.

| Part | Meaning |
|---|---|
| `WT-SP316-HH155` | Turbine with specific power 316 W/m² and hub height 155 m. `SP370` also exists |
| `OFF_bottom_fixed` | Bottom-fixed offshore |
| `RG1` / `RG2` / `RG3` | **Resource grade**, not distance. The three classes have identical costs; their areas differ in full-load hours (DK1: 5103 / 4652 / 4401 h for SP316) |
| `Y-2020` | **Vintage**, as above |

Areas are allowed to invest in these through `INVDATA_renewable.inc` (e.g. area `DK1_OFF_VRE-OFF_bottom_fixed_SP316-HH155_RG1` → dataset `VRE-OFF_bottom_fixed_SP316-HH155_RG1`), not through explicit `AGKN` lines.

### Radial offshore wind (defined, not used)

`DK1-OFF1_WT_WIND_OFF_L-RG1_Y-2020` and the same name for other countries, in `OFFSHOREGRID_GDATA.inc`. These are the radial technologies from the same 2021–2022 data as hub-connected wind, and the ones that match the papers' radial rows. No `AGKN` line or `INVDATA` entry allows them anywhere, so the model cannot invest in them. Here `RG1`/`RG2`/`RG3` were distance classes (nearshore AC / far-offshore AC / far-offshore DC; `RG3` was deleted in 2022). The meaning of `L` is unknown.

## 2. Hub regions and areas

A hub is a Balmorel **region**, assigned to a country (`OFFSHOREGRID_CCCRRR.inc`). The **hub area** in the glossary is this region. Inside it, the data creates one Balmorel area per **distance class** and **vintage**:

```
DK_hub_1                 region, country DENMARK
├── DK_hub_1_RG1_2020    area: distance class 1, vintage 2020
├── DK_hub_1_RG1_2030    ...
├── DK_hub_1_RG2_2020
└── ...
```

An area only allows the technologies with its own distance class and vintage (`DK_hub_1_RG1_2030` → `..._RG1_SD-20M_Y-2030`). The hub platform is allowed in the `RG1` area of each vintage.

| | Baltic hubs | North Sea hubs |
|---|---|---|
| Region names | `DK_hub_1–3`, `DE_hub_1`, `EE_hub_1–2`, `FI_hub_1–4`, `LT_hub_1`, `LV_hub_1–2`, `PL_hub_1`, `SE_hub_1–4` | `31_DE_OFF_2_Hub_BorWin`, `93_UK_OFF_2_Hub_DoggerBank_w`, `NSY_OFF_2_Hub_NO_e`, `DK_w_OFF_2_Hub_DK_hub`, … |
| Distance classes | `RG1`, `RG2` (as `RG2_6-GW`) | `RG1`, `RG2`, `RG3` |
| Sea depth class | `SD-20M` only | `SD-20M` or `SD-30M`, depending on the hub |

## 3. Vintage vs simulation year

A **simulation year** uses the **vintage** that covers it: simulation year 2025 invests in vintage 2020, 2035 in vintage 2030, 2045 in vintage 2040. The papers report costs by simulation year, so their 2025 / 2035 / 2045 columns are vintages 2020 / 2030 / 2040. Vintage 2050 does not appear in the papers.

## 4. GDATA fields and units

| Field | Meaning | Unit |
|---|---|---|
| `GDINVCOST0` | Investment cost | M€2012/MW |
| `GDOMFCOST0` | Fixed O&M | k€2012/MW/yr |
| `GDOMVCOST0` | Variable O&M | €2012/MWh |
| `GDFROMYEAR` / `GDLASTYEAR` | First and last year the vintage can be invested in | year |
| `GDUCUNITSIZE` | Standard unit size; for wind, the turbine rating | MW |

The model runs in €2012 (`OFFSHOREGRID_XINVCOST.inc` states its unit). The papers use €2016. Convert with M€2016 = M€2012 ÷ 0.98. The papers divided by exactly 0.98; the hub platform implies 0.980217. The difference is 0.02%.

## 5. Paper rows → GDATA names

| Paper row | GDATA name | Data version the paper matches |
|---|---|---|
| Offshore wind radial, nearshore, AC | `*-OFF1_WT_WIND_OFF_L-RG1` (not used, see 1) | Feb/Apr 2021 |
| Offshore wind radial, far offshore, AC | `*-OFF1_WT_WIND_OFF_L-RG2` (not used) | Feb/Apr 2021 |
| Offshore wind radial, far offshore, DC | `*-OFF1_WT_WIND_OFF_L-RG3` (deleted Mar 2022) | Feb/Apr 2021 |
| Hub-connected, 20 m / 30 m, step 1 / 2 / 3 (Energies 2022) | `GNR_WT_WIND_OFF_HUB_RG1/2/3_SD-20M/30M` | Apr 2021 (`d6f3c7e`) |
| Hub-connected, 20 m / 30 m, close / far from hub (Energy Policy 2023, Energy 2026) | `GNR_WT_WIND_OFF_HUB_RG1 / RG2_SD-20M/30M` | Feb 2021 (`0574846`) |
| Offshore hub (platform and equipment) | `GNR_OFF_HUB_2GW` | unchanged since 2020 |
| (not in any paper) | `GNR_WT_WIND_OFF_HUB_RG2_6-GW_SD-20M` | existed as `SD-30M` before; `SD-20M` since Mar 2022 (`6651489`) |
| (not in any paper) | `GNR_WT-SP316/SP370-HH155_OFF_bottom_fixed_RG1–3` | Aug 2025 renewables data, offshore costs ×1.30 in Feb 2026 |

Hub-connected wind costs in the model come from the April 2022 revision. They are 0.17–0.34 M€2016/MW below every paper. The commit-by-commit values are in the `gdata_history` tab of the cost comparison workbook.

**The Energy 2026 paper ran on 2022 data, although its cost table shows February 2021 values.** Its Table 1 matches `0574846` (Feb 2021) exactly: hub-connected wind at 20 m, close to hub, 2.1165 M€2016/MW × 0.98 = 2.074 M€2012/MW. But the paper's runs cannot have used that data version:

- `0574846` and every later version up to `778f98d` (Jan 2022) contain only the 16 North Sea hubs. The 18 Baltic hubs, with 2 + 4 GW potentials, first appear in `aff797b` (4 Feb 2022, "Improving VRE data, baltics and hubs").
- The paper models 18 Baltic hubs of 2 / 4 / 6 GW (its Fig. 1a and section 2), so its runs used `aff797b` or later.
- No version with Baltic hubs carries the Table 1 costs:

  | Data version | Hub-connected wind RG1, 20 m, vintage 2020 (M€2012/MW) |
  |---|---|
  | `aff797b` to `30c862d` (Feb 2022) | 2.015 |
  | `6651489` (Mar 2022) | 1.900 |
  | `d246ab9` (Mar 2022) | 1.496 |
  | `a29f2f9` (Apr 2022) | 1.942 |
  | `7684909` / `ebe4d2c` (Apr 2022) and later | 1.893 |

- The `master` state at submission ([`f7b98eb`](https://github.com/balmorelcommunity/Balmorel_data/tree/f7b98ebb95a924b9489501f4e49c686216878b1a), Nov 2024, matching the paper's citation "Balmorel data. 2024") and Poly's `db4af3a` both carry the final April 2022 hub data ([`ebe4d2c`](https://github.com/balmorelcommunity/Balmorel_data/tree/ebe4d2ca7a771b8f026ae3d0d3de1eebb7914297)).

So the paper's Table 1 was most likely carried over from the earlier papers (whose rows match Feb/Apr 2021), while the runs most likely used the April 2022 costs. Only the input files of the runs can prove which 2022 version: the input GDX or data folder, from the authors.

## 6. Open questions

- What `6-GW` stands for, and why every Baltic hub region uses it for `RG2`.
- The reasons for the 2022 changes: sea depth premiums 0.13 / 0.11 / 0.11 / 0.10, distance steps 1.5× larger, and a flat −0.05 on all hub-connected wind. Expected from the source workbook `Data.xlsm`.
- How to harmonise the hub platform with the catalogue. Cable costs sit in different places for the two routes. Radial offshore areas lie inside onshore regions (e.g. `DK1`), so the model has no transmission line, `XINVCOST` or `XCOST` for them, and their grid connection is inside `GDINVCOST0`. For hub-connected wind, the export cable is a transmission investment between the hub region and the onshore region (`XINVCOST_BALTHUB` in `OFFSHOREGRID_XINVCOST.inc`). Against the catalogue's own cost parts (M€2012/MW, vintage 2030):
  - turbine side: hub-connected wind 1.58–1.69 vs catalogue 1.47 (AC Fixed) or 1.50 (DC Fixed);
  - export cables: hub 0.16–0.26 vs catalogue ≈ 0.25 (60 km AC);
  - platform: hub 0.18 vs the catalogue's AC substation ≈ 0.54 (three times as much) or DC substation 1.00 (five times, onshore converter included).

  So the platform explains most of the gap between the routes (2.33 vs ≈ 1.92–2.02). See [ADR 0002](adr/0002-radial-and-hub-connected-costs-from-different-datasets.md). Re-basing the hub costs on the DC sheet is on the [to-do list](todo.md).
- What `L` means in the unused `*-OFF1_..._L-RG*` names.
