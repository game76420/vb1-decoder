#!/bin/bash
set -x
cd ~/workspace/rodents_revenge_html/tools/vb1_decoder/
USE_CACHE=1 WORKERS=4 python3 work_v25/c_form/measure_v25.py --code-dir work_v25/c_form/pkg_before --out work_v25/c_form/preview_before_92.json --label "v25C修前(v24基線+v25鏡像)" > work_v25/c_form/measure_before.log 2>&1
echo MEASURE_BEFORE_EXIT:$?
USE_CACHE=1 WORKERS=4 python3 work_v25/c_form/measure_v25.py --code-dir work_v25/c_form/pkg_after --out work_v25/c_form/preview_after_92.json --label "v25C修後" > work_v25/c_form/measure_after.log 2>&1
echo MEASURE_AFTER_EXIT:$?
python3 work_v25/c_form/collect_v25.py work_v25/c_form/pkg_after work_v25/c_form/rows_after.pkl > work_v25/c_form/collect_after.log 2>&1
echo COLLECT_EXIT:$?
cat work_v25/c_form/collect_after.log
python3 work_v25/c_form/analyze_v25.py work_v25/c_form/rows_after.pkl after work_v25/c_form/analyze_after.json > work_v25/c_form/analyze_after.log 2>&1
echo ANALYZE_EXIT:$?
cat work_v25/c_form/analyze_after.log
echo QUANT_DONE
