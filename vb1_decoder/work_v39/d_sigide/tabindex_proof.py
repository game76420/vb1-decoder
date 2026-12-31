#!/usr/bin/env python3
"""v39-D TabIndex 重複原版值證明: strict 失敗 22 檔,
匯出 FRM TabIndex 多重集 vs analyze 表單控制項 props TabIndex 多重集。
一致 = 匯出值即二進位解析值, 非匯出生成/改值 (IDE 容忍度仍未測)。"""
import collections, importlib.util, json, os, re, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
RT = {1: "work_v3/orig/vbrun100.dll", 2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}
DEC = None
def load(p):
    s = importlib.util.spec_from_file_location("dec_mod", p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def init(dec):
    global DEC; DEC = load(dec)
def one(row):
    name, grp, rel, ver, files = row
    exe = os.path.join(ROOT, rel)
    try:
        r = DEC.analyze(exe, os.path.join(ROOT, RT[ver]))
        forms = DEC._exp_collect_forms(exe, r)
    except Exception as e:
        return dict(name=name, error=repr(e))
    out = []
    for fname in files:
        path = os.path.join(ROOT, "work_v38/c_ide/exports_v38",
                            f"{grp}_{name}", fname)
        txt = open(path, "rb").read().decode("latin1")
        frm_tabs = collections.Counter(
            int(x) for x in re.findall(r"TabIndex\s*=\s*(-?\d+)", txt))
        # 對應表單: 檔名 stem 與表單名近似 (8.3 截斷) 或控制項數/TabIndex 集比對
        best = None
        for f in forms:
            tabs = collections.Counter()
            for c in f.get("controls") or []:
                # appearance.props 為原始 prop id->值; TabIndex 槽位
                # 依 runtime 類別 propmap (_EXP_PROP_NAMES)
                names = (DEC._EXP_PROP_NAMES.get(ver) or {}).get(
                    c.get("class_name")) or ()
                if "TabIndex" not in names:
                    continue
                props = (c.get("appearance") or {}).get("props") or {}
                v = props.get(str(names.index("TabIndex")))
                if isinstance(v, int):
                    tabs[v] += 1
            score = sum((tabs & frm_tabs).values())
            stem = os.path.splitext(fname)[0].lower()
            fn = (f.get("name") or "").lower()
            if fn.startswith(stem) or stem.startswith(fn[:8]):
                score += 1000
            if best is None or score > best[0]:
                best = (score, f.get("name"), tabs)
        out.append(dict(file=fname, frm_tabs=dict(frm_tabs),
                        form=best[1] if best else None,
                        bin_tabs=dict(best[2]) if best else {},
                        equal=bool(best and best[2] == frm_tabs),
                        dup={str(k): v for k, v in frm_tabs.items() if v > 1}))
    return dict(name=name, group=grp, files=out)
if __name__ == "__main__":
    dec = os.path.join(HERE, "backup_v38_decoder.py")
    load(dec)
    d = json.load(open(os.path.join(
        ROOT, "work_v38/c_ide/export_validate_v38.json")))
    rows = []
    for r in d["rows"]:
        files = [e.split(" TabIndex")[0] for e in r.get("strict_errors") or []
                 if "TabIndex dup" in e]
        if files:
            rows.append((r["name"], r["group"], r["exe_path"],
                         r["vb_version"], files))
    print("samples", len(rows), "files", sum(len(x[4]) for x in rows),
          flush=True)
    with Pool(4, initializer=init, initargs=(dec,)) as pool:
        res = pool.map(one, rows)
    nfile = neq = 0
    for r in res:
        if "error" in r:
            print(r["name"], "ERROR", r["error"]); continue
        for f in r["files"]:
            nfile += 1; neq += bool(f["equal"])
            print(r["name"], f["file"], "form", f["form"],
                  "equal", f["equal"], "dup", f["dup"],
                  "" if f["equal"] else
                  f"frm={f['frm_tabs']} bin={f['bin_tabs']}")
    print(f"TabIndex multiset equal {neq}/{nfile}")
    json.dump(res, open(os.path.join(HERE, "tabindex_proof.json"), "w",
                        encoding="utf-8"), ensure_ascii=False, indent=1,
              default=str)
