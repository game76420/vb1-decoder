import importlib.util,os,sys,collections
ROOT=os.path.abspath('../..'); sys.path.insert(0,os.path.join(ROOT,'work_v40')); sys.path.insert(0,os.path.join(ROOT,'work_v19','b'))
from quant_v40 import plan353
import collect as C
s=importlib.util.spec_from_file_location('dec','vb1_decoder.py'); dec=importlib.util.module_from_spec(s); s.loader.exec_module(dec)
LOOP_HEAD=('FOR_SETUP','FOR_VARIANT','WHILE_HEAD','DO_WHILE_HEAD','DO_HEAD','FOR_NEXT')
LOOP_TAIL=('NEXT_','WEND_BRANCH','LOOP_BRANCH','FOR_NEXT')
want={'BUBBLE4','WOLFSB1','STARDUST','MINESWEEPER','FIGURPIC','RENT3','WINMINE','GOLF3','WINTILE','FIFTEEN'}
for name,rel,ver,grp in plan353():
 if name not in want: continue
 a=dec.analyze(os.path.join(ROOT,rel),runtime_path=os.path.join(ROOT,C.RT[ver]))
 for mod in a.get('modules',[]):
  for p in mod.get('procs',[]):
  insns=p.get('insns') or []
  epi=[i['off'] for i in insns if (i['mnemonic'] or '') in ('PROC_EPILOGUE','END_PROC')]
  for i,ins in enumerate(insns):
   if (ins['mnemonic'] or '').startswith('EXIT_BRANCH') and ins['operands']:
    tgt=ins['operands'][-1]
    if epi and tgt>=min(epi)-2:
     prior=[x['mnemonic'] for x in insns[:i]]
     heads=sum(1 for m in prior if m and m.startswith(LOOP_HEAD))
     tails=sum(1 for m in prior if m and m.startswith(LOOP_TAIL))
     sig=(p.get('signature') or {}).get('kind')
     print(name,p['name'],'sig',sig,'heads',heads,'tails',tails,'tgt-epi',tgt-min(epi))
