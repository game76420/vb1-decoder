import json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import backup_v28_decoder as D
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'))
sel={s['name']:s for s in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sources.json')))['selected']}
RT={1:"work_v3/orig/vbrun100.dll",2:"work_v6/runtime/VBRUN200.DLL",3:"work_v6/runtime/VBRUN300.DLL"}
name=sys.argv[1]; toks={int(x,16) for x in sys.argv[2:]}
s=sel[name]; r=D.analyze(os.path.join(ROOT,s['exe_path']),os.path.join(ROOT,RT[s['vb_version']]))
shown=0
for mod in r.get('modules',[]):
 for p in mod.get('procs',[]) or []:
  ins=p.get('instructions') or []
  for i,x in enumerate(ins):
   if x['token'] in toks and shown<8:
    shown+=1; print(f"\n-- {mod.get('name')} {p.get('name')} @{i}")
    for j in range(max(0,i-8),min(len(ins),i+6)):
     y=ins[j]; print('  ',hex(y['token']),y.get('mnemonic'),y.get('operands'))
  # pseudo lines containing field/unknown markers
 for line in (mod.get('pseudo') or []):
  pass
print('pseudo sample:')
for mod in r.get('modules',[]):
 pl=mod.get('pseudo') or []
 if isinstance(pl,str): pl=pl.splitlines()
 for line in pl[:5]: print(line)
 break
