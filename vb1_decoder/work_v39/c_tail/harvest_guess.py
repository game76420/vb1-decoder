#!/usr/bin/env python3
"""Tier B GUESS 全語料 context harvest。只靜態分析不執行樣本。"""
import collections, importlib.util, json, os, sys
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v19","b")); sys.path.insert(0,os.path.join(ROOT,"work_v38"))
import collect as C
from quant_v38 import plan353
DEC=None
def load(p):
    s=importlib.util.spec_from_file_location("hdec",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def init(decpath):
    global DEC
    src=open(decpath,encoding="utf-8").read()
    anchor="""        _delta_reasons = [k for k, v in reasons.items()
                          if v > _before_reasons.get(k, 0)]"""
    assert src.count(anchor)==1
    src=src.replace(anchor,anchor+"""
        if _delta_reasons or partial:
            _CENSUS.append({"proc":proc_name,"ver":version,
              "reasons":list(_delta_reasons),"partial":bool(partial),
              "parts":list(parts),"notes":list(stmt_notes),
              "insns":[(i["off"],hex(i["token"]),i["mnemonic"],list(i["operands"])) for i in stmt]})""")
    src=src.replace("def _vb23_pseudo_proc(","_CENSUS=[]\ndef _vb23_pseudo_proc(",1)
    tmp=os.path.join(HERE,"_harvest_tmp_decoder.py"); open(tmp,"w",encoding="utf-8").write(src)
    DEC=load(tmp)
def one(item):
    name,rel,ver,grp=item
    if ver==1: return []
    DEC._CENSUS.clear()
    try: DEC.analyze(os.path.join(ROOT,rel),os.path.join(ROOT,C.RT[ver]))
    except Exception as e: return [{"sample":name,"error":repr(e)}]
    out=[]
    for c in DEC._CENSUS:
        if any("GUESS" in r or "NO_OBJ" in r for r in c["reasons"]) or \
           any(i[2] and ("GUESS" in i[2] or "NO_OBJ" in i[2]) for i in c["insns"]):
            out.append(dict(c,sample=name,group=grp))
    return out
if __name__=="__main__":
    dec=os.path.abspath(sys.argv[1]); out=sys.argv[2]
    plan=plan353(); rows=[]
    with Pool(4,initializer=init,initargs=(dec,)) as pool:
        for n,r in enumerate(pool.imap_unordered(one,plan,chunksize=1)):
            rows+=r
            if n%50==0: print(n,len(rows),flush=True)
    json.dump(rows,open(out,"w",encoding="utf-8"),ensure_ascii=False)
    cnt=collections.Counter(); tok=collections.Counter()
    for c in rows:
        for r in c.get("reasons",[]): cnt[r]+=1
        for i in c.get("insns",[]):
            if i[2] and ("GUESS" in i[2] or "NO_OBJ" in i[2]): tok[(c["ver"],i[1],i[2])]+=1
    print("rows",len(rows)); print(cnt.most_common())
    for k,v in tok.most_common(): print(k,v)
