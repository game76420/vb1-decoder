import importlib.util, os, struct
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
s=importlib.util.spec_from_file_location("d","backup_v38_decoder.py"); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
exe=os.path.join(ROOT,"work_v38/e_blind/samples/WIZFOR_ZIP/extracted/WFORMAT.EXE")
data=open(exe,"rb").read()
ne=D.NEFile(data,"WFORMAT.EXE")
print([(i,seg) for i,seg in enumerate(ne.segments)])
# find segment containing token stream: search BOS0+PROC_ENTRY pattern 51 36 82 3f
pat=bytes.fromhex("5136823f")
idx=data.find(pat); print("pat file off",hex(idx))
for i,seg in enumerate(ne.segments):
    b=ne.segment_bytes(seg)
    j=b.find(pat)
    if j>=0:
        print("seg",i,"off",hex(j))
        for base in range(j+0x100,j+0x220,16):
            words=[struct.unpack_from("<H",b,base+k)[0] for k in range(0,16,2)]
            print(hex(base-j+0x1420)," ".join("%04x"%w for w in words))
