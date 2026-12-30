import importlib.util, os, sys, collections
sys.path.insert(0,'work_v19/b'); import collect as C
spec=importlib.util.spec_from_file_location('dec','work_v33/b_sig_declare/vb1_decoder.py'); DEC=importlib.util.module_from_spec(spec); spec.loader.exec_module(DEC)
rel='work_v22/c_blind/samples/FootSteps10/extracted/FOOTBALL.EXE'
r=DEC.analyze(rel, C.RT[2])
for f in r['forms']:
 print(f['name'], 'records',len(f.get('control_records') or []),'events',len(f.get('events') or []))
 for c in f.get('control_records') or []:
  print(' ',c['index'],c.get('array_index'),c['name'],c['class_guess'],c.get('class_code'),c.get('vbx'))
 for e in f.get('events') or []:
  print('  ev',e['control'],e['event'],e['event_index'],e['seg'],e['proc_index'],e.get('param_types'))
