#!/usr/bin/env python3
"""Tier B GUESS + family 全語料 context harvest（494 支，VB2/3）。只靜態分析。"""
import collections, json, os, sys
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v19","b")); sys.path.insert(0,HERE)
import collect as C
from quant_v40 import plan353
from census import instrument, load
DEC=None
def init(decpath):
    global DEC; DEC=load(instrument(decpath))
def one(item):
    name,rel,ver,grp=item
    if ver==1: return []
    DEC._CENSUS.clear()
    try: DEC.analyze(os.path.join(ROOT,rel),os.path.join(ROOT,C.RT[ver]))
    except Exception as e: return [{"sample":name,"error":repr(e)}]
    out=[]
    for c in DEC._CENSUS:
        if any("GUESS" in r or "NO_OBJ" in r or r=="family" for r in c["reasons"]):
            out.append(dict(c,sample=name,group=grp))
    return out
if __name__=="__main__":
    dec=os.path.abspath(sys.argv[1]); out=sys.argv[2]
    plan=plan353(); rows=[]
    with Pool(4,initializer=init,initargs=(dec,)) as pool:
        for n,r in enumerate(pool.imap_unordered(one,plan,chunksize=1)):
            rows+=r
            if n%100==0: print(n,len(rows),flush=True)
    json.dump(rows,open(out,"w",encoding="utf-8"),ensure_ascii=False)
    cnt=collections.Counter(); tok=collections.Counter()
    for c in rows:
        for r in c.get("reasons",[]): cnt[r]+=1
        for i in c.get("insns",[]):
            if i[2] and ("GUESS" in i[2] or "NO_OBJ" in i[2] or i[4]): tok[(c["ver"],i[1],i[2])]+=1
    print("rows",len(rows)); print(cnt.most_common())
    for k,v in tok.most_common(): print(k,v)
