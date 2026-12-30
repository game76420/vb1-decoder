set -e
cd ~/workspace/rodents_revenge_html/tools/vb1_decoder
export DISPLAY=:99
Xvfb :99 -screen 0 1400x900x24 & XVFB=$!
sleep 2
python3 work_v34/screenshot_v34.py work_v34/d_blind/samples/GRAF10_ZIP/extracted/GRAFFITI.EXE 1 表單預覽 AUTO gui_screenshots/129_gui_formpreview_graffiti_vb1_v34.png
python3 work_v34/screenshot_v34.py work_v34/d_blind/samples/FM20B_ZIP/extracted/FONTMGR.EXE 1 表單預覽 AUTO gui_screenshots/130_gui_formpreview_fontmgr_vb1_v34.png
python3 work_v34/screenshot_v34.py work_v34/d_blind/samples/POVCAD1B_ZIP/extracted/POVCAD.EXE 2 表單預覽 AUTO gui_screenshots/131_gui_formpreview_povcad_vb2_v34.png
python3 work_v34/screenshot_v34.py work_v34/d_blind/samples/WMORTPRO_ZIP/extracted/WMORTPRO.EXE 2 表單預覽 AUTO gui_screenshots/132_gui_formpreview_wmortpro_vb2_v34.png
python3 work_v34/screenshot_v34.py work_v34/d_blind/samples/WMNIA15A_ZIP/extracted/WEBMANIA.EXE 3 表單預覽 AUTO gui_screenshots/133_gui_formpreview_webmania_vb3_v34.png
python3 work_v34/screenshot_v34.py work_v34/d_blind/samples/ESUNITM_ZIP/extracted/ESUNITS.EXE 3 表單預覽 AUTO gui_screenshots/134_gui_formpreview_esunits_vb3_v34.png
python3 work_v34/screenshot_v34.py work_v34/d_blind/samples/WMNIA15A_ZIP/extracted/WEBMANIA.EXE 3 "偽 Basic" AUTO gui_screenshots/135_gui_pseudo_basic_webmania_v34.png
python3 work_v34/screenshot_v34.py work_v34/d_blind/samples/POVCAD1B_ZIP/extracted/POVCAD.EXE 2 "偽 Basic" AUTO gui_screenshots/136_gui_pseudo_basic_povcad_v34.png
python3 test_gui.py > work_v34/test_gui.log 2>&1; echo test_gui $?
tail -3 work_v34/test_gui.log; grep -c "^PASS" work_v34/test_gui.log || true
kill $XVFB
