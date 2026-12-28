#!/usr/bin/env python3
"""GUI 截圖（Xvfb）：VB3 偽 Basic 分頁 + VB2 總覽。路徑欄只顯示檔名。"""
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


def select_longest(app):
    best=None
    for mod in app.tree.get_children():
        for item in app.tree.get_children(mod):
            app.tree.selection_set(item); app.on_tree_select()
            txt=app.pseudo_text.get("1.0","end"); n=txt.count("\n")-3*txt.count("partial")
            if best is None or n>best[0]: best=(n,item)
    app.tree.selection_set(best[1]); app.tree.see(best[1]); app.on_tree_select()

tk, _ttk, _fd, _mb = gui._import_tk()
root = tk.Tk()
app = gui.Vb1GuiApp(root)
exe3 = os.path.join(ROOT, "work_v6/samples/vb3/bcryp/BCRYP.EXE")
rt3 = os.path.join(ROOT, "work_v6/runtime/VBRUN300.DLL")
rep3 = gui.decode_file(exe3, rt3)
app.exe_var.set("BCRYP.EXE"); app.runtime_var.set("VBRUN300.DLL")
app._on_decode_done(exe3, rep3); select_longest(app)
for tab_id in app.notebook.tabs():
    if app.notebook.tab(tab_id, "text") == "偽 Basic":
        app.notebook.select(tab_id)
shot(app, os.path.join(ROOT, "gui_screenshots/10_gui_vb3_v8.png"))
exe2 = os.path.join(ROOT, "work_v6/samples/vb2/hangem/HANGEM.EXE")
rt2 = os.path.join(ROOT, "work_v6/runtime/VBRUN200.DLL")
rep2 = gui.decode_file(exe2, rt2)
app.exe_var.set("HANGEM.EXE"); app.runtime_var.set("VBRUN200.DLL")
app._on_decode_done(exe2, rep2); select_longest(app)
for tab_id in app.notebook.tabs():
    if app.notebook.tab(tab_id, "text") == "偽 Basic":
        app.notebook.select(tab_id)
shot(app, os.path.join(ROOT, "gui_screenshots/11_gui_vb2_v8.png"))
root.destroy()
