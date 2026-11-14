* File HYRSBB123includebb12data.inc for the Balmorel model.
* For use with addon HYRSBB123.

* Data for handling of annual hydro constraints in BB3.
* Supposed to be saved by a previous execution of model BALBASE1 or BALBASE2 (BB1 or BB2).

* Folder the results are imported from. Set it in the scenario's balopt.opt to import a specific
* scenario's results, e.g. $setglobal simexdir ../../simex/8x56/ (keep the trailing slash).
$if not set simexdir $setglobal simexdir ../../simex/

$ifi %HYRSBB123%==none    $goto label_no_hydro_results_import

execute_load '%simexdir%HYRSG.gdx',    HYRSG;
execute_load '%simexdir%WATERVAL.gdx', WATERVAL;
execute_load '%simexdir%VHYRS_SL.gdx', VHYRS_SL;

* Trim with respect to S for the case that S in the current run is a proper subset of the S used in the import run, for nicety of output only:
HYRSG(Y,AAA,SSS)$(not S(SSS))    = 0;
WATERVAL(Y,AAA,SSS)$(not S(SSS)) = 0;
VHYRS_SL(Y,AAA,SSS)$(not S(SSS)) = 0;
* The indexes Y and IA(AAA) are simply assumed to be the same.

$label label_no_hydro_results_import

*Storage
$ifi not %ADDESTOVOLTS%==none  execute_load  '%simexdir%ESTOVOLTS.gdx', ESTOVOLTS;
$ifi not %ADDHSTOVOLTS%==none  execute_load  '%simexdir%HSTOVOLTS.gdx', HSTOVOLTS;
$ifi not %ADDESTOVOLTS%==none  execute_load  '%simexdir%ESTOVOLTSVAL.gdx', ESTOVOLTSVAL;
$ifi not %ADDHSTOVOLTS%==none  execute_load  '%simexdir%HSTOVOLTSVAL.gdx', HSTOVOLTSVAL;
$ifi not %ADDESTOVOLT%==none  execute_load  '%simexdir%ESTOVOLT.gdx', ESTOVOLT;
$ifi not %ADDHSTOVOLT%==none  execute_load  '%simexdir%HSTOVOLT.gdx', HSTOVOLT;
$ifi not %ADDESTOVOLT%==none  execute_load  '%simexdir%ESTOVOLTVAL.gdx', ESTOVOLTVAL;
$ifi not %ADDHSTOVOLT%==none  execute_load  '%simexdir%HSTOVOLTVAL.gdx', HSTOVOLTVAL;
$ifi %HYDROGEN%==yes $ifi not %ADDH2STOVOLTS%==none  execute_load  '%simexdir%H2STOVOLTS.gdx', H2STOVOLTS;
$ifi %HYDROGEN%==yes $ifi not %ADDH2STOVOLTS%==none  execute_load  '%simexdir%H2STOVOLTSVAL.gdx', H2STOVOLTSVAL;
$ifi %HYDROGEN%==yes $ifi not %ADDBIOMETHSTOVOLTS%==none  execute_load  '%simexdir%BIOMETHSTOVOLTS.gdx', BIOMETHSTOVOLTS;
$ifi %HYDROGEN%==yes $ifi not %ADDBIOMETHSTOVOLTS%==none  execute_load  '%simexdir%BIOMETHSTOVOLTSVAL.gdx', BIOMETHSTOVOLTSVAL;
$ifi %EV%==yes $ifi not %ADDEVSTOS%==none execute_load '%simexdir%EV_BE_BEV.gdx', EV_BE_BEV;
$ifi %EV%==yes $ifi not %ADDEVSTOS%==none execute_load '%simexdir%EV_BE_PHEV.gdx', EV_BE_PHEV;
$ifi %EV%==yes $ifi not %ADDEVSTOS%==none execute_load '%simexdir%EV_BEV_NETCHARGING.gdx', EV_BEV_NETCHARGING;
$ifi %EV%==yes $ifi not %ADDEVSTOS%==none execute_load '%simexdir%EV_PHEV_NETCHARGING.gdx', EV_PHEV_NETCHARGING;


*Investments with/without decommissioning of endogenous capacity
$ifi %ADDTECHDEV%==yes      execute_load  '%simexdir%GKACCUMNET.gdx', GKACCUMNET;
$ifi %ADDTRANSDEV%==yes     execute_load  '%simexdir%XKACCUMNET.gdx', XKACCUMNET;
$ifi %HEATTRANS%==yes  $ifi %ADDHEATTRANSDEV%==yes execute_load  '%simexdir%XHKACCUMNET.gdx', XHKACCUMNET;
$ifi %HYDROGEN%==yes   $ifi %ADDH2TRANSDEV%==yes   execute_load  '%simexdir%XH2KACCUMNET.gdx', XH2KACCUMNET;


