@echo off
chcp 65001 >nul
cd /d "%~dp0"
title VB1-VB4 16-bit 萬用解碼器 v41（第四十一輪）
where py >nul 2>nul && (py -3 vb1_gui.py %* & goto :eof)
where python >nul 2>nul && (python vb1_gui.py %* & goto :eof)
echo 找不到 Python，請先安裝 Python 3 並勾選 tcl/tk。
pause
