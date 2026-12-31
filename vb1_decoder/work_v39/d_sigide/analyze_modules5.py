#!/usr/bin/env python3
"""v39-D: 表單/模組同名 5 專案模組結構盤點 (靜態分析, 不執行樣本)。
查: modules 名稱/is_form/rcdata_id/segment/procs/事件綁定, forms rcdata_id/name。
假設: 同名多 segment = 同一邏輯模組被編譯器拆段 (form code 跨段),
匯出應併入 FRM 而非另開 BAS。"""
import importlib.util, json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
s = importlib.util.spec_from_file_location("dec", os.path.join(os.path.dirname(os.path.abspath(__file__)), "backup_v38_decoder.py"))
D = importlib.util.module_from_spec(s); s.loader.exec_module(D)
RT = {2: "work_v6/runtime/VBRUN200.DLL", 3: "work_v6/runtime/VBRUN300.DLL"}
SAMPLES = [
    ("3DXWord124", "work_v25/e_blind/samples/G630_3DXWD124/extracted/3DXWD.EXE", 3),
    ("RUMMY500", "work_v27/e_blind/samples/win31_festival_RUMMY500/extracted/RUMMY500.EXE", 3),
    ("davedude", "work_v28/e_blind/samples/win3_dave_dude_in_the_holiday_story_95/extracted/davedude.exe", 2),
    ("TAROPRO", "work_v30/e_blind/samples/win3_TARO521S/extracted/TAROPRO.EXE", 3),
    ("WEBMANIA", "work_v34/d_blind/samples/WMNIA15A_ZIP/extracted/WEBMANIA.EXE", 3),
]
out = {}
_want = sys.argv[1:] or None
for name, rel, ver in SAMPLES:
    if _want and name not in _want:
        continue
    r = D.analyze(os.path.join(ROOT, rel), os.path.join(ROOT, RT[ver]))
    mods = []
    for i, m in enumerate(r.get("modules", [])):
        ev = [p.get("name") for p in m.get("procs", []) if p.get("event")]
        mods.append(dict(idx=i, segment=m.get("segment"), name=m.get("name"),
                         is_form=m.get("is_form"), rcdata_id=m.get("rcdata_id"),
                         procs=len(m.get("procs", [])), events=len(ev),
                         event_names=ev[:8],
                         keys=sorted(k for k in m.keys()
                                     if not isinstance(m.get(k), (list, dict)))))
    forms = []
    # forms 可能在 report["forms"] 或經 _exp_collect_forms
    try:
        fl = D._exp_collect_forms(os.path.join(ROOT, rel), r)
    except Exception as e:
        fl = []
        print(name, "collect_forms error", repr(e))
    for f in fl:
        forms.append(dict(name=f.get("name"), rcdata_id=f.get("rcdata_id"),
                          source=f.get("source"),
                          controls=len(f.get("controls") or [])))
    out[name] = dict(modules=mods, forms=forms,
                     project_files=(r.get("project") or {}).get("files"))
    print("==", name)
    for m in mods:
        print("  mod", m["idx"], "seg", m["segment"], "name", m["name"],
              "is_form", m["is_form"], "rcdata", m["rcdata_id"],
              "procs", m["procs"], "events", m["events"], m["event_names"][:4])
    for f in forms:
        print("  form", f)
    print("  project_files", out[name]["project_files"])
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "modules5.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1, default=str)
print("written modules5.json")
