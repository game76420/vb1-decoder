#!/usr/bin/env python3
# v41 B quantification: v40 backup vs v41, same 11 samples/denominators
import collections, importlib.util, json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
RT=os.path.join(ROOT,"work_v38/personal_src/runtime/VB40016.DLL")
SAMPLES=[("QUOTEDAY","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE"),("WORDADAY","work_v38/f_vb4/samples/WORD10_4_ZIP/unpacked/WORDADAY.EXE"),
("APHVB423","work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE"),("RUMMY516","work_v38/f_vb4/samples/MRUMMY/unpacked/rummy516.EXE"),
("GINRUM16","work_v38/f_vb4/samples/GINRMM/unpacked/GINRUM16.EXE"),("TDEMO40","work_v35/e_blind/samples/TREELIST_ZIP/extracted/TDEMO40.EXE"),
("T1VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T1VB416.EXE"),("T2VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T2VB416.EXE"),
("fishoot","work_v37/e_blind/samples/fishoot/extracted/fishoot.exe"),("ctltk16","work_v38/e_blind/samples/CTLTK16_ZIP/extracted/ctltk16.exe"),
("SETUP1","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/SETUP1.EXE")]
KEYS=["thunks","resolved_procs","unresolved_thunks","wrapper_procs","descriptors",
"descriptors_matched_proven","descriptors_matched_inferred","descriptors_ambiguous",
"events_total","events_bound_form","events_named_proven","events_named_inferred",
"events_param_ok","signature_proven","signature_total","call_far","call_far_import",
"call_far_wrapper","call_far_native","call_far_unresolved","method_calls","vtable_iid",
"iid_identity_proven","iid_identity_inferred","iid_identity_unresolved",
"member_calls_total","member_name_proven","member_name_inferred","member_name_unresolved",
"form_descriptors","form_descriptors_mapped","tokens","semantic_proven",
"semantic_inferred","semantic_unknown","pseudo_statements","pseudo_restored"]
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path); mod=importlib.util.module_from_spec(spec)
    sys.modules[name]=mod; spec.loader.exec_module(mod); return mod
mods={"before_v40":load("vb1_v40",os.path.join(HERE,"..","backup_v40_decoder.py")),
      "after_v41":load("vb1_v41",os.path.join(HERE,"vb1_decoder.py"))}
out={"samples":[n for n,_ in SAMPLES],"per_sample":{},"totals":{}}
for label,mod in mods.items():
    tot=collections.Counter(); per={}
    for name,rel in SAMPLES:
        rep=mod.analyze(os.path.join(ROOT,rel),RT); t=rep["totals"]
        row={k:t.get(k) for k in KEYS}
        # before: identity/member naming did not exist -> 0/0/denominator
        if row["iid_identity_proven"] is None:
            row["iid_identity_proven"]=0; row["iid_identity_inferred"]=0
            row["iid_identity_unresolved"]=row["vtable_iid"]
            row["member_calls_total"]=row["vtable_iid"]+row["method_calls"]
            row["member_name_proven"]=0; row["member_name_inferred"]=0
            row["member_name_unresolved"]=row["member_calls_total"]
        per[name]=row
        for k,v in row.items():
            if isinstance(v,(int,float)): tot[k]+=v
    out["per_sample"][label]=per; out["totals"][label]=dict(tot)
    print(label,dict(tot))
json.dump(out,open(os.path.join(HERE,"quant_v41.json"),"w"),ensure_ascii=False,indent=1)
