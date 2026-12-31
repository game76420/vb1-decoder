import sys,struct,re,collections
sys.path.insert(0,'.')
import vb1_decoder as D
from handler_sim import simulate,CODE
ROOT='../..'
SAMPLES=[("QUOTEDAY","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/QUOTEDAY.EXE"),
("WORDADAY","work_v38/f_vb4/samples/WORD10_4_ZIP/unpacked/WORDADAY.EXE"),
("APHVB423","work_v38/f_vb4/samples/APHVB423_ZIP/unpacked/APHVB423.EXE"),
("RUMMY516","work_v38/f_vb4/samples/MRUMMY/unpacked/rummy516.EXE"),
("GINRUM16","work_v38/f_vb4/samples/GINRMM/unpacked/GINRUM16.EXE"),
("TDEMO40","work_v35/e_blind/samples/TREELIST_ZIP/extracted/TDEMO40.EXE"),
("T1VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T1VB416.EXE"),
("T2VB416","work_v36/e_blind/samples/AINET122_ZIP/extracted/DLL/VB4/16BIT/T2VB416.EXE"),
("fishoot","work_v37/e_blind/samples/fishoot/extracted/fishoot.exe"),
("ctltk16","work_v38/e_blind/samples/CTLTK16_ZIP/extracted/ctltk16.exe"),
("SETUP1","work_v38/f_vb4/samples/QUOTE10_ZIP/unpacked/SETUP1.EXE")]
pat=re.compile(rb'\xb9(..)\x3d\x33\xc9\xb8(..)\xba(..)\xea(....)(....)',re.S)
simcache={}
def token_info(tok):
    if tok not in simcache:
        r=simulate(tok)
        terms=r.get('terminals',[])
        nxt=sorted(set(si for k,si,*_ in terms if k=='next' and si is not None))
        var=any(k=='next' and si is None for k,si,*_ in terms)
        # branch tokens: operand is branch offset, linear oplen=2
        if tok in (0x1474,0x147c,0x148b,0x3d79):
            nxt=[(4,0)]; var=False
        ret=any(k=='ret' for k,si,*_ in terms)
        bad=any(k in ('unknown_insn','oob','far_jmp','jmp_rm') for k,si,*_ in terms)
        # oplen = advance-2
        oplens=[(c-2,k) for c,k in nxt if c>=2]  # (const,coeff of op0)
        simcache[tok]=dict(oplens=oplens,var=var,ret=ret,bad=bad,terms=terms)
    return simcache[tok]
def procs_of(p):
    data=open(p,'rb').read(); ne=D.NEFile(data)
    segs={s['index']:ne.segment_bytes(s) for s in ne.segments if s['flags']&0x10}
    out=[]; unresolved=0
    for s in ne.segments:
        b=ne.segment_bytes(s)
        for m in pat.finditer(b):
            cx,ax,dx=[struct.unpack('<H',m.group(i))[0] for i in (1,2,3)]; cands=[]
            for idx,bb in segs.items():
                if ax+0x24<=len(bb) and ax>=2:
                    w=lambda o,bb=bb: struct.unpack_from('<H',bb,o)[0]
                    if w(ax-2)==0x1069 and w(ax+6) in (22,26,30,34,38,42,46,50) and w(ax) in (4,8,12,16,20,24,28) and 0<w(ax+4)<=ax:
                        cands.append((idx,w(ax+4)))
            if len(cands)==1:
                idx,plen=cands[0]; out.append((idx,ax-plen,ax,segs[idx]))
            else: unresolved+=1
    return out,unresolved
def decode_proc(seg,start,end,b):
    # DP backward: best (proven,inferred) from pos to end
    from functools import lru_cache
    sys.setrecursionlimit(100000)
    # iterative DP from end
    best={end:(0,0,None)}  # pos -> (proven_tokens,total_tokens,nextpos)
    for pos in range(end-2,start-1,-2):
        tok=struct.unpack_from('<H',b,pos)[0]; info=token_info(tok)
        cands=[]
        op0=struct.unpack_from('<H',b,pos+2)[0] if pos+4<=end else 0
        proven_oplens=[c+k*op0 for c,k in info['oplens']]
        if info['ret'] and not proven_oplens: cands=[(0,True)]
        elif proven_oplens:
            cands=[(o,True) for o in proven_oplens]
        if not cands:
            cands+= [(o,False) for o in range(0,18,2) if o not in proven_oplens]
        bb=None
        for oplen,proven in cands:
            np=pos+2+oplen
            if np in best:
                cand=(best[np][0]+(1 if proven else 0),best[np][1]+1,np,oplen,proven,tok)
                if bb is None or (cand[0],-cand[1])>(bb[0],-bb[1]): bb=cand
        if bb: best[pos]=bb
    if start not in best: return None
    toks=[]; pos=start
    while pos<end:
        _,_,np,oplen,proven,tok=best[pos]
        toks.append((pos,tok,oplen,proven)); pos=np
    return toks
for name,rel in SAMPLES:
    procs,unres=procs_of(f"{ROOT}/{rel}")
    tot=prov=desync=0; tokfreq=collections.Counter(); infreq=collections.Counter()
    for seg,start,end,b in procs:
        toks=decode_proc(seg,start,end,b)
        if toks is None: desync+=1; continue
        tot+=len(toks); prov+=sum(1 for t in toks if t[3])
        for pos,tok,oplen,proven in toks:
            tokfreq[tok]+=1
            if not proven: infreq[tok]+=1
    print(name,"procs",len(procs),"unresolved_thunks",unres,"desync_procs",desync,
          "tokens",tot,"proven_oplen",prov,f"{100*prov/tot:.2f}%" if tot else "-",
          "distinct_tokens",len(tokfreq),"inferred_distinct",len(infreq),
          "top_inferred",[(hex(k),v) for k,v in infreq.most_common(8)])
