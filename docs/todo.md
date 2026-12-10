# To-do

## Hydrogen at the hubs

See [h2-pipelines/README.md](h2-pipelines/README.md). Hub pipelines are restored and costed after Kountouris et al. (2024) (Dec 2026). Still open:

- [x] **Desalination cost** of hub electrolysers: set from Caldera & Breyer (2017) to +0.0075 / 0.0062 / 0.0053 / 0.0044 M€/MW (vintages 2020–2050), replacing +1,100 €/MW (see docs/h2-pipelines/README.md). Optional: ask Juan how the 4,280 €2016/MWe in Gea-Bermúdez et al. (2023) was derived.
- [ ] **Platform for hub electrolysers:** `QHUBSIZE` sizes the hub platform, now an HVDC converter platform at 0.69 M€2012/MW (2030), for export *and* electrolyser power draw. An electrolyser does not need an HVDC converter. Decide whether it gets its own platform cost.
- [ ] **Transit through hubs pays the offshore converter** (raised by Matti, discuss in Jan 2027): `QHUBSIZE` counts every flow out of a hub, so a flow from one country to another through a hub needs platform capacity, although DC in and DC out needs no converter. Makes transit through hubs somewhat too expensive.
- [x] **Pipeline currency:** EHB costs read as €2020 (unchanged since the July 2020 report) and converted to €2012 with 0.924 (EU HICP), for onshore, corridor and hub pipelines (docs/h2-pipelines/README.md). Optional: confirm with Ioannis.
- [x] **Money year: all inputs are €2012 for now.** The model reads every input as €2012 (`OMONEY` 1.022). The DEA-based data was €2016 in practice (DEA €2020 × 0.944 = EU HICP 2016/2020): Theo's renewables (`GDATA_renewable.inc`: onshore wind, radial offshore wind, PV, existing wind) and the hub DEA re-basing. Now converted: `GDATA_renewable.inc` divides its cost columns by 1.022 after the table (`GRENEW_CUR`), and the hub re-basing uses €2020 × 0.924, as the hydrogen pipelines. When adopting Balmorel_data #51 (all inputs €2016, `OMONEY` 1): remove the `GRENEW_CUR` block, set the hub factor (`CUR` in docs/hub-dea-update/scripts/compute.py) and `HYDROGEN_EHBCUR` to 0.944, and multiply the other €2012 inputs by 1.022. Confirm the factor 0.944 with Theo.
- [ ] **Onshore stretch of hub links:** hub pipelines include the stretch from the coast to the onshore region centre; hub electricity lines are costed as offshore cable over their full length.
- [ ] **Restored corridors:** 8 of 51 restored, costed as new pipe. The other 43 replicate pipelines through neighbouring regions and are left out (`h2-pipelines/h2_corridors_dropped.csv`). Check with Ioannis whether any of the 8 should count as repurposed pipe.
- [ ] **Move hub electrolysers to the offshoregrid add-on:** `GNR_ELYS_ELEC_AEC_Y-20xx_HUB` can only be placed in hub areas, which exist only with `OFFSHOREGRID` (North Sea hubs too). Move them from `HYDROGEN_GGG`, `HYDROGEN_G`, `HYDROGEN_GDATA`, the hub block of `HYDROGEN_AGKN`, `ANNUITYCG` and `HYDROGEN_ANNUITYCG` into the matching `OFFSHOREGRID_*` files under `$ifi %HYDROGEN%==yes`. Check: input data GDX identical before and after (both add-ons on). The pipeline hook in `hydrogen/bb4/hydrogen_pardefine.inc` stays, because the offshoregrid add-on's pardefine runs before the hydrogen data.
- [ ] **Economies-of-scale data NOT updated:** `XH2INVCOST_ES` and `XH2KN_ES`, for hubs (`OFFSHOREGRID_*`) and onshore (`HYDROGEN_*`), still hold the 2022 values: DEA 400 €2015/MW/km × size × scale factor, the same in every year. They follow neither the EHB costs nor the new lengths. They are off today (`ES_H2TRANS`); re-base them before switching it on.

## Re-base hub-connected offshore wind costs on the DEA catalogue

