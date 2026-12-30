set -e
cd ~/workspace/rodents_revenge_html/tools/vb1_decoder
python3 work_v32/screenshot_v32.py work_v32/e_blind/samples/EINST500_ZIP/extracted/Einstein.exe 1 表單預覽 AUTO gui_screenshots/113_gui_formpreview_einstein_vb1_v32.png
python3 work_v32/screenshot_v32.py work_v32/e_blind/samples/WINBDF_ZIP/extracted/VIEWBDF.EXE 1 表單預覽 AUTO gui_screenshots/114_gui_formpreview_viewbdf_vb1_v32.png
python3 work_v32/screenshot_v32.py work_v32/e_blind/samples/EQUATOR1_ZIP/extracted/EQUATOR.EXE 2 表單預覽 AUTO gui_screenshots/115_gui_formpreview_equator_vb2_v32.png
python3 work_v32/screenshot_v32.py work_v32/e_blind/samples/MBBOOT51_ZIP/extracted/OHEAD-22.EXE 2 表單預覽 AUTO gui_screenshots/116_gui_formpreview_ohead22_vb2_v32.png
python3 work_v32/screenshot_v32.py work_v32/e_blind/samples/STAFFS1_ZIP/extracted/STAFF.EXE 3 表單預覽 AUTO gui_screenshots/117_gui_formpreview_staff_vb3_v32.png
python3 work_v32/screenshot_v32.py work_v32/e_blind/samples/DAEDFIX1_ZIP/extracted/DAEDALUS.EXE 3 表單預覽 AUTO gui_screenshots/118_gui_formpreview_daedalus_vb3_v32.png
python3 work_v32/screenshot_v32.py work_v32/e_blind/samples/DAEDFIX1_ZIP/extracted/DAEDALUS.EXE 3 "偽 Basic" AUTO gui_screenshots/119_gui_pseudo_basic_daedalus_v32.png
python3 work_v32/screenshot_v32.py work_v32/e_blind/samples/EQUATOR1_ZIP/extracted/EQUATOR.EXE 2 "偽 Basic" AUTO gui_screenshots/120_gui_pseudo_basic_equator_v32.png
python3 test_gui.py > work_v32/test_gui.log 2>&1; echo test_gui $?
tail -3 work_v32/test_gui.log; grep -c PASS work_v32/test_gui.log || true
