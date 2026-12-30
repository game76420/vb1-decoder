import importlib.util, struct, os, collections
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..')); os.chdir(ROOT)
s=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
r=D.analyze("work_v22/c_blind/samples/BBox10/extracted/BLACKBOX.EXE","work_v6/runtime/VBRUN200.DLL")
for mod in r['modules']:
 print(mod['name'],(mod.get('module_descriptor') or {}).get('module_desc_off'))
 for pr in mod['procs']:
  sg=pr.get('signature') or {}
  acc=collections.Counter((i['mnemonic'],i['operands'][0]) for i in pr['instructions'] if i['mnemonic'] and 'LOCAL' in i['mnemonic'] and i['operands'] and i['operands'][0]<0x8000)
  print(pr['name'],(pr.get('event') or {}).get('event'),'n',sg.get('nparam'),[p.get('type') for p in sg.get('params',[])],'inf',sg.get('types_inferred'),'words', (pr.get('descriptor') or {}).get('words'))
  print('  ',sorted(acc.items(),key=lambda kv:kv[0][1]))
