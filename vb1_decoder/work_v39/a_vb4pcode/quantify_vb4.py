"""VB4 11 支量化（正式 API；樣本/runtime 只靜態分析不執行）。"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vb1_decoder as D
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RUNTIME = os.path.join(ROOT, "work_v38/personal_src/runtime/VB40016.DLL")
SAMPLES = [
 ("QUOTEDAY","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE"),
 ("WORDADAY","work_v38/f_vb4/samples/WORD10_4_ZIP/unpacked/WORDADAY.EXE"),
 ("APHVB423","work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE"),
 ("RUMMY516","work_v38/f_vb4/samples/MRUMMY/unpacked/rummy516.EXE"),
 ("GINRUM16","work_v38/f_vb4/samples/GINRMM/unpacked/GINRUM16.EXE"),
 ("TDEMO40","work_v35/e_blind/samples/TREELIST_ZIP/extracted/TDEMO40.EXE"),
 ("T1VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T1VB416.EXE"),
 ("T2VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T2VB416.EXE"),
 ("fishoot","work_v37/e_blind/samples/fishoot/extracted/fishoot.exe"),
 ("ctltk16","work_v38/e_blind/samples/CTLTK16_ZIP/extracted/ctltk16.exe"),
 ("SETUP1","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/SETUP1.EXE"),
]
def run(runtime_path):
    rows=[]
    for name, rel in SAMPLES:
        rep = D.analyze(os.path.join(ROOT, rel), runtime_path)
        t = rep["totals"]
        rows.append({"name":name,"path":rel,"vb_version":rep.get("vb_version"),
          "forms":t.get("forms"),"controls":t.get("controls_total"),
          "thunks":t.get("thunks"),"procs":t.get("procs"),
          "unresolved_thunks":t.get("unresolved_thunks"),
          "desync_procs":t.get("desyncs"),"tokens":t.get("tokens"),
          "proven_oplen":t.get("proven_oplen"),
          "inferred_oplen":t.get("inferred_oplen"),
          "distinct_tokens":t.get("distinct_tokens"),
          "semantic_proven":t.get("semantic_proven"),
          "semantic_inferred":t.get("semantic_inferred"),
          "semantic_unknown":t.get("semantic_unknown"),
          "statements":t.get("pseudo_statements"),
          "restored":t.get("pseudo_restored"),
          "completion_percent":rep["completion"]["percent"],
          "oplen_source":rep.get("vb4_pcode",{}).get("oplen_source")})
    return rows
if __name__ == "__main__":
    rows = run(RUNTIME)
    rows_embedded = run(None)
    def agg(rs):
        keys=["forms","controls","thunks","procs","unresolved_thunks","desync_procs","tokens","proven_oplen","inferred_oplen","semantic_proven","semantic_inferred","semantic_unknown","statements","restored"]
        return {k:sum(r[k] or 0 for r in rs) for k in keys}
    out={"runtime":RUNTIME,"samples":rows,"totals":agg(rows),
         "embedded_check_totals":agg(rows_embedded),
         "basis":"tokens/statements 僅 resolved procs；unresolved thunk 不計分母；restored=BOS 切分段內 token 全 proven-oplen 且語意證實"}
    here=os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here,"quantify_vb4.json"),"w",encoding="utf-8") as f:
        json.dump(out,f,ensure_ascii=False,indent=1)
    for r in rows: print(r)
    print("TOTALS",out["totals"])
    print("EMBEDDED",out["embedded_check_totals"])
