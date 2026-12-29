import importlib.util, struct, os, collections, sys
spec=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
ROOT=os.path.abspath("../.."); sys.path.insert(0,os.path.join(ROOT,"work_v19/b")); import collect as C
# Use analyze to get modules/procs code ranges + declares ext
exe=os.path.join(ROOT,"work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE")
r=D.analyze(exe, os.path.join(ROOT,C.RT[3]))
for m in r['modules'][:6]:
 print(m.get('name'),m.get('segment'),[(p['name'],p['code_start'],p['code_end']) for p in m['procedures'][:4]])
print('ext',[(e['desc_off'],e['w10_module_base'],e['w12'],e['name']) for e in r['ext_descriptors']])
