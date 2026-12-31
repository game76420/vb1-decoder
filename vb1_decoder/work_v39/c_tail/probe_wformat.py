import importlib.util, os, json
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
s=importlib.util.spec_from_file_location("d","vb1_decoder.py"); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
exe=os.path.join(ROOT,"work_v38/e_blind/samples/WIZFOR_ZIP/extracted/WFORMAT.EXE")
rt=os.path.join(ROOT,"work_v3/orig/vbrun100.dll")
r=D.analyze(exe,rt)
for mod in r["modules"]:
    for p in mod.get("procs",[]):
        if p.get("desync_off") is not None:
            print(mod.get("name"),p.get("name"),"desync",p["desync_off"],hex(p["desync_off"]),"insns",len(p["instructions"]))
            for i in p["instructions"][-40:]:
                print(hex(i["off"]),hex(i["token"]),i["mnemonic"],i["operands"],i.get("string",""))
            print("pseudo:",p.get("pseudo_basic","")[-2000:])
