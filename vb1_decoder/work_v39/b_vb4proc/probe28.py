import sys, json, struct, re
sys.path.insert(0,'../..')
import vb1_decoder as D
samples={s['name']:s for s in json.load(open('../../work_v38/f_vb4/quantify_vb4.json'))['samples']}
for name in ['QUOTEDAY','ctltk16','APHVB423']:
    s=samples[name]; data=open('../../'+s['path'],'rb').read(); ne=D.NEFile(data,name)
    print('\n==',name)
    for res in D._vb4_named_resources(ne):
        if res['type_name'].upper()!='TYPELIB': continue
        blob=data[res['file_off']:res['file_off']+res['length']]
        print('typelib id',res['id_name'],'len',len(blob),'head',blob[:64].hex(' '))
        for m in re.finditer(rb'[ -~]{3,}',blob):
            print(hex(m.start()),m.group().decode(),blob[max(0,m.start()-8):m.start()].hex())
