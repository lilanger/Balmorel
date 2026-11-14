* Folders for exchanging results between runs (export_results / import_results): reads from %simexdir%,
* writes to %simexexportdir%. Set them in the scenario's balopt.opt (keep the trailing slash).
$if not set simexdir       $setglobal simexdir ../../simex/
$if not set simexexportdir $setglobal simexexportdir ../../simex/
$ifi %bb1%==yes execute_unload '%simexexportdir%HYDROGEN_STOVOL_START.gdx',IHYDROGEN_STOVOL_START;
$ifi %bb2%==yes execute_unload '%simexexportdir%HYDROGEN_STOVOL_START.gdx',IHYDROGEN_STOVOL_START;


