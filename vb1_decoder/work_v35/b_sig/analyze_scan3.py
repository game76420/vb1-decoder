import json, collections, sys
sys.path.insert(0,"work_v35/b_sig")
from scan2_proto import scan2
rows=json.load(open("work_v35/b_sig/census_v35.json"))
stats=collections.Counter(); examples=collections.defaultdict(list)
for r in rows:
    procs=r.get("procs",[])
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
            if not p["frame"] or p["event"]: continue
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
            anchors=sorted(set(anchors))
            array_access={}
            for m,ops in zip(p["mn"],p["operands"]):
                if "ARRAY" in m and ops and len(ops)>=2 and ops[1]>=4:
                    wi=(ops[1]-4)//2
                    if wi<len(words): array_access.setdefault(wi,set()).add(m)
            call=p["call_nargs"][0] if len(p["call_nargs"])==1 else None
            npv=p["nparam"] if p["np"] else None
            cands=scan2(words,lo,hi,p["frame"],anchors,access,call,npv,array_access)
            cat="full" if p["full"] else "inc"
            if len(cands)==1:
                frames=next(iter(cands))[0]
                if p["np"] and p["nparam"] is not None:
                    key=(cat,"unique_ok" if len(frames)==p["nparam"] else "unique_bad")
                else: key=(cat,"unique_np_unproven")
                stats[key]+=1
                if key[1]!="unique_ok" and len(examples[key])<10:
                    examples[key].append((p["sample"],p["name"],p["frame"],next(iter(cands)),p["nparam"],p["call_nargs"]))
            elif len(cands)>1:
                stats[(cat,"multi")]+=1
                if cat=="inc" and len(examples[(cat,"multi")])<10:
                    examples[(cat,"multi")].append((p["sample"],p["name"],p["frame"],list(cands)[:4],p["nparam"],p["call_nargs"]))
            else: stats[(cat,"none")]+=1
for k in sorted(stats): print(k,stats[k])
for k in sorted(examples):
    print("\n",k)
    for e in examples[k]: print(" ",e)
