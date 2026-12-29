import json,os,sys,collections
sys.path.insert(0,'.'); import backup_v25_decoder as D
ROOT=os.path.abspath('../..')
sel={s['name']:s for s in json.load(open('sources.json'))['selected']}
RT={1:"work_v3/orig/vbrun100.dll",2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
for name in ['DISKERS','WINSHARK']:
 s=sel[name]; exe=os.path.join(ROOT,s['exe_path'])
 r=D.analyze(exe,os.path.join(ROOT,RT[s['vb_version']]))
 print('==',name,r['totals'])
 for mod in r.get('modules',[]):
  for p in mod.get('procs',[]) or []:
   if p.get('desync_off') is not None:
    print(' desync proc',p.get('name'),hex(p['desync_off']))
    ins=p.get('instructions') or []
    for i in ins[-15:]: print('  ',i)
 # forms parse errors
 forms=r.get('forms') or []
 if isinstance(forms,dict): forms=list(forms.values())
 for f in forms:
  if not isinstance(f,dict): continue
  for c in f.get('controls') or []:
   if isinstance(c,dict) and (c.get('appearance') or {}).get('parse_error'):
    print(' perr form',f.get('name'),'ctrl',c.get('name'),c.get('class'),c.get('appearance'))
