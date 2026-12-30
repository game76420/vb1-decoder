import collections, importlib.util, os, sys
ROOT=os.path.abspath('.')
sys.path.insert(0,'work_v19/b'); import collect as C
spec=importlib.util.spec_from_file_location('dec','work_v33/b_sig_declare/vb1_decoder.py'); DEC=importlib.util.module_from_spec(spec); spec.loader.exec_module(DEC)
samples=[('GroceryManager202','work_v22/c_blind/samples/GroceryManager202/extracted/GMW.EXE',2),
('CardsMore25','work_v22/c_blind/samples/CardsMore25/extracted/CARDS.EXE',3),
('Measures11','work_v22/c_blind/samples/Measures11/extracted/measures.exe',3),
('Spades27','work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE',3),
('FootBall10','work_v22/c_blind/samples/FootSteps10/extracted/FOOTBALL.EXE',2),
('GradeBook302','work_v22/c_blind/samples/GradeBook302/extracted/GRADEBK.EXE',3)]
for name,rel,ver in samples:
 r=DEC.analyze(os.path.join(ROOT,rel), os.path.join(ROOT,C.RT[ver]))
 print('\n==',name,'totals sig',r['totals'].get('sig_procs'),r['totals'].get('sig_full_proven'))
 for f in r.get('forms',[]):
  ctrls=f.get('controls') or []
  print(' form',f.get('name'),'seg',f.get('segment'),'ctrls',len(ctrls),'events',len(f.get('events') or []),
        collections.Counter(str(c)[:40] for c in ctrls))
  ev=f.get('events') or []
  print('   ev sample',[(e.get('control'),e.get('event'),e.get('seg'),e.get('proc_index')) for e in ev[:5]])
 for mod in r.get('modules',[]):
  procs=mod.get('procs',[])
  inc=[p for p in procs if not ((p.get('signature') or {}).get('types_proven') and (p.get('signature') or {}).get('nparam_proven'))]
  bound=sum(1 for p in procs if p.get('event'))
  if inc: print('  mod',mod.get('name'),'seg',mod.get('segment'),'procs',len(procs),'bound',bound,'inc',len(inc),
                 collections.Counter((p.get('signature') or {}).get('nparam') for p in inc))
