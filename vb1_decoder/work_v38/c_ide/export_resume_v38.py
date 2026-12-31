#!/usr/bin/env python3
"""v38-C 匯出驗證續跑: runtime restart 中斷 export_validate_v38
(187/298 已匯出)。已匯出者載入 export_stats.json (含 ide_risks),
未匯出者全流程; strict v38 + roundtrip 全 298 重算。"""
import collections, hashlib, importlib.util, json, os, shutil, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import strict_checker_v38 as strict_checker
from export_validate_v38 import plan, agg, RT
DEC = None; OUT = None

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
        stats_path = os.path.join(out, "export_stats.json")
        proj = [f for f in os.listdir(out)
                if f.lower().endswith((".mak", ".vbp"))] \
            if os.path.isdir(out) else []
        if os.path.isfile(stats_path) and proj:
            st = json.load(open(stats_path, encoding="utf-8"))
            row["resumed"] = True
        else:
            if os.path.isdir(out):
                shutil.rmtree(out)
            os.makedirs(out)
            r = DEC.analyze(exe, os.path.join(ROOT, RT[ver]))
            st = DEC.export_project(exe, r, out)
            row["resumed"] = False
        row["export_stats"] = {k: v for k, v in st.items()
                               if isinstance(v, (int, float, str))
                               or v is None}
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
    print(name, grp, ver, "resumed" if row.get("resumed") else "fresh",
          row.get("error", ""), flush=True)
    return row

def main():
    p = plan()
    print("plan", len(p), flush=True)
    out = os.path.join(HERE, "exports_v38")
    with Pool(4, initializer=init,
              initargs=(os.path.join(HERE, "vb1_decoder.py"), out)) as pool:
        rows = pool.map(one, p)
    data = dict(
        meta=dict(decoder_sha256=hashlib.sha256(
            open(os.path.join(HERE, "vb1_decoder.py"), "rb").read()
        ).hexdigest(), n=len(rows),
            resumed=sum(1 for r in rows if r.get("resumed"))),
        rows=rows,
        strict_agg=agg(rows, "strict_checks"),
        roundtrip_agg=agg(rows, "roundtrip_checks"))
    json.dump(data, open(os.path.join(HERE, "export_validate_v38.json"),
                         "w", encoding="utf-8"),
              ensure_ascii=False, indent=1, default=str)
    for name, a in [("strict", data["strict_agg"]),
                    ("roundtrip", data["roundtrip_agg"])]:
        ok = sum(c["ok"] for c in a.values())
        tot = sum(c["total"] for c in a.values())
        print(name, f"{ok}/{tot}", "kinds", len(a), "fails",
              {k: v for k, v in a.items() if v["ok"] < v["total"]})
    es = [r.get("export_stats") or {} for r in rows]
    print("errors", [r["name"] for r in rows if "error" in r],
          "resumed", data["meta"]["resumed"],
          "parsed", sum(e.get("parsed_props") or 0 for e in es),
          "named", sum(e.get("exported_named") or 0 for e in es),
          "comment", sum(e.get("exported_comment") or 0 for e in es),
          "lost", sum(e.get("lost_props") or 0 for e in es),
          "pictures", sum(e.get("pictures") or 0 for e in es))
    rk = [x for r in rows for x in r.get("ide_risks") or []]
    print("ide risks", len(rk),
          dict(collections.Counter(x["kind"] for x in rk)))

if __name__ == "__main__":
    main()
