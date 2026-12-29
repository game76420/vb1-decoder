import importlib.util, json
s=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
data=open("work_v22/c_blind/samples/ViaPrint/extracted/ROTEXT1.VBX",'rb').read()
r=D.analyze_vbx_bytes(data,"ROTEXT1.VBX")
print(json.dumps(r,ensure_ascii=False,indent=1,default=str)[:6000])
