import json,os,sys,importlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
D=importlib.import_module(sys.argv[1])
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
sel={s['name']:s for s in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sources.json')))['selected']}
RT={1:"work_v3/orig/vbrun100.dll",2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
name,pat=sys.argv[2],(sys.argv[3] if len(sys.argv)>3 else '')
s=sel[name]; r=D.analyze(os.path.join(ROOT,s['exe_path']),os.path.join(ROOT,RT[s['vb_version']]))
for mod in r.get('modules',[]):
 for proc,lines in (mod.get('pseudo_basic') or {}).items():
  for i,line in enumerate(lines):
   if pat.lower() in line.lower(): print(mod.get('name'),proc,i,line)
t=r['totals']; print('stmt',t['pseudo_statements'],'restored',t['pseudo_restored'],'partial',t['pseudo_partial'],'desync',t['desyncs'])
