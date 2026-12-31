#!/usr/bin/env python3
"""v40-D TabIndex 重複原版值證明擴充: v39 法只用標準類別 propmap,
VBX 類別 TabIndex 槽不在表內致 4/22 檔未證實。本輪併用
_EXP_VBX_PROP_NAMES (MODEL 屬性序) 取 VBX 控制項 TabIndex 槽,
匯出 FRM TabIndex 多重集 vs 二進位解析多重集逐檔對照。
一致 = 匯出重複值即原版值 (IDE 載入容忍度仍未測)。靜態分析。"""
import collections, importlib.util, json, os, re
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
RT = {1: "work_v3/orig/vbrun100.dll", 2: "work_v6/runtime/VBRUN200.DLL",
      3: "work_v6/runtime/VBRUN300.DLL"}
DEC = None

def load(p):
    s = importlib.util.spec_from_file_location("dec_mod", p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return m

def init(dec):
    global DEC; DEC = load(dec)

def tab_slot(cls, ver):
    names = (DEC._EXP_PROP_NAMES.get(ver) or {}).get(cls) or ()
    if "TabIndex" in names:
        return names.index("TabIndex"), "std"
    names = DEC._EXP_VBX_PROP_NAMES.get(cls) or ()
    if "TabIndex" in names:
        return names.index("TabIndex"), "vbx"
    return None, None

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
        path = os.path.join(ROOT, "work_v39/d_sigide/exports_v39",
                            f"{grp}_{name}", fname)
        txt = open(path, "rb").read().decode("latin1")
        frm_tabs = collections.Counter(
            int(x) for x in re.findall(r"TabIndex\s*=\s*(-?\d+)", txt))
        # 匯出檔逐控制項 TabIndex (Begin 區塊序)
        frm_ctrl = []
        cur = None
        for line in txt.splitlines():
            m = re.match(r"\s*Begin\s+(\S+)\s+(\S+)", line)
            if m:
                cur = [m.group(1), m.group(2), None]
                frm_ctrl.append(cur)
            m2 = re.match(r"\s*TabIndex\s*=\s*(-?\d+)", line)
            if m2 and cur is not None:
                cur[2] = int(m2.group(1))
        best = None
        for f in forms:
            tabs = collections.Counter(); ctrl = []
            for c in f.get("controls") or []:
                slot, src = tab_slot(c.get("class_name"), ver)
                if slot is None:
                    continue
                props = (c.get("appearance") or {}).get("props") or {}
                v = props.get(str(slot))
                if isinstance(v, int):
                    tabs[v] += 1
                    ctrl.append((c.get("name"), c.get("class_name"),
                                 src, slot, v))
            score = sum((tabs & frm_tabs).values())
            stem = os.path.splitext(fname)[0].lower()
            fn = (f.get("name") or "").lower()
            if fn.startswith(stem) or stem.startswith(fn[:8]):
                score += 1000
            if best is None or score > best[0]:
                best = (score, f.get("name"), tabs, ctrl)
        out.append(dict(
            file=fname, frm_tabs=dict(frm_tabs),
            form=best[1] if best else None,
            bin_tabs=dict(best[2]) if best else {},
            bin_ctrl=best[3] if best else [],
            frm_ctrl=[tuple(x) for x in frm_ctrl if x[2] is not None],
            equal=bool(best and best[2] == frm_tabs),
            dup={str(k): v for k, v in frm_tabs.items() if v > 1},
            dup_in_bin={str(k): (best[2].get(k, 0) if best else 0)
                        for k, v in frm_tabs.items() if v > 1}))
    return dict(name=name, group=grp, files=out)

def main():
    dec = os.path.join(HERE, "vb1_decoder.py")
    load(dec)
    d = json.load(open(os.path.join(
        ROOT, "work_v39/d_sigide/export_validate_v39.json")))
    rows = []
    for r in d["rows"]:
        files = [e.split(" TabIndex")[0]
                 for e in r.get("strict_errors") or []
                 if "TabIndex dup" in e]
        if files:
            rows.append((r["name"], r["group"], r["exe_path"],
                         r["vb_version"], files))
    print("samples", len(rows), "files", sum(len(x[4]) for x in rows),
          flush=True)
    with Pool(2, initializer=init, initargs=(dec,)) as pool:
        res = pool.map(one, rows)
    nfile = neq = ndup = 0
    for r in res:
        if "error" in r:
            print(r["name"], "ERROR", r["error"]); continue
        for f in r["files"]:
            nfile += 1; neq += bool(f["equal"])
            dup_ok = all(f["dup_in_bin"].get(k, 0) >= v
                         for k, v in f["dup"].items())
            ndup += bool(dup_ok)
            print(r["name"], f["file"], "form", f["form"],
                  "equal", f["equal"], "dup", f["dup"],
                  "dup_in_bin", f["dup_in_bin"],
                  "" if f["equal"] else
                  f"frm={f['frm_tabs']} bin={f['bin_tabs']}")
            if not f["equal"]:
                print("   frm_ctrl", f["frm_ctrl"])
                print("   bin_ctrl", f["bin_ctrl"])
    print(f"TabIndex multiset equal {neq}/{nfile}, "
          f"dup values proven in binary {ndup}/{nfile}")
    json.dump(res, open(os.path.join(HERE, "tabindex_proof_v40.json"),
                        "w", encoding="utf-8"),
              ensure_ascii=False, indent=1, default=str)

if __name__ == "__main__":
    main()
