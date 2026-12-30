import json, collections
rows=json.load(open("work_v35/b_sig/census_v35.json"))
def seq_at(words,start,frame,allow_zero_last=False):
    # returns (frames tuple, slots, tags tuple, end_index) or None
    frames=[]; tags=[]; i=start
    while i<len(words):
        w=words[i]
        if w==0 and allow_zero_last and frames and frames[-1]>6:
            # placeholder for frame 6
            if frames[-1]-6 not in (2,4,8,16): return None
            frames.append(6); tags.append(("zero_frame",)); i+=1
            break
        if w<6 or w%2 or w>400: return None
        if frames and not (frames[-1]>w and frames[-1]-w in (2,4,8,16)): return None
        frames.append(w); i+=1
        # optional tag
        tag=None
        if i<len(words) and words[i]==0:
            # 0 tag only if next word is a valid next frame or end-ish; consume as tag
            # lookahead: if next is frame continuing seq or w==6 (last)
            if w==6 or (i+1<len(words) and 6<=words[i+1]<w and words[i+1]%2==0 and w-words[i+1] in (2,4,8,16)):
                tag=("zero",); i+=1
            elif allow_zero_last and i+1<len(words) and words[i+1]==0:
                # [frame,0,0,0] variant + zero-frame last with tag
                tag=("zero",); i+=1
        elif i+1<len(words) and 0<=words[i]<=8 and words[i+1] in (-15103,-15102,-15101,-15100):
            tag=("array",words[i],words[i+1]); i+=2
        tags.append(tag)
        if w==6: break
    else:
        return None
    if not frames or frames[-1]!=6: return None
    if len(frames)==1: slots=[frame]
    else:
        slot0=frame-(frames[0]-6)
        slots=[slot0]+[frames[k]-frames[k+1] for k in range(len(frames)-2)]+[frames[-2]-6]
    if any(x not in (2,4,8,16) for x in slots): return None
    # maximal left
    if start>0:
        prev=words[start-1]
        if prev>frames[0] and prev%2==0 and prev-frames[0] in (2,4,8,16) and prev<=400:
            return None
        # prev tag pair belonging to a frame before start?
        if prev in (-15103,-15102,-15101) and start>=3:
            pf=words[start-3]
            if pf>frames[0] and pf%2==0 and pf-frames[0] in (2,4,8,16):
                return None
        if prev==0 and start>=2:
            pf=words[start-2]
            if pf>frames[0] and pf%2==0 and pf-frames[0] in (2,4,8,16) and pf<=400:
                return None
    return tuple(frames),tuple(slots),tuple(tags),i
def scan(words,lo,hi,frame,anchors,allow_zero_last=False):
    cands={}
    for start in range(lo,hi):
        got=seq_at(words,start,frame,allow_zero_last)
        if not got: continue
        frames,slots,tags,end=got
        # anchor word indices must match descriptor frame positions: recompute positions
        pos=[]; i=start
        for fr,tag in zip(frames,tags):
            pos.append(i)
            i+=1
            if tag and tag[0]=="zero": i+=1
            elif tag and tag[0]=="array": i+=2
            elif tag and tag[0]=="zero_frame": pass
        ok=True
        for wi,fr in anchors:
            if wi not in pos or frames[pos.index(wi)]!=fr: ok=False; break
        if ok: cands.setdefault(frames,(slots,tags,start))
    return cands
for allow_zero in (False,True):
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
                if not p["frame"]: continue
                lo=0
                for k in range(i-1,-1,-1):
                    if ranges[k]: lo=ranges[k][1]+1; break
                hi=len(words)
                for k in range(i+1,len(items)):
                    if ranges[k]: hi=ranges[k][0]; break
                anchors=[]
                for o in p["ops_uniq"]:
                    if o>=4:
                        wi=(o-4)//2
                        if wi<len(words) and 6<=words[wi]<=400 and words[wi]%2==0:
                            anchors.append((wi,words[wi]))
                anchors=sorted(set(anchors))
                cands=scan(words,lo,hi,p["frame"],anchors,allow_zero)
                cat="full" if p["full"] else "inc"
                if len(cands)==1:
                    frames=next(iter(cands))
                    if p["np"] and p["nparam"] is not None:
                        key=(cat,"unique_ok" if len(frames)==p["nparam"] else "unique_bad")
                    else: key=(cat,"unique_np_unproven")
                    stats[key]+=1
                    if key[1]!="unique_ok" and len(examples[key])<8:
                        examples[key].append((p["sample"],p["name"],p["frame"],frames,p["nparam"],cands[frames][1]))
                elif len(cands)>1: stats[(cat,"multi")]+=1
                else: stats[(cat,"none")]+=1
    print("\nallow_zero_last",allow_zero)
    for k in sorted(stats): print(k,stats[k])
    for k in sorted(examples):
        print(k)
        for e in examples[k]: print("  ",e)
