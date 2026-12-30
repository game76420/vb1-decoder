#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v26 C 截圖（Xvfb，非真機）：指定 pkg + 樣本 + 表單名，繪預覽後
以 scrot 擷取視窗。用法 screenshot_v26.py <pkg> <exe_rel> <rt_rel>
<form_name> <out_png> [open_menu]。樣本只靜態分析不執行。"""
import os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
pkg, exe_rel, rt_rel, form_name, out = sys.argv[1:6]
open_menu = len(sys.argv) > 6 and sys.argv[6] == "open_menu"
sys.path.insert(0, os.path.abspath(pkg))
import vb1_gui as G  # noqa: E402
exe = os.path.join(ROOT, exe_rel)
rep = G.decode_file(exe, os.path.join(ROOT, rt_rel))
forms = G.form_preview_data(rep, exe)
form = next(f for f in forms if f["name"] == form_name)
tk, ttk, _fd, _mb = G._import_tk()
root = tk.Tk()
root.geometry("1180x820")
app = G.Vb1GuiApp(root)
app.exe_path = exe
app.preview_forms = forms
app.preview_current = form
# 切到表單預覽分頁
for i in range(app.notebook.index("end")):
    if app.notebook.tab(i, "text") == "表單預覽":
        app.notebook.select(i)
        break
root.update_idletasks()
root.update()
if open_menu:
    menus = [c for c in form["controls"] if c.get("menu")
             and (c.get("menu_level") or 0) == 0]
    if menus:
        app._preview_menu_open = menus[0]
app._draw_preview()
root.update_idletasks()
root.update()
time.sleep(0.6)
root.update()
from PIL import ImageGrab
ImageGrab.grab().save(out)
print("wrote", out, "form", form_name,
      "controls", len(form["controls"]))
root.destroy()
