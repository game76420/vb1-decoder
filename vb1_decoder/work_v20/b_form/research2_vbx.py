#!/usr/bin/env python3
import os,sys,re,struct,hashlib,collections
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'../..'));sys.path.insert(0,ROOT);sys.path.insert(0,os.path.join(ROOT,'work_v19'))
import vb1_decoder as D
from research_vbx_model import find_models, strings_in, parse_pprops

# census instances from cache
import pickle
rows=pickle.load(open(os.path.join(ROOT,'work_v19/controls_after.pkl'),'rb'))
EV=set(D._FP_EV_MAP)|D._FP_EV_NO_PROP
inst=collections.defaultdict(list)
for r in rows:
 for f in r['forms']:
  for c in f['controls']:
   cls=c.get('class_name') or ''
   if cls.startswith('VBX:') and cls not in EV:
       inst[cls].append((r['sample'],r['ver'],f.get('name'),c))
print('unmapped VBX classes/instances:')
for cls,v in sorted(inst.items(),key=lambda kv:-len(kv[1])):
    print(cls,len(v),[(s,ver,form,c['name'],c.get('geometry_abs') or c.get('geometry'),(c.get('appearance') or {}).get('parse_ok'),(c.get('appearance') or {}).get('props')) for s,ver,form,c in v[:4]])

print('\n=== CMDIALOG.VBX variants ===')
seen={}
for base,dirs,files in os.walk(ROOT):
    if 'work_v20' in base: continue
    for fn in files:
        if fn.upper()=='CMDIALOG.VBX':
            p=os.path.join(base,fn);h=hashlib.sha256(open(p,'rb').read()).hexdigest()
            seen.setdefault(h,[]).append(os.path.relpath(p,ROOT))
for h,paths in seen.items():
    p=os.path.join(ROOT,paths[0]);data=open(p,'rb').read()
    print(paths[0],'copies',len(paths),'size',len(data),'sha',h[:12])
    try: ne=D.NEFile(data,os.path.basename(p))
    except Exception as e: print(' NE fail',e);continue
    print(' autodata',ne.autodata,'segs',[(s['index'],s['length'],s['flags']) for s in ne.segments],'imports',ne.imported_modules)
    print(' models',find_models(p))
    if 1<=ne.autodata<=len(ne.segments):
        d=ne.segment_bytes(ne.segments[ne.autodata-1]);strings=strings_in(d)
        print(' data len',len(d),'strings sample',[s for s in strings.values() if len(s)>=3][:60])
        for target in ('CommonDialog','CMDialog','Dialog'):
            offs=[o for o,s in strings.items() if s==target]
            print('  string',target,offs)
            for o in offs:
                # find u16 pointers to o in data
                ptrs=[i for i in range(0,len(d)-1,2) if struct.unpack_from('<H',d,i)[0]==o]
                print('   ptrs to it',ptrs[:20])
                for i in ptrs[:10]:
                    print('    ctx',i, [hex(struct.unpack_from('<H',d,j)[0]) for j in range(max(0,i-10),min(len(d)-1,i+20),2)],
                          [strings.get(struct.unpack_from('<H',d,j)[0]) for j in range(max(0,i-10),min(len(d)-1,i+20),2)])
