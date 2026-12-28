#!/usr/bin/env python3
"""GUI 截圖 v9（Xvfb）：VB3 BCRYP / VB2 Hangem 偽 Basic 分頁，
顯示結構化 If/Else 縮排。路徑欄只顯示檔名。樣本只靜態分析不執行。"""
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

def select_structured(app):
    """挑前段即有結構化 If/End If 且含 Else 的程序；捲到 Else 附近。"""
    best = None
    for mod in app.tree.get_children():
        for item in app.tree.get_children(mod):
            app.tree.selection_set(item); app.on_tree_select()
            txt = app.pseudo_text.get("1.0", "end")
            head = "\n".join(txt.splitlines()[:45])
            score = (head.count("End If") * 3 + head.count("If (")
                     + head.count("Else") * 10)
            if best is None or score > best[0]:
                best = (score, item)
    app.tree.selection_set(best[1]); app.tree.see(best[1])
    app.on_tree_select()
    txt = app.pseudo_text.get("1.0", "end")
    lines = txt.splitlines()
    # 捲到第一個 Else 前 8 行，讓 If/Else/End If 與縮排同時可見；
    # 若 Else 太後面（>60 行）則留在開頭（巢狀 If 已可見）。
    for i, ln in enumerate(lines):
        if ln.strip() in ("Else",) or ln.strip().startswith("ElseIf"):
            if 10 < i <= 60:
                app.pseudo_text.yview(max(i - 8, 0))
            break
    print("selected score", best[0], "lines", len(lines),
          "EndIf", txt.count("End If"), "Else", txt.count("Else"))

tk, _ttk, _fd, _mb = gui._import_tk()
root = tk.Tk()
app = gui.Vb1GuiApp(root)
for exe_rel, rt_rel, exe_name, rt_name, out in [
    ("work_v6/samples/vb3/bcryp/BCRYP.EXE", "work_v6/runtime/VBRUN300.DLL",
     "BCRYP.EXE", "VBRUN300.DLL", "gui_screenshots/12_gui_vb3_v9.png"),
    ("work_v6/samples/vb2/hangem/HANGEM.EXE", "work_v6/runtime/VBRUN200.DLL",
     "HANGEM.EXE", "VBRUN200.DLL", "gui_screenshots/13_gui_vb2_v9.png"),
]:
    exe = os.path.join(ROOT, exe_rel); rt = os.path.join(ROOT, rt_rel)
    rep = gui.decode_file(exe, rt)
    app.exe_var.set(exe_name); app.runtime_var.set(rt_name)
    app._on_decode_done(exe, rep); select_structured(app)
    for tab_id in app.notebook.tabs():
        if app.notebook.tab(tab_id, "text") == "偽 Basic":
            app.notebook.select(tab_id)
    shot(app, os.path.join(ROOT, out))
root.destroy()
