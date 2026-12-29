import importlib.util, os, collections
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
for off in sorted(ext):
    w=ext[off]
    print(f"{sym.get(w[23]):28} "+" ".join(f"{i}:{x}" for i,x in enumerate(w)))
