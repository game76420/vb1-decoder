#!/usr/bin/env python3
import importlib.util, os, sys, collections
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
sys.path.insert(0,os.path.join(ROOT,'work_v19','b')); sys.path.insert(0,os.path.join(ROOT,'work_v22')); sys.path.insert(0,os.path.join(ROOT,'work_v24')); sys.path.insert(0,os.path.join(ROOT,'work_v25','e_blind'))
import collect as C
from collect147 import plan147
from quant_v25 import plan206
spec=importlib.util.spec_from_file_location('dec',os.path.join(ROOT,'vb1_decoder.py')); DEC=importlib.util.module_from_spec(spec); spec.loader.exec_module(DEC)
want=sys.argv[1:] or ['DBLMATCH.EXE','FS.EXE']
plan={p[0]:p for p in plan206()+plan147()}
for name in want:
 p=plan[name]; exe=os.path.join(ROOT,p[1]); ver=p[2]
 r=DEC.analyze(exe,os.path.join(ROOT,C.RT[ver]))
 by={}
 for mod in r['modules']:
  for pr in mod['procs']: by[pr.get('desc')]=(mod,pr)
 direct=DEC.VB23_DIRECT_CALL_TOKENS[ver]
 shown=0
 print('===',name,ver)
 for mod in r['modules']:
  for pr in mod['procs']:
   ins=pr['instructions']
   for idx,i in enumerate(ins):
    if i['token'] in direct and i['operands'] and i['operands'][0]>0:
     tgt=by.get(i['operands'][1] if len(i['operands'])>1 else None)
     if not tgt: continue
     sg=tgt[1].get('signature') or {}
     if shown>=8: break
     shown+=1
     print(f"\n-- caller {mod['name']}/{pr['name']} -> {tgt[0]['name']}/{tgt[1]['name']} nargs={i['operands'][0]} sig={sg.get('kind')} nparam={sg.get('nparam')} params={[(x.get('type'),x.get('byref'),x.get('proven')) for x in sg.get('params',[])]} tp={sg.get('types_proven')} tile={sg.get('param_desc_tile')}")
     for j in range(max(0,idx-28),min(len(ins),idx+3)):
      x=ins[j]; print('  ',j-idx,x['mnemonic'],x['operands'])
   if shown>=8: break
  if shown>=8: break
