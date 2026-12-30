import json, collections, sys, importlib.util
sys.path.insert(0,"work_v35/b_sig")
from scan2_proto import scan2
s=importlib.util.spec_from_file_location("dec","work_v35/b_sig/backup_v34_decoder.py")
DEC=importlib.util.module_from_spec(s); s.loader.exec_module(DEC)
rows=json.load(open("work_v35/b_sig/census_v35.json"))
SLOT_OK={("Integer",True):4,("String",False):4,("Single",False):4,("Object",None):4,("Variant",True):4,("Long",False):4,("Integer",False):2}
gt=collections.defaultdict(collections.Counter); gt_strict=collections.defaultdict(collections.Counter)
for r in rows:
    procs=r.get("procs",[])
    if not procs: continue
    bydesc={p["desc"]:p for p in procs if p["desc"] is not None}
    # scan2 tags per proc
    tags_by_desc={}
    groups=collections.OrderedDict()
    for p in procs: groups.setdefault(p["w10"],[]).append(p)
    for w10,items in groups.items():
        words=r["tpl_words"].get(str(w10)) or []
        if not words: continue
        ranges=[]
        for p in items:
            ops=[o for o in p["ops_uniq"] if o>=4]
            ranges.append(((min(ops)-4)//2,(max(ops)-4)//2) if ops else None)
        for i,p in enumerate(items):
            if p["event"] or not p["frame"]: continue
            lo=0
            for k in range(i-1,-1,-1):
                if ranges[k]: lo=ranges[k][1]+1; break
            hi=len(words)
            for k in range(i+1,len(items)):
                if ranges[k]: hi=ranges[k][0]; break
            anchors=[]; access={}
            uniq=set(p["ops_uniq"])
            for m,ops in zip(p["mn"],p["operands"]):
                if "LOCAL" in m and ops and ops[0] in uniq and ops[0]>=4:
                    wi=(ops[0]-4)//2
                    if wi<len(words) and 6<=words[wi]<=400 and words[wi]%2==0:
                        anchors.append((wi,words[wi])); access.setdefault(wi,set()).add(m)
            array_access={}
            for m,ops in zip(p["mn"],p["operands"]):
                if "ARRAY" in m and ops and len(ops)>=2 and ops[1]>=4:
                    wi=(ops[1]-4)//2
                    if wi<len(words): array_access.setdefault(wi,set()).add(m)
            call=p["call_nargs"][0] if len(p["call_nargs"])==1 else None
            npv=p["nparam"] if p["np"] else None
            cands=scan2(words,lo,hi,p["frame"],sorted(set(anchors)),access,call,npv,array_access)
            if len(cands)==1:
                (frames,slotw,tags),pos=next(iter(cands.items()))
                tags_by_desc[p["desc"]]=(slotw,tags,pos,access)
    for p in procs:
        ins=[{"mnemonic":m,"operands":ops} for m,ops in zip(p["mn"],p["operands"])]
        for i,insn in enumerate(ins):
            m=insn["mnemonic"] or ""; ops=insn["operands"] or []
            if m not in ("CALL_PROC","CALL_DESC") or len(ops)<2 or ops[0]<=0: continue
            callee=bydesc.get(ops[1])
            if not callee or not callee["full"] or callee["event"]: continue
            if ops[0]!=callee["nparam"]: continue
            mk=DEC._vb32_caller_markers(ins,i)
            if len(mk)!=ops[0]: continue
            for pos,(t,b) in enumerate(mk):
                if not t: continue
                true=(callee["types"][pos],callee["byref"][pos])
                gt[(t,b)][true]+=1
                info=tags_by_desc.get(ops[1])
                if info:
                    slotw,tags,poslist,access=info
                    if pos<len(tags) and tags[pos] is None and SLOT_OK.get((t,b))==slotw[pos]:
                        mn=access.get(poslist[pos],set())
                        ACC={"Integer":{"LOAD_LOCAL_LONG","LOAD_LOCAL_FAR_DWORD","LOAD_LOCAL_FAR","LOAD_LOCAL_STRING_DEREF","STORE_LOCAL_WORD_C"},
                             "String":{"LOAD_LOCAL_LONG"},"Long":{"LOAD_LOCAL_LONG","LOAD_LOCAL_FAR_DWORD"},
                             "Object":{"LOAD_LOCAL_DESC_FAR","LOAD_LOCAL_STRING_B","LOAD_FAR_OBJECT_LOCAL","LOAD_LOCAL_LONG"},
                             "Single":{"LOAD_LOCAL_SINGLE_B","STORE_LOCAL_SINGLE_C"},
                             "Variant":{"LOAD_LOCAL_VARIANT_C","LOAD_LOCAL_TYPED","STORE_LOCAL_VARIANT_B"}}
                        if mn and not mn<=ACC.get(t,set()): continue
                        gt_strict[(t,b)][true]+=1
print("per callsite GT")
for k,c in sorted(gt.items(),key=lambda kv:-sum(kv[1].values())): print(k,dict(c))
print("\nstrict (scan2 plain tag+slot+access) per callsite GT")
for k,c in sorted(gt_strict.items(),key=lambda kv:-sum(kv[1].values())): print(k,dict(c))
