import importlib.util,os,sys,json
spec=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
ROOT=os.path.abspath("../..")
for label,rel,ver in [("WS","work_v20/d_blind/samples/WordsearchMania/extracted/WS.EXE",3),("rodent","work_v3/orig/rodent.exe",1)]:
 rt={1:"work_v3/orig/vbrun100.dll",3:"work_v6/runtime/VBRUN300.DLL"}[ver]
 exe=os.path.join(ROOT,rel); r=D.analyze(exe,os.path.join(ROOT,rt))
 out=os.path.join("exports_test",label); st=D.export_project(exe,r,out)
 print(label,{k:st[k] for k in ('parsed_props','exported_named','exported_comment','lost_props','resolved_props','resolved_by_kind','prop_named_ratio','prop_resolved_ratio','pictures','picture_sentinel')})
