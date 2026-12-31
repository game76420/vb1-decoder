#!/usr/bin/env python3
import sys,os,json,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import vb1_decoder as D
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"probe3.py")).read().split("tokfreq=")[0])
keys=["thunks","resolved_procs","unresolved_thunks","wrapper_procs","tokens","proven_oplen","inferred_oplen","desyncs","semantic_proven","semantic_inferred","semantic_unknown","pseudo_statements","pseudo_restored","descriptors","descriptors_matched_proven","descriptors_matched_inferred","descriptors_ambiguous","events_total","events_bound_form","events_named_proven","events_named_inferred","events_param_ok","procs_named_event","signature_proven","signature_total","call_far","call_far_import","call_far_wrapper","call_far_native","call_far_unresolved","method_calls","vtable_iid","wrapper_tokens","wrapper_proven_oplen","wrapper_desyncs","wrapper_semantic_proven","wrapper_semantic_inferred","wrapper_semantic_unknown","declares_complete","declare_candidates"]
out={}
tot=collections.Counter()
for name,rel in SAMPLES:
    rep=D.analyze(os.path.join(ROOT,rel),RT); t=rep["totals"]
    out[name]={k:t.get(k,0) for k in keys}
    out[name]["completion"]=rep["completion"]["percent"]
    for k in keys: tot[k]+=t.get(k,0)
    print(name,out[name],flush=True)
out["_total"]=dict(tot)
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"quantify_v40b.json"),"w"),indent=1,ensure_ascii=False)
print("TOTAL",dict(tot))
