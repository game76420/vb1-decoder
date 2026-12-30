import collections
ARRAY_TAGS=(-15103,-15102,-15101,-15100)
VAR_MN={"LOAD_LOCAL_VARIANT_C","LOAD_LOCAL_TYPED","STORE_LOCAL_VARIANT_B","LOAD_LOCAL_VARIANT"}
SLOTS=(2,4,8,16)
def candidates_at(words,start,frame_bytes):
    out=[]; maxn=max(1,frame_bytes//2)
    def finish(frames,tags,pos):
        n=len(frames)
        def recb(idx,next_frame,assigned_rev):
            if idx<0:
                assigned=list(reversed(assigned_rev))
                slot0=frame_bytes-(assigned[0]-6)
                if slot0 not in SLOTS: return
                slots=[slot0]+[assigned[k-1]-assigned[k] for k in range(1,n)]
                if any(s not in SLOTS for s in slots): return
                for tag,slot in zip(tags,slots):
                    if tag in ("variant","variant_placeholder") and slot not in (4,16): return
                    if tag and tag.startswith("array") and slot!=4: return
                if assigned[0]>400: return
                out.append((tuple(assigned),tuple(slots),tuple(tags),tuple(pos)))
                return
            fr=frames[idx]
            if idx==n-1:
                if fr is not None and fr!=6: return
                recb(idx-1,6,[6]); return
            if fr is not None:
                if fr-next_frame not in SLOTS: return
                recb(idx-1,fr,assigned_rev+[fr])
            else:
                for slot in SLOTS:
                    recb(idx-1,next_frame+slot,assigned_rev+[next_frame+slot])
        recb(n-1,None,[])
    def rec(i,frames,tags,pos,known_span):
        if len(frames)>=maxn and not (frames and frames[-1]==6): 
            # still allow finish check below via opts? depth cap
            if len(frames)>maxn: return
        if i>=len(words) or len(frames)>maxn: return
        w=words[i]; opts=[]
        if 6<=w<=400 and w%2==0:
            # first frame must satisfy slot0
            if not frames and frame_bytes-(w-6) not in SLOTS: return
            opts.append((w,None,i+1))
            if i+1<len(words) and words[i+1]==0: opts.append((w,"variant",i+2))
            if i+2<len(words) and 0<=words[i+1]<=8 and words[i+2] in ARRAY_TAGS:
                opts.append((w,f"array:{words[i+1]}",i+3))
        elif w==0:
            opts.append((None,"placeholder",i+1))
            if i+1<len(words) and words[i+1]==0: opts.append((None,"variant_placeholder",i+2))
            if i+2<len(words) and 0<=words[i+1]<=8 and words[i+2] in ARRAY_TAGS:
                opts.append((None,f"array_placeholder:{words[i+1]}",i+3))
        else:
            return
        for fr,tag,ni in opts:
            if frames and frames[-1] is not None and fr is not None:
                d=frames[-1]-fr
                if d not in SLOTS: continue
                span=known_span+d
            else:
                span=known_span
            if span>frame_bytes: continue
            nf=frames+[fr]; nt=tags+[tag]; np_=pos+[i]
            if fr==6:
                finish(nf,nt,np_)
            elif fr is None:
                finish(nf,nt,np_)
                if len(nf)<maxn: rec(ni,nf,nt,np_,span)
            else:
                if len(nf)<maxn: rec(ni,nf,nt,np_,span)
    rec(start,[],[],[],0)
    return list(dict.fromkeys(out))
def scan2(words,lo,hi,frame_bytes,anchors,access_mn_by_pos=None,call_nargs=None,nparam_proven=None):
    cands={}
    first_frames={6+frame_bytes-s for s in SLOTS}
    starts=[]
    for start in range(lo,hi):
        w=words[start]
        if w in first_frames or w==0:
            starts.append(start)
    if anchors:
        amin=min(a[0] for a in anchors); amax=max(a[0] for a in anchors)
        starts=[s for s in starts if amin-3*max(1,frame_bytes//2)-3<=s<=amin]
    for start in starts:
        for frames,slots,tags,pos in candidates_at(words,start,frame_bytes):
            if pos[-1]>=hi+3: pass
            if start>0:
                prev=words[start-1]
                if 6<=prev<=400 and prev%2==0 and prev>frames[0] and prev-frames[0] in SLOTS: continue
                if prev in ARRAY_TAGS and start>=3:
                    pf=words[start-3]
                    if pf==0 or (6<=pf<=400 and pf>frames[0] and pf-frames[0] in SLOTS): continue
                if prev==0 and start>=2:
                    pf=words[start-2]
                    if 6<=pf<=400 and pf>frames[0] and pf-frames[0] in SLOTS: continue
            ok=True; posmap={p:(f,t) for p,f,t in zip(pos,frames,tags)}
            for wi,fr in anchors:
                if wi not in posmap or posmap[wi][0]!=fr or (posmap[wi][1] and "placeholder" in str(posmap[wi][1])):
                    ok=False; break
            if not ok: continue
            if access_mn_by_pos:
                for p,f,t in zip(pos,frames,tags):
                    mn=access_mn_by_pos.get(p)
                    if not mn: continue
                    if t=="variant":
                        if not mn<=VAR_MN: ok=False
                    elif t is None or (t and t.startswith("array")):
                        if mn<=VAR_MN: ok=False
                    if t and "placeholder" in t: ok=False
                if not ok: continue
            if call_nargs is not None and len(frames)!=call_nargs: continue
            if nparam_proven is not None and len(frames)!=nparam_proven: continue
            cands.setdefault((frames,slots,tags),pos)
    return cands
# v2 access-aware: monkeypatch candidates_at/scan2 with pruning
_orig_candidates_at=candidates_at
def candidates_at2(words,start,frame_bytes,access=None,anchor_pos=None):
    out=[]; maxn=max(1,frame_bytes//2)
    access=access or {}; anchor_pos=anchor_pos or set()
    def finish(frames,tags,pos):
        n=len(frames)
        def recb(idx,next_frame,assigned_rev):
            if idx<0:
                assigned=list(reversed(assigned_rev))
                slot0=frame_bytes-(assigned[0]-6)
                if slot0 not in SLOTS: return
                slots=[slot0]+[assigned[k-1]-assigned[k] for k in range(1,n)]
                if any(s not in SLOTS for s in slots): return
                for tag,slot in zip(tags,slots):
                    if tag in ("variant","variant_placeholder") and slot not in (4,16): return
                    if tag and tag.startswith("array") and slot!=4: return
                if assigned[0]>400: return
                out.append((tuple(assigned),tuple(slots),tuple(tags),tuple(pos)))
                return
            fr=frames[idx]
            if idx==n-1:
                if fr is not None and fr!=6: return
                recb(idx-1,6,[6]); return
            if fr is not None:
                if fr-next_frame not in SLOTS: return
                recb(idx-1,fr,assigned_rev+[fr])
            else:
                for slot in SLOTS:
                    recb(idx-1,next_frame+slot,assigned_rev+[next_frame+slot])
        recb(n-1,None,[])
    def rec(i,frames,tags,pos):
        if i>=len(words) or len(frames)>maxn: return
        w=words[i]; opts=[]
        if 6<=w<=400 and w%2==0:
            if not frames and frame_bytes-(w-6) not in SLOTS: return
            opts.append((w,None,i+1))
            if i+1<len(words) and words[i+1]==0: opts.append((w,"variant",i+2))
            if i+2<len(words) and 0<=words[i+1]<=8 and words[i+2] in ARRAY_TAGS:
                opts.append((w,f"array:{words[i+1]}",i+3))
        elif w==0:
            if i in anchor_pos: return
            opts.append((None,"placeholder",i+1))
            if i+1<len(words) and words[i+1]==0: opts.append((None,"variant_placeholder",i+2))
            if i+2<len(words) and 0<=words[i+1]<=8 and words[i+2] in ARRAY_TAGS:
                opts.append((None,f"array_placeholder:{words[i+1]}",i+3))
        else:
            return
        mn=access.get(i)
        for fr,tag,ni in opts:
            if mn:
                if tag=="variant" and not mn<=VAR_MN: continue
                if (tag is None or (tag and tag.startswith("array"))) and mn<=VAR_MN: continue
                if tag and "placeholder" in tag: continue
            if frames and frames[-1] is not None and fr is not None and frames[-1]-fr not in SLOTS: continue
            nf=frames+[fr]; nt=tags+[tag]; np_=pos+[i]
            if fr==6:
                finish(nf,nt,np_)
            elif fr is None:
                finish(nf,nt,np_)
                if len(nf)<maxn: rec(ni,nf,nt,np_)
            else:
                if len(nf)<maxn: rec(ni,nf,nt,np_)
    rec(start,[],[],[])
    return list(dict.fromkeys(out))
def scan2(words,lo,hi,frame_bytes,anchors,access_mn_by_pos=None,call_nargs=None,nparam_proven=None):
    cands={}
    first_frames={6+frame_bytes-s for s in SLOTS}
    anchor_pos={a[0] for a in anchors}
    starts=[s for s in range(lo,hi) if words[s] in first_frames or (words[s]==0 and anchors)]
    if anchors:
        amin=min(anchor_pos)
        starts=[s for s in starts if amin-3*max(1,frame_bytes//2)-3<=s<=amin]
    for start in starts:
        for frames,slots,tags,pos in candidates_at2(words,start,frame_bytes,access_mn_by_pos,anchor_pos):
            if start>0:
                prev=words[start-1]
                if 6<=prev<=400 and prev%2==0 and prev>frames[0] and prev-frames[0] in SLOTS: continue
                if prev in ARRAY_TAGS and start>=3:
                    pf=words[start-3]
                    if pf==0 or (6<=pf<=400 and pf>frames[0] and pf-frames[0] in SLOTS): continue
                if prev==0 and start>=2:
                    pf=words[start-2]
                    if 6<=pf<=400 and pf>frames[0] and pf-frames[0] in SLOTS: continue
            posmap={p:(f,t) for p,f,t in zip(pos,frames,tags)}
            if any(wi not in posmap or posmap[wi][0]!=fr for wi,fr in anchors): continue
            if call_nargs is not None and len(frames)!=call_nargs: continue
            if nparam_proven is not None and len(frames)!=nparam_proven: continue
            cands.setdefault((frames,slots,tags),pos)
    return cands
# v3: slot/mn consistency + array access + maximal end per frames
SLOT_MN={2:{"LOAD_LOCAL_INT","LOAD_LOCAL_INT_B","STORE_LOCAL_INT","STORE_LOCAL_INT_C","LOAD_LOCAL_ADDR_B"},
4:{"LOAD_LOCAL_FAR","LOAD_LOCAL_STRING_DEREF","STORE_LOCAL_WORD_C","LOAD_LOCAL_LONG","LOAD_LOCAL_SINGLE_B","STORE_LOCAL_SINGLE_C","LOAD_LOCAL_VARIANT_C","LOAD_LOCAL_DESC_FAR","LOAD_LOCAL_STRING_B","LOAD_FAR_OBJECT_LOCAL","LOAD_LOCAL_DOUBLE_B","STORE_LOCAL_DOUBLE_C","LOAD_LOCAL_FAR_DWORD"},
8:{"LOAD_LOCAL_DOUBLE_B","STORE_LOCAL_DOUBLE_C","LOAD_LOCAL_DOUBLE","STORE_LOCAL_DOUBLE"},
16:{"LOAD_LOCAL_TYPED","STORE_LOCAL_VARIANT_B"}}
def scan2(words,lo,hi,frame_bytes,anchors,access_mn_by_pos=None,call_nargs=None,nparam_proven=None,array_access_by_pos=None):
    cands={}
    first_frames={6+frame_bytes-s for s in SLOTS}
    anchor_pos={a[0] for a in anchors}
    starts=[s for s in range(lo,hi) if words[s] in first_frames or (words[s]==0 and anchors)]
    if anchors:
        amin=min(anchor_pos)
        starts=[s for s in starts if amin-3*max(1,frame_bytes//2)-3<=s<=amin]
    access_mn_by_pos=access_mn_by_pos or {}
    array_access_by_pos=array_access_by_pos or {}
    for start in starts:
        for frames,slots,tags,pos in candidates_at2(words,start,frame_bytes,access_mn_by_pos,anchor_pos):
            if start>0:
                prev=words[start-1]
                if 6<=prev<=400 and prev%2==0 and prev>frames[0] and prev-frames[0] in SLOTS: continue
                if prev in ARRAY_TAGS and start>=3:
                    pf=words[start-3]
                    if pf==0 or (6<=pf<=400 and pf>frames[0] and pf-frames[0] in SLOTS): continue
                if prev==0 and start>=2:
                    pf=words[start-2]
                    if 6<=pf<=400 and pf>frames[0] and pf-frames[0] in SLOTS: continue
            posmap={p:(f,t) for p,f,t in zip(pos,frames,tags)}
            if any(wi not in posmap or posmap[wi][0]!=fr for wi,fr in anchors): continue
            ok=True
            for p,f,t,slot in zip(pos,frames,tags,slots):
                mn=access_mn_by_pos.get(p)
                if mn and not mn<=SLOT_MN.get(slot,set()): ok=False; break
                amn=array_access_by_pos.get(p)
                if amn:
                    if not (t and t.startswith("array")): ok=False; break
                if mn and t and t.startswith("array"): ok=False; break
            if not ok: continue
            if call_nargs is not None and len(frames)!=call_nargs: continue
            if nparam_proven is not None and len(frames)!=nparam_proven: continue
            key=(frames,slots,tags)
            end=pos[-1]+(3 if tags[-1] and tags[-1].startswith("array") else 2 if tags[-1] in ("variant","variant_placeholder") else 1)
            if key not in cands or end>cands[key][1]:
                cands[key]=(pos,end)
    # maximal end among same frames+slots
    byframes={}
    for (frames,slots,tags),(pos,end) in cands.items():
        k=(frames,slots)
        if k not in byframes or end>byframes[k][2]:
            byframes[k]=((frames,slots,tags),pos,end)
    # if multiple tags same frames+slots+end, keep all (ambiguous)
    out={}
    maxend={k:v[2] for k,v in byframes.items()}
    for (frames,slots,tags),(pos,end) in cands.items():
        if end==maxend[(frames,slots)]:
            out[(frames,slots,tags)]=pos
    return out
