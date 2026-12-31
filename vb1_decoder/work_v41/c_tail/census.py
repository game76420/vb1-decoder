#!/usr/bin/env python3
"""v40C 普查:指定樣本 partial/reason 敘述。只靜態分析不執行樣本。
用法 census.py [decoder.py] [out.json] [name,...|ALL] [reason_substr]"""
import collections, importlib.util, json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v19","b")); sys.path.insert(0,HERE); sys.path.insert(0,os.path.join(ROOT,"work_v40"))
import collect as C
from quant_v40 import plan353
def load(p):
    s=importlib.util.spec_from_file_location("cdec",p)
    m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def instrument(decpath):
    src=open(decpath,encoding="utf-8").read()
    if "_CENSUS" in src: return decpath
    anchor="""        _delta_reasons = [k for k, v in reasons.items()
                          if v > _before_reasons.get(k, 0)]"""
    assert src.count(anchor)==1, src.count(anchor)
    src=src.replace(anchor,anchor+"""
        if _delta_reasons or partial:
            _CENSUS.append({"proc":proc_name,"ver":version,"seg":seg_idx,
              "reasons":list(_delta_reasons),"partial":bool(partial),
              "parts":list(parts),"notes":list(stmt_notes),
              "prev_depth":prev_depth,"stack_after":list(stack),
              "rendered":bool(rendered_parts),
              "insns":[(i["off"],hex(i["token"]),i["mnemonic"],list(i["operands"]),bool(i.get("family"))) for i in stmt]})""")
    src=src.replace("def _vb23_pseudo_proc(","_CENSUS=[]\ndef _vb23_pseudo_proc(",1)
    tmp=os.path.join(HERE,"_census_tmp_decoder.py")
    open(tmp,"w",encoding="utf-8").write(src); return tmp
def main():
    decpath=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 else os.path.join(HERE,"vb1_decoder.py")
    out=sys.argv[2] if len(sys.argv)>2 else os.path.join(HERE,"census.json")
    names=sys.argv[3].split(",") if len(sys.argv)>3 and sys.argv[3]!="ALL" else None
    rsub=sys.argv[4] if len(sys.argv)>4 else None
    plan=plan353()
    samples=[s for s in plan if not names or s[0] in names]
    DEC=load(instrument(decpath)); allrows=[]
    for name,rel,ver,grp in samples:
        DEC._CENSUS.clear()
        r=DEC.analyze(os.path.join(ROOT,rel),os.path.join(ROOT,C.RT[ver]))
        rows=[dict(c,sample=name,group=grp) for c in DEC._CENSUS]
        if rsub: rows=[c for c in rows if any(rsub in x for x in c["reasons"]) or
                       any(i[2] and rsub in i[2] for i in c["insns"])]
        t=r["totals"]
        print(name,"VB%d"%ver,grp,"stmts",t.get("pseudo_statements"),"restored",t.get("pseudo_restored"),
              "partial",t.get("pseudo_partial"),"desync",t.get("desyncs"),"rows",len(rows),flush=True)
        allrows+=rows
    json.dump(allrows,open(out,"w",encoding="utf-8"),ensure_ascii=False)
    cnt=collections.Counter(); tok=collections.Counter()
    for c in allrows:
        for r in c["reasons"]: cnt[r]+=1
        if c["partial"] and not c["reasons"]: cnt["PARTIAL_NO_REASON"]+=1
        for i in c["insns"]:
            if not i[2] or "FAMILY" in i[2] or i[4] or "GUESS" in i[2]:
                tok[(c["ver"],i[1],i[2])]+=1
    print("reasons",cnt.most_common())
    print("unknown/family/guess tokens:")
    for k,v in tok.most_common(): print(" ",k,v)
if __name__=="__main__": main()
