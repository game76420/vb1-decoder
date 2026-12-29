#!/usr/bin/env python3
"""定位 v21 desync 4：逐模組/程序/token。只靜態分析。"""
import importlib.util, json, os, struct, sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
def load(p):
 s=importlib.util.spec_from_file_location("dec",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
D=load(os.path.join(ROOT,"vb1_decoder.py"))
RT={2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
SAMPLES=[("Infothek","work_v13/blind/samples/INFOTK15_ZIP/extracted/INFOTHEK.EXE",3),
("WindowsMailManager","work_v16/blind_vb2/samples/WMM131_ZIP/extracted/WMM.EXE",2),
("FontMonster","work_v16/blind_vb3/samples/FMONS342_ZIP/extracted/FMONSTER.EXE",3)]
out=[]
for name,rel,ver in SAMPLES:
 exe=os.path.join(ROOT,rel); rt=os.path.join(ROOT,RT[ver])
 r=D.analyze(exe,rt)
 print(f"\n=== {name} VB{ver} totals desync={r['totals'].get('desyncs')} restored={r['totals'].get('pseudo_restored')}/{r['totals'].get('pseudo_statements')}")
 for mi,mod in enumerate(r.get("modules",[])):
  # dump keys
  print(f" module[{mi}] keys={sorted(mod.keys())} name={mod.get('name')} stats={mod.get('stats')}")
  for pi,p in enumerate(mod.get("procs",[]) or []):
   if p.get("desync_off") is not None:
    print(f"  PROC desync idx={pi} { {k:p.get(k) for k in p if k!='instructions'} }")
    ins=p.get("instructions",[])
    for insn in ins[-25:]:
        print(f"    @{insn['off']:04x} tok={insn['token']:04X} {insn.get('mnemonic')} ops={insn.get('operands')} oplen={insn.get('oplen')} str={insn.get('string')!r}")
    out.append(dict(sample=name,ver=ver,module=mi,modname=mod.get('name'),proc_idx=pi,proc={k:v for k,v in p.items() if k!='instructions'},tail=ins[-30:]))
 # also pseudo lines containing desync?
 # raw segment info via internals: try find code segments
 try:
  data=open(exe,'rb').read(); ne=D.NEFile(data,os.path.basename(exe))
  print(" segments:", [(s.get('index'),s.get('is_code'),s.get('length'),s.get('file_offset')) for s in ne.segments])
 except Exception as e: print(" ne err",e)
json.dump(out,open(os.path.join(os.path.dirname(__file__),"desync_locate.json"),"w"),ensure_ascii=False,indent=1,default=str)
print("\nwrote desync_locate.json",len(out))
