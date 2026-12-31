#!/bin/sh
while [ ! -f quant_done.txt ]; do sleep 10; done
python3 -u tabindex_proof_v40.py > tabindex_proof_v40.log 2>&1
echo TABINDEX_DONE >> queue_done.txt
python3 -u export_validate_v40.py > export_validate_v40_new57.log 2>&1
echo EXPORT_DONE >> queue_done.txt
python3 -u test_ide_v40.py > test_ide_v40.log 2>&1
echo TESTIDE_DONE >> queue_done.txt
