set -e
cd ~/workspace/rodents_revenge_html/tools/vb1_decoder
export DISPLAY=:99
Xvfb :99 -screen 0 1400x900x24 & XVFB=$!
sleep 2
python3 work_v33/screenshot_v33.py work_v33/d_blind/samples/TRAN02_ZIP/extracted/TRAN.EXE 1 表單預覽 AUTO gui_screenshots/121_gui_formpreview_tran_vb1_v33.png
python3 work_v33/screenshot_v33.py work_v33/d_blind/samples/SOLRSZ10_ZIP/extracted/SOLAR.EXE 1 表單預覽 AUTO gui_screenshots/122_gui_formpreview_solar_vb1_v33.png
python3 work_v33/screenshot_v33.py work_v33/d_blind/samples/WALLPEEP_ZIP/extracted/WALLPEEP.EXE 2 表單預覽 AUTO gui_screenshots/123_gui_formpreview_wallpeep_vb2_v33.png
python3 work_v33/screenshot_v33.py work_v33/d_blind/samples/DIGI135_ZIP/extracted/DIGITIZE.EXE 2 表單預覽 AUTO gui_screenshots/124_gui_formpreview_digitize_vb2_v33.png
python3 work_v33/screenshot_v33.py work_v33/d_blind/samples/EMAIL300_ZIP/extracted/EMAIL.EXE 3 表單預覽 AUTO gui_screenshots/125_gui_formpreview_email_vb3_v33.png
python3 work_v33/screenshot_v33.py work_v33/d_blind/samples/schneemann_202310/extracted/SCHNEEM.EXE 3 表單預覽 AUTO gui_screenshots/126_gui_formpreview_schneem_vb3_v33.png
python3 work_v33/screenshot_v33.py work_v33/d_blind/samples/EMAIL300_ZIP/extracted/EMAIL.EXE 3 "偽 Basic" AUTO gui_screenshots/127_gui_pseudo_basic_email_v33.png
python3 work_v33/screenshot_v33.py work_v33/d_blind/samples/DIGI135_ZIP/extracted/DIGITIZE.EXE 2 "偽 Basic" AUTO gui_screenshots/128_gui_pseudo_basic_digitize_v33.png
python3 test_gui.py > work_v33/test_gui.log 2>&1; echo test_gui $?
tail -3 work_v33/test_gui.log; grep -c "^PASS" work_v33/test_gui.log || true
kill $XVFB
