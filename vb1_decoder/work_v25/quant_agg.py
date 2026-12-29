import json,collections,hashlib
done={}
for part in (0,1):
    data=json.load(open(f'work_v25/quant_part{part}.json'))
    for j,r in enumerate(data): done[part+4*j]=r
for line in open('work_v25/quant_done.jsonl'):
    r=json.loads(line); done[r.pop('_idx')]=r
samples=[done[i] for i in range(206)]
agg={}
def add(key,ss):
    a=dict(samples=len(ss),statements=sum(s["statements"] or 0 for s in ss),restored=sum(s["restored"] or 0 for s in ss),desyncs=sum(s["desyncs"] or 0 for s in ss),procs=sum(s["procs"] or 0 for s in ss),forms=sum(s.get("forms") or 0 for s in ss),controls=sum(s.get("controls") or 0 for s in ss),parse_error=sum(s.get("parse_error") or 0 for s in ss))
    a["pct"]=round(100*a["restored"]/a["statements"],2) if a["statements"] else None
    rc=collections.Counter()
    for s in ss: rc.update(s.get("reasons") or {})
    a["reasons"]=dict(rc.most_common()); agg[key]=a
ok=[s for s in samples if "error" not in s]
for grp in sorted(set(s["group"] for s in ok)): add(grp,[s for s in ok if s["group"]==grp])
for ver in (1,2,3):
    add(f"main31_VB{ver}",[s for s in ok if s["group"]=="main31" and s["ver"]==ver])
    add(f"all206_VB{ver}",[s for s in ok if s["ver"]==ver])
    add(f"all185_VB{ver}",[s for s in ok if s["ver"]==ver and s["group"]!="v25blind21"])
    add(f"blind25_VB{ver}",[s for s in ok if s["group"]=="v25blind21" and s["ver"]==ver])
add("all166",[s for s in ok if s["group"] not in ("v24blind19","v25blind21")])
add("all185",[s for s in ok if s["group"]!="v25blind21"])
add("blind25",[s for s in ok if s["group"]=="v25blind21"])
add("all206",ok)
meta=dict(decoder="vb1_decoder.py",sha256=hashlib.sha256(open("vb1_decoder.py","rb").read()).hexdigest(),n=len(samples),errors=[s["name"] for s in samples if "error" in s])
json.dump(dict(meta=meta,agg=agg,samples=samples),open("work_v25/quant_v25.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
for k,a in agg.items(): print(k,a["samples"],f'{a["restored"]}/{a["statements"]}={a["pct"]}%',"desync",a["desyncs"],"forms",a["forms"],"ctrls",a["controls"],"perr",a["parse_error"],list(a["reasons"].items())[:6])
