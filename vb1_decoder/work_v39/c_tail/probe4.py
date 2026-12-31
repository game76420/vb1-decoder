import importlib.util, os, struct
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
s=importlib.util.spec_from_file_location("d","backup_v38_decoder.py"); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
exe=os.path.join(ROOT,"work_v38/e_blind/samples/WIZFOR_ZIP/extracted/WFORMAT.EXE")
data=open(exe,"rb").read(); ne=D.NEFile(data,"WFORMAT.EXE")
for res in ne.resources:
    if res["type"]!="RCDATA": continue
    blob=ne.resource_bytes(res); mod=D.Module(res["id"],blob,res["file_off"])
    for p in mod.procs:
        if p["code_start"]<=0x1420<p["code_end"]:
            print("mod",res["id"],mod.name if hasattr(mod,'name') else '',p)
            for base in range(0x1520,0x1620,16):
                words=[struct.unpack_from("<H",blob,base+k)[0] for k in range(0,16,2)]
                print(hex(base)," ".join("%04x"%w for w in words))
