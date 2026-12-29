import importlib.util, struct, collections, os
spec=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
ROOT=os.path.abspath("../..")
path=os.path.join(ROOT,"work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE")
data=open(path,'rb').read(); ne=D.NEFile(data)
print("segs",ne.segments)
print("resources",[(r['type'],r['id'],r['length']) for r in ne.resources])
seg3=ne.segment_bytes(ne.segments[2]); print("seg3 len",len(seg3))
proc,ext=D._vb23_scan_seg3_records(seg3,3)
print("proc",len(proc),"ext",len(ext))
for off in sorted(ext):
    print("EXT",off,ext[off])
# chain from 72 module descriptors
md=72
while md!=0xFFFF and md+64<=len(seg3):
    w=struct.unpack_from("<32H",seg3,md); print("MODDESC",md,list(w))
    if w[0]!=22: break
    md=w[15]
# descriptor chain w13 starting each module table? tables from relocations
info=D._vb23_parse_seg3(ne,3,{})
print("modules",{k:(v['table'],v['module_desc_off']) for k,v in info['modules'].items()})
for seg,mod in sorted(info['modules'].items()):
    chain=[];cur=mod['table'];seen=set()
    while cur not in seen and cur+56<=len(seg3) and cur!=0xFFFF:
        seen.add(cur); w=struct.unpack_from("<28H",seg3,cur)
        kind='EXT' if cur in ext else ('PROC' if cur in proc else '?')
        chain.append((cur,kind,w[6],w[12],w[20],w[23]))
        cur=w[13]
        if len(chain)>80: break
    print("CHAIN seg",seg,chain)
# global blob
blob=None
for r in ne.resources:
    if r['type']=="RCDATA" and r['id']==2: blob=ne.resource_bytes(r)
print("blob len",len(blob) if blob else None, blob[:64].hex(' ') if blob else '')
pool=D._vb23_parse_declare_pool(blob); print(pool['pool_start'], pool['records'][-1])
# hexdump before pool and after pool end
def hd(b,base):
    for i in range(0,len(b),16):
        chunk=b[i:i+16]
        print(f"{base+i:5d}",chunk.hex(' '),''.join(chr(c) if 32<=c<127 else '.' for c in chunk))
print("--- blob 0..pool_start (first 512 + last 256 before pool)")
hd(blob[:512],0); print('...'); hd(blob[pool['pool_start']-256:pool['pool_start']],pool['pool_start']-256)
end=pool['records'][-1]['off']+1+len(pool['records'][-1]['name'])+3
print("--- after pool end",end); hd(blob[end:end+512],end)
