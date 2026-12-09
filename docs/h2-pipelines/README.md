# Hydrogen pipelines to offshore hubs

December 2026. This change moves the hub hydrogen pipelines into the offshoregrid add-on and costs them with the rule of Kountouris et al. (2024). It also restores pipelines that had silently dropped out of the model years.

## What was wrong

- **No hub pipelines in the model years.** Up to Juan's data (Final_changes_JGB, 2022) and the Balthub paper data (Balmorel_data branch Balthub_data), the hub pipeline costs sat in a 2016 table. A line then copied them to all years: `XH2INVCOST(Y,IRE,IRI)=XH2INVCOST('2016',IRE,IRI)`.
  - Kountouris replaced the onshore costs with year tables (2025–2040) and commented that line out.
  - The North Sea hub table stayed under 2016, so no year reached the model.
  - The Baltic hub table was missing altogether since the Balthub data was rebuilt on master.
  - Result: in the Oct 2026 run (only2035_45_myopic_8x24) no hub had a buildable pipeline (`IXH2KN`), so no hub electrolyser was built.
- **Onshore corridors lost as well.** Both 2016 tables also held pipelines between onshore regions that the Kountouris year tables lack, 51 in all:
  - the North Sea table: DK1–DE4-W, DE4-W–NO2, DE4-W–UK and NL–NO2;
  - the Baltic matrix in Balthub_data: 47 links across the Baltic, e.g. DK2–LT and SE3–DE4-N.

  8 of them are restored. The other 43 replicate pipelines through neighbouring regions and are left out (see below).
- **No other parameter is affected.** A scan of every year-indexed parameter in the run found other gaps only for:
  - areas that are not simulated (heat transmission of IT, CH);
  - the eight North Sea hubs that are excluded on purpose (electricity lines).

## What changed

| File | Change |
|---|---|
| `base/data/HYDROGEN_XH2INVCOST.inc` | 2016 hub table and hub exclusions removed. The 8 restored onshore corridors are added after the year mapping, with `HYDROGEN_EHBCOST` (cost rule) and `HYDROGEN_XH2KM` (lengths). Kountouris' onshore values are unchanged. |
| `base/data/HYDROGEN_XH2LOSS.inc` | Offshoregrid section removed; corridor losses added by the loss rule. |
| `base/data/HYDROGEN_XH2INVCOST_ES.inc`, `HYDROGEN_XH2KN_ES.inc` | Hub entries removed. The onshore entries that remain still have the 2022 basis (see below). |
| `base/data/OFFSHOREGRID_XH2INVCOST.inc` | New: 573 hub pairs (North Sea and Baltic, both directions) with lengths `OFFSHOREGRID_XH2KM`, the cost rule, and the excluded North Sea hubs (moved). |
| `base/data/OFFSHOREGRID_XH2LOSS.inc` | New: hub pipeline losses from the same lengths. |
| `base/data/OFFSHOREGRID_XH2INVCOST_ES.inc`, `OFFSHOREGRID_XH2KN_ES.inc` | New: hub economies-of-scale entries, moved **unchanged, still 2022 values** (see below). |
| `base/addons/_hooks/xh2additions.inc` | New hook. It is included at the end of `hydrogen/bb4/hydrogen_pardefine.inc` and calls `offshoregrid/bb4/offshoregrid_xh2additions.inc` when `OFFSHOREGRID=yes`. |

