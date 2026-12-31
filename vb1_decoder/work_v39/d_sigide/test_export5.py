#!/usr/bin/env python3
"""v39-D 同名模組合併驗證: 5 專案匯出 + strict v38 + roundtrip。"""
import importlib.util, json, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v38", "c_ide"))
import strict_checker_v38 as strict_checker
def load(p, name):
    s = importlib.util.spec_from_file_location(name, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
RT = {2: "work_v6/runtime/VBRUN200.DLL", 3: "work_v6/runtime/VBRUN300.DLL"}
SAMPLES = [
    ("3DXWord124", "work_v25/e_blind/samples/G630_3DXWD124/extracted/3DXWD.EXE", 3),
    ("RUMMY500", "work_v27/e_blind/samples/win31_festival_RUMMY500/extracted/RUMMY500.EXE", 3),
    ("davedude", "work_v28/e_blind/samples/win3_dave_dude_in_the_holiday_story_95/extracted/davedude.exe", 2),
    ("TAROPRO", "work_v30/e_blind/samples/win3_TARO521S/extracted/TAROPRO.EXE", 3),
    ("WEBMANIA", "work_v34/d_blind/samples/WMNIA15A_ZIP/extracted/WEBMANIA.EXE", 3),
]
dec_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "vb1_decoder.py")
tag = sys.argv[2] if len(sys.argv) > 2 else "after"
D = load(dec_path, "dec")
out = {}
for name, rel, ver in SAMPLES:
    exe = os.path.join(ROOT, rel)
    r = D.analyze(exe, os.path.join(ROOT, RT[ver]))
    outdir = os.path.join(HERE, f"exports5_{tag}", name)
    if os.path.isdir(outdir):
        shutil.rmtree(outdir)
    os.makedirs(outdir)
    st = D.export_project(exe, r, outdir)
    sc = strict_checker.check_project(outdir)
    rt = D.parse_exported_project(outdir)
    def agg(checks):
        return (sum(c["ok"] for c in checks.values()),
                sum(c["total"] for c in checks.values()),
                {k: v for k, v in checks.items() if v["ok"] < v["total"]})
    so, stot, sfail = agg(sc["checks"])
    ro, rtot, rfail = agg(rt["checks"])
    out[name] = dict(files=sorted(os.listdir(outdir)),
                     form_files=st.get("form_files"),
                     bas_files=st.get("bas_files"),
                     ide_risks=st.get("ide_risks"),
                     strict=[so, stot], strict_errors=sc["errors"],
                     roundtrip=[ro, rtot], roundtrip_errors=rt["errors"],
                     procs=st.get("procs"), procs_exported=st.get("procs_exported"))
    print(name, "strict", so, "/", stot, "errors", sc["errors"],
          "roundtrip", ro, "/", rtot, "errors", rt["errors"][:3],
          "risks", [(x["kind"], x["file"]) for x in st.get("ide_risks") or []],
          "merged", [(f["file"], f.get("merged_segments"))
                     for f in st.get("form_files") or []
                     if f.get("merged_segments")],
          "bas", [b["file"] for b in st.get("bas_files") or []],
          flush=True)
json.dump(out, open(os.path.join(HERE, f"exports5_{tag}.json"), "w",
                    encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
print("written", f"exports5_{tag}.json")
