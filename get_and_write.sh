#!/bin/sh
#
# Fetches data from BdP (Banco de Portugal) with respect to agencies,
# and writes in tsv:	tables-pt/agencias.tsv

bp_getter ()
{
 wget https://www.bportugal.pt/sites/default/files/listaiban.xls -O docs/listaiban.xls
 return $?
}


#
# Main script
#

if [ "$(basename $(pwd))" != bptables ]; then
	echo "Not at bptables/, cowardly quitting..."
	exit 2
fi

#rm -f docs/listaiban.xls; bp_getter

echo Generating $(ls tables-pt/*.tsv) ...
python readlistaiban.py
exit $?
