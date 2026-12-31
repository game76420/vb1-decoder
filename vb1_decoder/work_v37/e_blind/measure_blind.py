#!/usr/bin/env python3
"""新盲測量化 measure_blind.py <decoder> <out.json>（sources.json 驅動,只靜態分析）。"""
import collections, hashlib, importlib.util, json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
RT={1:"work_v3/orig/vbrun100.dll",2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
def load(p):
    s=importlib.util.spec_from_file_location("dec_mod",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def main():
    dec=os.path.abspath(sys.argv[1]); D=load(dec); rows=[]
    sel=json.load(open(os.path.join(HERE,"sources.json")))["selected"]
    _only=os.environ.get("ONLY")
    if _only: sel=[s for s in sel if s["name"] in _only.split(",")]
    for s in sel:
        exe=os.path.join(ROOT,s["exe_path"]); ver=s["vb_version"]
        row=dict(name=s["name"],exe_path=s["exe_path"],vb_version=ver,archive_id=s["archive_id"],
                 exe_bytes=s["exe_bytes"],exe_sha256=s["exe_sha256"])
        try:
            v,rt=D.detect_vb_version_file(exe); row["ne_import"]=rt; row["detected"]=v
            r=D.analyze(exe,os.path.join(ROOT,RT[ver])); t=r["totals"]
            reasons=collections.Counter()
            for mod in r.get("modules",[]):
                ps=(mod.get("stats") or {}).get("pseudo") or {}
                for k,val in ps.items():
                    if k.startswith("reason_"): reasons[k[7:]]+=val
            forms=r.get("forms") or []
            if isinstance(forms,dict): forms=list(forms.values())
            ctrls=[c for f in forms if isinstance(f,dict) and isinstance(f.get("controls"),list)
                   for c in f["controls"] if isinstance(c,dict)]
            gen=sum(1 for c in ctrls if str(c.get("name","")).startswith(("Control","ctl","Unknown")))
            # VB2/VB3 forms[].controls 為計數 int, 控制項總數取 totals
            nctrl=t.get("controls_total") or t.get("control_records") or len(ctrls)
            row.update(statements=t.get("pseudo_statements"),restored=t.get("pseudo_restored"),comment_only=t.get("pseudo_comment_only"),
                partial=t.get("pseudo_partial"),desyncs=t.get("desyncs"),procs=t.get("procs"),
                forms=len(forms),controls=nctrl,control_records=t.get('control_records'),generated_ctrl_names=gen,
                parse_error=sum(1 for c in ctrls if (c.get("appearance") or {}).get("parse_error")),
                reasons=dict(reasons.most_common(15)))
            row["pct"]=round(100*row["restored"]/row["statements"],2) if row["statements"] else None
        except Exception as e: row["error"]=repr(e)
        rows.append(row); print(row["name"],ver,row.get("restored"),"/",row.get("statements"),row.get("pct"),
            "desync",row.get("desyncs"),"forms",row.get("forms"),"ctrls",row.get("controls"),
            "perr",row.get("parse_error"),row.get("error",""),flush=True)
    agg={}
    for key,ss in [("all",rows)]+[(f"VB{v}",[r for r in rows if r["vb_version"]==v]) for v in (1,2,3)]:
        ok=[r for r in ss if "error" not in r]
        a=dict(samples=len(ok),statements=sum(r["statements"] or 0 for r in ok),
               restored=sum(r["restored"] or 0 for r in ok),desyncs=sum(r["desyncs"] or 0 for r in ok),
               procs=sum(r["procs"] or 0 for r in ok),parse_error=sum(r["parse_error"] or 0 for r in ok),
               forms=sum(r["forms"] or 0 for r in ok),controls=sum(r["controls"] or 0 for r in ok))
        a["pct"]=round(100*a["restored"]/a["statements"],2) if a["statements"] else None
        rc=collections.Counter()
        for r in ok: rc.update(r.get("reasons") or {})
        a["reasons"]=dict(rc.most_common(20)); agg[key]=a
    json.dump(dict(meta=dict(decoder=dec,sha256=hashlib.sha256(open(dec,'rb').read()).hexdigest()),
                   agg=agg,samples=rows),open(sys.argv[2],"w",encoding="utf-8"),ensure_ascii=False,indent=1)
    print(json.dumps(agg,ensure_ascii=False))
if __name__=="__main__": main()
