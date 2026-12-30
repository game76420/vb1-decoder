set -e
cd ~/workspace/rodents_revenge_html/tools/vb1_decoder
export DISPLAY=:99
Xvfb :99 -screen 0 1400x900x24 & XVFB=$!
sleep 2
python3 work_v35/screenshot_v35.py work_v35/e_blind/samples/MEDLEY_SE200040/extracted/TIMEBILL.EXE 1 表單預覽 AUTO gui_screenshots/137_gui_formpreview_timebill_vb1_v35.png
python3 work_v35/screenshot_v35.py work_v35/e_blind/samples/SLM20_ZIP/extracted/SLM2.EXE 1 表單預覽 AUTO gui_screenshots/138_gui_formpreview_slm2_vb1_v35.png
python3 work_v35/screenshot_v35.py work_v35/e_blind/samples/win3_UCS2V100/extracted/VAMPIRE.EXE 2 表單預覽 AUTO gui_screenshots/139_gui_formpreview_vampire_vb2_v35.png
python3 work_v35/screenshot_v35.py work_v35/e_blind/samples/MSGPAD20_ZIP/extracted/MP1.EXE 2 表單預覽 AUTO gui_screenshots/140_gui_formpreview_mp1_vb2_v35.png
python3 work_v35/screenshot_v35.py work_v35/e_blind/samples/WLAB1B_ZIP/extracted/WINLABEL.EXE 3 表單預覽 AUTO gui_screenshots/141_gui_formpreview_winlabel_vb3_v35.png
python3 work_v35/screenshot_v35.py work_v35/e_blind/samples/PHONEB21_ZIP/extracted/phonebas.exe 3 表單預覽 AUTO gui_screenshots/142_gui_formpreview_phonebas_vb3_v35.png
python3 work_v35/screenshot_v35.py work_v35/e_blind/samples/MEDLEY_SE200040/extracted/TIMEBILL.EXE 1 "偽 Basic" AUTO gui_screenshots/143_gui_pseudo_basic_timebill_v35.png
python3 work_v35/screenshot_v35.py work_v35/e_blind/samples/WLAB1B_ZIP/extracted/WINLABEL.EXE 3 "偽 Basic" AUTO gui_screenshots/144_gui_pseudo_basic_winlabel_v35.png
kill $XVFB
echo SHOTS_DONE
