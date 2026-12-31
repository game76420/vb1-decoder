#!/usr/bin/env python3
"""v40-D 新增 57 支中 GLVIDEO TabIndex dup 3 檔原版值證明
(同 tabindex_proof_v40 法, 匯出目錄 exports_v40_new57)。"""
import collections, importlib.util, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
s = importlib.util.spec_from_file_location(
    "dec", os.path.join(HERE, "vb1_decoder.py"))
D = importlib.util.module_from_spec(s); s.loader.exec_module(D)
ex = json.load(open(os.path.join(
    HERE, "export_validate_v40_new57.json")))
row = [r for r in ex["rows"] if r["name"] == "GLVIDEO"][0]
print(row["group"], row["exe_path"], row["vb_version"],
      row["strict_errors"])
RT = {1: "work_v3/orig/vbrun100.dll",
      2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}
exe = os.path.join(ROOT, row["exe_path"])
r = D.analyze(exe, os.path.join(ROOT, RT[row["vb_version"]]))
forms = D._exp_collect_forms(exe, r)

def tab_slot(cls, ver):
    names = (D._EXP_PROP_NAMES.get(ver) or {}).get(cls) or ()
    if "TabIndex" in names:
        return names.index("TabIndex")
    names = D._EXP_VBX_PROP_NAMES.get(cls) or ()
    if "TabIndex" in names:
        return names.index("TabIndex")
    return None

out = []
for fname in ("Form1.FRM", "Form2.FRM", "Form3.FRM"):
    path = os.path.join(HERE, "exports_v40_new57",
                        f"{row['group']}_GLVIDEO", fname)
    txt = open(path, "rb").read().decode("latin1")
    frm_tabs = collections.Counter(
        int(x) for x in re.findall(r"TabIndex\s*=\s*(-?\d+)", txt))
    best = None
    for f in forms:
        tabs = collections.Counter()
        for c in f.get("controls") or []:
            slot = tab_slot(c.get("class_name"), row["vb_version"])
            if slot is None:
                continue
            props = (c.get("appearance") or {}).get("props") or {}
            v = props.get(str(slot))
            if isinstance(v, int):
                tabs[v] += 1
        score = sum((tabs & frm_tabs).values())
        stem = os.path.splitext(fname)[0].lower()
        fn = (f.get("name") or "").lower()
        if fn.startswith(stem) or stem.startswith(fn[:8]):
            score += 1000
        if best is None or score > best[0]:
            best = (score, f.get("name"), tabs)
    print(fname, "form", best[1], "equal", best[2] == frm_tabs,
          "dup", {k: v for k, v in frm_tabs.items() if v > 1},
          "" if best[2] == frm_tabs else
          f"frm={dict(frm_tabs)} bin={dict(best[2])}")
    out.append(dict(file=fname, form=best[1],
                    equal=best[2] == frm_tabs,
                    frm_tabs=dict(frm_tabs),
                    bin_tabs=dict(best[2])))
json.dump(out, open(os.path.join(HERE, "tabindex_glvideo_v40.json"),
                    "w", encoding="utf-8"),
          ensure_ascii=False, indent=1, default=str)
