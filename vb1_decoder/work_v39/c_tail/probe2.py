import importlib.util, os
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
s=importlib.util.spec_from_file_location("d","backup_v38_decoder.py"); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
exe=os.path.join(ROOT,"work_v38/e_blind/samples/WIZFOR_ZIP/extracted/WFORMAT.EXE")
r=D.analyze(exe,os.path.join(ROOT,"work_v3/orig/vbrun100.dll"))
for mod in r["modules"]:
  for p in mod.get("procs",[]):
    if p.get("desync_off") is not None:
      ins=p["instructions"]
      for n,i in enumerate(ins):
        print(n,hex(i["off"]),hex(i["token"]),i["mnemonic"],i["operands"],repr(i.get("string",""))[:60])
