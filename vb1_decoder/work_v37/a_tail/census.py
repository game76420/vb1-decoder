#!/usr/bin/env python3
"""v37A 普查:目標樣本 unknown/family/partial 敘述。只靜態分析不執行樣本。
用法 census.py [decoder.py] [out.json] [name,...]"""
import collections, importlib.util, json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v19","b"))
import collect as C
ALL=[("MINICAL","work_v36/e_blind/samples/MEDLEY_SE130040/extracted/MINICAL.EXE",2),
 ("FONTPRT2","work_v36/e_blind/samples/FONTPRT2_ZIP/extracted/FONTPRT2.EXE",2),
 ("VBTEST2","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB3/TEST2/VBTEST2.EXE",3),
 ("TRAP","work_v36/e_blind/samples/win3_TrapShot/extracted/TRAP.EXE",3),
 ("ELIM1","work_v36/e_blind/samples/EliminationWhist/extracted/ELIM1.EXE",3),
 ("WINLABEL","work_v35/e_blind/samples/WLAB1B_ZIP/extracted/WINLABEL.EXE",3),
 ("MP1","work_v35/e_blind/samples/MSGPAD20_ZIP/extracted/MP1.EXE",2),
 ("ADDER30","work_v35/e_blind/samples/ADDER30_ZIP/extracted/ADDER30.EXE",3)]
def load(p):
    s=importlib.util.spec_from_file_location("cdec",p)
    m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def main():
    decpath=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 else os.path.join(HERE,"vb1_decoder.py")
    out=sys.argv[2] if len(sys.argv)>2 else os.path.join(HERE,"census.json")
    names=sys.argv[3].split(",") if len(sys.argv)>3 else None
    samples=[s for s in ALL if not names or s[0] in names]
    src=open(decpath,encoding="utf-8").read()
    if "_CENSUS" not in src:
        anchor="""        _delta_reasons = [k for k, v in reasons.items()
                          if v > _before_reasons.get(k, 0)]"""
        assert src.count(anchor)==1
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
        open(tmp,"w",encoding="utf-8").write(src); decpath=tmp
    DEC=load(decpath)
    allrows=[]
    for name,rel,ver in samples:
        DEC._CENSUS.clear()
        r=DEC.analyze(os.path.join(ROOT,rel),os.path.join(ROOT,C.RT[ver]))
        rows=[dict(c,sample=name) for c in DEC._CENSUS]
        t=r["totals"]
        print(name,"VB%d"%ver,"stmts",t.get("pseudo_statements"),"restored",t.get("pseudo_restored"),
              "partial",t.get("pseudo_partial"),"desync",t.get("desyncs"),"census rows",len(rows))
        allrows+=rows
    json.dump(allrows,open(out,"w",encoding="utf-8"),ensure_ascii=False)
    cnt=collections.Counter(); tok=collections.Counter()
    for c in allrows:
        for r in c["reasons"]: cnt[(c["sample"],r)]+=1
        if c["partial"] and not c["reasons"]: cnt[(c["sample"],"PARTIAL_NO_REASON")]+=1
        for i in c["insns"]:
            if not i[2] or "FAMILY" in i[2] or i[4] or "GUESS" in i[2]:
                tok[(c["sample"],c["ver"],i[1],i[2])]+=1
    print("reasons",cnt.most_common())
    print("unknown/family/guess tokens:")
    for k,v in tok.most_common(): print(" ",k,v)
if __name__=="__main__": main()
