#!/usr/bin/env python3
import sys,os,json,collections,importlib.util
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
SAMPLES=[
 ("QUOTEDAY","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE"),("WORDADAY","work_v38/f_vb4/samples/WORD10_4_ZIP/unpacked/WORDADAY.EXE"),
 ("APHVB423","work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE"),("RUMMY516","work_v38/f_vb4/samples/MRUMMY/unpacked/rummy516.EXE"),
 ("GINRUM16","work_v38/f_vb4/samples/GINRMM/unpacked/GINRUM16.EXE"),("TDEMO40","work_v35/e_blind/samples/TREELIST_ZIP/extracted/TDEMO40.EXE"),
 ("T1VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T1VB416.EXE"),("T2VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T2VB416.EXE"),
 ("fishoot","work_v37/e_blind/samples/fishoot/extracted/fishoot.exe"),("ctltk16","work_v38/e_blind/samples/CTLTK16_ZIP/extracted/ctltk16.exe"),
 ("SETUP1","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/SETUP1.EXE")]
RT=os.path.join(ROOT,"work_v38/personal_src/runtime/VB40016.DLL")
def load(path):
    spec=importlib.util.spec_from_file_location("dec_"+os.path.basename(os.path.dirname(path))+"_"+str(abs(hash(path))),path)
    m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
def run(dec_path,samples):
    D=load(dec_path); out={}; tot=collections.Counter()
    for name,rel in samples:
        p=rel if os.path.isabs(rel) else os.path.join(ROOT,rel)
        rep=D.analyze(p,RT); t=rep.get("totals",{})
        out[name]={k:v for k,v in t.items() if isinstance(v,(int,float))}
        out[name]["_completion"]=rep.get("completion",{}).get("percent")
        for k,v in out[name].items():
            if isinstance(v,(int,float)) and not k.startswith("_"): tot[k]+=v
        print(name,{k:out[name].get(k) for k in ("thunks","resolved_procs","unresolved_thunks","wrapper_procs","tokens","proven_oplen","inferred_oplen","desyncs","semantic_proven","semantic_inferred","semantic_unknown","pseudo_statements","pseudo_restored","vb4_structured_if","vb4_structured_else","vb4_structured_do","vb4_structured_for","vb4_structured_select","vb4_retained_goto","vb4_retained_if_goto")},flush=True)
    out["_total"]=dict(tot); return out
if __name__=="__main__":
    dec=sys.argv[1]; mode=sys.argv[2] if len(sys.argv)>2 else "old11"
    if mode=="blind6":
        src=json.load(open(os.path.join(ROOT,"work_v40/f_blind/sources.json")))
        samples=[(s["name"],s["exe_path"]) for s in src["selected"] if s["vb_version"]==4]
    else: samples=SAMPLES
    out=run(dec,samples)
    print("TOTAL",json.dumps(out["_total"],ensure_ascii=False,sort_keys=True))
    if len(sys.argv)>3: json.dump(out,open(sys.argv[3],"w"),indent=1,ensure_ascii=False)
