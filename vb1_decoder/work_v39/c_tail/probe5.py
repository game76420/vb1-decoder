import importlib.util, os
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
s=importlib.util.spec_from_file_location("d","vb1_decoder.py"); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
r=D.analyze(os.path.join(ROOT,"work_v38/e_blind/samples/WIZFOR_ZIP/extracted/WFORMAT.EXE"),os.path.join(ROOT,"work_v3/orig/vbrun100.dll"))
print(D.render_pseudo(r))
