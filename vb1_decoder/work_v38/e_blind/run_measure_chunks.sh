#!/bin/bash
cd "$(dirname "$0")"
run(){ ONLY="$1" python3 measure_blind.py backup_v37_decoder.py "blind_chunk_$2.json" > "blind_chunk_$2.log" 2>&1; echo "chunk $2 exit=$?"; cat "blind_chunk_$2.log"; }
run "PRINTCLP,CRETE,WFORMAT,WPFMFIX,FONTSEE,REMAKEMU,WINTRACE" vb1
run "CALENDR2,TVSETUP,WINTRAIL,ACCPANEL,WCUTIL,WCANVAS,GD11" vb2
run "DB2SQL,YELOWSUB,MMAKER,ICONCLEN,OJRACE" vb3a
run "3DSTRFGT" vb3b
run "islandsw" vb3c
