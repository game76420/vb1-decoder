set -e
cd ~/workspace/rodents_revenge_html/tools/vb1_decoder
export DISPLAY=:172
Xvfb :172 -screen 0 1400x900x24 & XVFB=$!
sleep 2
S=work_v39/screenshot_v39.py
python3 $S work_v39/f_blind/samples/TIDALWAV_ZIP/extracted/TIDALWAV.EXE 1 "表單預覽" AUTO gui_screenshots/171_gui_formpreview_tidalwav_vb1_v39.png
python3 $S work_v39/f_blind/samples/OT170_ZIP/extracted/ONETOUCH.EXE 2 "表單預覽" AUTO gui_screenshots/172_gui_formpreview_onetouch_vb2_v39.png
python3 $S work_v39/f_blind/samples/AIRPORT_ZIP/extracted/AIRPORT.EXE 3 "表單預覽" AUTO gui_screenshots/173_gui_formpreview_airport_vb3_v39.png
python3 $S work_v39/f_blind/samples/IQAN31_ZIP/extracted/iqan.exe 4 "表單預覽" AUTO gui_screenshots/174_gui_formpreview_iqan_vb4_v39.png
python3 $S work_v39/f_blind/samples/SM31HIDN_ZIP/extracted/HIDDEN.exe 4 "表單預覽" AUTO gui_screenshots/175_gui_formpreview_hidden_vb4_v39.png
python3 $S work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE 4 "偽 Basic" AUTO gui_screenshots/176_gui_pseudo_basic_quoteday_vb4_v39.png
python3 $S work_v39/f_blind/samples/IQAN31_ZIP/extracted/iqan.exe 4 "偽 Basic" AUTO gui_screenshots/177_gui_pseudo_basic_iqan_vb4_v39.png
python3 $S work_v39/f_blind/samples/OT170_ZIP/extracted/ONETOUCH.EXE 2 "偽 Basic" AUTO gui_screenshots/178_gui_pseudo_basic_onetouch_vb2_v39.png
python3 $S work_v39/f_blind/samples/AIRPORT_ZIP/extracted/AIRPORT.EXE 3 "偽 Basic" AUTO gui_screenshots/179_gui_pseudo_basic_airport_vb3_v39.png
python3 $S work_v39/f_blind/samples/HCALC_ZIP/extracted/HCALC.EXE 1 "表單預覽" AUTO gui_screenshots/180_gui_formpreview_hcalc_vb1_v39.png
kill $XVFB
echo SHOTS_DONE
