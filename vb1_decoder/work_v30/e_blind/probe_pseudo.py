import json,os,sys,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import backup_v29_decoder as D
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
sel={s['name']:s for s in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sources.json')))['selected']}
RT={1:"work_v3/orig/vbrun100.dll",2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
name=sys.argv[1]; s=sel[name]
r=D.analyze(os.path.join(ROOT,s['exe_path']),os.path.join(ROOT,RT[s['vb_version']]))
print(r['totals'])
for mod in r.get('modules',[]):
 print('MODULE',mod.get('name'),mod.get('stats'))
 pl=mod.get('pseudo') or []
 if isinstance(pl,str): pl=pl.splitlines()
 for line in pl[:60]: print(line)
 print('---procs',len(mod.get('procs') or []))
 for p in (mod.get('procs') or [])[:3]:
  print(p.get('name'),{k:v for k,v in p.items() if k not in ('instructions','pseudo')})
  for x in (p.get('instructions') or [])[:25]: print(' ',hex(x['token']),x.get('mnemonic'),x.get('operands'))
