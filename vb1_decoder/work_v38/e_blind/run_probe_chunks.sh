#!/bin/bash
cd "$(dirname "$0")"
run(){ ONLY="$1" OUT="probe_chunk_$2.json" python3 probe_blind.py > "probe_chunk_$2.log" 2>&1; echo "probe $2 exit=$?"; cat "probe_chunk_$2.log"; }
run "PRINTCLP,CRETE,WFORMAT,WPFMFIX,FONTSEE,REMAKEMU,WINTRACE" vb1
run "CALENDR2,TVSETUP,WINTRAIL,ACCPANEL,WCUTIL,WCANVAS,GD11" vb2
run "DB2SQL,YELOWSUB,MMAKER,ICONCLEN,OJRACE,3DSTRFGT,islandsw" vb3
