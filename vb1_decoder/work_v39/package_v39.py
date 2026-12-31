#!/usr/bin/env python3
"""打包 v30 完整包＋輕量包。完整包以 v21 清單為基底，內容換現版，
移除 v21 繼承的 6 個 .bin runtime dump，加截圖 55-57、
work_v23 研究產出（排除 backup_v22/samples/scratch/__pycache__/
patched/pkg_*/舊程式副本/大檔>2MB/禁檔；e_export 的 exports 與
loose_frm 含樣本衍生二進位 .FRX/.bin.frm，一併排除）。
無 exe/dll/vbx/bin/pkl/pyc/zip、無舊程式副本、無樣本/runtime。"""
import hashlib, os, re, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
with zipfile.ZipFile(os.path.join(ROOT, "vb1-decoder-v38.zip")) as z:
    FILES = list(z.namelist())
FILES = [f for f in FILES if not f.lower().endswith(".bin")]
SHOTS = ['171_gui_formpreview_tidalwav_vb1_v39.png', '172_gui_formpreview_onetouch_vb2_v39.png', '173_gui_formpreview_airport_vb3_v39.png', '174_gui_formpreview_iqan_vb4_v39.png', '175_gui_formpreview_hidden_vb4_v39.png', '176_gui_pseudo_basic_quoteday_vb4_v39.png', '177_gui_pseudo_basic_iqan_vb4_v39.png', '178_gui_pseudo_basic_onetouch_vb2_v39.png', '179_gui_pseudo_basic_airport_vb3_v39.png']
FILES += [f"gui_screenshots/{n}" for n in SHOTS]
EXCLUDE_DIRS = {"__pycache__", "scratch", "samples", "backup_v22", "repo",
                "patched", "exports", "loose_frm", "tools_bin", "test_out",
                "exports_v22base", "exports_v23", "export_test", "verify",
                "loose_frm_before", "loose_frm_after", "pkg_after",
                "personal_src","test_run", "exports_integrated", "pkg_integrated", "upx_old_test", "screenshots", "exports_v31","exports_v33","exports_v35","exports_v36","exports_v37","exports_v38","exports","tmp", "verify"}
EXCLUDE_SUFFIX = (".exe", ".dll", ".vbx", ".bin", ".pkl", ".pyc", ".zip", ".frx")
# 舊程式副本：decoder/gui 本體各種 vXX 命名、*_decoder.py、backup 檔
COPY_RE = re.compile(r"^(pkg_.*|test_v\d+|.*_v\d+copy|_scratch.*|vb1_decoder.*|vb1_gui.*|decoder(_v\d+.*|_copy)?|"
                     r"gui(_v\d+.*|_copy)?|.*_decoder|backup_.*|.*_backup.*)\.py$|"
                     r"^.*_backup\.(json|txt|md)$")
EXCLUDE_NAMES = {"base_records.json", "base_records_full.json",
                 "proc_cache.pkl", "cache.pkl", "backup_v23_decoder.py",
                 "backup_v23_gui.py", "vb1_decoder.py", "vb1_gui.py",
                 "publish_v39.log", "upload_v39.log", "test_decoder.log",
                 "test_samples.log", "test_gui.log", "quant_v39.log","quant_v39.json.jsonl",
                 "backup_v38_decoder.py", "backup_v38_gui.py"}
for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, "work_v39")):
    dirnames[:] = [d for d in dirnames if d not in EXCLUDE_DIRS
                   and not d.startswith(("backup", "pkg_", "exports",
                                         "report_cache", "tools_upx"))
                   and d not in ("out", "refs")]
    for fn in sorted(filenames):
        if fn in EXCLUDE_NAMES or COPY_RE.match(fn) \
                or fn.lower().endswith(EXCLUDE_SUFFIX):
            continue
        full = os.path.join(dirpath, fn)
        if not os.path.isfile(full):
            continue
        if os.path.getsize(full) > 2_000_000:
            print("skip large", os.path.relpath(full, ROOT), os.path.getsize(full))
            continue
        FILES.append(os.path.relpath(full, ROOT))
FILES = sorted(set(FILES))
# v31:完整包超過 GitHub blob API 上限(43.3MB 422),排除歷輪研究目錄內截圖 png
# (gui_screenshots 正式截圖保留),研究報告/量化檔不減。
FILES = [f for f in FILES if not (f.startswith("work_") and f.lower().endswith(".png"))]
# v33:完整包 42.3MB 超 GitHub blob API 上限(302/404),排除舊程式副本
# census_decoder* 與 gui_screenshots 01-54 號舊截圖(本機與 repo
# screenshots/ 仍保留),研究報告/量化檔不減。
import re as _re
FILES = [f for f in FILES if "census_decoder" not in f
         and not _re.match(r"gui_screenshots/(0\d|[1-8]\d|9\d|1[0-3]\d|140)_", f)
         and not f.endswith("existing_inventory.json")]
FILES = [f for f in FILES if not _re.match(r"gui_screenshots/(9\d|1[0-6]\d|170)_", f)]
# v39:排除 gui_screenshots 93-170 號舊截圖
# (本機與 repo screenshots/ 仍保留),研究報告/量化檔不減。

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

pack(os.path.join(ROOT, "vb1-decoder-v39.zip"), FILES)
light = ["vb1_decoder.py", "vb1_gui.py", "啟動GUI.bat", "先看我.txt",
         "README.md", "GUI_README.md", "LICENSE"]
for f in light:
    if f == "LICENSE":
        continue
    t = open(os.path.join(ROOT, f), encoding="utf-8", errors="replace").read()
    assert "v39" in t, f
pack(os.path.join(ROOT, "vb1-decoder-v39-輕量.zip"), sorted(light))

# 個人整合包（只本地，含 runtime 四支 dll 含 VB40016，不上傳公開包/GitHub）
import shutil
psrc = os.path.join(HERE, "personal_src")
assert os.path.isdir(os.path.join(psrc, "runtime")), psrc
personal = []
for dirpath, dirnames, filenames in os.walk(psrc):
    for fn in sorted(filenames):
        personal.append(os.path.relpath(os.path.join(dirpath, fn), psrc))
def pack_personal(out):
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for rel in sorted(personal):
            z.write(os.path.join(psrc, rel), rel)
    data = open(out, "rb").read()
    print(out, len(data), hashlib.sha256(data).hexdigest(), f"{len(personal)} files")
pack_personal(os.path.join(ROOT, "vb1-decoder-v39-個人整合包.zip"))
