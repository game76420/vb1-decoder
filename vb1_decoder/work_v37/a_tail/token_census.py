#!/usr/bin/env python3
"""v37A 全437 token 普查（只靜態分析）。"""
import collections, importlib.util, json, os, sys
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v19","b")); sys.path.insert(0,os.path.join(ROOT,"work_v36"))
import collect as C
from quant_v36 import plan353
DEC=None
def load(p):
    s=importlib.util.spec_from_file_location("dec",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def init(p):
    global DEC; DEC=load(p)
TARGETS={0x3f,0xa1,0x15e,0x175,0x235,0x751,0x77a,0x813,0x816,0x1478,0x1480,0x1482,0x148a,0x74e1,0x4ffc,0x5002,0x79d}
def one(item):
    name,rel,ver,grp=item
    try: r=DEC.analyze(os.path.join(ROOT,rel),os.path.join(ROOT,C.RT[ver]))
    except Exception as e: return (name,ver,{},repr(e))
    cnt=collections.Counter(); seq=collections.Counter()
    for mod in r.get("modules",[]):
        for p in mod.get("procs",[]):
            ins=p.get("instructions") or []
            for i,x in enumerate(ins):
                if x["token"] in TARGETS: cnt[(ver,hex(x["token"]),x["mnemonic"])]+=1
                if x["mnemonic"]=="LOAD_ARRAY_ELEM_ADDR_B":
                    nxt=ins[i+1]["mnemonic"] if i+1<len(ins) else None
                    prv=tuple(y["mnemonic"] for y in ins[max(0,i-3):i])
                    seq[(ver,nxt,prv)]+=1
    return (name,ver,{"cnt":dict(cnt),"seq":{str(k):v for k,v in seq.items()}},None)
if __name__=="__main__":
    with Pool(8,initializer=init,initargs=(os.path.join(HERE,"backup_v36_decoder.py"),)) as pool:
        res=pool.map(one,plan353())
    cnt=collections.Counter(); seq=collections.Counter(); errs=[]
    persample={}
    for name,ver,d,err in res:
        if err: errs.append((name,err)); continue
        for k,v in d["cnt"].items(): cnt[k]+=v
        for k,v in d["seq"].items(): seq[k]+=v
        persample[name]=d["cnt"]
    print("errors",errs)
    for k,v in sorted(cnt.items()): print(v,k)
    print("\nADDR_B next/prev shapes top40:")
    for k,v in seq.most_common(40): print(v,k)
    json.dump({"cnt":{str(k):v for k,v in cnt.items()},"seq":dict(seq),"persample":{k:{str(a):b for a,b in v.items()} for k,v in persample.items()}},
              open(os.path.join(HERE,"token_census.json"),"w"),ensure_ascii=False)
