#!/usr/bin/env python3
"""打包 v21 完整包＋輕量包。完整包以 v19 清單為基底，內容換現版，
加截圖 49-54、work_v20 四路報告（排除 samples/副本/pkl）、
work_v21 整合產出（排除 backup_v19/repo）、LICENSE。
無 exe/dll/vbx/pkl/pyc、無舊程式副本、無樣本/runtime。"""
import hashlib, os, zipfile
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
with zipfile.ZipFile(os.path.join(ROOT,"vb1-decoder-v19.zip")) as z:
    FILES=list(z.namelist())
FILES+=["LICENSE"]+[f"gui_screenshots/{n}" for n in (
    "49_gui_formpreview_vb1_v21.png","50_gui_formpreview_vb2_v21.png",
    "51_gui_formpreview_fontmonster_v21.png","52_gui_pseudo_basic_v21.png",
    "53_gui_formpreview_hebrew_vbx_v21.png","54_gui_formpreview_wincraps_about_v21.png")]
EXCLUDE_DIRS={"__pycache__","scratch","samples","backup_v19","repo","pkg_v19","pkg_v20","patched"}
EXCLUDE_SUFFIX=(".exe",".dll",".vbx",".bin",".pkl",".pyc",".zip")
EXCLUDE_NAMES={"vb1_gui.py","vb1_decoder.py","decoder_v19_copy.py","decoder_v20.py",
               "gui_v19_copy.py","gui_v20.py","vb1_decoder_v20a.py","decoder_patched_v20.py",
               "base_records.json","base_records_full.json","proc_cache.pkl","cache.pkl"}
for work in ("work_v20","work_v21"):
    for dirpath,dirnames,filenames in os.walk(os.path.join(ROOT,work)):
        dirnames[:]=[d for d in dirnames if d not in EXCLUDE_DIRS and not d.startswith("backup")]
        for fn in sorted(filenames):
            if fn in EXCLUDE_NAMES or fn.endswith("_decoder.py") or fn.lower().endswith(EXCLUDE_SUFFIX) or fn.startswith("backup_"):
                continue
            full=os.path.join(dirpath,fn)
            if os.path.getsize(full)>2_000_000:
                print("skip large",os.path.relpath(full,ROOT),os.path.getsize(full)); continue
            FILES.append(os.path.relpath(full,ROOT))
FILES=sorted(set(FILES))
def pack(out,files):
    with zipfile.ZipFile(out,"w",zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for rel in files:
            path=os.path.join(ROOT,rel)
            assert os.path.isfile(path),rel
            assert not rel.lower().endswith((".exe",".dll",".vbx",".pkl",".pyc")),rel
            z.write(path,rel)
    data=open(out,"rb").read()
    print(out,len(data),hashlib.sha256(data).hexdigest(),f"{len(files)} files")
    with zipfile.ZipFile(out) as z:
        names=z.namelist()
        bad=[n for n in names if n.lower().endswith((".exe",".dll",".vbx",".pkl",".pyc"))]
        assert not bad,bad
        copies=[n for n in names if os.path.basename(n) in ("vb1_gui.py","vb1_decoder.py")]
        assert copies==["vb1_decoder.py","vb1_gui.py"],copies
        assert "LICENSE" in names
    return len(data),hashlib.sha256(data).hexdigest()
pack(os.path.join(ROOT,"vb1-decoder-v21.zip"),FILES)
light=["vb1_decoder.py","vb1_gui.py","啟動GUI.bat","先看我.txt","README.md","GUI_README.md","LICENSE"]
for f in light:
    t=open(os.path.join(ROOT,f),encoding="utf-8",errors="replace").read() if f.endswith((".py",".bat",".txt")) else ""
    if f in ("vb1_gui.py","啟動GUI.bat","先看我.txt"): assert "v21" in t,f
pack(os.path.join(ROOT,"vb1-decoder-v21-輕量.zip"),sorted(light))
