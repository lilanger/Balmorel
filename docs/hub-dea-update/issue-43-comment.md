Status update: the cost check is done on the Balthub2 data branch, and Matti is reviewing it now. Once his review is in, I will open a PR.

**What changed** (data commit [08111f6](https://github.com/lilanger/Balmorel_data/commit/08111f6e4def93c901fe2cf477ea0a26a60a4f5d) on lilanger/Balmorel_data, branch `Balthub2`)

The hub turbine, platform and cable costs now follow the DEA technology catalogue. They used to be the 2022 values. All figures are €2012, because the model currently reads every input as €2012 (`OMONEY`).

- [x] **Investment costs in turbines.** Hub wind follows DEA offshore wind. For RG1 SD-20M in 2030:
  - investment 1.58 → 1.35 M€/MW;
  - fixed O&M 37.5 → 31.4 k€/MW/yr, the same as radial offshore wind.

  The hub platform (`GNR_OFF_HUB_2GW`) costs 0.18 → 0.69 M€/MW in 2030, with a 30-year lifetime instead of 40.
- [x] **Investment costs in cables.** `XINVCOST` for all 820 hub lines is rebuilt from the DEA cable and converter costs.
  - Hub–shore lines are about 2.9× the 2022 values (median) and hub–hub lines about 2.6×.
  - Example: DK_hub_1–DK2 rises from 156 k€/MW to 510 k€/MW in 2030.
  - Line losses and lifetimes are unchanged.

In levelised cost for 2030, hub wind goes from about 37 to 44 €/MWh, compared with 35 €/MWh for radial offshore and 22 €/MWh for onshore wind.

**Details**
- Review deck with the sources, method and old/new tables: [hub-dea-update.pptx](https://github.com/lilanger/Balmorel/blob/balthub2/docs/hub-dea-update/hub-dea-update.pptx)
- Old/new values per technology and line: [hub_wind.csv](https://github.com/lilanger/Balmorel/blob/balthub2/docs/hub-dea-update/hub_wind.csv), [hub_lines.csv](https://github.com/lilanger/Balmorel/blob/balthub2/docs/hub-dea-update/hub_lines.csv)
- Scripts that produce the values: [docs/hub-dea-update/scripts](https://github.com/lilanger/Balmorel/tree/balthub2/docs/hub-dea-update/scripts)

**Before merging**
1. **Scope.** `Balthub2` also carries other changes:
   - updated hydrogen pipelines (`HYDROGEN_XH2*`);
   - desalination;
   - a €2016 → €2012 conversion block in `GDATA_renewable.inc`.

   I suggest that the PR for this issue holds only the offshore hub files, and that the rest goes in separate PRs.
2. **Money year.** The values are €2012 for now. When #51 moves the inputs to €2016, they scale by 1.022, and the conversion block in `GDATA_renewable.inc` is removed.
3. **Addon or suboption.** We still need to decide whether the Baltic offshore options go into the offshore addon or become a suboption of it.
4. **Rebase.** The branch needs a rebase onto the current master, which adds dfa9cfa (the ADR system).
