#!/usr/bin/env python3
"""打包 v22 完整包＋輕量包。完整包以 v21 清單為基底，內容換現版，
移除 v21 繼承的 6 個 .bin runtime dump，加截圖 55-57、
work_v22 研究產出（排除 backup_v21/samples/scratch/__pycache__/
patched/pkg_*/舊程式副本/大檔>2MB/禁檔；e_export 的 exports 與
loose_frm 含樣本衍生二進位 .FRX/.bin.frm，一併排除）。
無 exe/dll/vbx/bin/pkl/pyc/zip、無舊程式副本、無樣本/runtime。"""
import hashlib, os, re, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
with zipfile.ZipFile(os.path.join(ROOT, "vb1-decoder-v21.zip")) as z:
    FILES = list(z.namelist())
removed = [f for f in FILES if f.lower().endswith(".bin")]
assert len(removed) == 6, removed
print("removed .bin:", removed)
FILES = [f for f in FILES if not f.lower().endswith(".bin")]
FILES += [f"gui_screenshots/{n}" for n in (
    "55_gui_formpreview_biobase_v22.png",
    "56_gui_formpreview_qdialer_v22.png",
    "57_gui_formpreview_hebrew_v22.png")]
EXCLUDE_DIRS = {"__pycache__", "scratch", "samples", "backup_v21", "repo",
                "patched", "exports", "loose_frm"}
EXCLUDE_SUFFIX = (".exe", ".dll", ".vbx", ".bin", ".pkl", ".pyc", ".zip", ".frx")
# 舊程式副本：decoder/gui 本體各種 vXX 命名、*_decoder.py、backup 檔
COPY_RE = re.compile(r"^(_scratch.*|vb1_decoder.*|vb1_gui.*|decoder(_v\d+.*|_copy)?|"
                     r"gui(_v\d+.*|_copy)?|.*_decoder|backup_.*|.*_backup.*)\.py$|"
                     r"^.*_backup\.(json|txt|md)$")
EXCLUDE_NAMES = {"base_records.json", "base_records_full.json",
                 "proc_cache.pkl", "cache.pkl",
                 "publish_v22.log", "upload_v22.log"}
for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, "work_v22")):
    dirnames[:] = [d for d in dirnames if d not in EXCLUDE_DIRS
                   and not d.startswith("backup") and not d.startswith("pkg_")]
    for fn in sorted(filenames):
        if fn in EXCLUDE_NAMES or COPY_RE.match(fn) \
                or fn.lower().endswith(EXCLUDE_SUFFIX):
            continue
        full = os.path.join(dirpath, fn)
        if os.path.getsize(full) > 2_000_000:
            print("skip large", os.path.relpath(full, ROOT), os.path.getsize(full))
            continue
        FILES.append(os.path.relpath(full, ROOT))
FILES = sorted(set(FILES))

def pack(out, files):
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for rel in files:
            path = os.path.join(ROOT, rel)
            assert os.path.isfile(path), rel
            assert not rel.lower().endswith(EXCLUDE_SUFFIX), rel
            z.write(path, rel)
    data = open(out, "rb").read()
    print(out, len(data), hashlib.sha256(data).hexdigest(), f"{len(files)} files")
    with zipfile.ZipFile(out) as z:
        names = z.namelist()
        bad = [n for n in names if n.lower().endswith(EXCLUDE_SUFFIX)]
        assert not bad, bad
        copies = [n for n in names if os.path.basename(n) in ("vb1_gui.py", "vb1_decoder.py")]
        assert copies == ["vb1_decoder.py", "vb1_gui.py"], copies
        assert "LICENSE" in names
    return len(data), hashlib.sha256(data).hexdigest()

pack(os.path.join(ROOT, "vb1-decoder-v22.zip"), FILES)
light = ["vb1_decoder.py", "vb1_gui.py", "啟動GUI.bat", "先看我.txt",
         "README.md", "GUI_README.md", "LICENSE"]
for f in light:
    if f == "LICENSE":
        continue
    t = open(os.path.join(ROOT, f), encoding="utf-8", errors="replace").read()
    assert "v22" in t, f
pack(os.path.join(ROOT, "vb1-decoder-v22-輕量.zip"), sorted(light))
