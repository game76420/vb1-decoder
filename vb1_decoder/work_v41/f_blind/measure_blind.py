#!/usr/bin/env python3
"""新盲測量化 measure_blind.py <decoder> <out.json>（sources.json 驅動,只靜態分析）。
VB1-3 敘述口徑同 v38 e_blind;VB4 另列容器/表單口徑,不混入敘述分母。"""
import collections, hashlib, importlib.util, json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
RT={1:"work_v3/orig/vbrun100.dll",2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL",4:"work_v38/personal_src/runtime/VB40016.DLL"}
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
            scan=D.scan_format(exe); row["scan_vb_version"]=scan.get("vb_version"); row["scan_code_kind"]=scan.get("code_kind")
            r=D.analyze(exe,os.path.join(ROOT,RT[ver]) if RT[ver] else None); t=r["totals"]
            row["totals"]=t; row["supported"]=r.get("supported"); row["partial"]=r.get("partial")
            row["completion_percent"]=(r.get("completion") or {}).get("percent")
            reasons=collections.Counter()
            for mod in r.get("modules",[]):
                ps=(mod.get("stats") or {}).get("pseudo") or {}
                for k,val in ps.items():
                    if k.startswith("reason_"): reasons[k[7:]]+=val
            forms=r.get("forms") or []
            if isinstance(forms,dict): forms=list(forms.values())
            ctrls=[c for f in forms if isinstance(f,dict) and isinstance(f.get("controls"),list)
                   for c in f["controls"] if isinstance(c,dict)]
            # VB4 controls 為名稱字串列,控制項記錄在 control_records
            crec=[c for f in forms if isinstance(f,dict) for c in (f.get("control_records") or []) if isinstance(c,dict)]
            gen=sum(1 for c in ctrls if str(c.get("name","")).startswith(("Control","ctl","Unknown")))
            nctrl=t.get("controls_total") or t.get("control_records") or len(ctrls)
            row.update(statements=t.get("pseudo_statements"),restored=t.get("pseudo_restored"),comment_only=t.get("pseudo_comment_only"),
                partial_count=t.get("pseudo_partial"),desyncs=t.get("desyncs"),procs=t.get("procs"),
                forms=len(forms),controls=nctrl,control_records=t.get('control_records'),generated_ctrl_names=gen,
                parse_error=sum(1 for c in ctrls if (c.get("appearance") or {}).get("parse_error")),
                reasons=dict(reasons.most_common(20)))
            row["pct"]=round(100*row["restored"]/row["statements"],2) if row["statements"] else None
            if ver==4:
                iid={x.upper() for x in (r.get("project") or {}).get("iid_forms",[])}
                fnames={f["name"].upper() for f in forms if isinstance(f,dict) and f.get("name")}
                # ffcc2d 原始出現數(可能含 p-code 假陽性,僅 probe)
                data=open(exe,"rb").read()
                row["vb4"]=dict(iid_forms=t.get("iid_forms"),iid_match=len(iid&fnames),
                    forms_not_in_iid=sorted(fnames-iid),iid_not_in_forms=sorted(iid-fnames),
                    controls_named=t.get("controls_named"),control_geometry=t.get("control_geometry"),
                    control_caption=t.get("control_caption"),menus=t.get("menus"),pictures=t.get("pictures"),
                    form_caption=t.get("form_caption"),form_geometry=t.get("form_geometry"),
                    pcode_segments=t.get("pcode_segments"),pcode_bytes=t.get("pcode_bytes"),
                    string_literals=t.get("string_literals"),public_members=t.get("public_members"),
                    declare_candidates=t.get("declare_candidates"),
                    unnamed_controls=sum(1 for c in crec if not c.get("name")),
                    unknown_class_controls=sum(1 for c in crec if str(c.get("class_guess") or "").startswith("未知")),
                    unknown_class_codes=sorted({c.get("class_code") for c in crec if str(c.get("class_guess") or "").startswith("未知")}),
                    class_census=dict(collections.Counter(str(c.get("class_guess")) for c in crec).most_common()),
                    ffcc2d_raw_count=data.count(b"\xff\xcc\x2d"),
                    project_name=(r.get("project") or {}).get("name"),
                    thunks=t.get("thunks"),resolved_procs=t.get("resolved_procs"),unresolved_thunks=t.get("unresolved_thunks"),
                    tokens=t.get("tokens"),proven_oplen=t.get("proven_oplen"),inferred_oplen=t.get("inferred_oplen"),
                    distinct_tokens=t.get("distinct_tokens"),semantic_proven=t.get("semantic_proven"),
                    semantic_inferred=t.get("semantic_inferred"),semantic_unknown=t.get("semantic_unknown"),
                    declares_complete=t.get("declares_complete"),descriptors=t.get("descriptors"),
                    descriptors_matched_proven=t.get("descriptors_matched_proven"),
                    descriptors_matched_inferred=t.get("descriptors_matched_inferred"),
                    descriptors_ambiguous=t.get("descriptors_ambiguous"),
                    events_total=t.get("events_total"),events_bound=t.get("events_bound_form") or t.get("events_bound"),
                    events_named_proven=t.get("events_named_proven"),
                    prop_streams_total=t.get("prop_streams_total"),prop_streams_parse_ok=t.get("prop_streams_parse_ok"),
                    props_total=t.get("props_total"),props_named=t.get("props_named"),
                    partial_forms=sum(1 for f in forms if isinstance(f,dict) and f.get("partial")),
                    oplen_source=(r.get("vb4_pcode") or {}).get("oplen_source"),
                    form_names=[f.get("name") for f in forms if isinstance(f,dict)])
                try:
                    exp=D.export_project(exe,r,os.path.join(HERE,"exports",s["name"]))
                    row["vb4"]["export_forms"]=len(exp.get("form_files") or [])
                    row["vb4"]["export_ok"]=True
                except Exception as e:
                    row["vb4"]["export_ok"]=False; row["vb4"]["export_error"]=repr(e)
        except Exception as e: row["error"]=repr(e)
        rows.append(row); print(row["name"],ver,row.get("restored"),"/",row.get("statements"),row.get("pct"),
            "desync",row.get("desyncs"),"forms",row.get("forms"),"ctrls",row.get("controls"),
            "perr",row.get("parse_error"),row.get("vb4",""),row.get("error",""),flush=True)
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
            for k in ("iid_forms","iid_match","controls_named","control_geometry","control_caption","menus","pictures","form_caption","form_geometry","pcode_segments","pcode_bytes","string_literals","public_members","declare_candidates","unnamed_controls","unknown_class_controls","ffcc2d_raw_count","thunks","resolved_procs","unresolved_thunks","tokens","proven_oplen","inferred_oplen","semantic_proven","semantic_inferred","semantic_unknown","declares_complete","descriptors","descriptors_matched_proven","descriptors_matched_inferred","descriptors_ambiguous","events_total","events_bound","events_named_proven","prop_streams_total","prop_streams_parse_ok","props_total","props_named","partial_forms"):
                a[k]=sum((r.get("vb4") or {}).get(k) or 0 for r in ok)
            a["export_ok"]=sum(1 for r in ok if (r.get("vb4") or {}).get("export_ok"))
            a["detected4"]=sum(1 for r in ok if r.get("detected")==4)
            cc=collections.Counter()
            for r in ok: cc.update((r.get("vb4") or {}).get("class_census") or {})
            a["class_census"]=dict(cc.most_common())
        agg[key]=a
    json.dump(dict(meta=dict(decoder=dec,sha256=hashlib.sha256(open(dec,'rb').read()).hexdigest()),
                   agg=agg,samples=rows),open(sys.argv[2],"w",encoding="utf-8"),ensure_ascii=False,indent=1)
    print(json.dumps(agg,ensure_ascii=False))
if __name__=="__main__": main()
