#!/usr/bin/env python3
import collections, importlib.util, json, os, struct, sys
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,"..",".."))
RT={1:"work_v3/orig/vbrun100.dll",2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
def load(p,n="dec"):
    s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
D=load(os.path.join(HERE,"vb1_decoder.py"))
sel={s["name"]:s for s in json.load(open(os.path.join(HERE,"sources.json")))["selected"]}
def ana(name,D=D):
    s=sel[name]; return D.analyze(os.path.join(ROOT,s["exe_path"]),os.path.join(ROOT,RT[s["vb_version"]]))
for name in ["Ultima21","Scat101","Wingo130","PictureThis10"]:
    r=ana(name); unk=collections.Counter(); ctx={}
    for mod in r.get("modules",[]):
        for p in mod.get("procs") or []:
            ins=p.get("instructions") or []
            for i,x in enumerate(ins):
                if x.get("mnemonic") is None:
                    unk[x["token"]]+=1
                    ctx.setdefault(x["token"],[y.get("mnemonic") or hex(y["token"]) for y in ins[max(0,i-2):i+3]])
    print(name,"unknown tokens",[(hex(k),v,ctx[k]) for k,v in unk.most_common(15)])
# PTTD override trials
for tok,ln in [(0x2A69,2),(0x2A69,4),(0x1D63,0),(0x1D63,4)]:
    D2=load(os.path.join(HERE,"vb1_decoder.py"),"dec2")
    D2.VB3_OVERRIDE[tok]=ln
    r=ana("PictureThis10",D2); t=r["totals"]
    print("PTTD trial",hex(tok),ln,"desync",t["desyncs"],"restored",t["pseudo_restored"],"/",t["pseudo_statements"],"known",t["known"],"/",t["tokens"])
