#!/usr/bin/env python3
"""v39 F路盲測 probe: VB1-3 unknown/family token 普查 + desync 定位（v38 本體,只靜態分析）。
VB4 p-code token 未解,不適用(不填0冒充),僅列容器異常。"""
import collections,json,os,sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
sys.path.insert(0,HERE); import backup_v38_decoder as D
RT={1:"work_v3/orig/vbrun100.dll",2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
sel=json.load(open(os.path.join(HERE,"sources.json")))["selected"]
_only=os.environ.get("ONLY")
if _only: sel=[x for x in sel if x["name"] in _only.split(",")]
out=[]
for s in sel:
    if s["vb_version"]==4:
        row=dict(name=s["name"],vb_version=4,note="p-code token/desync/unknown/family 未解不適用")
        out.append(row); print(4,s["name"],row["note"],flush=True); continue
    r=D.analyze(os.path.join(ROOT,s["exe_path"]),os.path.join(ROOT,RT[s["vb_version"]]))
    unk=collections.Counter(); fam=collections.Counter(); ctx={}
    desyncs=[]
    for mod in r.get("modules",[]):
        for p in mod.get("procs",[]) or []:
            if p.get("desync_off") is not None:
                ins=p.get("instructions") or []
                desyncs.append(dict(module=mod.get("name"),proc=p.get("name"),
                    desync_off=p["desync_off"],n_insns=len(ins),
                    tail=[(hex(x["token"]),x.get("mnemonic")) for x in ins[-6:]]))
            ins=p.get("instructions") or []
            for i,x in enumerate(ins):
                key=None
                if x.get("mnemonic") is None: unk[x["token"]]+=1; key=("unk",x["token"])
                elif "FAMILY" in str(x.get("mnemonic")): fam[(x["token"],x["mnemonic"])]+=1; key=("fam",x["token"],x["mnemonic"])
                if key and key not in ctx:
                    ctx[key]=[ins[j].get("mnemonic") for j in range(max(0,i-3),min(len(ins),i+4))]
    row=dict(name=s["name"],vb_version=s["vb_version"],
        unknown_tokens=[dict(token=hex(k),count=v,ctx=ctx[("unk",k)]) for k,v in unk.most_common()],
        family_tokens=[dict(token=hex(k[0]),mnemonic=k[1],count=v,ctx=ctx[("fam",k[0],k[1])]) for k,v in fam.most_common()],
        desyncs=desyncs)
    out.append(row)
    print(s["vb_version"],s["name"],"unk_insns",sum(unk.values()),row["unknown_tokens"][:8],
          "fam_insns",sum(fam.values()),row["family_tokens"][:5],"desyncs",desyncs,flush=True)
json.dump(out,open(os.path.join(HERE,os.environ.get("OUT","probe_blind.json")),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
for ver in (1,2,3):
    u=collections.Counter(); f=collections.Counter()
    for row in out:
        if row["vb_version"]!=ver: continue
        for t in row.get("unknown_tokens",[]): u[t["token"]]+=t["count"]
        for t in row.get("family_tokens",[]): f[(t["token"],t["mnemonic"])]+=t["count"]
    print("VB",ver,"unknown insns",sum(u.values()),u.most_common(15))
    print("VB",ver,"family insns",sum(f.values()),f.most_common(15))
