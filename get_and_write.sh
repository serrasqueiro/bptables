#!/bin/sh

bp_getter ()
{
 wget https://www.bportugal.pt/sites/default/files/listaiban.xls -O docs/listaiban.xls
 return $?
}


#
# Main script
#
rm -f docs/listaiban.xls; bp_getter

