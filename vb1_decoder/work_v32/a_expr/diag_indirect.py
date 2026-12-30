import importlib.util, json, os, sys, struct, collections
ROOT=os.path.abspath("../..")
sys.path.insert(0,os.path.join(ROOT,"work_v19","b")); import collect as C
spec=importlib.util.spec_from_file_location("d","vb1_decoder.py"); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
d=json.load(open("quant_before.json"))
for name in sys.argv[1].split(","):
    s=[x for x in d['samples'] if x['name']==name][0]
    data=open(os.path.join(ROOT,s['rel']),"rb").read()
    rt=open(os.path.join(ROOT,C.RT[s['ver']]),"rb").read()
    # replicate analyze_vb23 head
    ne=m.NEFile(data, os.path.basename(s['rel']))
    handler=m.Vb23Handler(rt,s['ver'])
    code_segs=[x for x in ne.segments if x["index"]>=4 and not (x["flags"]&0x0100)]
    seg_data=[]
    for seg in code_segs:
        code=ne.segment_bytes(seg); insns,des=m._vb23_decode_segment(code,handler,s['ver'])
        seg_data.append({"seg":seg,"code":code,"insns":insns,"desync":des,"procs":m._vb23_split_procs(insns,len(code))})
    counts={x["seg"]["index"]:len(x["procs"]) for x in seg_data}
    seg3info=m._vb23_parse_seg3(ne,s['ver'],counts)
    print(name,"segs",counts,"proc_recs",len(seg3info.get("proc_records") or {}),"ext",len(seg3info.get("ext_records") or {}))
    seg3=ne.segment_bytes(ne.segments[2])
    gw=struct.unpack_from("<32H",seg3,136); print(" global w0,w15",gw[0],gw[15])
    md=gw[15] if gw[0]==22 and gw[15] not in (0,0xffff) else 72
    chain=[]; seen=set()
    while md!=0xffff and md not in seen and md+64<=len(seg3):
        seen.add(md); w=list(struct.unpack_from("<32H",seg3,md))
        print("  md",md,"w0",w[0],"w13",w[13],"w15",w[15],"w21",hex(w[21]),"w29",w[29])
        if w[0]!=22 or w[21]!=0xfffd or w[29] not in (256,4352): break
        chain.append((md,w)); md=w[15]
    imap=m._vb23_id2_indirect_map(ne,seg3info,seg_data,m.VB23_INDIRECT_CALL_TOKENS[s['ver']])
    print(" imap",sorted(imap.items())[:40],len(imap))
    # unresolved slots
    slots=collections.Counter()
    for x in seg_data:
        for i in x['insns']:
            if i['token'] in m.VB23_INDIRECT_CALL_TOKENS[s['ver']] and len(i['operands'])>=2:
                if (x['seg']['index'],i['operands'][1]) not in imap:
                    slots[(x['seg']['index'],i['operands'][0],i['operands'][1])]+=1
    print(" unresolved",slots)