`base/data` is ignored by this repository; it is a checkout of Balmorel_data, branch `Balthub2`, where these changes are commit [e3afe01](https://github.com/lilanger/Balmorel_data/commit/e3afe01568138cdec2150a59a1d9b8eaff430318). The pre-change files are kept locally in `base/data/_backup_pre_h2_offshore_20261209/`.

## Cost and loss rule

This is the rule Kountouris et al. (2024) describe: *Nat Commun* 15:5517, Supplementary Method 5 and Supplementary Table 1.

- **Investment (€/MW):** onshore km × EHB onshore-new + offshore km × EHB offshore-new.

  | Year | Onshore new, EHB (€2020) | Offshore new, EHB (€2020) | Onshore in model (€2012) | Offshore in model (€2012) | Applied to model years |
  |---|---|---|---|---|---|
  | 2030 | 536.17 | 902.13 | 495.42 | 833.57 | 2017–2034 |
  | 2035 | 399.63 | 676.45 | 369.26 | 625.04 | 2035–2039 |
  | 2040 | 263.08 | 450.77 | 243.09 | 416.51 | 2040–2050 |

  Costs are in €/MW/km. The year ranges follow the year mapping Kountouris uses for his onshore tables. The cost columns of `h2_pipelines.csv` are in €2012.

  **Where the values come from.** The EHB April 2022 report (Table 2, medium scenario, new pipe) gives pipeline and compressor capex in M€/km and the capacity in GW. The cost per MW is the sum of the two capexes divided by the capacity. It reproduces Kountouris' values exactly:

  | EHB pipe, new | GW | Pipeline + compressor capex (M€/km) | €/MW/km | Used for |
  |---|---|---|---|---|
  | Medium 36", onshore | 4.7 | 2.2 + 0.32 | 536.17 | 2030 onshore |
  | Medium 36", offshore | 4.7 | 3.7 + 0.54 | 902.13 | 2030 offshore |
  | Large 48", onshore | 13 | 2.8 + 0.62 | 263.08 | 2040 onshore |
  | Large 48", offshore | 13 | 4.8 + 1.06 | 450.77 | 2040 offshore |
  | Mean of medium and large | | | 399.63 / 676.45 | 2035 onshore / offshore |

  - **The fall over time is a pipe-size assumption, not a cost decline:** medium pipe in 2030, large pipe from 2040, the mean in between. A large pipe is cheaper per MW only because it carries more.
  - **Not used:** the small 20" pipe (1.2 GW, 1,250 €/MW/km plus 75 for compression) and repurposed pipe (5–10× cheaper per MW).
  - **Price year:** the report gives none. The values are read as €2020 and converted to €2012 (see the next section).
- **Loss:** 0.0022 %/km × length.
- **Length:** the great-circle distance between region centres (`base/auxils/plotting_tool/input/geo_files/coordinates_RRR.csv`). The existing `XH2LOSS` data already follows this distance: median ratio 1.000.
- **Onshore/offshore split:** where the straight line crosses the onshore region polygons (`geo_files/geojson_files`). The polygons cover land only; points in the North Sea, Skagerrak, Kattegat, Baltic, Bothnian Sea and Gulf of Finland all fall outside them. For pairs of new pipe, this reproduces Kountouris' own split; for example DK1–UK gives 189 km onshore by geometry against 194 km in his data.
  - Examples: DK2–LT crosses 476 km of sea (64% offshore). DE4-E–SE1 crosses 108 km between Rügen and Skåne and then runs over Swedish land (93% onshore).

## Which onshore corridors are restored

**Rule:** a corridor is left out if it replicates pipelines through neighbouring regions. Two conditions must both hold:
- its straight line crosses the land of another region for more than 5 km;
- the network already links its two ends through regions whose land lies within 100 km of the line.

The network is Kountouris' pairs plus the corridors that cross no third region. `FI.geojson` is an exact copy of `FIN.geojson` and is treated as FIN.

**43 corridors are left out.** [h2_corridors_dropped.csv](h2_corridors_dropped.csv) lists each one with the regions it crosses and the path it replicates. Examples:
- DK2–LT crosses Skåne, so it replicates DK2–SE4–LT.
- DE4-W–DK1 replicates DE4-W–DE4-N–DK1.
- SE1–SE4 replicates SE1–SE2–SE3–SE4.

**8 corridors are restored.** Each crosses the sea without passing through a third region:

| Corridor | Source | Length | Offshore |
|---|---|---|---|
| DE4-W–NO2 | North Sea table | 784 km | 66% |
| NL–NO2 | North Sea table | 779 km | 68% |
| DE4-N–DK2 | Baltic matrix | 201 km | 49% |
| DK2–PL | Baltic matrix | 503 km | 43% |
| EE–SE4 | Baltic matrix | 707 km | 51% |
| LV–SE4 | Baltic matrix | 647 km | 50% |
| FIN–SE2 | Baltic matrix | 489 km | 31% |
| DE4-E–FIN | Baltic matrix | 1,323 km | 65% |
- **New pipe only.** Hub and corridor pipelines are all costed as new pipe.

Values per pair are in [h2_pipelines.csv](h2_pipelines.csv), including the old 2016 cost. Rebuild everything with `python scripts/build.py`. The script reads the backup copies and `Balmorel_data` (`origin/Balthub_data`), and writes to `scripts/out/`.

**Effect:**
- Hub pipelines now cost a median about 2× the old 2030 value (400 €/MW/km at any year), falling to about the old level by 2040.
- Median hub pipeline: 415 km, 26% of it onshore (from the hub to the onshore region centre).
- The restored corridors cost 1.4–2.5× their old 2030 value.

**Checked by:**
- Compiling `base/model`.
- Reading the model's input gdx (`INPUTDATA2GDX`, stopped before the solve). All 2,324 cost and loss entries match `h2_pipelines.csv`, none of the 43 dropped corridors has a cost in the model, and Kountouris' 189 onshore entries are unchanged. In the base setup, 72 buildable links (`IXH2KN`) involve a hub; base simulates only a few of the Baltic regions.

## Economies-of-scale data: not updated

**`XH2INVCOST_ES` and `XH2KN_ES` still hold the 2022 values,** both for the hub pipelines (moved to `OFFSHOREGRID_XH2INVCOST_ES.inc`, `OFFSHOREGRID_XH2KN_ES.inc`) and for the onshore pipelines (`HYDROGEN_XH2INVCOST_ES.inc`, `HYDROGEN_XH2KN_ES.inc`). Kountouris did not update them either.

- **What they are:** Table 2 of Gea-Bermúdez et al. (2023).
  - Size steps: 0, 250, 500, 1,000, 6,000 and 50,000 MW.
  - Total cost of a pipe of each size = old 2016 cost per MW (DEA 400 €2015/MW/km × length) × size × a scale factor of 4.0 / 1.75 / 1.0 / 0.5 / 0.5.
  - Example: BorWin–DolWin at 1,000 MW costs 17.8 M€ = 17,801 €/MW × 1,000.
  - The values are the same in every year.
- **Where they don't match the new data:** they follow neither the EHB costs nor the new lengths. At 1,000 MW they are about 2× below the new 2030 hub costs and about equal from 2040.
- **When they matter:** only with `ES_H2TRANS=yes`. It is off in `balopt.opt`, so they have no effect today. Re-base them, e.g. as the new cost × size × the same scale factors per year, before switching it on.
- The file headers say so as well.

## Desalination at hub electrolysers

The hub electrolyser (`GNR_ELYS_ELEC_AEC_Y-*_HUB`) is the onshore AEC plus a reverse-osmosis plant. Gea-Bermúdez et al. (2023), *Energy Policy* 174:113382, section 2.1, cite IEA (2019) for it.

| | Capital cost | Electricity |
|---|---|---|
| Paper text | 4,280 €2016/MWe | "0.04 kWh per ton of hydrogen" (should read per kg) |
| Paper Table 1, Juan's data | +500 €/MW (0.6505 vs 0.6500 M€/MW) | — |
| Current data (Kountouris) | +1,100 €/MW | efficiency 0.05% lower, i.e. 0.026 kWh/kgH2 |
| IEA (2019), *The Future of Hydrogen*, p. 43 | not given; water costs USD 0.7–2.5/m³ in total, adding USD 0.01–0.02/kgH2 | 3–4 kWh/m³ × 9 l/kgH2 = 0.027–0.036 kWh/kgH2 |

- **Electricity** sits at the low edge of the IEA range. The paper's 0.04 kWh/kgH2 is the IEA upper end: 4 kWh/m³ × 10 l/kgH2.
- **The 4,280 €/MWe cannot be traced to the cited source.**
  - The paper cites "IEA, 2019. IEA G20 hydrogen report: assumptions", the annex to *The Future of Hydrogen*. That annex says "Water costs are not considered" and has no desalination figures.
  - The main report (p. 43) gives energy use and total water cost only, quoting Tractebel (2018) and Caldera et al. (2018).
  - 4,280 €/MWe is about 980 € per m³/day of plant capacity. One MWe of AEC needs about 4.4 m³ of water a day (about 20 kgH2/h × 9 l). That is the order of reverse-osmosis capital cost in Caldera et al.'s learning-curve work, so it was probably derived from there, but this is not confirmed.
  - Only Juan can say how it was derived.
- **The capital cost in the data was 4× below the paper's figure:** +1,100 €/MW (+500 in Juan's data).
- **Both are negligible.** Even at 4,280 €/MWe, desalination adds 0.5% to the electrolyser cost (0.80 M€/MW in 2030) and about 0.005 €/kgH2.

