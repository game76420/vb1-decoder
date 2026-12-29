import importlib.util, os, struct
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
spec=importlib.util.spec_from_file_location('dec',os.path.join(os.path.dirname(__file__),'vb1_decoder.py'))
D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
exe=os.path.join(ROOT,'work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE')
ne=D.NEFile(open(exe,'rb').read())
forms,proj,blob,skip=D._vb23_parse_forms(ne,3)
pool=D._vb23_parse_declare_pool(blob)
seg3=ne.segment_bytes(ne.segments[2])
proc,ext=D._vb23_scan_seg3_records(seg3,3)
sym={90+r['off']-pool['pool_start']:r['name'] for r in pool['records']}
# id2 template records scan generic
for o in range(len(blob)-8):
    md,size,c,d=struct.unpack_from('<4H',blob,o)
    if size and size%2==0 and 20<=size<=16384 and c==0 and d==30 and o+8+size<=len(blob):
        print(f'template @{o} md={md} size={size}')
# seg3 header / module descriptors at w10 values
for base in sorted({w[10] for w in ext.values()}):
    print('w10',base,'seg3 words',struct.unpack_from('<32H',seg3,base) if base+64<=len(seg3) else None)
# dump blob hex around pool_start-200..pool_start
print('blob pre-pool',blob[pool['pool_start']-64:pool['pool_start']].hex(' '))
print('blob[0:128]',blob[:128].hex(' '))
# For BitBlt w12=228: try blob offsets: search patterns? dump blob[0:1200] printable runs
import re
for m in re.finditer(rb'[ -~]{4,}',blob[:pool['pool_start']]):
    print('str',m.start(),m.group()[:60])
