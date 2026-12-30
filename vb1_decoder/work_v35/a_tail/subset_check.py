import importlib.util, json, os, sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import quant_v35a as q
plan=q.plan353()
base={s["name"]:s for s in json.load(open(os.path.join(ROOT,"work_v34","quant_v34.json")))["samples"]}
affected=[it for it in plan if (base.get(it[0],{}).get("reasons") or {}).get("unknown",0)+(base.get(it[0],{}).get("reasons") or {}).get("family",0)>0]
print("affected",len(affected))
from multiprocessing import Pool
with Pool(4,initializer=q.init,initargs=(os.path.abspath("vb1_decoder.py"),)) as pool:
    res=pool.map(q.one,affected)
for s in sorted(res,key=lambda x:x["name"]):
    b=base[s["name"]]
    print(s["name"],s["ver"],"restored",b["restored"],"->",s["restored"],"stmt",b["statements"],"->",s["statements"],"desync",b["desyncs"],"->",s["desyncs"],
          "unk",(b["reasons"] or {}).get("unknown",0),"->",(s["reasons"] or {}).get("unknown",0),
          "fam",(b["reasons"] or {}).get("family",0),"->",(s["reasons"] or {}).get("family",0),
          "err",s.get("error"))
json.dump(res,open("subset_v35a.json","w"),ensure_ascii=False,indent=1)
