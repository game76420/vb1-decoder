import json, collections
rows=json.load(open("work_v34/b_sig_declare/census2_v34.json"))
# For full procs, param frame_offsets known; find op whose tpl word = frame, look at neighboring words
for delta in range(-6,9):
    corr=collections.defaultdict(collections.Counter)
    n=0
    for r in rows:
        if "procs" not in r: continue
        for p in r["procs"]:
            if not p["full"] or not p["frame_offsets"] or any(x is None for x in p["frame_offsets"]): continue
            words=r["tpl_words"].get(str(p["w10"]))
            if not words: continue
            # op index by frame
            fr2idx={}
            for o in p["ops_uniq"]:
                if o>=4:
                    wi=(o-4)//2
                    if wi < len(words) and words[wi] in p["frame_offsets"]:
                        fr2idx.setdefault(words[wi],wi)
            for fr,typ,byref in zip(p["frame_offsets"],p["types"],p["byref"]):
                wi=fr2idx.get(fr)
                if wi is None: continue
                j=wi+delta
                if 0<=j<len(words):
                    corr[words[j]][(typ,byref)]+=1; n+=1
    # purity: for each neighbor value, majority type share weighted
    tot=sum(sum(c.values()) for c in corr.values())
    maj=sum(max(c.values()) for c in corr.values())
    print(f"delta {delta:+d} n={tot} distinct={len(corr)} majority_purity={maj/tot:.3f}" if tot else delta)
    # top values
    top=sorted(corr.items(), key=lambda kv:-sum(kv[1].values()))[:8]
    for v,c in top: print("   ",v,dict(c.most_common(4)))
