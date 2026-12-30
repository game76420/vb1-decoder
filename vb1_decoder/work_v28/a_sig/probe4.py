import importlib.util, os
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')); os.chdir(ROOT)
s=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
r=D.analyze("work_v22/c_blind/samples/BBox10/extracted/BLACKBOX.EXE","work_v6/runtime/VBRUN200.DLL")
for mod in r['modules']:
 for name,lines in (mod.get('pseudo_basic') or {}).items():
  if name in ('Form1_Proc20','Form1_Proc2','Form_MouseDown','Form_MouseUp','Form1_Proc28'):
   print('\n==',name); print('\n'.join(lines[:30]))
 for pr in mod['procs']:
  if pr['name'] in ('Form1_Proc20','Form_MouseUp'):
   print('\nINSN',pr['name'])
   for i in pr['instructions'][:36]: print(i['mnemonic'],i['operands'])
