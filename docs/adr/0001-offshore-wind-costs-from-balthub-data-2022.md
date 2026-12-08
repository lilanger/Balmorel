# Offshore wind costs come from Balthub_data (April 2022), not the published papers

_The reasoning about radial offshore wind is superseded by [0002](0002-radial-and-hub-connected-costs-from-different-datasets.md). The choice of April 2022 data over the papers still holds for hub-connected wind and the hub platform._

The investment costs for hub-connected wind, radial offshore wind and hub platforms are taken as they are in the `Balthub_data` branch of `balmorelcommunity/Balmorel_data`, as last revised in April 2022 (commits `6651489`, `d246ab9`, `a29f2f9`, `7684909`, `b9aff83`). We cite that branch and date, not the papers that print a cost table: Energies 2022 reproduces the April 2021 data (`d6f3c7e`), while Energy Policy 2023 and Energy 2026 reproduce the February 2021 data (`0574846`). Energy 2026 nevertheless ran on 2022 data: its 18 Baltic hubs exist only from `aff797b` (Feb 2022) on (see [offshoregrid-naming.md](../offshoregrid-naming.md), section 5). After the 2022 revision the model is 0.17–0.34 M€2016/MW below those tables for hub-connected wind.

We keep the 2022 data, rather than going back to the published 2021 data, because radial offshore wind and hub-connected wind were revised together that week; reverting only one of them would distort the radial-versus-hub comparison. Radial and hub-connected costs are always judged and changed together.

Still open: the 2022 commits change only the generated `.inc` files, with no rationale. The reasons (new sea depth premiums of 0.13/0.11/0.11/0.10, distance steps 1.5× larger, a flat −0.05 on all hub-connected wind, and the undocumented `6-GW` class used by every Baltic hub area) are to be recovered from the source workbook `Data.xlsm` (Flex4RES SharePoint).

Costs are reported in M€2016/MW for comparison with the literature; the model runs in €2012 and the values are converted by ÷ 0.98.
