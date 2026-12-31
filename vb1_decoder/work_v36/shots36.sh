set -e
cd ~/workspace/rodents_revenge_html/tools/vb1_decoder
export DISPLAY=:99
Xvfb :99 -screen 0 1400x900x24 & XVFB=$!
sleep 2
python3 test_gui.py > work_v36/test_gui.log 2>&1 || true
tail -3 work_v36/test_gui.log
python3 work_v36/screenshot_v36.py work_v36/e_blind/samples/MEDLEY_SE230160/extracted/WINSTOCK.EXE 1 表單預覽 AUTO gui_screenshots/145_gui_formpreview_winstock_vb1_v36.png
python3 work_v36/screenshot_v36.py work_v36/e_blind/samples/MEDLEY_SE120015/extracted/LOANMATE.EXE 1 表單預覽 AUTO gui_screenshots/146_gui_formpreview_loanmate_vb1_v36.png
python3 work_v36/screenshot_v36.py work_v36/e_blind/samples/MEDLEY_SE130040/extracted/MINICAL.EXE 2 表單預覽 AUTO gui_screenshots/147_gui_formpreview_minical_vb2_v36.png
python3 work_v36/screenshot_v36.py work_v36/e_blind/samples/win3_ZAN12C/extracted/ZANTI12C.EXE 2 表單預覽 AUTO gui_screenshots/148_gui_formpreview_zanti12c_vb2_v36.png
python3 work_v36/screenshot_v36.py work_v36/e_blind/samples/EliminationWhist/extracted/ELIM1.EXE 3 表單預覽 AUTO gui_screenshots/149_gui_formpreview_elim1_vb3_v36.png
python3 work_v36/screenshot_v36.py work_v36/e_blind/samples/CHERRY44_ZIP/extracted/CHERRY.EXE 3 表單預覽 AUTO gui_screenshots/150_gui_formpreview_cherry_vb3_v36.png
python3 work_v36/screenshot_v36.py work_v36/e_blind/samples/EliminationWhist/extracted/ELIM1.EXE 3 "偽 Basic" AUTO gui_screenshots/151_gui_pseudo_basic_elim1_v36.png
python3 work_v36/screenshot_v36.py work_v36/e_blind/samples/MEDLEY_SE130040/extracted/MINICAL.EXE 2 "偽 Basic" AUTO gui_screenshots/152_gui_pseudo_basic_minical_v36.png
kill $XVFB
echo SHOTS_DONE
