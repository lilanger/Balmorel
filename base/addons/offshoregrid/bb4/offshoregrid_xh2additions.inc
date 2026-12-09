* Hydrogen pipelines to and between offshore hubs (offshoregrid add-on).
* Included through base/addons/_hooks/xh2additions.inc when HYDROGEN and OFFSHOREGRID are both on.

$if     EXIST '../data/OFFSHOREGRID_XH2INVCOST.inc' $INCLUDE         '../data/OFFSHOREGRID_XH2INVCOST.inc';
$if not EXIST '../data/OFFSHOREGRID_XH2INVCOST.inc' $INCLUDE '../../base/data/OFFSHOREGRID_XH2INVCOST.inc';

$if     EXIST '../data/OFFSHOREGRID_XH2LOSS.inc' $INCLUDE         '../data/OFFSHOREGRID_XH2LOSS.inc';
$if not EXIST '../data/OFFSHOREGRID_XH2LOSS.inc' $INCLUDE '../../base/data/OFFSHOREGRID_XH2LOSS.inc';

$if     EXIST '../data/OFFSHOREGRID_XH2INVCOST_ES.inc' $INCLUDE         '../data/OFFSHOREGRID_XH2INVCOST_ES.inc';
$if not EXIST '../data/OFFSHOREGRID_XH2INVCOST_ES.inc' $INCLUDE '../../base/data/OFFSHOREGRID_XH2INVCOST_ES.inc';

$if     EXIST '../data/OFFSHOREGRID_XH2KN_ES.inc' $INCLUDE         '../data/OFFSHOREGRID_XH2KN_ES.inc';
$if not EXIST '../data/OFFSHOREGRID_XH2KN_ES.inc' $INCLUDE '../../base/data/OFFSHOREGRID_XH2KN_ES.inc';