### Applied: cost per vintage from Caldera & Breyer (2017)

The mark-up is now derived from the learning-curve paper that the IEA report quotes: Caldera & Breyer (2017), *Water Resources Research* 53:10523, doi 10.1002/2017WR021402. It uses the reverse-osmosis capital cost in USD2015 per m³/day of capacity, in the case of 10% annual capacity growth (Table 4). The 20% case is about 15% lower in 2030.

| Electrolyser vintage | Desalination cost, USD2015 per m³/day | Water per MWe (m³/day)¹ | **Mark-up, M€2015/MW**² | Hub `GDINVCOST0` (was) |
|---|---|---|---|---|
| 2020 | ≈1,960 (between 2015 and 2022) | 4.25 | **0.0075** | 1.0075 (1.0011) |
| 2030 | 1,580 (text) | 4.36 | **0.0062** | 0.8062 (0.8011) |
| 2040 | 1,282 | 4.58 | **0.0053** | 0.6553 (0.6511) |
| 2050 | 1,025 | 4.81 | **0.0044** | 0.5044 (0.5011) |

¹ Hydrogen output at each vintage's efficiency × 9 litres of water per kg (IEA).
² At 0.90 €/USD (2015 average). No conversion to €2012 is applied; the difference is far below the uncertainty of the figure.

