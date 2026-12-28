#!/usr/bin/env python3
"""GUI 截圖（Xvfb）：VB2 總覽 + VB3 表單/Declare 分頁。
路徑欄位以檔名取代完整路徑，避免截圖露本機路徑。"""
import os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
import vb1_gui as gui

def shot(app, path):
    app.root.update_idletasks(); app.root.update()
    time.sleep(0.6); app.root.update()
    subprocess.run(["import", "-window", "root", path], check=True)
    print(path, os.path.getsize(path))

tk, _ttk, _fd, _mb = gui._import_tk()
root = tk.Tk()
app = gui.Vb1GuiApp(root)
# VB2 Ball Climber 總覽
exe = os.path.join(ROOT, "work_v6/samples/vb2/ball-climber/BALLCLIM.EXE")
rt = os.path.join(ROOT, "work_v6/runtime/VBRUN200.DLL")
rep = gui.decode_file(exe, rt)
app.exe_var.set("BALLCLIM.EXE"); app.runtime_var.set("VBRUN200.DLL")
app._on_decode_done(exe, rep)
shot(app, os.path.join(ROOT, "gui_screenshots/08_gui_vb2_v7.png"))
# VB3 Noisy 表單/Declare 分頁
exe3 = os.path.join(ROOT, "work_v6/samples/vb3/noisy-video-poker/NOISY.EXE")
rt3 = os.path.join(ROOT, "work_v6/runtime/VBRUN300.DLL")
rep3 = gui.decode_file(exe3, rt3)
app.exe_var.set("NOISY.EXE"); app.runtime_var.set("VBRUN300.DLL")
app._on_decode_done(exe3, rep3)
for tab_id in app.notebook.tabs():
    if app.notebook.tab(tab_id, "text") == "表單/Declare":
        app.notebook.select(tab_id)
shot(app, os.path.join(ROOT, "gui_screenshots/09_gui_vb3_v7.png"))
root.destroy()
