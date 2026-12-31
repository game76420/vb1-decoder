#!/usr/bin/env python3
"""合併分塊 blind_chunk_*.json -> blind_before.json/.log（同 measure agg 口徑）。"""
import collections,json,os
HERE=os.path.dirname(os.path.abspath(__file__))
rows=[]; meta=None
for f in ("blind_chunk_vb12.json","blind_chunk_vb3a.json","blind_chunk_vb3b.json","blind_chunk_vb4.json"):
    d=json.load(open(os.path.join(HERE,f))); rows+=d["samples"]; meta=d["meta"]
order={s["name"]:i for i,s in enumerate(json.load(open(os.path.join(HERE,"sources.json")))["selected"])}
rows.sort(key=lambda r:order[r["name"]])
agg={}
for key,ss in [("all_vb123",[r for r in rows if r["vb_version"] in (1,2,3)])]+[(f"VB{v}",[r for r in rows if r["vb_version"]==v]) for v in (1,2,3,4)]:
    ok=[r for r in ss if "error" not in r]
    a=dict(samples=len(ok),statements=sum(r["statements"] or 0 for r in ok),
           restored=sum(r["restored"] or 0 for r in ok),desyncs=sum(r["desyncs"] or 0 for r in ok),
           procs=sum(r["procs"] or 0 for r in ok),parse_error=sum(r["parse_error"] or 0 for r in ok),
           forms=sum(r["forms"] or 0 for r in ok),controls=sum(r["controls"] or 0 for r in ok))
    a["pct"]=round(100*a["restored"]/a["statements"],2) if a["statements"] else None
    rc=collections.Counter()
    for r in ok: rc.update(r.get("reasons") or {})
    a["reasons"]=dict(rc.most_common(20))
    if key=="VB4":
        for k in ("iid_forms","iid_match","controls_named","control_geometry","control_caption","menus","pictures","form_caption","form_geometry","pcode_segments","pcode_bytes","string_literals","public_members","declare_candidates","unnamed_controls","unknown_class_controls","ffcc2d_raw_count"):
            a[k]=sum((r.get("vb4") or {}).get(k) or 0 for r in ok)
        a["export_ok"]=sum(1 for r in ok if (r.get("vb4") or {}).get("export_ok"))
        a["detected4"]=sum(1 for r in ok if r.get("detected")==4)
        cc=collections.Counter()
        for r in ok: cc.update((r.get("vb4") or {}).get("class_census") or {})
        a["class_census"]=dict(cc.most_common())
    agg[key]=a
json.dump(dict(meta=meta,agg=agg,samples=rows),open(os.path.join(HERE,"blind_before.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
lines=[]
for r in rows:
    lines.append(f'{r["name"]} VB{r["vb_version"]} {r.get("restored")}/{r.get("statements")} {r.get("pct")} desync {r.get("desyncs")} forms {r.get("forms")} ctrls {r.get("controls")} perr {r.get("parse_error")} reasons {r.get("reasons")} vb4 {r.get("vb4","")}')
lines.append(json.dumps(agg,ensure_ascii=False))
open(os.path.join(HERE,"blind_before.log"),"w",encoding="utf-8").write("\n".join(lines)+"\n")
print("\n".join(lines))
