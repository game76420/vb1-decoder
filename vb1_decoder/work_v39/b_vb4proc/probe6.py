import sys, json
sys.path.insert(0,'../..')
import vb1_decoder as D
samples={s['name']:s for s in json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']}
for name in ['fishoot','T1VB416','QUOTEDAY','APHVB423','ctltk16']:
    s=samples[name]; r=D.analyze('../../'+s['path'])
    print('\n==',name,'project',r['project'],'public',r['public_members'],'declares',r['declares'])
    for f in r['forms']:
        print(f" form {f['name']} cap={f['caption']!r} seg{f['segment']}@{f['segment_offset']:#x} len={f['blob_length']:#x} count_byte={f['count_byte']}")
        for c in f['control_records']:
            print(f"   idx={c['index']} arr={c['array_index']} {c['class_guess']}({c['class_code']:#x}) {c['name']} cap={c['caption']!r} geom={c['geometry']} depth={c['depth']} parent={c['parent_pos']}")
