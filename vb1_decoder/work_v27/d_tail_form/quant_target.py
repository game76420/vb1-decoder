#!/usr/bin/env python3
"""v27D 目標樣本量化對照：quant_target.py <decoder> <names,csv> <out.json>"""
import collections, json, os, sys
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import quant_v27 as Q
if __name__=="__main__":
    dec=os.path.abspath(sys.argv[1]); want=set(sys.argv[2].split(",")); out=sys.argv[3]
    plan=[p for p in Q.plan227() if p[0] in want]
    with Pool(2,initializer=Q.init,initargs=(dec,)) as pool:
        samples=pool.map(Q.one,plan)
    json.dump(samples,open(out,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
    before={s["name"]:s for s in json.load(open(os.path.join(HERE,"quant_before.json")))["samples"]}
    for s in samples:
        b=before[s["name"]]
        print(s["name"],f"{b['restored']}/{b['statements']} -> {s['restored']}/{s['statements']}",
              "desync",b["desyncs"],"->",s["desyncs"])
        rb,ra=collections.Counter(b["reasons"]),collections.Counter(s["reasons"])
        for k in sorted(set(rb)|set(ra)):
            if rb[k]!=ra[k]: print("   ",k,rb[k],"->",ra[k])
