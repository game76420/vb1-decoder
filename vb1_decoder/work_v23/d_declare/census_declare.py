#!/usr/bin/env python3
"""Declare 普查：147 支語料，VB1 結構化記錄 / VB23 池+ext 描述子/呼叫點。
只靜態分析。用法 census_declare.py <decoder> <out.json>"""
import collections, importlib.util, json, os, struct, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v22"))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v21"))
from collect147 import plan147
import collect as C

def load(p):
    s = importlib.util.spec_from_file_location("dec", p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

def main():
    D = load(os.path.abspath(sys.argv[1])); out = sys.argv[2]
    rows = []
    for name, rel, ver, grp in plan147():
        exe = os.path.join(ROOT, rel); rt = os.path.join(ROOT, C.RT[ver])
        try:
            r = D.analyze(exe, rt)
        except Exception as e:
            rows.append(dict(name=name, ver=ver, group=grp, error=repr(e))); continue
        row = dict(name=name, rel=rel, ver=ver, group=grp)
        if ver == 1:
            decls = []
            for m in r.get("modules", []):
                decls += m.get("declares") or []
            row["declares"] = decls
        else:
            row["declares"] = r.get("declares") or []
            row["ext_descriptors"] = r.get("ext_descriptors") or []
            row["declare_pool"] = r.get("declare_pool")
        row["totals"] = {k: v for k, v in (r.get("totals") or {}).items()
                         if isinstance(v, (int, float, str))}
        rows.append(row)
        print(ver, name, "decl", len(row["declares"]),
              "ext", len(row.get("ext_descriptors") or []), flush=True)
    json.dump(rows, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    # summary
    for ver in (1, 2, 3):
        ss = [x for x in rows if x["ver"] == ver and "error" not in x]
        nd = sum(len(x["declares"]) for x in ss)
        print(f"VB{ver}: samples={len(ss)} declares={nd} ext={sum(len(x.get('ext_descriptors') or []) for x in ss)}")
if __name__ == "__main__":
    main()
