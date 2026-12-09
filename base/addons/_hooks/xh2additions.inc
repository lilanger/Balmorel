* Location of hydrogen pipeline data additions used in add-ons.
* Included from the hydrogen add-on (hydrogen/bb4/hydrogen_pardefine.inc) after its own pipeline data,
* so add-ons can add or override XH2INVCOST, XH2LOSS, XH2INVCOST_ES and XH2KN_ES.

$ifi %OFFSHOREGRID%==yes  $include   "../../base/addons/offshoregrid/bb4/offshoregrid_xh2additions.inc";
