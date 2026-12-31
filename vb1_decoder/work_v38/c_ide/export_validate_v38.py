#!/usr/bin/env python3
"""v38-C 匯出驗證: 全 298 支以整合版 v37 基底 (+本路風險盤點
patch) 重新匯出 + roundtrip + strict v38 + IDE 風險盤點。
消除 v37 caveat (舊277 strict 基底為 v36 C 路 exports 非整合版
匯出)。樣本只靜態分析。IDE 實開未測。"""
import collections, hashlib, importlib.util, json, os, shutil, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import strict_checker_v38 as strict_checker
RT = {1: "work_v3/orig/vbrun100.dll", 2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}
DEC = None; OUT = None

def plan():
    p = []
    groups = [("work_v24/e_blind", "v24blind19"),
              ("work_v23/e_vb1_blind", "v23blind19"),
              ("work_v25/e_blind", "v25blind21"),
              ("work_v26/e_blind", "v26blind21"),
              ("work_v27/e_blind", "v27blind21"),
              ("work_v28/e_blind", "v28blind21"),
              ("work_v29/e_blind", "v29blind21"),
              ("work_v30/e_blind", "v30blind21"),
              ("work_v31/e_blind", "v31blind21"),
              ("work_v32/e_blind", "v32blind21"),
              ("work_v33/d_blind", "v33blind21"),
              ("work_v34/d_blind", "v34blind21"),
              ("work_v35/e_blind", "v35blind21"),
              ("work_v36/e_blind", "v36blind21")]
    for rel, grp in groups:
        for s in json.load(open(os.path.join(ROOT, rel, "sources.json")))["selected"]:
            p.append((s["name"], s["exe_path"], s["vb_version"], grp))
    sys.path.insert(0, os.path.join(ROOT, "work_v19/b"))
    sys.path.insert(0, os.path.join(ROOT, "work_v21"))
    from collect126 import plan126
    want = {"rodent": "rodent", "HANGEM.EXE": "Hangem",
            "BOGLE.EXE": "Bogle", "CodeBreaker": "CodeBreaker",
            "Nails": "Nails", "WordsearchMania": "WordsearchMania",
            "PIM": "PIM", "CalendarMaster": "CalendarMaster"}
    found = {}
    for item in plan126():
        if item[0] in want:
            found[want[item[0]]] = item
    for n in sorted(want.values()):
        it = found[n]
        p.append((n, it[1], it[2], "v23c8"))
    return p

def init(dec, out):
    global DEC, OUT
    s = importlib.util.spec_from_file_location("dec_mod", dec)
    DEC = importlib.util.module_from_spec(s); s.loader.exec_module(DEC)
    OUT = out

def one(item):
    name, rel, ver, grp = item
    exe = os.path.join(ROOT, rel)
    out = os.path.join(OUT, f"{grp}_{name}")
    row = dict(name=name, group=grp, vb_version=ver, exe_path=rel)
    try:
        if os.path.isdir(out):
            shutil.rmtree(out)
        os.makedirs(out)
        r = DEC.analyze(exe, os.path.join(ROOT, RT[ver]))
        st = DEC.export_project(exe, r, out)
        row["export_stats"] = {k: v for k, v in st.items()
                               if isinstance(v, (int, float, str)) or v is None}
        row["ide_risks"] = st.get("ide_risks") or []
        rt = DEC.parse_exported_project(out)
        row["roundtrip_checks"] = rt["checks"]
        row["roundtrip_errors"] = rt["errors"]
        sc = strict_checker.check_project(out)
        row["strict_checks"] = sc["checks"]
        row["strict_errors"] = sc["errors"]
    except Exception as e:
        import traceback
        row["error"] = repr(e); row["tb"] = traceback.format_exc()[-1500:]
    print(name, grp, ver, row.get("error", ""), flush=True)
    return row

def agg(rows, key):
    tot = collections.Counter(); ok = collections.Counter()
    for r in rows:
        for k, c in (r.get(key) or {}).items():
            tot[k] += c["total"]; ok[k] += c["ok"]
    return {k: {"ok": ok[k], "total": tot[k]} for k in sorted(tot)}

def main():
    p = plan()
    print("plan", len(p), flush=True)
    out = os.path.join(HERE, "exports_v38")
    os.makedirs(out, exist_ok=True)
    with Pool(4, initializer=init,
              initargs=(os.path.join(HERE, "vb1_decoder.py"), out)) as pool:
        rows = pool.map(one, p)
    data = dict(
        meta=dict(decoder_sha256=hashlib.sha256(
            open(os.path.join(HERE, "vb1_decoder.py"), "rb").read()).hexdigest(),
            n=len(rows)),
        rows=rows,
        strict_agg=agg(rows, "strict_checks"),
        roundtrip_agg=agg(rows, "roundtrip_checks"))
    json.dump(data, open(os.path.join(HERE, "export_validate_v38.json"), "w",
                         encoding="utf-8"), ensure_ascii=False, indent=1,
              default=str)
    for name, a in [("strict", data["strict_agg"]),
                    ("roundtrip", data["roundtrip_agg"])]:
        ok = sum(c["ok"] for c in a.values())
        tot = sum(c["total"] for c in a.values())
        print(name, f"{ok}/{tot}", "kinds", len(a), "fails",
              {k: v for k, v in a.items() if v["ok"] < v["total"]})
    es = [r.get("export_stats") or {} for r in rows]
    print("errors", [r["name"] for r in rows if "error" in r],
          "parsed", sum(e.get("parsed_props") or 0 for e in es),
          "named", sum(e.get("exported_named") or 0 for e in es),
          "comment", sum(e.get("exported_comment") or 0 for e in es),
          "lost", sum(e.get("lost_props") or 0 for e in es),
          "pictures", sum(e.get("pictures") or 0 for e in es))
    rk = [x for r in rows for x in r.get("ide_risks") or []]
    print("ide risks", len(rk), dict(collections.Counter(x["kind"] for x in rk)))
    for x in rk:
        if x["kind"] not in ("tabindex_dup", "contextual_name"):
            print(" risk", x)

if __name__ == "__main__":
    main()
