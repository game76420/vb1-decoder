import importlib.util, os, struct, collections, json
s=importlib.util.spec_from_file_location("dec","vb1_decoder.py"); D=importlib.util.module_from_spec(s); s.loader.exec_module(D)
for exe,ver in [("work_v6/samples/vb2/four-seasons/FS.EXE",2),("work_v6/samples/vb2/ball-climber/BALLCLIM.EXE",2)]:
    data=open(exe,'rb').read(); ne=D.NEFile(data)
    print('\n====',exe,'segments',[(sg['index'],sg['length'],hex(sg['flags'])) for sg in ne.segments])
    print('resources',[(r['type'],r['id'],r.get('length')) for r in ne.resources][:20])
    seg3=ne.segment_bytes(ne.segments[2]); print('seg3 len',len(seg3))
    forms,project,blob,skipped=D._vb23_parse_forms(ne,ver)
    print('global_blob len',len(blob) if blob else None,'forms',[f['name'] for f in forms])
    # proc counts
    handler=None
    # use analyze for module descriptor info (slow but 1 sample)
    r=D.analyze(exe,"work_v6/runtime/VBRUN200.DLL")
    for mod in r['modules']:
        md=mod.get('module_descriptor') or {}
        print('mod',mod['name'],'seg',mod['segment'],'table',md.get('table'),'md_off',md.get('module_desc_off'),'ok',md.get('module_ok'),'words',md.get('words'))
        for pr in mod['procs'][:14]:
            acc=collections.Counter((i['mnemonic'],tuple(i['operands'])) for i in pr['instructions'] if i['mnemonic'] and 'LOCAL' in i['mnemonic'] and i['operands'])
            sg=pr.get('signature') or {}
            print(' ',pr['name'],'ev',(pr.get('event') or {}).get('event'),'n',sg.get('nparam'),[p.get('type') for p in sg.get('params',[])],'desc',pr.get('desc'),'acc',acc.most_common(8))
    # dump seg3 words at module desc + operand region guess: print seg3[0:256] words
    print('seg3 first 64 words',[struct.unpack_from('<H',seg3,i*2)[0] for i in range(64)])
