"""VBTOOLS.VBX MODEL pprops 靜態解析（不執行）。"""
import os,sys
sys.path.insert(0,'../../work_v19'); sys.path.insert(0,'.')
import backup_v25_decoder as D
# reuse research parser but point its D
import importlib.util
s=importlib.util.spec_from_file_location("rvm","../../work_v19/research_vbx_model.py")
# research module imports vb1_decoder from ROOT - that is v25 body, fine for NEFile
m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
for path in ["samples/G630_WINSHARK/extracted/VBTOOLS.VBX","samples/G630_WINSHARK/extracted/CARDS.DLL"]:
 print("==",path,os.path.getsize(path))
 try: models=m.find_models(path)
 except Exception as e: print("ERR",e); continue
 for mod in models: print(mod)
