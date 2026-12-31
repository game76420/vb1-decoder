#!/usr/bin/env python3
import os,sys,json
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,"..","..","work_v40","c_tail"))
from quant_v40 import plan353,init,one
if __name__=="__main__":
    plan=[it for it in plan353() if it[3]=="main31"]
    out={}
    for label,dec in [("v41",os.path.join(HERE,"vb1_decoder.py")),
                      ("v40main",os.path.join(HERE,"..","..","vb1_decoder.py"))]:
        with Pool(4,initializer=init,initargs=(dec,)) as pool:
            rows=list(pool.imap(one,plan,chunksize=1))
        out[label]=rows
        print(label,len(rows),"restored",sum(r.get("restored") or 0 for r in rows),
              "statements",sum(r.get("statements") or 0 for r in rows),
              "desyncs",sum(r.get("desyncs") or 0 for r in rows),
              "errors",[r for r in rows if "error" in r],flush=True)
    diff=[(a["name"],a.get("restored"),b.get("restored"))
          for a,b in zip(out["v41"],out["v40main"])
          if (a.get("restored"),a.get("statements"),a.get("desyncs"))!=(b.get("restored"),b.get("statements"),b.get("desyncs"))]
    print("diff_rows",diff)
    json.dump(out,open(os.path.join(HERE,"vb123_main31_v41.json"),"w"),ensure_ascii=False,indent=1)
