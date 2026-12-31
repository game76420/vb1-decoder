#!/usr/bin/env python3
"""v36A 普查:unknown/family 4 支。只靜態分析不執行樣本。
用法 census.py [decoder.py] [out.json]  (預設 census_decoder.py / census.json)
若給一般 decoder（無 _CENSUS）則即時套 hook 產生 census 副本。"""
import collections, importlib.util, json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v19","b"))
import collect as C
SAMPLES=[("ADDER30","work_v35/e_blind/samples/ADDER30_ZIP/extracted/ADDER30.EXE",3),
 ("WINLABEL","work_v35/e_blind/samples/WLAB1B_ZIP/extracted/WINLABEL.EXE",3),
 ("PROJCTIL","work_v35/e_blind/samples/MEDLEY_SE160068/extracted/PROJCTIL.EXE",2),
 ("MP1","work_v35/e_blind/samples/MSGPAD20_ZIP/extracted/MP1.EXE",2)]
def load(p):
    s=importlib.util.spec_from_file_location("cdec",p)
    m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def main():
    decpath=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 else os.path.join(HERE,"census_decoder.py")
    out=sys.argv[2] if len(sys.argv)>2 else os.path.join(HERE,"census.json")
    src=open(decpath,encoding="utf-8").read()
    if "_CENSUS" not in src:
        anchor="""        _delta_reasons = [k for k, v in reasons.items()
                          if v > _before_reasons.get(k, 0)]"""
        assert src.count(anchor)==1
        src=src.replace(anchor,anchor+"""
        if _delta_reasons:
            _CENSUS.append({"proc":proc_name,"ver":version,"seg":seg_idx,
              "reasons":list(_delta_reasons),"parts":list(parts),
              "notes":list(stmt_notes),"prev_depth":prev_depth,
              "stack_after":list(stack),"rendered":bool(rendered_parts),
              "insns":[(i["off"],hex(i["token"]),i["mnemonic"],list(i["operands"]),bool(i.get("family"))) for i in stmt]})""")
        src=src.replace("def _vb23_pseudo_proc(","_CENSUS=[]\ndef _vb23_pseudo_proc(",1)
        tmp=os.path.join(HERE,"_census_tmp_decoder.py")
        open(tmp,"w",encoding="utf-8").write(src); decpath=tmp
    DEC=load(decpath)
    allrows=[]
    for name,rel,ver in SAMPLES:
        DEC._CENSUS.clear()
        r=DEC.analyze(os.path.join(ROOT,rel),os.path.join(ROOT,C.RT[ver]))
        rows=[dict(c,sample=name) for c in DEC._CENSUS
              if "unknown" in c["reasons"] or "family" in c["reasons"]]
        t=r["totals"]
        print(name,"VB%d"%ver,"stmts",t.get("pseudo_statements"),"restored",t.get("pseudo_restored"),
              "desync",t.get("desyncs"),"unknown/family stmts",len(rows))
        allrows+=rows
    json.dump(allrows,open(out,"w",encoding="utf-8"),ensure_ascii=False)
    cnt=collections.Counter(); tok=collections.Counter()
    for c in allrows:
        for r in c["reasons"]: cnt[(c["sample"],r)]+=1
        for i in c["insns"]:
            if not i[2] or "FAMILY" in i[2] or i[4]:
                tok[(c["sample"],c["ver"],i[1],i[2])]+=1
    print("reasons",cnt.most_common())
    print("unknown/family tokens:")
    for k,v in tok.most_common(): print(" ",k,v)
if __name__=="__main__": main()
