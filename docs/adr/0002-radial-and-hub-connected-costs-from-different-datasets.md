# Radial and hub-connected offshore wind costs come from different datasets

Supersedes the rationale in [0001](0001-offshore-wind-costs-from-balthub-data-2022.md). ADR 0001 assumed radial and hub-connected costs were revised together in April 2022. They were not. The radial technologies from that revision (`*-OFF1_WT_WIND_OFF_L-RG*`) are defined but cannot be invested in anywhere.

Radial offshore wind in the model is `GNR_WT-SP316/SP370-HH155_OFF_bottom_fixed_RG1–3` (`GDATA_renewable.inc`). It follows the Danish Energy Agency technology catalogue (`Balmorel_data` `ae1251e`, February 2026; sheet `21 Offshore Wind AC Fixed`, financial data in €2020). Its cost includes the grid connection to shore. The catalogue total contains an offshore substation (0.574 M€2020/MW) and a 60 km export cable (0.265 M€2020/MW) for 2025–2030. The model's values match the catalogue totals converted to €2012: fixed and variable O&M are exactly 0.944 × the catalogue's. Investment is 1–3% above the catalogue for SP316 and 6–8% below it for SP370, so the two turbine types bracket the catalogue. Radial offshore areas lie inside onshore regions, so the model has no transmission line or transmission cost for them.

Hub-connected wind (`GNR_WT_WIND_OFF_HUB_*`) and the hub platform (`GNR_OFF_HUB_2GW`) keep the April 2022 `Balthub_data` costs. Their export cable is priced separately as a transmission investment between the hub region and the onshore region (`XINVCOST_BALTHUB`).

We keep both datasets as they are rather than harmonising them now. The comparison below uses the catalogue's own cost parts (M€2012/MW, vintage 2030):

- **Turbine side** (project development + turbines + foundation + array cables, at 30 m): catalogue 1.47, hub-connected wind 1.69 (`SD-30M`) or 1.58 (`SD-20M`). The hub-connected cost probably also includes the cable to the hub.
- **Export cable:** catalogue ≈ 0.25 (60 km AC), hub 0.16–0.26.
- **Platform:** catalogue AC offshore substation ≈ 0.54, hub platform 0.18 (Koivisto et al. 2019b).

That brings the radial route to 2.33 (SP316) or 2.13 (SP370) and the hub route to ≈ 1.92–2.02 at 20 m. Hub-connected wind is more expensive than the catalogue on the turbine side and much cheaper on the platform. Any hub advantage in results is therefore driven mainly by the hub platform cost and must be reported as such.

Assuming DC-connected hubs makes the platform gap larger: the catalogue's DC substation (`21 Far shore Wind DC Fixed`, onshore converter included) is 1.00, against the hub platform's 0.18.

Harmonising means re-basing the hub platform, hub-connected wind and hub export cables on the same catalogue, using the DC sheet. This is on the [to-do list](../todo.md), and the full comparison is in [wind-technologies-dea-catalogue.md](../wind-technologies-dea-catalogue.md).
