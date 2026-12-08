# Balmorel Balthub

Balmorel energy system model set up for the Baltic Sea with offshore hubs (Balthub), including the offshore grid add-on that lets offshore wind connect to shore either radially or through offshore hubs.

## Wind turbines

**Turbine type**:
A turbine design named by its specific power (rated power per swept rotor area) and hub height. Written `SP316-HH155` (316 W/m², 155 m) in technology names.
_Avoid_: turbine class (that is the IEC wind class), technology class

## Offshore wind

**Hub-connected wind**:
Offshore wind turbines that connect to an offshore hub rather than directly to shore.
_Avoid_: hub wind turbines, HUB WT

**Radial offshore wind**:
Offshore wind turbines connected directly to shore by their own export cable.
_Avoid_: near-shore wind (when far-offshore radial is also meant), standard offshore wind

**Distance class**:
The band of distance between hub-connected wind turbines and their hub. Written `RG1`/`RG2`/`RG3` in hub-connected wind names.
_Avoid_: step, close/far from hub

**Resource grade**:
A share of the wind sites within a region, ranked by mean wind speed, from the best sites (`RG1`) to the poorest (`RG3`). Written `RG1`/`RG2`/`RG3` in radial offshore and onshore wind names, where it does not mean distance, and `RGA`/`RGB`/`RGC` in the DTU wind time series.
_Avoid_: distance class (for radial offshore wind)

**Sea depth class**:
The band of sea depth at the turbine site, which sets foundation cost. Written `SD-20M`/`SD-30M` in technology names.
_Avoid_: water depth, foundation class

## Hubs

**Hub area**:
An offshore location where hub-connected wind and transmission lines meet, modelled as its own region (e.g. `DK_hub_1`).
_Avoid_: hub (alone), offshore hub, energy island

**Hub platform**:
The platform and electrical equipment built in a hub area, invested in as its own technology (`GNR_OFF_HUB_2GW`).
_Avoid_: hub (alone), offshore hub, energy island

## Time

**Vintage**:
A generation of a technology that can be invested in for ten years from its first year; vintage 2020 (`Y-2020`) covers 2020–2029.
_Avoid_: model year, technology year, cost year

**Simulation year**:
A year the model solves. Investments made in a simulation year use the vintage that covers it; simulation year 2025 uses vintage 2020.
_Avoid_: model year, scenario year
