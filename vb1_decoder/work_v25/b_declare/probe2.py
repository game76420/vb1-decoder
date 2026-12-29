import importlib.util, os, struct
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
spec=importlib.util.spec_from_file_location('dec',os.path.join(os.path.dirname(__file__),'vb1_decoder.py'))
D=importlib.util.module_from_spec(spec); spec.loader.exec_module(D)
exe=os.path.join(ROOT,'work_v22/c_blind/samples/Spades27/extracted/SPADES.EXE')
ne=D.NEFile(open(exe,'rb').read())
print('segs',[(s.get('index'),s['length'],s['flags']) for s in ne.segments])
forms,proj,blob,skip=D._vb23_parse_forms(ne,3)
print('blob len',len(blob) if blob else None,'forms',len(forms))
pool=D._vb23_parse_declare_pool(blob)
print('pool_start',pool['pool_start'],'recs',len(pool['records']))
for r in pool['records'][:12]: print(r, 'sym',90+r['off']-pool['pool_start'])
seg3=ne.segment_bytes(ne.segments[2]); print('seg3 len',len(seg3))
proc,ext=D._vb23_scan_seg3_records(seg3,3)
print('proc',len(proc),'ext',len(ext))
for off in sorted(ext):
    w=ext[off]
    print(f"ext@{off} w={w}")
    # name by w23
    sym={90+r['off']-pool['pool_start']:r['name'] for r in pool['records']}
    print('  name',sym.get(w[23]),'dll',sym.get(w[20]))
    break
# dump all ext compact
sym={90+r['off']-pool['pool_start']:r['name'] for r in pool['records']}
for off in sorted(ext, key=lambda o:(ext[o][10],ext[o][12])):
    w=ext[off]
    print(f"{sym.get(w[23])!r:32} off={off} w6={w[6]:#x} w10={w[10]} w12={w[12]} w20={w[20]}({sym.get(w[20])}) w23={w[23]} w2={w[2]} w13={w[13]} w18={w[18]} w26={w[26]} w27={w[27]:#x}")
