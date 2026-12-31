set -e
cd ~/workspace/rodents_revenge_html/tools/vb1_decoder
export DISPLAY=:173
Xvfb :173 -screen 0 1400x900x24 & XVFB=$!
sleep 2
S=work_v40/screenshot_v40.py
python3 $S work_v40/f_blind/samples/cica199603d2_ddeuti/extracted/DDEUTIL.EXE 1 "表單預覽" AUTO gui_screenshots/180_gui_formpreview_ddeutil_vb1_v40.png
python3 $S work_v40/f_blind/samples/cica199603d2_vlib250/extracted/VLIBVB.EXE 2 "表單預覽" AUTO gui_screenshots/181_gui_formpreview_vlibvb_vb2_v40.png
python3 $S work_v40/f_blind/samples/cica199603d2_webindx2/extracted/WEB.EXE 3 "表單預覽" AUTO gui_screenshots/182_gui_formpreview_web_vb3_v40.png
python3 $S work_v40/f_blind/samples/vb4unleashed_CTR_TEXT/extracted/CTR-TEXT.EXE 4 "表單預覽" AUTO gui_screenshots/183_gui_formpreview_ctrtext_vb4_v40.png
python3 $S work_v40/f_blind/samples/vb4unleashed_SAMS/extracted/SAMS.EXE 4 "表單預覽" AUTO gui_screenshots/184_gui_formpreview_sams_vb4_v40.png
python3 $S work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE 4 "偽 Basic" AUTO gui_screenshots/185_gui_pseudo_basic_quoteday_vb4_v40.png
python3 $S work_v40/f_blind/samples/vb4unleashed_MCI/extracted/MCI.EXE 4 "偽 Basic" AUTO gui_screenshots/186_gui_pseudo_basic_mci_vb4_v40.png
python3 $S work_v40/f_blind/samples/cica199603d2_vlib250/extracted/VLIBVB.EXE 2 "偽 Basic" AUTO gui_screenshots/187_gui_pseudo_basic_vlibvb_vb2_v40.png
kill $XVFB
echo SHOTS_DONE
