#!/usr/bin/env python3
"""採集 partial 敘述形狀（debug 版解碼器，僅靜態分析）。"""
import collections, importlib.util, json, os, sys
from multiprocessing import Pool
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work_v19", "b"))
sys.path.insert(0, os.path.join(ROOT, "work_v21"))
sys.path.insert(0, os.path.join(ROOT, "work_v23"))
import collect as C
from collect166 import plan166

def make_debug():
    src = open(os.path.join(ROOT, "work_v24/backup_v23_decoder.py"),
               encoding="utf-8").read()
    src = src.replace("import collections", "import collections\nDEBUG_STMTS=[]\nDEBUG_CUR={}", 1)
    # VB23: snapshot reasons
    src = src.replace("        before = sum(reasons.values())\n        stmt_notes = []",
                      "        before = sum(reasons.values())\n        _before_r = dict(reasons)\n        stmt_notes = []", 1)
    src = src.replace("""        records.append({"parts": parts, "partial": partial,""",
                      """        if partial or bare_residual:
            DEBUG_STMTS.append({"ver": version, "sample": DEBUG_CUR.get("name"),
                "group": DEBUG_CUR.get("group"), "proc": proc_name,
                "off": stmt[0]["off"], "parts": parts, "partial": partial,
                "bare": bare_residual,
                "delta": {k: v - _before_r.get(k, 0) for k, v in reasons.items()
                          if v - _before_r.get(k, 0)},
                "resid": list(stack[prev_depth:]), "prev_depth": prev_depth,
                "rendered": list(rendered_parts),
                "insns": [[i["token"], i["mnemonic"], i["operands"]] for i in stmt]})
        records.append({"parts": parts, "partial": partial,""", 1)
    # VB1: after flags computed
    src = src.replace("""        _flags = classify_vb1_strict(text)""",
                      """        _flags = classify_vb1_strict(text)
        if (not restored) or ("comment_only" in _flags):
            DEBUG_STMTS.append({"ver": 1, "sample": DEBUG_CUR.get("name"),
                "group": DEBUG_CUR.get("group"), "proc": name,
                "off": s["off"], "parts": [text], "partial": not restored,
                "flags": sorted(_flags),
                "insns": [[i["token"], i["mnemonic"], i["operands"]] for i in s["insns"]]})""", 1)
    p = os.path.join(os.path.dirname(__file__), "debug_decoder.py")
    open(p, "w", encoding="utf-8").write(src)
    return p

DEC = None
def init(path):
    global DEC
    s = importlib.util.spec_from_file_location("dbg", path)
    DEC = importlib.util.module_from_spec(s); s.loader.exec_module(DEC)

def one(item):
    name, rel, ver, grp = item
    DEC.DEBUG_STMTS.clear(); DEC.DEBUG_CUR.update(name=name, group=grp)
    try:
        r = DEC.analyze(os.path.join(ROOT, rel), os.path.join(ROOT, C.RT[ver]))
    except Exception as e:
        return {"name": name, "error": repr(e), "stmts": []}
    return {"name": name, "ver": ver, "group": grp,
            "totals": {k: r["totals"].get(k) for k in
                       ("pseudo_statements", "pseudo_restored", "desyncs")},
            "stmts": list(DEC.DEBUG_STMTS)}

if __name__ == "__main__":
    scope = sys.argv[1] if len(sys.argv) > 1 else "main_blind"
    plan = plan166()
    if scope == "main_blind":
        plan = [p for p in plan if p[3] in ("main31", "v22blind21")]
    elif scope == "vb23":
        plan = [p for p in plan if p[2] in (2, 3)]
    out = sys.argv[2]
    with Pool(4, initializer=init, initargs=(make_debug(),)) as pool:
        res = pool.map(one, plan)
    json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False)
    print(scope, len(res), "stmts", sum(len(r["stmts"]) for r in res),
          "errors", [r["name"] for r in res if "error" in r])