**Status (Dec 2026): applied** in Balmorel_data branch `Balthub2` (commit [08111f6](https://github.com/lilanger/Balmorel_data/commit/08111f6e4def93c901fe2cf477ea0a26a60a4f5d)). Method, values and the review points for Matti are in [hub-dea-update.pptx](hub-dea-update/hub-dea-update.pptx); scripts in `hub-dea-update/scripts`. Where the result differs from the plan below: the turbine factor is 0.935 on the turbine alone (not 0.96 on the turbine side); the DC substation is split into the hub platform (offshore converter + platform) and an onshore converter in each hub–shore line; hub lines keep 40 years for now. All figures below are €2012 (DEA €2020 × 0.924).

**Why.** Radial offshore wind follows the DEA catalogue, through Theo's update `ae1251e` (data sheet `21 Offshore Wind AC Fixed`). Hub-connected wind, the hub platform and the hub export cables still use Juan's 2022 data. A cost comparison between the two routes is therefore not like for like. The hub platform is 63–67% cheaper than the catalogue's AC substation and 80–82% cheaper than its DC substation, and the hub turbine side is 5–25% more expensive than the catalogue's (AC or DC sheet). See [wind-technologies-dea-catalogue.md](wind-technologies-dea-catalogue.md) and [ADR 0002](adr/0002-radial-and-hub-connected-costs-from-different-datasets.md).

**Source.** The same catalogue as radial offshore wind: DEA data sheet August 2026, €2020 × 0.924 → €2012 (Theo's factor 0.944 gives €2016; see the money-year item). First confirm with Theo which catalogue release and conversion factor he used. Assume DC-connected hubs: data sheet `21 Far shore Wind DC Fixed` (175 km to shore, 40 m sea depth). Radial offshore wind stays on `21 Offshore Wind AC Fixed`.

**Steps:**

- [x] **Hub-connected wind investment** (`GNR_WT_WIND_OFF_HUB_*`, `GDINVCOST0`): use the DC sheet's project development + turbines + foundation + array cables.
  - DEA turbine side, 2030 / 2040 / 2050: 1.47 / 1.29 / 1.21 M€2012/MW.
  - Scale for the hub turbine type `SP340-HH150`: applied as **0.935** × the turbines (WISDEM, turbine alone), the same in every vintage, never to the substation or export cable. (The plan was 0.96 on the whole turbine side.)
  - For comparison, the AC sheet gives 1.44 / 1.27 / 1.19.
  - The DC sheet assumes 40 m sea depth. `SD-20M` and `SD-30M`: derived from the foundation cost of the AC sheet (30 m) vs the DC sheet (40 m), extrapolated to 20 m (2022 premium was about 0.11).
  - Distance-class step (the cable to the hub): 11.7 km × the DEA AC offshore cable per km (2022 step was about 0.04 per class).
- [x] **Hub-connected wind O&M** (as radial):
  - fixed 31.40 / 27.71 / 25.86 k€2012/MW/yr;
  - variable 3.19 / 2.76 / 2.57 €2012/MWh.
- [x] **Hub platform** (`GNR_OFF_HUB_2GW`):
  - the DC sheet's offshore substation is 0.98 / 0.90 / 0.82 M€2012/MW, against 0.18 / 0.16 / 0.16 in the 2022 data;
  - this **includes the onshore converter station**. The offshore wind DC sheet's substation equals the Energy Transport catalogue's (version 0008, Table 7, €2020/MW, from Netzentwicklungsplan 2023) DC offshore substation with converter and platform plus the DC onshore substation with converter: 0.75 + 0.32 = 1.07 against 1.059 (2025–2030), and 0.72 + 0.30 = 1.02 against 1.01 (2035);
  - so do not add an onshore converter on top. Applied: split into the Energy Transport catalogue's two parts, the platform (0.69 / 0.64 / 0.58) and the onshore converter in each hub–shore line (0.30 / 0.27 / 0.25);
  - the Energy Transport catalogue notes that Balmorel's 2022 DC substation plus platform (0.23 + 0.45 M€/MW) agrees with Netzentwicklungsplan 2023 (0.63). That combination is not what the Balthub hub platform uses (0.18);
  - economies-of-scale steps (`OFFSHOREGRID_GINVCOST_ES.inc`) scaled to the new base cost.
- [x] **Hub export cables** (`XINVCOST_BALTHUB` and the North Sea hub lines): rebuild as the DC sheet's export cable cost per km times line length.
  - DC per-km rate (175 km assumed): about 3.0 / 2.8 / 2.5 k€2012/MW/km for 2030 / 2040 / 2050. Applied: the Energy Transport rate (3.22 k€2020/MW/km in 2030) with the DEA year rule.
  - This matches the Energy Transport catalogue's DC offshore cable forecast (Table 5: 3.22 k€2020/km/MW in 2030, against 0.574 / 175 = 3.28 from the wind sheet). Its AC offshore cable is 4.51.
  - The same rate applies to hub-to-hub lines.
  - Keep the year factors consistent with the catalogue years.
- [x] **Converter losses** (`OFFSHOREGRID_XLOSS.inc`): applied as +1% for the onshore converter on hub–shore lines; the offshore converter loss is in the hub profiles (review point 1). today the losses grow with distance only (DK_hub_1–DK2 0.2%, DK_hub_1–DK_hub_2 0.3%). For DC, add a fixed loss of about 1% per converter station. The catalogue assumes 2% grid losses in total. Decide whether hub-to-hub links form one DC grid (no extra converters, but DC circuit breakers) or point-to-point links (converters at both ends).
- [ ] **Capacity steps:** align the hub platform size and the transmission capacity steps (`OFFSHOREGRID_XKN_ES.inc`, `OFFSHOREGRID_XINVCOST_ES.inc`) with standard DC link sizes (2 GW).
- [ ] **Annuities for grid parts** (hub platform now 30 years; hub lines still 40, review point 5): today radial offshore wind annualises its substation and export cable over 30 years (0.0578), while the hub platform and export cables use 40 years (0.0505). Use the same lifetime for grid parts on both routes, or document why not.
  - **Where the 40 years come from:**
    - The export cables use the model-wide transmission default `LIFETIME_X=40` (`LIFETIME_X.inc`, added by tilseb in Feb 2019 without a source). It applies to all electricity lines through `ANNUITYCX`.
    - The hub platform has `GDLIFETIME` = 40 since its first appearance (Juan, `f7dc4eb`, Aug 2020), also without a source.
  - **What the DEA catalogues say:**
    - The offshore wind sheets give 30 years for the whole wind farm, substation and export cable included.
    - The current *Technology Data for Energy Transport* (version 0008, chapter 3 updated Feb 2025) gives no lifetime for transmission cables or substations.
    - Version 0002 (2017) gave 40 years (range 35–50) for electricity cables and stations, from the Swedish network price regulation (Energimarknadsinspektionen). That covers distribution grids, not offshore transmission.
  - **So:** 40 years has an old regulatory basis for cables and stations in general, but nothing specific to offshore. 30 years follows the offshore wind sheets.
- [x] **Vintage 2020:** applied as for radial (vintage 2020 = 2030). Use the same rule as radial offshore wind (vintage 2020 = vintage 2030), or DEA 2025. Make the same choice for both routes.
- [ ] **Lifetime and unit size:** 30 years (done); unit size from the catalogue (20 / 30 / 35 MW), not changed yet.
- [x] **Turbine and profiles:** decided to keep the hub turbine type `SP340-HH150` (18 MW, 7 MW/km², Energy 2026 paper, section 2.3) and its existing profiles, so the hub data stay consistent with the past runs. The cost follows through the turbine factor above (0.935 on the turbine). No regeneration of hub full-load hours and time series is needed for the re-basing. If they are regenerated later with another turbine, re-derive the factor. Keep potential, full-load hours and time series as one package (see the potentials discussion: Juan's 6 GW package vs Poly's 4 GW package).
- [ ] **Paperwork:** document the result in a new ADR that supersedes the cost part of ADR 0002, update [offshoregrid-naming.md](offshoregrid-naming.md), rerun `only2035_45_myopic_8x24`, and report how the hub advantage changes.

**Inputs needed:**
- Theo: catalogue release, conversion factor, and the source of the SP316 / SP370 factor (see the question below).
- Juan: `Data.xlsm`, to see what hub-connected wind includes (the cable to the hub?) and why sea-depth and distance steps were chosen.

## Other wind data questions (from the consistency check)

- [ ] **North Sea hub full-load hours look low** (Matti, Dec 2026): RG1 4,620–5,040 h (DK North Sea hub 4,830 h) against radial DK1 RG1 5,103 h. Probably not from the same CorRES assumptions as the Baltic hubs. Re-run CorRES for the relevant offshore wind technologies in Jan/Feb 2027 so the full-load hours are aligned.
- [x] Where the onshore turbine-type premiums come from: Swisher et al. 2022 (Applied Energy 306, 118043), Table 5, NREL WISDEM scaled to the DEA catalogue (× 1.296). Juan's Nov 2020 data match it exactly, and Theo's `SP199-HH100` factor (1.22) is its `SP198-HH100`. See [wind-technologies-dea-catalogue.md](wind-technologies-dea-catalogue.md), section 6.
- [ ] Ask Theo where the radial offshore factor `SP370` / `SP316` = 0.915 comes from. It matches the onshore rule ((316 / 370)^0.58 = 0.912). A WISDEM check gives 0.87–0.89 for the turbine alone, about 0.94 on total investment with a turbine share of 0.5 (see [wind-technologies-dea-catalogue.md](wind-technologies-dea-catalogue.md), section 6).
- [ ] Decide whether radial offshore turbine factors should follow the DEA turbine by vintage. The DEA turbine grows from 15 MW, SP343, HH150 (2025) to 35 MW, SP310, HH220 (2050), while the model keeps `SP316` / `SP370` at HH155 for every vintage. Options: a `SP370` factor by vintage, or price both types from the DEA turbine of each vintage with WISDEM. Also check the yield mismatch: DEA full-load hours assume the taller hub, the DTU profiles stay at 155 m.
- [ ] Decide whether onshore costs should be re-based on the current DEA data sheet, as offshore costs were in `ae1251e`. The Swisher factors could be kept on top of the new reference turbine.
- [ ] Onshore vintage 2020 costs the same for all three turbine types, although they differ by up to 53% from 2030. Check whether this is intended. It matters only for simulation years 2020–2029.
- [ ] Find the source of the higher O&M for existing turbines (onshore +53%, offshore +15% against the catalogue).
- [ ] Radial `RG1` unit size is fixed at 15 MW, while `RG2–3` grow to 30 MW. Check whether this matters anywhere (unit commitment).
- [ ] Full-load hours do not change by vintage, while the catalogue expects +6% from 2025 to 2050. Decide whether this needs changing.