- **Where it is set:** `base/data/HYDROGEN_GDATA.inc`, column `GDINVCOST0` of `GNR_ELYS_ELEC_AEC_Y-*_HUB`, as onshore AEC + mark-up, with a source comment above the rows. Efficiency and O&M are unchanged.
- **Backup:** `base/data/_backup_pre_h2_offshore_20261209/HYDROGEN_GDATA.inc`.
- **The 2030 value (6,200 €/MW) is close to the paper's 4,280 €2016/MWe** and confirms the order of magnitude. Juan may still be asked how his figure was derived.

## Currency: EHB costs read as €2020

The model's money unit is €2012. Kountouris used the EHB costs without conversion, and none of the EHB reports states a price year. Their unit costs have not changed since the first report:

| | July 2020 | April 2021 | April 2022 (used) |
|---|---|---|---|
| Pipe sizes | 48" only | 20" / 36" / 48" | 20" / 36" / 48", plus offshore |
| New 48" pipe (M€/km, medium) | 2.75 | 2.8 | 2.8 |
| New 36" pipe (M€/km) | – | 2.2 | 2.2 |
| Compressor station (M€/MWe) | 3.4 | 3.4 | 3.4 |
| Compression capex, 48" / 36" (M€/km) | from 190–330 MWe per 1,000 km | 0.62 / 0.32 | 0.62 / 0.32 |
| Offshore pipe (M€/km) | – | – | 3.7 (36") / 4.8 (48"), about 1.7 × onshore |

- The 2021 table is "adapted from the original European Hydrogen Backbone Report (2020)", and both later reports call their costs "consistent with" the earlier ones. Prices stayed flat through 8.4% inflation in 2022, so the 2020 cost basis was carried forward.
- **Applied (Dec 2026):** the costs are read as €2020 and converted with 0.924 = 0.944 (EU HICP 2016/2020) ÷ 1.022 (2016/2012, as in `OMONEY.inc`). That makes every pipeline cost 7.6% lower. Mathias' pull request `pr/eur2016-prices` on Balmorel_data (Oct 2026) also reads the EHB costs as €2020.
- **Where:** `SCALAR HYDROGEN_EHBCUR` in `base/data/HYDROGEN_XH2INVCOST.inc`. It scales Kountouris' year tables right after the year mapping, and it scales `HYDROGEN_EHBCOST`, from which the 8 corridors and the hub pipelines (`OFFSHOREGRID_XH2INVCOST.inc`) are costed.
- **Not converted:** the economies-of-scale data. It is DEA-based (€2015), not EHB, and inactive.
- **Check:** in the model's input data, all 1,083 pipeline costs for 2030 match: 894 from the EHB rule, and 189 of Kountouris' pairs at 0.924 × their previous value.

## Open points

- **Currency.** Settled as €2020 (see below). Ioannis may still confirm which year he assumed.
- **Hub pipelines run to the onshore region centre,** so they include an onshore stretch (median 26% of the length). The hub electricity lines are costed as offshore cable over their full length. Decide whether the two routes should treat the onshore stretch the same way.
- **Economies-of-scale data** (hub and onshore) keeps the 2022 values; see above.
- **The 8 restored corridors** are costed as new pipe along the straight line. Check with Ioannis whether any should count as repurposed pipe (EHB).
- **The platform constraint** (`QHUBSIZE`) also sizes the platform for the electrolyser's power draw. Since the hub DEA update that costs 0.69 M€2012/MW in 2030 (HVDC converter platform) instead of 0.18.
