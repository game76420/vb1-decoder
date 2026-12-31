#!/usr/bin/env python3
"""v39-D Declare 天花板/Alias 普查 (declare99 同分母, 靜態)。
未 typed 分類: 無呼叫點 / 有呼叫但位置 Any / 其他; Alias 欄位盤點。"""
import collections, importlib.util, json, os, sys
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v22"))
import collect as C
from collect147 import plan147
DEC = None
def load(p):
    s = importlib.util.spec_from_file_location("dec_mod", p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def init(dec):
    global DEC; DEC = load(dec)
def one(item):
    name, rel, ver, grp = item
    try:
        r = DEC.analyze(os.path.join(ROOT, rel),
                        os.path.join(ROOT, C.RT[ver]))
    except Exception as e:
        return dict(name=name, error=repr(e))
    return dict(name=name, declares=r.get("declares") or [])
if __name__ == "__main__":
    dec = os.path.join(HERE, "backup_v38_decoder.py")
    load(dec)
    items = [p for p in plan147() if p[2] in (2, 3)]
    print("samples", len(items), flush=True)
    with Pool(4, initializer=init, initargs=(dec,)) as pool:
        rows = pool.map(one, items)
    decl = [dict(sample=r["name"], **d) for r in rows
            for d in r.get("declares", [])]
    print("errors", [r["name"] for r in rows if "error" in r])
    print("pool", len(decl))
    typed = [d for d in decl if d.get("signature_typed_complete")]
    untyped = [d for d in decl if not d.get("signature_typed_complete")]
    print("typed", len(typed), "untyped", len(untyped))
    print("untyped no calls", sum(1 for d in untyped
                                  if not d.get("call_sites")))
    print("untyped with calls", sum(1 for d in untyped
                                    if d.get("call_sites")))
    cats = collections.Counter()
    for d in untyped:
        if not d.get("call_sites"):
            cats["no_call_sites"] += 1
        elif any(a.get("type") == "Any" for a in d.get("arg_types", [])):
            cats["calls_but_any_position"] += 1
        elif not d.get("arg_types"):
            cats["calls_no_arg_types"] += 1
        else:
            cats["calls_other"] += 1
    print("untyped cats", dict(cats))
    print("typed with calls", sum(1 for d in typed if d.get("call_sites")),
          "typed zeroarg", sum(1 for d in typed
                               if d.get("signature_typed_complete_zeroarg")))
    print("alias_stored values",
          collections.Counter(str(d.get("alias_stored")) for d in decl))
    print("alias_inferred", sum(1 for d in decl
                                if d.get("alias_inferred_vb_name")))
    print("transfer sources", collections.Counter(
        d.get("transfer_source") for d in decl
        if d.get("signature_typed_complete_transfer")))
    # position grades
    grades = collections.Counter()
    for d in decl:
        for a in d.get("arg_types", []):
            grades[(a.get("type"), a.get("grade"))] += 1
    print("position type/grade", grades.most_common(20))
    json.dump(dict(rows=[dict(name=r["name"],
                              n_declares=len(r.get("declares", [])))
                         for r in rows],
                   untyped=[dict(sample=d["sample"], dll=d.get("dll"),
                                 name=d.get("name"), nargs=d.get("nargs"),
                                 calls=d.get("call_sites"),
                                 arg_types=[(a.get("type"), a.get("grade"))
                                            for a in d.get("arg_types", [])],
                                 transfer=d.get("transfer_source"))
                            for d in untyped]),
              open(os.path.join(HERE, "declare_census.json"), "w",
                   encoding="utf-8"), ensure_ascii=False, indent=1)
    print("written declare_census.json")
