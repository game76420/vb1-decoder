# v28 B: 未唯一解呼叫窗口 operand dump（靜態）
import importlib.util,os,sys,collections
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
sys.path.insert(0,os.path.join(ROOT,"work_v22"));sys.path.insert(0,os.path.join(ROOT,"work_v19","b"));sys.path.insert(0,os.path.join(ROOT,"work_v21"))
from collect147 import plan147
import collect as C
s=importlib.util.spec_from_file_location("dec",os.path.join(ROOT,"work_v28/b_declare/base_v27_decoder.py"))
D=importlib.util.module_from_spec(s);s.loader.exec_module(D)
TARGET={("Notebook23","WritePrivateProfileString"),("HelpColr","GetNearestColor"),
("ViaPrint","GetObject"),("QDialer","WinHelp"),("MegaJatsy","BitBlt"),
("FontMonster","WritePrivateProfileString"),("Spades27","WritePrivateProfileString"),
("IconWorks","GetNearestColor")}
seen=set()
for name,rel,ver,grp in plan147():
    if ver not in (2,3): continue
    exe=os.path.join(ROOT,rel);ne=D.NEFile(open(exe,'rb').read())
    handler,_,_=D._load_runtime(os.path.join(ROOT,C.RT[ver]),ver)
    sd=[]
    for seg in ne.segments:
        if seg["index"]<4 or (seg["flags"]&0x100): continue
        code=ne.segment_bytes(seg);insns,_=D._vb23_decode_segment(code,handler,ver)
        sd.append({"seg":seg,"code":code,"insns":insns,"procs":D._vb23_split_procs(insns,len(code))})
    counts={d["seg"]["index"]:len(d["procs"]) for d in sd}
    info=D._vb23_parse_seg3(ne,ver,counts)
    imap=D._vb23_id2_indirect_map(ne,info,sd,D.VB23_INDIRECT_CALL_TOKEN[ver])
    forms,proj,blob,skip=D._vb23_parse_forms(ne,ver)
    pool=D._vb23_parse_declare_pool(blob);sym={}
    if pool:
        for r in pool["records"]: sym[90+r["off"]-pool["pool_start"]]=r["name"]
    ext=info["ext_records"];names={o:sym.get(w[23]) for o,w in ext.items()}
    for d in sd:
        for p in d["procs"]:
            insns=p["insns"]
            tracked=D._vb23_declare_track_proc(insns,set(ext),D.VB23_DIRECT_CALL_TOKENS[ver],
                D.VB23_INDIRECT_CALL_TOKEN[ver],imap,d["seg"]["index"])
            wins=[]
            for i,ins in enumerate(insns):
                tok=ins["token"]
                if tok in D.VB23_DIRECT_CALL_TOKENS[ver] or tok==D.VB23_INDIRECT_CALL_TOKEN[ver]:
                    ops=ins["operands"];tgt=ops[1] if len(ops)>1 else None
                    desc=tgt if tok in D.VB23_DIRECT_CALL_TOKENS[ver] else imap.get((d["seg"]["index"],tgt))
                    if desc in ext:
                        j=i
                        while j>0 and not (insns[j]["mnemonic"] or "").startswith("BOS"): j-=1
                        wins.append(insns[j:i+1])
            for c,win in zip(tracked,wins):
                st,solved=D._vb23_declare_solve_call(c)
                key=(name,names.get(c["desc"]))
                if key in TARGET and st!="unique" and key not in seen:
                    seen.add(key)
                    print("==",key,st,c)
                    for x in win: print("  ",x["mnemonic"],x["operands"],hex(x["token"]))
                # also one unique example same target for contrast
                if key in TARGET and st=="unique" and (key+("u",)) not in seen:
                    seen.add(key+("u",))
                    print("== UNIQUE",key,c,solved)
                    for x in win: print("  ",x["mnemonic"],x["operands"],hex(x["token"]))
