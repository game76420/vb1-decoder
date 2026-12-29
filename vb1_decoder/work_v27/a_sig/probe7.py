import importlib.util
s=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
r=D.analyze("work_v22/c_blind/samples/ViaPrint/extracted/VIA.EXE","work_v6/runtime/VBRUN200.DLL")
for f in r['forms']:
 for c in f.get('control_records') or []:
  if 'Rotext' in str(c.get('class_guess')) or c.get('name')=='PicAngles':
   print(f['name'],c)
 for e in f.get('events') or []:
  if e.get('control')=='PicAngles': print('EV',e)
