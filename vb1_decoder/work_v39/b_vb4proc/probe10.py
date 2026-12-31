import sys, json, collections
sys.path.insert(0,'../..')
import vb1_decoder as D
samples=json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']
for s in samples:
    rpt=D.analyze('../../'+s['path'])
    for f in rpt['forms']:
        for c in f['control_records']:
            if c['class_code'] in (255,22,23) or c['class_code'] is None:
                print(s['name'],f['name'],c['index'],c['name'],c['class_code'],c['class_guess'],c['caption'],c['geometry'],'arr',c['array_index'])
    # typelib / project
    print(s['name'],'typelib',rpt['typelib_names'],'public',rpt['public_members'])
