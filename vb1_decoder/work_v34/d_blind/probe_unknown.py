import json,os,sys,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import backup_v33_decoder as D
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
sel=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sources.json')))['selected']
RT={1:"work_v3/orig/vbrun100.dll",2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
only=sys.argv[1:] 
for s in sel:
 if s['vb_version']==1: continue
 if only and s['name'] not in only: continue
 r=D.analyze(os.path.join(ROOT,s['exe_path']),os.path.join(ROOT,RT[s['vb_version']]))
 unk=collections.Counter(); ctx={}
 for mod in r.get('modules',[]):
  for p in mod.get('procs',[]) or []:
   ins=p.get('instructions') or []
   for i,x in enumerate(ins):
    if x.get('mnemonic') is None:
     unk[x['token']]+=1
     ctx.setdefault(x['token'],[ins[j].get('mnemonic') for j in range(max(0,i-3),min(len(ins),i+4))])
 print(s['vb_version'],s['name'],[(hex(k),v,ctx[k]) for k,v in unk.most_common(20)],flush=True)
