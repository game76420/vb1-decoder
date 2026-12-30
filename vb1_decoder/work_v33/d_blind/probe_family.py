import json,os,sys,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import backup_v32_decoder as D
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
sel={s['name']:s for s in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sources.json')))['selected']}
RT={1:"work_v3/orig/vbrun100.dll",2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
for name in sys.argv[1:]:
 s=sel[name]; r=D.analyze(os.path.join(ROOT,s['exe_path']),os.path.join(ROOT,RT[s['vb_version']]))
 c=collections.Counter(); ctx={}
 for mod in r.get('modules',[]):
  for p in mod.get('procs',[]) or []:
   ins=p.get('instructions') or []
   for i,x in enumerate(ins):
    if x.get('mnemonic') and 'FAMILY' in x['mnemonic']:
     c[(x['token'],x['mnemonic'])]+=1
     ctx.setdefault((x['token'],x['mnemonic']),[ins[j].get('mnemonic') for j in range(max(0,i-3),min(len(ins),i+4))])
 print(name,[(hex(k[0]),k[1],v,ctx[k]) for k,v in c.most_common(15)],flush=True)
