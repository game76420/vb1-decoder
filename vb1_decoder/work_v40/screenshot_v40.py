#!/usr/bin/env python3
"""v21 截圖（Xvfb）：screenshot_v21.py <exe_rel> <ver> <tab> <form> <out>
tab=表單預覽/偽 Basic；form 表單名（偽 Basic 時忽略）。樣本只靜態分析。"""
import os, subprocess, sys, time
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..'))
exe_rel,ver,tab,form,out=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4],os.path.abspath(sys.argv[5])
sys.path.insert(0,ROOT)
import vb1_gui as gui
RT={1:"work_v3/orig/vbrun100.dll",2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL",4:"work_v38/f_vb4/samples/XASTRO/extracted/VB40016.DLL"}
EXE=os.path.join(ROOT,exe_rel); rt=os.path.join(ROOT,RT[ver])
tk,_ttk,_fd,_mb=gui._import_tk()
root=tk.Tk(); root.geometry("1380x860")
app=gui.Vb1GuiApp(root)
print("title:",root.title())
rep=gui.decode_file(EXE,rt)
app.exe_var.set(os.path.basename(EXE)); app.runtime_var.set(os.path.basename(rt))
app._on_decode_done(EXE,rep)
for tab_id in app.notebook.tabs():
    if app.notebook.tab(tab_id,"text")==tab: app.notebook.select(tab_id)
if tab=="偽 Basic":
    # 選一個偽 Basic 行數多的程序顯示
    best=None
    for mi,m in enumerate(rep["modules"]):
        for pi,(k,lines) in enumerate(m["pseudo_basic"].items()):
            if best is None or len(lines)>best[0]: best=(len(lines),mi,pi,k)
    parents=app.tree.get_children()
    child=app.tree.get_children(parents[best[1]])[best[2]]
    app.tree.selection_set(child); app.tree.see(child); app.on_tree_select()
    print("pseudo proc",best)
if tab=="表單預覽":
    if form=="AUTO":
        idx=max(range(len(app.preview_forms)),key=lambda i:len(app.preview_forms[i].get("controls") or []))
        print("auto form",app.preview_forms[idx]["name"])
    else:
        idx=next(i for i,f in enumerate(app.preview_forms) if f["name"]==form)
    app.preview_list.selection_clear(0,"end"); app.preview_list.selection_set(idx); app.preview_list.see(idx)
    app._on_preview_select()
app.root.update_idletasks(); app.root.update(); time.sleep(0.6); app.root.update()
display=os.environ.get("DISPLAY",":99")
size=f"{app.root.winfo_screenwidth()}x{app.root.winfo_screenheight()}"
subprocess.run(["ffmpeg","-y","-loglevel","error","-f","x11grab","-video_size",size,"-i",display,"-frames:v","1",out],check=True)
print(out,os.path.getsize(out))
root.destroy()
