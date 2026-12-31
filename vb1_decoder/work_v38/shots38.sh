set -e
cd ~/workspace/rodents_revenge_html/tools/vb1_decoder
export DISPLAY=:171
Xvfb :171 -screen 0 1400x900x24 & XVFB=$!
sleep 2
python3 work_v38/screenshot_v38.py work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE 4 "偽 Basic" AUTO gui_screenshots/170_gui_pseudo_basic_quoteday_vb4_v38.png
kill $XVFB
echo SHOTS_DONE
