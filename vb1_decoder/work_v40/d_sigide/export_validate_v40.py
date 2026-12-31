#!/usr/bin/env python3
"""v40-D 匯出覆蓋擴大: v39 298 支 (至 v36 盲測) 之外新增
v37/v38/v39 盲測 VB1-3 共 57 支, 同 strict v38 checker 口徑
重新匯出+roundtrip+strict+IDE 風險盤點。298 支本輪未重跑
(解碼器本輪僅簽名推定層變更, 匯出路徑未動; 合併總數明標
兩批)。樣本只靜態分析。IDE 實開未測。"""
import collections, hashlib, importlib.util, json, os, shutil, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v38", "c_ide"))
import strict_checker_v38 as strict_checker
RT = {1: "work_v3/orig/vbrun100.dll", 2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}
DEC = None; OUT = None

def plan():
    p = []
    for rel, grp in [("work_v37/e_blind", "v37blind21"),
                     ("work_v38/e_blind", "v38blind21"),
                     ("work_v39/f_blind", "v39blind15")]:
        for s in json.load(open(os.path.join(
                ROOT, rel, "sources.json")))["selected"]:
            if s["vb_version"] <= 3:
                p.append((s["name"], s["exe_path"],
                          s["vb_version"], grp))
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
        row["export_stats"] = {
            k: v for k, v in st.items()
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
    out = os.path.join(HERE, "exports_v40_new57")
    os.makedirs(out, exist_ok=True)
    with Pool(2, initializer=init,
              initargs=(os.path.join(HERE, "vb1_decoder.py"),
                        out)) as pool:
        rows = pool.map(one, p)
    data = dict(
        meta=dict(decoder_sha256=hashlib.sha256(open(
            os.path.join(HERE, "vb1_decoder.py"), "rb").read()
        ).hexdigest(), n=len(rows)),
        rows=rows,
        strict_agg=agg(rows, "strict_checks"),
        roundtrip_agg=agg(rows, "roundtrip_checks"))
    json.dump(data, open(os.path.join(
        HERE, "export_validate_v40_new57.json"), "w",
        encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    for name, a in [("strict", data["strict_agg"]),
                    ("roundtrip", data["roundtrip_agg"])]:
        ok = sum(c["ok"] for c in a.values())
        tot = sum(c["total"] for c in a.values())
        print(name, f"{ok}/{tot}", "kinds", len(a), "fails",
              {k: v for k, v in a.items() if v["ok"] < v["total"]})
    print("errors", [r["name"] for r in rows if "error" in r])
    rk = [x for r in rows for x in r.get("ide_risks") or []]
    print("ide risks", len(rk),
          dict(collections.Counter(x["kind"] for x in rk)))
    for r in rows:
        if r.get("strict_errors"):
            print(" strict_errors", r["group"], r["name"],
                  r["strict_errors"][:5])

if __name__ == "__main__":
    main()
