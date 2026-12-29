#!/bin/bash
set -x
cd ~/workspace/rodents_revenge_html/tools/vb1_decoder/
python3 work_v24/c_form/collect_v24.py work_v24/c_form/pkg_after work_v24/c_form/rows_after.pkl
python3 work_v24/c_form/analyze_v24.py work_v24/c_form/rows_before.pkl before work_v24/c_form/analyze_before.json
python3 work_v24/c_form/analyze_v24.py work_v24/c_form/rows_after.pkl after work_v24/c_form/analyze_after.json
WORKERS=4 python3 work_v24/c_form/measure_v24.py --code-dir work_v24/c_form/pkg_before --out work_v24/c_form/preview_before_92.json
WORKERS=4 python3 work_v24/c_form/measure_v24.py --code-dir work_v24/c_form/pkg_after --out work_v24/c_form/preview_after_92.json
echo QUANT_DONE
