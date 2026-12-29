#!/usr/bin/env python3
"""v22 B 截圖（Xvfb）：screenshot_v22.py <pkg_dir> <exe_rel> <ver> <form> <out>
樣本只靜態分析不執行。"""
import os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
pkg, exe_rel, ver, form, out = (sys.argv[1], sys.argv[2], int(sys.argv[3]),
                                sys.argv[4], os.path.abspath(sys.argv[5]))
sys.path.insert(0, os.path.abspath(pkg))
import vb1_gui as gui
RT = {1: "work_v3/orig/vbrun100.dll", 2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}
EXE = os.path.join(ROOT, exe_rel); rt = os.path.join(ROOT, RT[ver])
tk, _ttk, _fd, _mb = gui._import_tk()
root = tk.Tk(); root.geometry("1380x860")
app = gui.Vb1GuiApp(root)
print("title:", root.title())
rep = gui.decode_file(EXE, rt)
app.exe_var.set(os.path.basename(EXE)); app.runtime_var.set(os.path.basename(rt))
app._on_decode_done(EXE, rep)
for tab_id in app.notebook.tabs():
    if app.notebook.tab(tab_id, "text") == "表單預覽":
        app.notebook.select(tab_id)
idx = next(i for i, f in enumerate(app.preview_forms) if f["name"] == form)
app.preview_list.selection_clear(0, "end")
app.preview_list.selection_set(idx); app.preview_list.see(idx)
app._on_preview_select()
app.root.update_idletasks(); app.root.update(); time.sleep(0.6); app.root.update()
display = os.environ.get("DISPLAY", ":99")
size = f"{app.root.winfo_screenwidth()}x{app.root.winfo_screenheight()}"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "x11grab",
                "-video_size", size, "-i", display, "-frames:v", "1", out],
               check=True)
print(out, os.path.getsize(out))
root.destroy()
