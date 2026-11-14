# Balmorel_IA

Capacity-expansion study of the European energy system with Balmorel: capacities are optimised for one weather year and then tested under other historical weather years.

## Language

### Weather years

**Investment Weather Year**:
The single historical weather year, 2012, whose weather the investment runs optimise capacities for. It is taken as representative of typical weather.
_Avoid_: base year, design year, reference year

**Test Weather Year**:
A historical weather year other than the Investment Weather Year, chosen because it shows one weather extreme, under which the optimised capacities are operated to see how they cope. Current ones: 2003 (low wind, dry hydro, cold and calm winter week), 2010 (cold winter, low wind, dry Norwegian reservoirs), 2015 (high wind).
_Avoid_: stress year, validation year

### Runs

**Investment Run**:
A Balmorel run that optimises capacities (generation, storage, transmission) for the Investment Weather Year.
_Avoid_: inv run, CapDev run, planning run

**Operational Run**:
A Balmorel run that operates capacities fixed to an Investment Run's result through one weather year, at a finer time resolution than the Investment Run.
_Avoid_: op run, dispatch run, adequacy run

**In-sample Baseline**:
The Operational Run on the Investment Weather Year. Differences between it and the Investment Run come from time resolution alone; differences between it and Operational Runs on Test Weather Years come from weather.
_Avoid_: reference run, WY12 run

**Unserved Electricity**:
Electricity demand an Operational Run cannot meet with the fixed capacities, counted as energy and as hours per country. It is the main measure of whether capacities cope with a weather year; unmet heat and hydrogen demand are counted separately.
_Avoid_: ENS, lost load, slack, penalty

### Scenarios

**Reference Scenario**:
The scenario without additional cost, technology or policy assumptions. Its capacities are the ones Operational Runs are built on.
_Avoid_: 8x56 (that is a time resolution), base, default scenario

**Time Resolution**:
The seasons × hours a run represents a year with, written as e.g. 8x56 or 26x168.
_Avoid_: using a resolution as a scenario name
