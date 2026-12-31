set -e
cd ~/workspace/rodents_revenge_html/tools/vb1_decoder
export DISPLAY=:98
Xvfb :98 -screen 0 1400x900x24 & XVFB=$!
sleep 2
python3 test_gui.py > work_v37/test_gui.log 2>&1 || true
tail -3 work_v37/test_gui.log
python3 work_v37/screenshot_v37.py work_v37/e_blind/samples/VBFONT_ZIP/extracted/FONTVIEW.EXE 1 表單預覽 AUTO gui_screenshots/153_gui_formpreview_fontview_vb1_v37.png
python3 work_v37/screenshot_v37.py work_v37/e_blind/samples/ICLOCKS_ZIP/extracted/ICLOCKS.EXE 1 表單預覽 AUTO gui_screenshots/154_gui_formpreview_iclocks_vb1_v37.png
python3 work_v37/screenshot_v37.py work_v37/e_blind/samples/WALLPIX_ZIP/extracted/WALLPIX.EXE 2 表單預覽 AUTO gui_screenshots/155_gui_formpreview_wallpix_vb2_v37.png
python3 work_v37/screenshot_v37.py "work_v37/e_blind/samples/win_5x5_solitaire_2_0_windows_1993/extracted/WN5X5-20/WN5X5-20.EXE" 2 表單預覽 AUTO gui_screenshots/156_gui_formpreview_wn5x5_vb2_v37.png
python3 work_v37/screenshot_v37.py work_v37/e_blind/samples/SEEKER12_ZIP/extracted/SEEKER.EXE 3 表單預覽 AUTO gui_screenshots/157_gui_formpreview_seeker_vb3_v37.png
python3 work_v37/screenshot_v37.py work_v37/e_blind/samples/MEDLEY_SE210008/extracted/COOK4.EXE 3 表單預覽 AUTO gui_screenshots/158_gui_formpreview_cook4_vb3_v37.png
python3 work_v37/screenshot_v37.py work_v37/e_blind/samples/WALLPIX_ZIP/extracted/WALLPIX.EXE 2 "偽 Basic" AUTO gui_screenshots/159_gui_pseudo_basic_wallpix_v37.png
python3 work_v37/screenshot_v37.py work_v37/e_blind/samples/SEEKER12_ZIP/extracted/SEEKER.EXE 3 "偽 Basic" AUTO gui_screenshots/160_gui_pseudo_basic_seeker_v37.png
kill $XVFB
echo SHOTS_DONE
