# To-do

## Re-base hub-connected offshore wind costs on the DEA catalogue

**Why.** Radial offshore wind follows the DEA catalogue, through Theo's update `ae1251e` (data sheet `21 Offshore Wind AC Fixed`). Hub-connected wind, the hub platform and the hub export cables still use Juan's 2022 data. A cost comparison between the two routes is therefore not like for like. The hub platform is 63–67% cheaper than the catalogue's substation, and the hub turbine side is 8–25% more expensive than the catalogue's. See [wind-technologies-dea-catalogue.md](wind-technologies-dea-catalogue.md) and [ADR 0002](adr/0002-radial-and-hub-connected-costs-from-different-datasets.md).

**Source.** The same as for radial offshore wind: DEA data sheet August 2026, €2020 × 0.944 → €2012. First confirm with Theo which catalogue release and conversion factor he used.

**Steps:**

- [ ] **Hub-connected wind investment** (`GNR_WT_WIND_OFF_HUB_*`, `GDINVCOST0`): use the catalogue's project development + turbines + foundation + array cables.
  - 2030 / 2040 / 2050: 1.47 / 1.30 / 1.22 M€2012/MW.
  - The catalogue assumes 30 m sea depth, so this is the `SD-30M` value. Decide how to derive `SD-20M`: from the catalogue's depth assumptions, or by keeping the 2022 sea-depth premium of about 0.11.
  - Decide how to derive the distance-class step (the cable to the hub): from the catalogue's array or export cable cost per km, or by keeping the 2022 step of about 0.04 per class.
- [ ] **Hub-connected wind O&M:**
  - fixed 32.10 / 28.32 / 26.43 k€2012/MW/yr;
  - variable 3.25 / 2.83 / 2.63 €2012/MWh.
- [ ] **Hub platform** (`GNR_OFF_HUB_2GW`):
  - use the catalogue's offshore substation: AC 0.54 / 0.50 / 0.45 M€2012/MW, or DC 1.00 / 0.92 / 0.84;
  - decide AC or DC per hub from its distance to shore;
  - keep the economies-of-scale tables (`OFFSHOREGRID_GINVCOST_ES.inc`, `OFFSHOREGRID_GKN_ES.inc`) consistent with the new base cost.
- [ ] **Hub export cables** (`XINVCOST_BALTHUB`): rebuild from the catalogue's export cable cost per km (AC: about 4.2 k€2012/MW/km for 2030) times line length. The DC rate for long lines comes from `21 Far shore Wind DC Fixed`. Keep the year factors consistent with the catalogue years.
- [ ] **Vintage 2020:** use the same rule as radial offshore wind (vintage 2020 = vintage 2030), or DEA 2025. Make the same choice for both routes.
- [ ] **Lifetime and unit size:** 30 years; unit size from the catalogue (20 / 30 / 35 MW).
- [ ] **Turbine and profiles:** use the radial turbine (SP316-HH155) for hub-connected wind, and regenerate hub full-load hours and time series with the 2 / 4 / 6 GW wake losses. Keep potential, full-load hours and time series as one package (see the potentials discussion: Juan's 6 GW package vs Poly's 4 GW package).
- [ ] **Paperwork:** document the result in a new ADR that supersedes the cost part of ADR 0002, update [offshoregrid-naming.md](offshoregrid-naming.md), rerun `only2035_45_myopic_8x24`, and report how the hub advantage changes.

**Inputs needed:**
- Theo: catalogue release, conversion factor, and the rule behind the SP316 / SP370 split.
- Juan: `Data.xlsm`, to see what hub-connected wind includes (the cable to the hub?) and why sea-depth and distance steps were chosen.

## Other wind data questions (from the consistency check)

- [ ] Ask Theo where the onshore `SP199` cost premiums (+13 to +58% over the catalogue) come from. Ask whether onshore costs should be updated to the current data sheet, as offshore costs were in `ae1251e`.
- [ ] Onshore vintage 2020 costs the same for all three turbine types, although they differ by up to 53% from 2030. Check whether this is intended. It matters only for simulation years 2020–2029.
- [ ] Find the source of the higher O&M for existing turbines (onshore +53%, offshore +15% against the catalogue).
- [ ] Radial `RG1` unit size is fixed at 15 MW, while `RG2–3` grow to 30 MW. Check whether this matters anywhere (unit commitment).
- [ ] Full-load hours do not change by vintage, while the catalogue expects +6% from 2025 to 2050. Decide whether this needs changing.