*Energy dispatch from previous optimization
*$ifi %ADDENERGYDISPATCH%==yes execute_load  '%simexdir%DE_T.gdx', DE_T;
*$ifi %ADDENERGYDISPATCH%==yes execute_load  '%simexdir%DH_T.gdx', DH_T;
$ifi %ADDENERGYDISPATCH%==yes execute_load  '%simexdir%GE_T.gdx', GE_T;
$ifi %ADDENERGYDISPATCH%==yes execute_load  '%simexdir%GH_T.gdx', GH_T;
$ifi %ADDENERGYDISPATCH%==yes $ifi %HYDROGEN%==yes  execute_load '%simexdir%GH2_T.gdx', GH2_T;
$ifi %ADDENERGYDISPATCH%==yes $ifi %HYDROGEN%==yes  execute_load '%simexdir%GBIOMETHANE_T.gdx', GBIOMETHANE_T;
$ifi %ADDENERGYDISPATCH%==yes $ifi %HYDROGEN%==yes  execute_load '%simexdir%GBIOGASMETHANATION_T.gdx', GBIOGASMETHANATION_T;
$ifi %ADDENERGYDISPATCH%==yes $ifi %HYDROGEN%==yes  execute_load '%simexdir%GBIOGASUPGRADING_T.gdx', GBIOGASUPGRADING_T;
*$ifi %ADDENERGYDISPATCH%==yes execute_load  '%simexdir%GF_T.gdx', GF_T;
*$ifi %ADDENERGYDISPATCH%==yes execute_load  '%simexdir%ESTOLOADT.gdx', ESTOLOADT;
*$ifi %ADDENERGYDISPATCH%==yes execute_load  '%simexdir%ESTOLOADTS.gdx', ESTOLOADTS;
*$ifi %ADDENERGYDISPATCH%==yes execute_load  '%simexdir%HSTOLOADT.gdx', HSTOLOADT;
*$ifi %ADDENERGYDISPATCH%==yes execute_load  '%simexdir%HSTOLOADTS.gdx', HSTOLOADTS;
*$ifi %ADDENERGYDISPATCH%==yes execute_load  '%simexdir%X_T.gdx', X_T;
*$ifi %ADDENERGYDISPATCH%==yes $ifi %HEATTRANS%==yes execute_load  '%simexdir%XH_T.gdx', XH_T;
$ifi %ADDENERGYDISPATCH%==yes $ifi %UnitComm%==yes execute_load  '%simexdir%UCON.gdx', UCON;
$ifi %ADDENERGYDISPATCH%==yes $ifi %UnitComm%==yes execute_load  '%simexdir%UCON_STOLOAD.gdx', UCON_STOLOAD;
$ifi %ADDENERGYDISPATCH%==yes execute_load  '%simexdir%ELECTRICITY_PRICE.gdx', ELECTRICITY_PRICE;
$ifi %ADDENERGYDISPATCH%==yes execute_load  '%simexdir%HEAT_PRICE.gdx', HEAT_PRICE;
$ifi %ADDENERGYDISPATCH%==yes $ifi %HYDROGEN%==yes  execute_load '%simexdir%HYDROGEN_PRICE.gdx', HYDROGEN_PRICE;
$ifi %ADDENERGYDISPATCH%==yes $ifi %HYDROGEN%==yes  execute_load '%simexdir%BIOMETHANE_PRICE.gdx', BIOMETHANE_PRICE;

*Fuel prices from previous optimization
$ifi %ADDFUELPRICE%==yes execute_load  '%simexdir%FUELPRICE_EXC.gdx', FUELPRICE_EXC;

*Import maximum fuel use per season from previous runs
$ifi %ADDMAXFUELUSES%==yes GMAXFS(Y,CCCRRRAAA,FFF,S)=0;
$ifi %ADDMAXFUELUSES%==yes execute_load  '%simexdir%GMAXFS.gdx', GMAXFS;

*Import planned maintenance
$ifi %ADDPLANNEDMAINTENANCE%==yes $ifi %UnitComm%==yes execute_load  '%simexdir%UCONMAINT.gdx', UCONMAINT;

*Import transport demand
$ifi %ADDTERMTRANSPORTDEMAND%==yes $ifi %transport%==yes execute_load  '%simexdir%TRANSDEMAND_T.gdx', TRANSDEMAND_T;
$ifi %ADDSEASONALTRANSPORTDEMAND%==yes $ifi %transport%==yes execute_load  '%simexdir%TRANSDEMAND_S.gdx', TRANSDEMAND_S;
$ifi %ADDPEAKTRANSPORTDEMAND%==yes $ifi %transport%==yes execute_load  '%simexdir%TRANSDEMAND_T_MAX.gdx', TRANSDEMAND_T_MAX;

*Import Share of heat demand in an individual user group
$ifi %INDIVUSERS%==yes $ifi %GROUP_DEMAND_SHIFT%==yes $ifi %ADDGROUP_DEMAND_SHIFT%==yes  execute_load  '%simexdir%INDIVUSERS_GROUPSHARE.gdx', INDIVUSERS_GROUPSHARE;
