import importlib.util, collections
s=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
r=D.analyze("work_v6/samples/vb2/ball-climber/BALLCLIM.EXE","work_v6/runtime/VBRUN200.DLL")
for mod in r['modules']:
 for name,lines in (mod.get('pseudo_basic') or {}).items():
  if 'KeyPress' in name or 'Proc5' in name:
   print('\n==',name); print('\n'.join(lines[:40]))
r=D.analyze("work_v6/samples/vb2/four-seasons/FS.EXE","work_v6/runtime/VBRUN200.DLL")
for mod in r['modules']:
 for pr in mod['procs']:
  if 'opt' in pr['name'] or 'txtName' in pr['name']:
   print(pr['name'],pr.get('event'),pr.get('signature'))
 for name,lines in (mod.get('pseudo_basic') or {}).items():
  if 'optAuto' in name or 'txtName' in name:
   print('\n==',name); print('\n'.join(lines[:30]))
