#!/usr/bin/env python3
"""v27D 採集 partial 敘述（248支同quant口徑）。只靜態分析。用法 harvest_v27.py <decoder> <out.json>"""
import collections, importlib.util, json, os, sys
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v19","b")); sys.path.insert(0,os.path.join(ROOT,"work_v24"))
sys.path.insert(0,HERE)
import collect as C
from quant_v28 import plan248 as plan227
def make_debug(dec_path):
    src=open(dec_path,encoding="utf-8").read()
    src=src.replace("import collections","import collections\nDEBUG_STMTS=[]\nDEBUG_CUR={}",1)
    assert "_before_reasons = dict(reasons)" in src
    src=src.replace("""        records.append({"parts": parts, "partial": partial,""",
        """        if partial or bare_residual:
            DEBUG_STMTS.append({"ver": version, "sample": DEBUG_CUR.get("name"),
                "group": DEBUG_CUR.get("group"), "proc": proc_name,
                "off": stmt[0]["off"], "parts": parts, "partial": partial,
                "bare": bare_residual,
                "delta": {k: v - _before_reasons.get(k, 0) for k, v in reasons.items()
                          if v - _before_reasons.get(k, 0)},
                "resid": list(stack[prev_depth:]), "prev_depth": prev_depth,
                "rendered": list(rendered_parts),
                "insns": [[i["token"], i["mnemonic"], i["operands"]] for i in stmt]})
        records.append({"parts": parts, "partial": partial,""",1)
    src=src.replace("""        _flags = classify_vb1_strict(text)""",
        """        _flags = classify_vb1_strict(text)
        if (not restored) or ("comment_only" in _flags):
            DEBUG_STMTS.append({"ver": 1, "sample": DEBUG_CUR.get("name"),
                "group": DEBUG_CUR.get("group"), "proc": name,
                "off": s["off"], "parts": [text], "partial": not restored,
                "flags": sorted(_flags),
                "insns": [[i["token"], i["mnemonic"], i["operands"]] for i in s["insns"]]})""",1)
    p=os.path.join(HERE,"debug_decoder.py"); open(p,"w",encoding="utf-8").write(src); return p
DEC=None
def init(path):
    global DEC
    s=importlib.util.spec_from_file_location("dbg",path); DEC=importlib.util.module_from_spec(s); s.loader.exec_module(DEC)
def one(item):
    name,rel,ver,grp=item
    DEC.DEBUG_STMTS.clear(); DEC.DEBUG_CUR.update(name=name,group=grp)
    try: r=DEC.analyze(os.path.join(ROOT,rel),os.path.join(ROOT,C.RT[ver]))
    except Exception as e: return {"name":name,"error":repr(e),"stmts":[]}
    return {"name":name,"ver":ver,"group":grp,
            "totals":{k:r["totals"].get(k) for k in ("pseudo_statements","pseudo_restored","desyncs")},
            "stmts":list(DEC.DEBUG_STMTS)}
if __name__=="__main__":
    dec=os.path.abspath(sys.argv[1]); out=sys.argv[2]
    plan=plan227()
    if len(sys.argv)>3 and sys.argv[3].startswith("names:"):
        want=set(sys.argv[3][6:].split(",")); plan=[x for x in plan if x[0] in want]
    with Pool(4,initializer=init,initargs=(make_debug(dec),)) as pool:
        res=pool.map(one,plan)
    json.dump(res,open(out,"w",encoding="utf-8"),ensure_ascii=False)
    print(len(res),"stmts",sum(len(r["stmts"]) for r in res),"errors",[r["name"] for r in res if "error" in r])
    tot=collections.Counter()
    for r in res:
        for s in r["stmts"]:
            for k,v in (s.get("delta") or {}).items(): tot[k]+=v
            for f in s.get("flags") or []: tot["vb1flag:"+f]+=1
    for k,v in tot.most_common(60): print(v,k)
