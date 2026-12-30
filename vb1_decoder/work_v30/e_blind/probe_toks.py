import json,os,sys,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import backup_v29_decoder as D
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
sel={s['name']:s for s in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sources.json')))['selected']}
RT={1:"work_v3/orig/vbrun100.dll",2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
name,target=sys.argv[1],sys.argv[2]; s=sel[name]
r=D.analyze(os.path.join(ROOT,s['exe_path']),os.path.join(ROOT,RT[s['vb_version']]))
c=collections.Counter(); ops=collections.Counter()
for mod in r.get('modules',[]):
 for p in mod.get('procs',[]) or []:
  for x in p.get('instructions') or []:
   if x.get('mnemonic')==target: c[x['token']]+=1; ops[tuple(x.get('operands') or [])]+=1
print([(hex(k),v) for k,v in c.most_common()]); print(ops.most_common(10))
