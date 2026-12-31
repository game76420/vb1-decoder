set -e
cd ~/workspace/rodents_revenge_html/tools/vb1_decoder
export DISPLAY=:174
Xvfb :174 -screen 0 1400x900x24 & XVFB=$!
sleep 2
S=work_v41/screenshot_v41.py
python3 $S work_v41/f_blind/samples/toolbox1996_BURGLAR_573eee/extracted/BURGLAR.EXE 1 "表單預覽" AUTO gui_screenshots/188_gui_formpreview_burglar_vb1_v41.png
python3 $S work_v41/f_blind/samples/toolbox1996_EASY3D2_7ab958/extracted/EASY3D2.EXE 2 "表單預覽" AUTO gui_screenshots/189_gui_formpreview_easy3d2_vb2_v41.png
python3 $S work_v41/f_blind/samples/vbpj1995_CHARTS_3fc5dd/extracted/CHARTS.EXE 3 "表單預覽" AUTO gui_screenshots/190_gui_formpreview_charts_vb3_v41.png
python3 $S work_v41/f_blind/samples/cica199708d1_TRKLOG22_68f0d6/extracted/TRUCKLOG.EXE 4 "表單預覽" AUTO gui_screenshots/191_gui_formpreview_trucklog_vb4_v41.png
python3 $S work_v41/f_blind/samples/cica199708d2_WROSARY_1af3f1/extracted/WROSARY.EXE 4 "表單預覽" AUTO gui_screenshots/192_gui_formpreview_wrosary_vb4_v41.png
python3 $S work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE 4 "偽 Basic" AUTO gui_screenshots/193_gui_pseudo_basic_quoteday_vb4_v41.png
python3 $S work_v41/f_blind/samples/cica199708d1_TRKLOG22_68f0d6/extracted/TRUCKLOG.EXE 4 "偽 Basic" AUTO gui_screenshots/194_gui_pseudo_basic_trucklog_vb4_v41.png
python3 $S work_v41/f_blind/samples/vbpj1995_CHARTS_3fc5dd/extracted/CHARTS.EXE 3 "偽 Basic" AUTO gui_screenshots/195_gui_pseudo_basic_charts_vb3_v41.png
kill $XVFB
echo SHOTS_DONE
