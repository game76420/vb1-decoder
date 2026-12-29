import os,sys,importlib.util
sys.path.insert(0,'.'); import vb1_decoder as D
ROOT=os.path.abspath('../..')
s=importlib.util.spec_from_file_location("rvm","../../work_v19/research_vbx_model.py")
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
print(m.find_models("samples/VB3_GIFWEB15_ZIP/extracted/IMVB3.VBX"))
cap=[]; orig=D._fp_appearance
def wrap(stream,cls):
 r=orig(stream,cls)
 if cls=='VBX:ImageMan': cap.append((r.get("parse_ok"),r.get("parse_error"),r.get("props"),stream.hex()))
 return r
D._fp_appearance=wrap
D.analyze(os.path.join(ROOT,"work_v26/e_blind/samples/VB3_GIFWEB15_ZIP/extracted/GIFWEB.EXE"),os.path.join(ROOT,"work_v6/runtime/VBRUN300.DLL"))
for c in cap: print(c)
print("ImageMan types",sorted((pid,t) for (cl,pid),t in D._FP_PROP_TYPES.items() if cl=='VBX:ImageMan'))
